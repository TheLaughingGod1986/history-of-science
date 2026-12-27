"""Preparation-only controller. Entry points accept only a controller-created local lab.

No live CLI, NAS adapter, cleanup, deletion or production authority exists here.
The accepted rsync/verification kernel is reused with two disclosed literal-name fixes.
"""
from contextlib import contextmanager
import datetime as dt
import hashlib
import json
import math
import multiprocessing as mp
import os
from pathlib import Path
import signal
import stat
import sys
import tempfile
import time
import uuid

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'J5989'))
sys.path.insert(0, str(HERE))
import paired_proposal as pp
import sweep_unified as sweep

Stop = pp.Stop
need = pp.need
UTC = dt.timezone.utc
REPOS = ('owb', 'hos', 'ww2')
USAGE = ('ps', 'lsof', 'tmux', 'launchd')
LEASE_NAME = 'studio-archive.lock'       # constant across rows, attempts and channels


def encoded(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False)+'\n').encode()


def sha(value):
    return hashlib.sha256(encoded(value)).hexdigest()


def directory_identity(path):
    try:
        with pp.Anchor(str(path)) as a:
            st = os.fstat(a.fd)
            fs = os.fstatvfs(a.fd)
            return [st.st_dev, st.st_ino, fs.f_fsid]
    except OSError as exc:
        raise Stop('directory identity unavailable') from exc


class Lab:
    """Own an ephemeral LOCAL fixture. Arbitrary live roots cannot be supplied to this API."""
    def __init__(self):
        self._tmp = tempfile.TemporaryDirectory(prefix='J7197-local-only-')
        self.root = Path(os.path.realpath(self._tmp.name))
        self._id = directory_identity(self.root)
        # No implicit disposal: interrupted fixtures are retained until the TEST explicitly disposes.
        self._tmp._finalizer.detach()
        for name in ('source', 'archive', 'state', 'receipts'):
            (self.root/name).mkdir()
        self.source, self.archive = self.root/'source', self.root/'archive'
        self.state, self.receipts = self.root/'state', self.root/'receipts'
        self._pins = {name: directory_identity(self.root/name) for name in ('source', 'archive', 'state', 'receipts')}

    def check(self, *paths):
        need(directory_identity(self.root) == self._id, 'fixture root changed')
        for name, identity in self._pins.items():
            need(directory_identity(self.root/name) == identity, 'fixture directory identity changed')
        for path in paths:
            raw = os.fspath(path)
            need(os.path.isabs(raw) and not raw.startswith('//') and os.path.normpath(raw) == raw,
                 'noncanonical fixture path')
            need(os.path.commonpath([raw, str(self.root)]) == str(self.root) and raw != str(self.root),
                 'outside synthetic fixture')
            # Reject links and non-directory ancestors even for not-yet-created paths.
            cur = self.root
            for component in Path(raw).relative_to(self.root).parts[:-1]:
                cur = cur/component
                if os.path.lexists(cur):
                    need(stat.S_ISDIR(os.lstat(cur).st_mode), 'unsafe fixture ancestor')
        need(directory_identity(self.state)[0] == self._id[0], 'external state changed device')
        need(directory_identity(self.receipts)[0] == self._id[0], 'external receipts changed device')


class Journal:
    """Exclusive immutable event files, fsynced with their directory; incomplete files STOP recovery.

    A mkdir intent without its committed identity never confers ownership on restart.
    The caller holds the stable lease; only the worker OR its reaping supervisor writes at a time.
    """
    def __init__(self, lab):
        need(isinstance(lab, Lab), 'local lab required')
        self.lab = lab
        self.read()

    def read(self):
        self.lab.check(self.lab.receipts)
        events, previous = [], '0'*64
        with pp.Anchor(str(self.lab.receipts)) as anchor:
            names = sorted(os.listdir(anchor.fd))
            for i, name in enumerate(names):
                need(name == f'{i:08d}.json', 'incomplete or unknown receipt entry')
                st = os.stat(name, dir_fd=anchor.fd, follow_symlinks=False)
                need(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and st.st_size <= 4_000_000,
                     'invalid receipt type or size')
                fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=anchor.fd)
                try:
                    data = b''
                    while len(data) <= 4_000_000:
                        chunk = os.read(fd, 65536)
                        if not chunk: break
                        data += chunk
                    need(pp.identity(os.fstat(fd)) == pp.identity(st), 'receipt changed')
                finally:
                    os.close(fd)
                try: event = json.loads(data)
                except (ValueError, UnicodeError): raise Stop('interrupted receipt')
                need(isinstance(event, dict) and set(event) == {'seq', 'previous', 'kind', 'data'} and event['seq'] == i
                     and event['previous'] == previous and encoded(event) == data,
                     'receipt chain invalid')
                previous = hashlib.sha256(data).hexdigest()
                events.append(event)
            need(sorted(os.listdir(anchor.fd)) == names, 'receipt namespace changed')
        return events

    def append(self, kind, data):
        events = self.read()
        previous = hashlib.sha256(encoded(events[-1])).hexdigest() if events else '0'*64
        event = dict(seq=len(events), previous=previous, kind=kind, data=data)
        blob = encoded(event)
        need(len(blob) <= 4_000_000, 'receipt size bound')
        with pp.Anchor(str(self.lab.receipts)) as a:
            a.create_exclusive(f'{len(events):08d}.json', blob)
        return event


