"""J5983 proposal only: guarded copy/verification kernel, with no cleanup or live CLI.

The caller must supply current usage, preservation, mount and window probes.
No callback defaults to success. Existing J5926 controller is never imported.
Only tests execute this module in this preparation job.
"""
import os
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'J4981'))
import r2_preflight as pf


class Stop(RuntimeError):
    """Terminal for this invocation; never caught by the retry loop."""


def require(clear, message):
    if not clear:
        raise Stop(message)


def payload(row):
    inv, errors = pf.source_payload(row)
    require(inv is not None and not errors, 'source validation failed: ' + repr(errors))
    require(pf.SUMS not in inv, 'reserved SHA256SUMS.txt exists in source')
    # The accepted legacy text format has no escaping; reject ambiguous names.
    require(all('\n' not in p and '\r' not in p and '\\' not in p for p in inv),
            'source filename cannot be represented unambiguously in sums')
    return inv


def checked_paths(row, dest, archive):
    root = os.path.abspath(os.path.expanduser(row['root']))
    dest, archive = os.path.abspath(dest), os.path.abspath(archive)
    require(not pf.ancestors_ok(archive), 'unsafe archive ancestor')
    require(not pf.ancestors_ok(root), 'unsafe source ancestor')
    require(os.path.commonpath([dest, archive]) == archive and dest != archive,
            'destination outside archive')
    require(os.path.commonpath([dest, root]) not in (dest, root), 'source/destination overlap')
    return root, dest, archive


def guards(row, dest, archive, probes, baseline):
    root, dest, archive = checked_paths(row, dest, archive)
    require(probes['window']() is True, 'outside approved window')
    require(probes['mounted']() is True, 'archive not mounted')
    reasons = probes['usage'](row, root)
    require(reasons == [], 'current usage not clear: ' + repr(reasons))
    # Must refresh quarantined metadata, commit-map and origin containment on every call.
    reasons = probes['preservation'](row, root)
    require(reasons == [], 'current preservation not clear: ' + repr(reasons))
    current = payload(row)
    require(baseline is None or current == baseline, 'source changed since first attempt')
    verdict, reasons = pf.dest_preflight(row, dest, archive_root=archive)
    require(verdict in ('fresh', 'resume_same_source') and not reasons,
            'destination STOP: ' + repr(reasons))
    require(payload(row) == current, 'source changed during destination guard')
    return current


def rsync_once(row, dest):
    """One attempt; copy data/links only, suppress macOS copyfile metadata handling.

    No -a/-E/-X, permissions/owner/time propagation, --delete or --inplace.
    A filesystem that still creates metadata is rejected by exact verification.
    """
    root = os.path.abspath(os.path.expanduser(row['root']))
    sources = ([os.path.expanduser(p) for p in row['move_only']] if row.get('file_only')
               else [root + '/'])
    env = dict(os.environ, COPYFILE_DISABLE='1', COPY_EXTENDED_ATTRIBUTES_DISABLE='1')
    result = subprocess.run(['rsync', '-rl', '--ignore-existing', '--', *sources, dest + '/'],
                            capture_output=True, env=env, timeout=1200)
    return result.returncode == 0


def verify(row, dest, baseline):
    require(payload(row) == baseline, 'source changed during copy')
    require(not pf.ancestors_ok(dest), 'unsafe destination ancestor at verification')
    have, errors = pf.inventory(dest)
    require(not errors, 'incomplete destination inventory: ' + repr(errors))
    expected = dict(baseline)
    sums = pf.sums_text(baseline).encode()
    # SHA256SUMS is legacy regular-file-only. Symlink target digests are checked
    # independently in the exact typed inventory, never followed or exempted.
    if pf.SUMS in have:
        require(have[pf.SUMS] == ('file', pf.sha256(sums)), 'sums mismatch')
        expected[pf.SUMS] = ('file', pf.sha256(sums))
    require(have == expected, 'destination inventory differs (including sidecars/link targets)')
    require(pf.sums_text(have).encode() == sums, 're-derived sums differ')
    return sums


def prepare_copy(row, dest, archive, probes, *, copy_once=rsync_once, attempts=3):
    """Return verification receipt only; never remove sources or write moved markers.

    Retry only a returned False from copy_once, after a full fresh guard pass.
    Exceptions/interruptions, guard failures and verification mismatches are terminal.
    A restart has no trusted success cache: starts all guards again.
    """
    require(type(attempts) is int and 1 <= attempts <= 3, 'invalid retry limit')
    baseline = None
    for attempt in range(1, attempts + 1):
        baseline = guards(row, dest, archive, probes, baseline)
        os.makedirs(dest, exist_ok=True)
        ok = copy_once(row, dest)
        # A nonzero copy can leave a valid subset; its next attempt is guarded.
        if not ok:
            continue
        guards(row, dest, archive, probes, baseline)
        sums = verify(row, dest, baseline)
        sums_path = os.path.join(dest, pf.SUMS)
        if pf.lentry(sums_path)[0] == 'missing':
            # Exclusive creation: never replace an existing file/link or partial sums.
            with open(sums_path, 'xb') as stream:
                stream.write(sums)
                stream.flush()
                os.fsync(stream.fileno())
        guards(row, dest, archive, probes, baseline)
        verify(row, dest, baseline)
        return dict(status='copy_verified_only', attempts=attempt,
                    inventory=baseline, sums_sha256=pf.sha256(sums), cleanup_authorized=False)
    raise Stop('copy retry limit exhausted; local retained, partial destination retained')


if __name__ == '__main__':
    sys.exit('PROPOSAL ONLY: no live runner or cleanup entry point; run synthetic unit tests.')
