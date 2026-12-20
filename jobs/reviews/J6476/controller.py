"""Preparation-only integration proposal. Only caller-owned synthetic temp fixtures.

No production adapter, deployment, import side effects, cleanup or retry entry point.
The supervisor never imports or starts the stopped J5926 runner.
"""
import datetime as dt
import hashlib
import json
import math
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / 'J5989'))
import paired_proposal as pp
import sweep_unified as kernel

Stop = pp.Stop
need = pp.need
PROBES = frozenset(('ps', 'lsof', 'tmux', 'launchd', 'queue', 'prs', 'preservation', 'file_pins'))
CONTROL = Path('/private/tmp/J6476-synthetic-studio-control')
LEASE = 'studio-archive-single-instance.lock'  # stable across rows/dates/attempts


def bindings():
    data = json.loads((HERE / 'BINDINGS.json').read_text())
    for name, digest in data['files'].items():
        need(hashlib.sha256((REPO / name).read_bytes()).hexdigest() == digest, 'helper binding changed')


def fixture(config):
    """Hard local boundary: generated test fixture only, never a NAS or orphan root."""
    root = config['fixture']
    need(isinstance(root, str) and root.startswith('/private/tmp/J6476-fixture-'), 'synthetic fixture required')
    need(os.path.normpath(root) == root, 'fixture alias')
    with pp.Anchor(root):
        pass
    need(Path(root, 'SYNTHETIC_ONLY').read_text() == 'J6476 local fixture\n', 'fixture marker')
    return Path(root)


def store(root):
    # External to both source and archive; existing, real, caller-created directory.
    return pp.Anchor(str(root / 'evidence'))


def receipt(root, name, data):
    with store(root) as anchor:
        anchor.create_exclusive(name, (json.dumps(data, sort_keys=True)+'\n').encode())


def utc(config, elapsed=0):
    now = dt.datetime.fromisoformat(config['now']) + dt.timedelta(seconds=elapsed)
    need(now.tzinfo is not None and now.utcoffset() == dt.timedelta(0), 'aware UTC required')
    return now


def admission(config):
    now = utc(config)
    budget, reserve = config['budget'], config['reserve']
    for value in (budget, reserve):
        need(type(value) in (int, float) and math.isfinite(value), 'finite numeric bound required')
    need(0 < budget <= kernel.MAX_TIMEOUT_S and reserve >= 300, 'budget/reserve bound')
    end = kernel.window_end(now)
    cutoff = end - dt.timedelta(seconds=reserve)
    need((cutoff-now).total_seconds() >= budget, 'insufficient full row budget')
    return min(budget, (cutoff-now).total_seconds())


def fixture_probes(config):
    """Mandatory current synthetic collector; re-open on EVERY guard.

    No static config fallback and no production collector. The fixture producer
    must refresh timestamps for long runs. Thirty seconds is evidence freshness,
    not a row-runtime limit; budgets can extend to the unchanged kernel maximum.
    """
    try:
        return json.loads((fixture(config) / 'probes.json').read_text())
    except (OSError, ValueError) as exc:
        raise Stop('current synthetic probe collection unavailable') from exc


def probes(config, now, provider=None):
    # Re-read caller-owned synthetic evidence on every guard; never a live adapter.
    evidence = (provider or fixture_probes)(config)
    need(isinstance(evidence, dict) and set(evidence) == PROBES, 'complete probe set required')
    for name, probe in evidence.items():
        need(isinstance(probe, dict), 'probe record missing')
        need(type(probe.get('exit')) is int and probe['exit'] == 0, 'probe command failed')
        need(probe.get('complete') is True and probe.get('clear') is True, 'probe unknown/partial/busy')
        need(probe.get('scope') == 'whole-studio', 'probe coverage incomplete')
        try:
            at = dt.datetime.fromisoformat(probe['at'])
        except (KeyError, TypeError, ValueError) as exc:
            raise Stop('invalid probe timestamp') from exc
        need(at.tzinfo is not None and at.utcoffset() == dt.timedelta(0), 'probe requires UTC')
        age = (now-at).total_seconds()
        need(0 <= age <= 30, 'probe stale or future')
        if name == 'prs':
            need(probe.get('pagination_exhausted') is True, 'PR pagination incomplete')
        if name == 'queue':
            need(probe.get('all_references') is True, 'queue references incomplete')
        if name == 'preservation':
            need(probe.get('quarantine_commit_map_origin') is True, 'preservation unknown')
        if name == 'file_pins':
            need(probe.get('exact_file_only') is True, 'file-only coverage unknown')


def mount_identity(root):
    """Synthetic stand-in for a future reviewed mount-table + export + device probe.

    This tuple is NOT a production mount-identity proof; no live adapter exists.
    """
    with pp.Anchor(str(root / 'archive')) as anchor:
        st = os.fstat(anchor.fd)
        return [st.st_dev, st.st_ino, (root / 'mount-token').read_text()]