@contextmanager
def studio_lease(lab):
    lab.check(lab.state)
    with pp.Anchor(str(lab.state)) as a:
        try:
            with pp.lease(a, LEASE_NAME):
                yield
        except BlockingIOError:
            raise Stop('studio lease occupied')


class Budget:
    """Pinned UTC day and monotonic finite row budget; 300 s reserve cannot be lowered."""
    def __init__(self, now, row_seconds, mono=time.monotonic):
        need(type(row_seconds) in (int, float) and math.isfinite(row_seconds) and row_seconds > 0,
             'finite positive row budget required')
        current = now()
        self.wall_stop = sweep.window_end(current) - dt.timedelta(seconds=300)
        self.start = current.replace(hour=1, minute=0, second=0, microsecond=0)
        remaining = (self.wall_stop-current).total_seconds()
        need(row_seconds >= sweep.MIN_TIMEOUT_S and remaining >= max(row_seconds, sweep.MIN_TIMEOUT_S),
             'row admission cutoff')
        self.now, self.mono = now, mono
        self.stop = mono() + min(remaining, row_seconds)

    def check(self):
        current = self.now()
        need(current.tzinfo is not None and current.utcoffset() == dt.timedelta(0)
             and self.start <= current < self.wall_stop and self.mono() < self.stop, 'deadline STOP')


def fresh(observed, now):
    try:
        stamp = dt.datetime.fromisoformat(observed)
        age = (now() - stamp).total_seconds()
    except (TypeError, ValueError):
        raise Stop('invalid observation timestamp')
    need(stamp.tzinfo is not None and stamp.utcoffset() == dt.timedelta(0)
         and 0 <= age <= 10, 'stale or non-UTC observation')


def references_path(root, reference):
    # References are explicit canonical absolute paths, not substring matches.
    need(os.path.isabs(reference) and not reference.startswith('//')
         and os.path.normpath(reference) == reference, 'unresolved reference path')
    ref = reference
    common = os.path.commonpath([root, ref])
    return common in (root, ref)


def pages(fetch, repo, kind, budget, now=None):
    """No first-page shortcut. Explicit terminal cursor, total count and stable snapshot required."""
    token, seen, items, snapshot, total = None, set(), [], None, None
    tokens = set()
    for _ in range(10000):
        budget.check()
        page = fetch(repo, kind, token)
        need(type(page) is dict and set(page) == {'items', 'next', 'total', 'snapshot', 'complete', 'observed_at'}
             and page['complete'] is True and type(page['items']) is list
             and type(page['total']) is int and page['total'] >= 0
             and isinstance(page['snapshot'], str) and bool(page['snapshot']), 'incomplete reference page')
        fresh(page['observed_at'], now or budget.now)
        if snapshot is None: snapshot, total = page['snapshot'], page['total']
        need((snapshot, total) == (page['snapshot'], page['total']), 'reference snapshot changed')
        for item in page['items']:
            need(type(item) is dict and set(item) == {'id', 'active', 'references'}
                 and isinstance(item['id'], str) and type(item['active']) is bool
                 and type(item['references']) is list
                 and all(isinstance(r, str) for r in item['references']), 'invalid reference item')
            need(item['id'] not in seen, 'duplicate reference item')
            seen.add(item['id']); items.append(item)
        nxt = page['next']
        if nxt is None:
            need(len(items) == total, 'truncated reference inventory')
            budget.check()
            return items
        need(isinstance(nxt, str) and bool(nxt) and nxt != token, 'invalid pagination cursor')
        # A cursor must be new even for empty pages.
        need(nxt not in tokens, 'pagination cycle')
        tokens.add(nxt); token = nxt
    raise Stop('pagination bound')


