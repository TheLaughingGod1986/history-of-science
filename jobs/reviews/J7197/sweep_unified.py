"""J5989 unified proposal only. Local fixtures only; no live CLI or cleanup.

Adapted from J5991 e6affff0 per Claude ruling of 15 Dec 2026.
"""
import datetime as dt
import paired_proposal as pp
import appledouble as ad
import stat
import time
import os
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'J4981'))
import r2_preflight as pf

WINDOW_START_H, WINDOW_END_H = 1, 6          # 01:00-06:00 UTC, unchanged
MAX_TIMEOUT_S = 4 * 3600                     # absolute bound on any single copy
MIN_TIMEOUT_S = 60
SAFETY_MARGIN_S = 300                        # finish copy+verify+sums this long before 06:00
STDERR_KEEP = 4000


Stop = pp.Stop


def require(clear, message):
    if not clear:
        raise Stop(message)


def sanitize(data, limit=STDERR_KEEP):
    """Durable-safe diagnostic text: decoded, control chars escaped, home path redacted, bounded."""
    # Do not retain arbitrary subprocess output: it may contain private paths or credentials.
    return 'stderr present (redacted)' if data else ''


def window_end(now):
    require(now.tzinfo is not None and now.utcoffset() == dt.timedelta(0), 'clock must be aware UTC')
    start = now.replace(hour=WINDOW_START_H, minute=0, second=0, microsecond=0)
    end = now.replace(hour=WINDOW_END_H, minute=0, second=0, microsecond=0)
    require(start <= now < end, 'outside 01:00-06:00 UTC window')
    return end


def copy_budget(now, requested, latest_start_s):
    """Seconds allowed for one copy: min(requested, time to 06:00 minus margin); STOP past latest start."""
    require(type(requested) is int and MIN_TIMEOUT_S <= requested <= MAX_TIMEOUT_S, 'invalid timeout')
    require(type(latest_start_s) is int and latest_start_s >= SAFETY_MARGIN_S, 'invalid latest-start cutoff')
    left = (window_end(now) - now).total_seconds()
    require(left >= latest_start_s, 'past latest-start cutoff before 06:00 UTC')
    budget = int(min(requested, left - SAFETY_MARGIN_S))
    require(budget >= MIN_TIMEOUT_S, 'no safe copy time left before 06:00 UTC')
    return budget


def payload(row):
    inv, errors = pf.source_payload(row)
    require(inv is not None and not errors, 'source validation failed: ' + repr(errors))
    require(pf.SUMS not in inv, 'reserved SHA256SUMS.txt exists in source')
    require(all('\n' not in p and '\r' not in p and '\\' not in p for p in inv),
            'source filename cannot be represented unambiguously in sums')
    require(len(inv) < pp.MAX_ENTRIES, 'source entry bound')
    require('._' + pf.SUMS not in inv, 'reserved sums sidecar exists in source')
    for path in inv:
        parts = pp.canonical(path)
        if parts[-1].startswith('._') and len(parts[-1]) > 2:
            partner = '/'.join(parts[:-1] + [parts[-1][2:]])
            require(partner not in inv, 'ambiguous payload/twin namespace')
    return {path: ('dir', '') if entry[0] == 'dir' else entry for path, entry in inv.items()}


def check_ancestors(row, dest, archive):
    root = os.path.abspath(os.path.expanduser(row['root']))
    for path in (root, dest, archive):
        require(os.path.isabs(path) and not path.startswith('//') and os.path.normpath(path) == path,
                'canonical absolute paths required')
    require(os.path.commonpath([dest, archive]) == archive and dest != archive, 'destination outside archive')
    for path in (root, archive, dest):
        current = '/'
        for part in path[1:].split('/'):
            current = os.path.join(current, part)
            kind = pf.lentry(current)[0]
            require(kind in ('dir', 'missing'), 'unsafe ancestor type')
    require(pf.lentry(archive)[0] == 'dir', 'archive must exist')


