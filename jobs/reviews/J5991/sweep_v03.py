"""J5991 proposal only: v03 guarded copy/verification kernel. No cleanup, no live CLI.

Changes from J5983 sweep_v02 (Chief J5985 FIX, reviews J5984/J5987):
1. Final verification REQUIRES SHA256SUMS.txt with exact bytes plus the exact typed inventory
   (v02 treated a missing sums file as acceptable in verify()).
2. Destination basename must equal row['archive_destination_id']; checked before any write.
   Ancestors of archive/destination are rechecked immediately before the copy and before sums creation.
3. No fixed 1200 s timeout: the controller supplies a bounded timeout; the kernel also caps it by the
   hard 06:00 UTC stop, refuses to start after a conservative latest-start cutoff, and keeps
   sanitized stderr/exit diagnostics in the receipt/Stop. Nonzero exit, timeout and partial/temp/unknown
   destination entries STOP: no overwrite, delete or namespace rollover. A later safe retry is only a
   fresh invocation whose destination is a matching subset (dest_preflight 'resume_same_source').
The caller must supply current usage, preservation, mount, window and clock probes; none defaults to success.
"""
import datetime as dt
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


class Stop(RuntimeError):
    """Terminal for this invocation."""


def require(clear, message):
    if not clear:
        raise Stop(message)


def sanitize(data, limit=STDERR_KEEP):
    """Durable-safe diagnostic text: decoded, control chars escaped, home path redacted, bounded."""
    text = (data or b'').decode('utf-8', 'backslashreplace')
    text = text.replace(os.path.expanduser('~'), '~')
    text = re.sub(r'[\x00-\x08\x0b-\x1f\x7f]', lambda m: '\\x%02x' % ord(m.group()), text)
    return text[-limit:]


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
    return inv


def check_ancestors(row, dest, archive):
    root = os.path.abspath(os.path.expanduser(row['root']))
    require(not pf.ancestors_ok(archive), 'unsafe archive ancestor')
    require(pf.lentry(archive)[0] == 'dir', 'archive root is not a real directory')
    require(not pf.ancestors_ok(root), 'unsafe source ancestor')
    # Every existing component between archive and dest must be a real directory, never a link.
    probe = os.path.dirname(dest)
    while probe != archive:
        t = pf.lentry(probe)[0]
        require(t in ('dir', 'missing'), f'unsafe destination ancestor ({t}): {probe}')
        probe = os.path.dirname(probe)
    t = pf.lentry(dest)[0]
    require(t in ('dir', 'missing'), f'destination exists as {t}')


def checked_paths(row, dest, archive):
    root = os.path.abspath(os.path.expanduser(row['root']))
    dest, archive = os.path.abspath(dest), os.path.abspath(archive)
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
    verdict, reasons = pf.dest_preflight(row, dest, archive_root=archive)
    require(verdict in ('fresh', 'resume_same_source') and not reasons, 'destination STOP: ' + repr(reasons))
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


def verify(row, dest, archive, baseline):
    """Final check: sums REQUIRED, exact bytes, exact typed inventory, no exemptions."""
    require(payload(row) == baseline, 'source changed during copy')
    check_ancestors(row, os.path.abspath(dest), os.path.abspath(archive))
    have, errors = pf.inventory(dest)
    require(not errors, 'incomplete destination inventory: ' + repr(errors))
    sums = pf.sums_text(baseline).encode()
    require(pf.SUMS in have, 'SHA256SUMS.txt missing at final verification')
    require(have[pf.SUMS] == ('file', pf.sha256(sums)), 'sums mismatch')
    with open(os.path.join(dest, pf.SUMS), 'rb') as f:
        require(f.read() == sums, 'sums bytes differ on re-read')
    require(have == {**baseline, pf.SUMS: ('file', pf.sha256(sums))},
            'destination inventory differs (including sidecars/link targets)')
    require(pf.sums_text(have).encode() == sums, 're-derived sums differ')
    return sums


def prepare_copy(row, dest, archive, probes, *, timeout, latest_start_s, copy_once=rsync_once):
    """Single guarded attempt. Returns a receipt; never removes sources or writes markers.

    Any nonzero exit, timeout, exception, guard failure or mismatch is a terminal Stop carrying
    diagnostics; the partial destination is left as-is (no overwrite/delete/rollover). Retrying is a new
    invocation that must again pass dest_preflight as a matching subset.
    """
    dest, archive = os.path.abspath(dest), os.path.abspath(archive)
    baseline = guards(row, dest, archive, probes, None)
    budget = copy_budget(probes['now'](), timeout, latest_start_s)
    checked_paths(row, dest, archive)                       # immediately before any write
    os.makedirs(dest, exist_ok=True)
    checked_paths(row, dest, archive)
    diag = copy_once(row, dest, budget)
    require(isinstance(diag, dict) and diag.get('exit') == 0 and diag.get('timed_out') is False,
            'copy failed, partial destination retained: ' + repr(diag))
    guards(row, dest, archive, probes, baseline)
    window_end(probes['now']())
    sums = pf.sums_text(baseline).encode()
    sums_path = os.path.join(dest, pf.SUMS)
    checked_paths(row, dest, archive)                       # immediately before sums creation
    t = pf.lentry(sums_path)[0]
    require(t in ('missing', 'file'), f'sums path exists as {t}')
    if t == 'missing':
        with open(sums_path, 'xb') as stream:               # exclusive: never replace anything
            stream.write(sums)
            stream.flush()
            os.fsync(stream.fileno())
    guards(row, dest, archive, probes, baseline)
    verify(row, dest, archive, baseline)
    return dict(status='copy_verified_only', inventory=baseline, sums_sha256=pf.sha256(sums),
                copy=diag, budget_s=budget, cleanup_authorized=False)


if __name__ == '__main__':
    sys.exit('PROPOSAL ONLY: no live runner or cleanup entry point; run synthetic unit tests.')