class Coverage:
    """Injected SYNTHETIC adapters only: no shell commands or connected APIs are executed.

    Real adapters require a separate scope and review. Each process view must explicitly cover
    argv, cwd, open files, environment and service/session launch specifications as appropriate.
    A permission error, unavailable command or omitted repo/view is an admission failure.
    """
    FIELDS = {'ps': {'argv', 'cwd', 'environment'}, 'lsof': {'open_files', 'cwd'},
              'tmux': {'sessions', 'panes', 'cwd', 'commands'},
              'launchd': {'jobs', 'arguments', 'working_directories', 'environment'}}
    def __init__(self, fetch, view, now):
        self.fetch, self.view, self.now = fetch, view, now

    def clear(self, root, budget):
        start = self.now()
        summaries = {}
        for repo in REPOS:
            for kind in ('pull_requests', 'queue'):
                entries = pages(self.fetch, repo, kind, budget, self.now)
                need(not any(x['active'] and any(references_path(root, r) for r in x['references']) for x in entries),
                     'active PR or queue reference')
                summaries[repo+':'+kind] = dict(count=len(entries), sha256=sha(entries))
        for name in USAGE:
            budget.check()
            view = self.view(name)
            need(type(view) is dict and set(view) == {'complete', 'fields', 'references', 'observed_at'}
                 and view['complete'] is True and type(view['fields']) is list
                 and set(view['fields']) == self.FIELDS[name]
                 and type(view['references']) is list
                 and all(isinstance(x, str) for x in view['references']), 'incomplete process coverage')
            fresh(view['observed_at'], self.now)
            need(not any(references_path(root, ref) for ref in view['references']), 'active process or service reference')
            summaries[name] = dict(count=len(view['references']), sha256=sha(view))
        budget.check()
        age = (self.now()-start).total_seconds()
        need(0 <= age <= 10, 'usage coverage not fresh')
        return summaries


def independent_inventory(row, budget):
    """Second implementation: fd-anchored scan, independent of r2_preflight.inventory()."""
    root = row['root']
    with pp.Anchor(root) as anchor:
        if not row.get('file_only'):
            # Treat every observed filename as payload here; metadata is not exempt in source.
            # Literal payload mode applies no sidecar size exemptions to source files.
            result, identities, _ = pp.scan(anchor, budget, literal_payload=True)
            return result, identities
        result, identities = {}, {}
        for path in row['move_only']:
            budget.check()
            base = os.path.basename(path)
            need(os.path.dirname(path) == root and len(pp.canonical(base)) == 1, 'unpinned file-only path')
            st = os.stat(base, dir_fd=anchor.fd, follow_symlinks=False)
            need(stat.S_ISREG(st.st_mode) and st.st_nlink == 1, 'file-only type')
            fd = os.open(base, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=anchor.fd)
            h = hashlib.sha256()
            try:
                need(pp.identity(os.fstat(fd)) == pp.identity(st), 'source replaced')
                while True:
                    budget.check(); block = os.read(fd, 1024*1024)
                    if not block: break
                    h.update(block)
                need(pp.identity(os.fstat(fd)) == pp.identity(st), 'source changed')
            finally: os.close(fd)
            need(pp.identity(os.stat(base, dir_fd=anchor.fd, follow_symlinks=False)) == pp.identity(st),
                 'source swapped')
            result[base] = ('file', h.hexdigest()); identities[base] = pp.identity(st)
        return result, identities