def snapshot(row, deadline):
    # Both content and stat identities, independently walked each time.
    payload = kernel.payload(row)
    need(all(not p.split('/')[-1] == '._' for p in payload), 'literal dotunderscore STOP before copy')
    with pp.Anchor(row['root']) as anchor:
        scanned = pp.scan(anchor, deadline, frozenset(payload))
    need(scanned[0] == payload and not scanned[2], 'source scan mismatch')
    st = os.lstat(row['root'])
    return dict(payload=payload, identities=scanned[1], root_identity=[st.st_dev, st.st_ino])


def create_edge(root, parent, child, index, deadline):
    """Durable creation intent, exclusive mkdir, durable ownership, then exact edge check."""
    need(len(pp.canonical(child)) == 1 and not child.startswith('._'), 'component invalid')
    receipt(root, f'edge-{index}-intent.json', dict(parent=str(parent), child=child, status='STOP/incomplete'))
    with pp.Anchor(str(parent)) as anchor:
        os.mkdir(child, dir_fd=anchor.fd)  # existing components STOP, no adoption or rollover
        os.fsync(anchor.fd)
        st = os.stat(child, dir_fd=anchor.fd, follow_symlinks=False)
        receipt(root, f'edge-{index}-owned.json', dict(parent=str(parent), child=child, identity=pp.identity(st)))
        anchor.revalidate()
    kernel.parent_twins(str(parent), {child}, deadline)
    return parent / child


def copy_fixture(row, destination, timeout):
    """Local synthetic copier injected into unchanged accepted kernel; exclusive writes only."""
    source = Path(row['root'])
    for path in sorted(source.rglob('*')):
        target = Path(destination) / path.relative_to(source)
        if path.is_symlink():
            raise Stop('fixture copier rejects symlinks')
        if path.is_dir():
            target.mkdir(exist_ok=True)
        elif path.is_file() and not path.is_symlink():
            with path.open('rb') as inp, target.open('xb') as out:
                out.write(inp.read())
        else:
            raise Stop('fixture copier unsupported type')
    return dict(exit=0, timed_out=False)


def worker(config):
    root = fixture(config)
    bindings()
    admission(config)
    started = time.monotonic()
    now = lambda: utc(config, time.monotonic()-started)
    deadline = pp.Deadline(now, reserve=config['reserve'], row_budget=config['budget'])
    probes(config, now())
    pinned_mount = mount_identity(root)
    row = dict(root=str(root / 'source'), archive_destination_id='fixture-row')
    first = snapshot(row, deadline)
    receipt(root, 'source-first.json', first)
    second = snapshot(row, deadline)
    need(first == second, 'source changed between complete scans')
    receipt(root, 'source-second.json', second)
    edges = []
    parent = root / 'archive'
    for i, child in enumerate((now().strftime('%Y-%m-%d'), 'J5296-stale-readers-r2', 'fixture-row')):
        deadline.check()
        need(mount_identity(root) == pinned_mount, 'mount changed')
        edges.append((parent, child))
        parent = create_edge(root, parent, child, i, deadline)
    def guard():
        deadline.check()
        probes(config, now())
        need(mount_identity(root) == pinned_mount, 'mount changed')
        for i, (edge, child) in enumerate(edges):
            owned = json.loads((root / 'evidence' / f'edge-{i}-owned.json').read_text())
            st = os.lstat(edge / child)
            need(list(pp.identity(st)[:2]) == owned['identity'][:2], 'owned component replaced')
            kernel.parent_twins(str(edge), {child}, deadline)
        need(snapshot(row, deadline) == first, 'source inventory changed')
    guard()
    def copier(row, destination, timeout):
        if config.get('fault') == 'hung-copy':
            child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])
            receipt(root, 'hung-copy.json', dict(worker=os.getpid(), descendant=child.pid,
                    entered_prepare_copy=True, timeout=timeout))
            while True:
                time.sleep(1)
        return copy_fixture(row, destination, min(timeout, config['budget']))
    def window():
        deadline.check()  # enforces caller's earlier reserve, not kernel's default
        kernel.window_end(now())
        return True
    def preservation(*args):
        probes(config, now())
        return []  # Only after current synthetic preservation/file-pin checks succeed.
    if config.get('fault') == 'hung-verification':
        def hung_verify(*args):
            receipt(root, 'hung-verification.json', dict(worker=os.getpid()))
            while True:
                time.sleep(1)
        kernel.verify = hung_verify  # subprocess-local synthetic fault only
    result = kernel.prepare_copy(row, str(parent), str(root / 'archive'),
        dict(now=now, mounted=lambda: mount_identity(root) == pinned_mount,
             window=window, usage=lambda *a: (guard() or []), preservation=preservation),
        # Accepted kernel requires integer timeout >=60; outer deadline still enforces subminute fixtures.
        timeout=max(kernel.MIN_TIMEOUT_S, math.ceil(config['budget'])),
        latest_start_s=math.ceil(config['reserve']), row_budget=config['budget'], copy_once=copier)
    guard()
    receipt(root, 'worker-result.json', dict(result=result, mount=pinned_mount, status='synthetic_verified_only'))