def checked_paths(row, dest, archive):
    root = os.path.abspath(os.path.expanduser(row['root']))
    for path in (root, dest, archive):
        require(os.path.isabs(path) and not path.startswith('//') and os.path.normpath(path) == path,
                'canonical absolute paths required')
    dest_id = row.get('archive_destination_id')
    require(isinstance(dest_id, str) and dest_id and '/' not in dest_id and dest_id not in ('.', '..'),
            'manifest row has no valid archive_destination_id')
    require(os.path.basename(dest) == dest_id, 'destination basename does not match archive_destination_id')
    require(os.path.commonpath([dest, archive]) == archive and dest != archive, 'destination outside archive')
    require(os.path.commonpath([dest, root]) not in (dest, root), 'source/destination overlap')
    check_ancestors(row, dest, archive)
    return root, dest, archive


def guards(row, dest, archive, probes, baseline):
    root, dest, archive = checked_paths(row, dest, archive)
    require(probes['window']() is True, 'outside approved window')
    window_end(probes['now']())
    require(probes['mounted']() is True, 'archive not mounted')
    reasons = probes['usage'](row, root)
    require(reasons == [], 'current usage not clear: ' + repr(reasons))
    reasons = probes['preservation'](row, root)
    require(reasons == [], 'current preservation not clear: ' + repr(reasons))
    current = payload(row)
    require(baseline is None or current == baseline, 'source changed since first check')
    # Exact matching subset, with sidecars paired only to already verified entries.
    if os.path.lexists(dest):
        with pp.Anchor(dest) as anchor:
            have, _, blobs = pp.scan(anchor, probes['deadline'], frozenset(current) | {pf.SUMS})
        sums_entry = ('file', pp.digest(pp.sums_bytes(current)))
        subset = {p: v for p, v in have.items() if p in current or p == pf.SUMS}
        for path, entry in subset.items():
            require(entry == (sums_entry if path == pf.SUMS else current[path]), 'partial mismatch')
        # split requires sums; a virtual expected sums does not permit an orphan real twin.
        if pf.SUMS not in subset:
            require('._'+pf.SUMS not in have, 'orphan sums sidecar')
            subset[pf.SUMS] = sums_entry
            have[pf.SUMS] = sums_entry
        pp.split(have, blobs, subset, probes['deadline'])
    require(payload(row) == current, 'source changed during destination guard')
    return current


def rsync_once(row, dest, timeout):
    """One attempt. Returns diagnostics dict; never raises on nonzero exit (caller STOPs)."""
    root = os.path.abspath(os.path.expanduser(row['root']))
    sources = ([os.path.expanduser(p) for p in row['move_only']] if row.get('file_only') else [root + '/'])
    env = dict(os.environ, COPYFILE_DISABLE='1', COPY_EXTENDED_ATTRIBUTES_DISABLE='1')
    try:
        r = subprocess.run(['rsync', '-rl', '--ignore-existing', '--', *sources, dest + '/'],
                           capture_output=True, env=env, timeout=timeout)
        return dict(exit=r.returncode, timed_out=False, stderr=sanitize(r.stderr))
    except subprocess.TimeoutExpired as e:
        return dict(exit=None, timed_out=True, stderr=sanitize(e.stderr))


def verify(row, dest, archive, baseline, deadline):
    require(payload(row) == baseline, 'source changed during copy')
    checked_paths(row, dest, archive)
    with pp.Anchor(dest) as anchor:
        receipt = pp.verify_proposal(anchor, baseline, deadline)
    require(payload(row) == baseline, 'source changed after destination verification')
    return receipt