class Controller:
    def __init__(self, lab, coverage, mount, preservation, now):
        need(isinstance(lab, Lab), 'synthetic local lab required')
        self.lab, self.coverage, self.mount = lab, coverage, mount
        self.preservation, self.now = preservation, now

    def _run_locked(self, row, *, row_seconds=60, copy_once=sweep.rsync_once, attempt=None):
        """Only called by supervise() under the studio lease, never directly by a live runner."""
        lab = self.lab
        lab.check(row['root'], lab.archive, lab.receipts)
        need(Path(row['root']) == lab.source, 'only fixture source accepted')
        for p in row.get('move_only', []) + row.get('files', []): lab.check(p)
        for component in (row['date'], row['namespace'], row['archive_destination_id']):
            need(len(pp.canonical(component)) == 1 and not component.startswith('._'), 'unsafe namespace name')
        dest = lab.archive/row['date']/row['namespace']/row['archive_destination_id']
        lab.check(dest)
        budget = Budget(self.now, row_seconds)
        journal = Journal(lab)
        attempt = attempt or uuid.uuid4().hex
        journal.append('attempt', dict(id=attempt, row=sha(row), production_authorized=False,
                                       cleanup_authorized=False))
        pinned = json.loads(encoded(self.mount()))
        need(type(pinned) is dict and set(pinned) == {'mounted', 'identity'} and pinned['mounted'] is True
             and isinstance(pinned['identity'], list) and bool(pinned['identity']), 'mount identity missing')
        baseline = None
        second_identity = None
        owned = []

        def guard():
            nonlocal baseline, second_identity
            budget.check(); lab.check(dest)
            need(self.mount() == pinned, 'mount identity changed')
            proof = self.coverage.clear(row['root'], budget)
            need(self.preservation(row) is True, 'preservation excluded')
            first = sweep.payload(row)
            second, identities = independent_inventory(row, budget)
            need(first == second, 'independent source inventories differ')
            need(baseline is None or (first == baseline and identities == second_identity), 'source changed')
            baseline, second_identity = first, identities
            journal.append('guard', dict(attempt=attempt, inventory=sha(first),
                                         identities=sha(identities), coverage=proof, mount=sha(pinned)))
            budget.check()
            if owned: namespace_check()
            return first

        def parent_check(parent, expected_identity=None):
            """Two anchored observations; only committed edges confer ownership.

            Shared archive-root directories are preserved, excluded from twin ownership.
            The dedicated date/sweep parents admit committed sibling rows only.
            """
            def observe():
                budget.check()
                try:
                    with pp.Anchor(str(parent)) as a:
                        st = os.fstat(a.fd)
                        parent_id = [st.st_dev, st.st_ino, st.st_mode]
                        need(expected_identity is None or parent_id == expected_identity,
                             'namespace parent replaced')
                        names = set(os.listdir(a.fd))
                        own, unknown, twins = {}, {}, {}
                        for name in sorted(names):
                            budget.check()
                            st = os.stat(name, dir_fd=a.fd, follow_symlinks=False)
                            ident = [st.st_dev, st.st_ino, st.st_mode]
                            evidence = committed.get(sha([str(parent), name]))
                            if evidence:
                                need(evidence['parent_identity'] == parent_id and evidence['identity'] == ident
                                     and stat.S_ISDIR(st.st_mode), 'owned namespace replaced')
                                own[name] = ident
                            elif not name.startswith('._'):
                                need(parent == lab.archive and stat.S_ISDIR(st.st_mode),
                                     'unowned namespace entries preserved')
                                unknown[name] = ident
                        for name in sorted(names):
                            if not name.startswith('._'): continue
                            partner = name[2:]
                            if partner in unknown:
                                # Shared siblings and their metadata never become ours.
                                continue
                            need(partner in own, 'unowned namespace twin')
                            fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=a.fd)
                            try:
                                before = os.fstat(fd)
                                need(stat.S_ISREG(before.st_mode) and before.st_nlink == 1
                                     and before.st_size == 4096, 'invalid parent twin')
                                blob = os.read(fd, 4097)
                                try: parsed = pp.ad.parse(blob)
                                except (pp.ad.Reject, ValueError) as exc: raise Stop('unsupported parent twin') from exc
                                need(len(parsed['value']) == 11, 'parent provenance length')
                                need(pp.identity(os.fstat(fd)) == pp.identity(before)
                                     == pp.identity(os.stat(name, dir_fd=a.fd, follow_symlinks=False)),
                                     'parent twin replaced')
                                twins[name] = dict(partner=partner, sha256=pp.digest(blob),
                                                   identity=pp.identity(before))
                            finally: os.close(fd)
                        need(set(os.listdir(a.fd)) == names, 'namespace changed')
                        a.revalidate()
                        return parent_id, own, unknown, twins
                except OSError as exc:
                    raise Stop('namespace component unavailable') from exc
            first = observe()
            need(first == observe(), 'parent namespace changed')
            return first

        def namespace_check():
            for parent, name, identity, parent_identity in owned:
                parent_id, siblings, unknown, twins = parent_check(parent, parent_identity)
                need(siblings.get(name) == identity, 'owned namespace missing')
                journal.append('namespace', dict(attempt=attempt, edge=sha([str(parent), name]),
                    identity=identity, parent_identity=parent_id, twins=twins,
                    unowned_count=len(unknown), unowned_names_sha256=sha(sorted(unknown))))

        try:
            guard()
            # Recover only committed identities; intent, name or a matching payload is never ownership.
            committed = {}
            for event in journal.read():
                if event['kind'] == 'creation':
                    evidence = event['data']
                    need(evidence['edge'] not in committed, 'duplicate creation ownership')
                    committed[evidence['edge']] = evidence

            for parent, name in ((lab.archive, row['date']),
                                 (lab.archive/row['date'], row['namespace']),
                                 (dest.parent, dest.name)):
                budget.check(); need(self.mount() == pinned, 'mount identity changed')
                sweep.copy_budget(self.now(), min(sweep.MAX_TIMEOUT_S, math.floor(row_seconds)), 300)
                edge = sha([str(parent), name])
                parent_check(parent)
                with pp.Anchor(str(parent)) as a:
                    parent_st = os.fstat(a.fd)
                    parent_identity = [parent_st.st_dev, parent_st.st_ino, parent_st.st_mode]
                    if name in os.listdir(a.fd):
                        st = os.stat(name, dir_fd=a.fd, follow_symlinks=False)
                        identity = [st.st_dev, st.st_ino, st.st_mode]
                        evidence = committed.get(edge)
                        need(evidence is not None and evidence['identity'] == identity
                             and evidence['parent_identity'] == parent_identity
                             and stat.S_ISDIR(st.st_mode), 'unowned existing namespace')
                        journal.append('ownership_recovered', dict(attempt=attempt, edge=edge,
                                                                   creation_attempt=evidence['attempt']))
                    else:
                        need(edge not in committed, 'owned namespace disappeared')
                        journal.append('creation_intent', dict(attempt=attempt, edge=edge,
                                                              parent_identity=parent_identity))
                        os.mkdir(name, mode=0o700, dir_fd=a.fd)
                        os.fsync(a.fd)
                        st = os.stat(name, dir_fd=a.fd, follow_symlinks=False)
                        identity = [st.st_dev, st.st_ino, st.st_mode]
                        evidence = dict(attempt=attempt, edge=edge, identity=identity, parent_identity=parent_identity)
                        journal.append('creation', evidence)
                        committed[edge] = evidence
                    owned.append((parent, name, identity, parent_identity))
                    a.revalidate()
                namespace_check()
            guard(); namespace_check()

            def guarded_copy(r, d, timeout):
                guard(); namespace_check()
                journal.append('copy_started', dict(attempt=attempt))
                remaining = min(timeout, budget.stop-budget.mono(),
                                (budget.wall_stop-self.now()).total_seconds())
                need(remaining > 0, 'copy budget expired')
                result = copy_once(r, d, remaining)
                budget.check(); guard(); namespace_check()
                journal.append('copy_finished', dict(attempt=attempt, diagnostic=result))
                return result

            probes = dict(window=lambda: True, mounted=lambda: self.mount() == pinned, now=self.now,
                          monotonic=budget.mono, usage=lambda *a: (guard(), [])[1], preservation=lambda *a: [] if self.preservation(row) is True else ['excluded'])
            receipt = sweep.prepare_copy(row, str(dest), str(lab.archive), probes, timeout=min(sweep.MAX_TIMEOUT_S, math.floor(row_seconds)),
                                         latest_start_s=300, row_budget=row_seconds, copy_once=guarded_copy)
            guard(); namespace_check(); budget.check()
            journal.append('row_candidate', dict(attempt=attempt, receipt=receipt, inventory_sha256=sha(baseline),
                                               production_authorized=False, cleanup_authorized=False))
            return 0
        except BaseException as exc:
            # Raw exception text may disclose paths or command output: retain type only.
            journal.append('STOP', dict(attempt=attempt, error_type=type(exc).__name__, cleanup=False))
            raise