def kill_group(process):
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    process.wait(timeout=5)  # TimeoutExpired propagates; lease closes, STOP keeps diagnostics


def supervise(config, *, wall_now=None):
    """Independent parent owns lease and durable STOP before subprocess starts.

    STOP is never overwritten or removed, even on success. A separate terminal
    synthetic receipt is valid only alongside a zero exit and final parent checks.
    No retry can reuse an evidence directory containing STOP.json.
    """
    root = fixture(config)
    bindings()
    CONTROL.mkdir(mode=0o700, exist_ok=True)
    with pp.Anchor(str(CONTROL)) as anchor, pp.lease(anchor, LEASE):
        lease_stat = os.stat(LEASE, dir_fd=anchor.fd, follow_symlinks=False)
        lease_id = (lease_stat.st_dev, lease_stat.st_ino)
        receipt(root, 'STOP.json', dict(status='STOP/incomplete', production_authorized=False,
                                      cleanup_authorized=False))
        try:
            clock = wall_now or (lambda elapsed: utc(config, elapsed))
            allowed = admission(config)
            probes(config, utc(config))
            mount = mount_identity(root)
            receipt(root, 'config.json', config)
            start = time.monotonic()
            # Keep worker tracebacks, including failures before a result exists.
            with (root / 'evidence' / 'worker-stderr.txt').open('xb') as diagnostics:
                process = subprocess.Popen([sys.executable, str(HERE / 'controller.py'),
                    '--synthetic-worker', str(root / 'evidence' / 'config.json')],
                    start_new_session=True, stdout=subprocess.DEVNULL, stderr=diagnostics)
            try:
                while process.poll() is None:
                    elapsed = time.monotonic()-start
                    # Both independent monotonic row budget and absolute UTC reserve cutoff.
                    need(elapsed < allowed, 'supervisor deadline')
                    need(clock(elapsed) < utc(config).replace(hour=6, minute=0, second=0,
                         microsecond=0)-dt.timedelta(seconds=config['reserve']), '05:55 reserve cutoff')
                    need(mount_identity(root) == mount, 'supervisor mount changed')
                    anchor.revalidate()
                    named = os.stat(LEASE, dir_fd=anchor.fd, follow_symlinks=False)
                    need((named.st_dev, named.st_ino) == lease_id and named.st_nlink == 1, 'lease replaced')
                    time.sleep(0.01)
                need(process.returncode == 0, 'worker failed/interrupted')
                need(time.monotonic()-start < allowed, 'late result')
                elapsed = time.monotonic()-start
                final_now = clock(elapsed)
                need(final_now < utc(config).replace(hour=6, minute=0, second=0, microsecond=0)
                     - dt.timedelta(seconds=config['reserve']), 'final reserve cutoff')
                anchor.revalidate()
                named = os.stat(LEASE, dir_fd=anchor.fd, follow_symlinks=False)
                need((named.st_dev, named.st_ino) == lease_id and named.st_nlink == 1, 'final lease replaced')
                probes(config, final_now)
                need(mount_identity(root) == mount, 'final mount changed')
                result = json.loads((root / 'evidence' / 'worker-result.json').read_text())
                need(result['status'] == 'synthetic_verified_only', 'missing verified result')
                receipt(root, 'TERMINAL.json', dict(status='synthetic_verified_only',
                        production_authorized=False, cleanup_authorized=False))
                return 'synthetic_verified_only'
            finally:
                # Never signal an already reaped PID/PGID; it may have been reused.
                if process.returncode is None:
                    kill_group(process)
        except Exception as exc:
            causes = []
            prior = exc.__cause__ or exc.__context__
            while prior is not None:
                causes.append(type(prior).__name__ + ': ' + str(prior))
                prior = prior.__cause__ or prior.__context__
            receipt(root, 'TERMINAL.json', dict(status='STOP', error=type(exc).__name__ + ': ' + str(exc), causes=causes, production_authorized=False,
                                               cleanup_authorized=False))
            return 'STOP'


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--synthetic-worker':
        config_path = Path(sys.argv[2])
        config = json.loads(config_path.read_text())
        root = fixture(config)
        need(config_path == root / 'evidence' / 'config.json', 'config boundary')
        worker(config)
    else:
        raise SystemExit('PREPARATION ONLY: no live execution or deployment entry point')