def _parent_twins_pass(parent, created_components, deadline):
    """Verify one namespace edge. Parent contents must be exactly the caller-owned components/twins.

    Caller inventories only its dedicated sweep namespace, not shared archive siblings.
    Ownership must come from the current invocation's durable creation record, never inferred by name.
    """
    require(isinstance(created_components, (set, frozenset)) and created_components, 'creation evidence required')
    for name in created_components:
        require(len(pp.canonical(name)) == 1 and not name.startswith('._'), 'invalid owned component')
    records, partner_identities = {}, {}
    with pp.Anchor(parent) as anchor:
        parent_identity = pp.identity(os.fstat(anchor.fd))
        names = set(os.listdir(anchor.fd))
        require(names <= created_components | {'._'+n for n in created_components}, 'unknown namespace entry')
        for name in created_components:
            deadline.check()
            try: st = os.stat(name, dir_fd=anchor.fd, follow_symlinks=False)
            except OSError as e: raise Stop('owned component unavailable') from e
            partner_identities[name] = pp.identity(st)
            require(stat.S_ISDIR(st.st_mode), 'namespace component not directory')
            twin = '._'+name
            if twin not in names: continue
            fd = os.open(twin, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=anchor.fd)
            try:
                before = os.fstat(fd)
                require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1 and before.st_size == 4096, 'invalid parent twin')
                chunks, size = [], 0
                while size < 4097:
                    deadline.check()
                    chunk = os.read(fd, 4097 - size)
                    if not chunk: break
                    chunks.append(chunk)
                    size += len(chunk)
                data = b''.join(chunks)
                require(pp.identity(os.fstat(fd)) == pp.identity(before), 'parent twin changed')
                try: parsed = ad.parse(data)
                except (ad.Reject, ValueError) as e: raise Stop('unsupported parent twin') from e
                require(len(parsed['value']) == 11, 'parent provenance length')
                require(pp.identity(os.stat(twin, dir_fd=anchor.fd, follow_symlinks=False)) == pp.identity(before), 'parent twin replaced')
                records[twin] = dict(partner=name, partner_identity=pp.identity(st), sha256=pp.digest(data),
                                     type='AppleDouble-v2', attribute='com.apple.provenance',
                                     value_sha256=pp.digest(parsed['value']),
                                     layout=parsed['layout'], identity=pp.identity(before))
            finally: os.close(fd)
        require(set(os.listdir(anchor.fd)) == names, 'namespace changed')
        require(pp.identity(os.fstat(anchor.fd)) == parent_identity, 'namespace parent changed')
        anchor.revalidate()
    return parent_identity, partner_identities, records


def parent_twins(parent, created_components, deadline, between=lambda: None):
    first = _parent_twins_pass(parent, created_components, deadline)
    between()
    final = _parent_twins_pass(parent, created_components, deadline)
    require(first == final, 'parent twins changed at final verification')
    deadline.check()
    return final[2]


def prepare_copy(row, dest, archive, probes, *, timeout, latest_start_s, row_budget, copy_once=rsync_once):
    """Single guarded attempt. Returns a receipt; never removes sources or writes markers.

    Any nonzero exit, timeout, exception, guard failure or mismatch is a terminal Stop carrying
    diagnostics; the partial destination is left as-is (no overwrite/delete/rollover). Retrying is a new
    invocation that must again pass dest_preflight as a matching subset.
    """
    deadline = pp.Deadline(probes['now'], monotonic=probes.get('monotonic', time.monotonic), row_budget=row_budget)
    probes = dict(probes, deadline=deadline)
    dest, archive = os.path.abspath(dest), os.path.abspath(archive)
    baseline = guards(row, dest, archive, probes, None)
    deadline.check()
    budget = min(copy_budget(probes['now'](), timeout, latest_start_s),
                 int(deadline.stop - deadline.mono()))
    require(budget > 0, 'no remaining work budget')
    checked_paths(row, dest, archive)                       # immediately before any write
    os.makedirs(dest, exist_ok=True)
    checked_paths(row, dest, archive)
    deadline.check()
    diag = copy_once(row, dest, budget)
    deadline.check()
    require(isinstance(diag, dict) and type(diag.get('exit')) is int and diag['exit'] == 0 and diag.get('timed_out') is False,
            'copy failed, partial destination retained: ' + repr(diag))
    guards(row, dest, archive, probes, baseline)
    window_end(probes['now']())
    sums = pf.sums_text(baseline).encode()
    sums_path = os.path.join(dest, pf.SUMS)
    checked_paths(row, dest, archive)                       # immediately before sums creation
    t = pf.lentry(sums_path)[0]
    require(t in ('missing', 'file'), f'sums path exists as {t}')
    if t == 'missing':
        fd = os.open(dest, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            deadline.check()
            out = os.open(pf.SUMS, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=fd)
            with os.fdopen(out, 'wb') as stream:
                stream.write(sums); stream.flush(); os.fsync(stream.fileno())
            os.fsync(fd)
        finally: os.close(fd)
    guards(row, dest, archive, probes, baseline)
    receipt = verify(row, dest, archive, baseline, deadline)
    deadline.check()
    return dict(receipt, copy=diag, budget_s=budget)



if __name__ == '__main__':
    sys.exit('PROPOSAL ONLY: no live runner or cleanup entry point; run synthetic unit tests.')