def record_stop(lab, journal, attempt, row, reason, exitcode):
    data = dict(attempt=attempt, row=sha(row), reason=reason, exitcode=exitcode, cleanup=False)
    try:
        journal.append('STOP', data)
    except (Stop, OSError):
        emergency_stop(lab, data)
    else:
        if reason == 'worker_drain_lock_fault': emergency_stop(lab, data)


def emergency_stop(lab, data):
    with pp.Anchor(str(lab.state)) as a:
        a.create_exclusive('STOP-'+uuid.uuid4().hex+'.json', encoded(data))


def no_emergency_stop(lab):
    with pp.Anchor(str(lab.state)) as a:
        need(not any(n.startswith('STOP-') and n.endswith('.json') for n in os.listdir(a.fd)),
             'sticky emergency STOP requires independent recovery')


def drain_worker(p, pgid, mono=time.monotonic):
    """Signal before reaping: the unreaped leader pins its PID/PGID against reuse.

    No signal is sent after join. A remaining group becomes a durable lock fault.
    """
    try: os.killpg(pgid or p.pid, signal.SIGKILL)
    except ProcessLookupError: pass
    # Before handshake setsid may not have run. Kill the unreaped leader explicitly.
    if pgid is None:
        try: os.kill(p.pid, signal.SIGKILL)
        except ProcessLookupError: pass
    p.join(2)
    need(p.exitcode is not None, 'worker cannot be reaped; lock fault')
    stop = mono()+2
    while True:
        try: os.killpg(pgid or p.pid, 0)
        except ProcessLookupError: return
        need(mono() < stop, 'worker group did not drain; lock fault')
        time.sleep(0.01)


def supervise(controller, row, *, row_seconds=60, copy_once=sweep.rsync_once):
    """Parent alone promotes a candidate after deadline, group-drain and lease checks.

    Worker sends its result then waits alive; neither is_alive(), exitcode nor join()
    may reap it before the single process-group kill. STOP always precedes failure.
    """
    lab = controller.lab
    budget = Budget(controller.now, row_seconds)
    with studio_lease(lab):
        no_emergency_stop(lab)
        with pp.Anchor(str(lab.state)) as a:
            lease_identity = pp.identity(os.stat(LEASE_NAME, dir_fd=a.fd, follow_symlinks=False))
        attempt = uuid.uuid4().hex
        try: journal = Journal(lab)
        except (Stop, OSError):
            # Even admission journal corruption has a durable external STOP.
            broken = Journal.__new__(Journal); broken.lab = lab
            record_stop(lab, broken, attempt, row, 'journal_unavailable', None)
            raise
        try:
            journal.append('supervisor_attempt', dict(attempt=attempt, row=sha(row),
                wall_stop=budget.wall_stop.isoformat(), row_seconds=row_seconds, cleanup=False))
        except (Stop, OSError):
            record_stop(lab, journal, attempt, row, 'admission_journal_STOP', None)
            raise
        ctx = mp.get_context('fork')
        ready_r, ready_w = ctx.Pipe(duplex=False)
        def worker():
            ready_r.close()
            os.setsid()
            ready_w.send(('group', os.getpid()))
            try:
                controller._run_locked(row, row_seconds=row_seconds, copy_once=copy_once, attempt=attempt)
                ready_w.send(('candidate', None))
            except BaseException:
                ready_w.send(('failed', None))
            finally:
                ready_w.close()
            # Keep the group leader alive and its identity reserved until parent kills it.
            while True: signal.pause()
        p = ctx.Process(target=worker)
        try: p.start()
        except BaseException:
            ready_r.close(); ready_w.close()
            record_stop(lab, journal, attempt, row, 'worker_start_STOP', None)
            raise
        ready_w.close()
        pgid, reason = None, None
        try:
            while not ready_r.poll(0.01): budget.check()
            tag, reported_pgid = ready_r.recv()
            need(tag == 'group' and reported_pgid == p.pid, 'invalid worker group')
            pgid = reported_pgid
            while not ready_r.poll(0.01): budget.check()
            tag, _ = ready_r.recv()
            need(tag == 'candidate', 'worker STOP')
            budget.check()
        except BaseException:
            reason = 'supervisor_STOP'
        finally:
            ready_r.close()
            try: drain_worker(p, pgid)
            except BaseException: reason = 'worker_drain_lock_fault'
            if reason:
                record_stop(lab, journal, attempt, row, reason, p.exitcode)
        if reason: raise Stop(reason)
        try:
            budget.check(); lab.check(lab.state); no_emergency_stop(lab)
            with pp.Anchor(str(lab.state)) as a:
                need(pp.identity(os.stat(LEASE_NAME, dir_fd=a.fd, follow_symlinks=False)) == lease_identity,
                     'studio lease replaced')
            candidates = [e['data'] for e in journal.read()
                          if e['kind'] == 'row_candidate' and e['data']['attempt'] == attempt]
            need(len(candidates) == 1, 'missing unique row candidate')
            journal.append('row_verified', candidates[0])
        except (Stop, OSError):
            record_stop(lab, journal, attempt, row, 'post_exit_STOP', p.exitcode)
            raise
        return journal.read()


if __name__ == '__main__':
    raise SystemExit('PREPARATION ONLY. No live runner. Run test_controller.py with synthetic local fixtures.')
