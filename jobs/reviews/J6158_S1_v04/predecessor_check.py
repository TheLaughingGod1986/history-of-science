"""J6158-S1 PROPOSED predecessor check, v02 (J6163 correction of J6162 FIX). DISABLED: still_driver.py does not import or
call this module. The wiring is in PROPOSED_WIRING.diff and is NOT applied.

verify(acc_snapshot) fails closed (raises PredecessorMismatch) unless ALL of these hold:
  0. (v02) Every path it inspects is absolute and NO component of it, from / down to the leaf, is a symbolic link
     (live or dangling). A stopped-evidence directory moved aside and replaced by a link, a linked parent directory or a
     linked exit record is refused even when the bytes behind it are unchanged: the stopped invocation must stay at its
     real path. Any component that cannot be inspected (permission, not-a-directory, other OS error) stops.
  1. The stopped J6115 invocation is exactly as published: attempt record, stop log, exit code file and the armed driver
     copy each exist as regular files (not links) with the pinned bytes (no reset, deletion, edit or move-aside).
  2. The J6115 evidence directory is a real directory holding exactly the attempt record (a regular file) and nothing
     else (no pre_ids, preupload, chips, pre_create_accounting, create_evidence, attribution, receipt or quarantine
     artefact). AppleDouble '._' twins count as additional artefacts too.
  3. The J6115 output directory is a real directory and is empty.
  4. (v02) Each successor target (evidence and output directory) is either genuinely absent or a real, empty
     directory. A regular file, a link (including a dangling one), a device/FIFO/socket or an uninspectable target
     stops. In the explicit successor_attempt mode only (the in-lock second check of the proposed wiring), the
     successor evidence directory must instead hold exactly that one attempt record, as a regular file whose name and
     sha256 match the bytes this invocation just wrote with no-clobber.
  5. The shared ledger (read through the HELD writer lock: SharedFlowAccounting.snapshot() raises if the lock is not
     held) has no pending charge, zero liability, no active reservation at all, and no charge or reservation whose key
     names J6115. Any active reservation is an unidentified active generation and stops.
Nothing here writes, moves, deletes, imports a browser or reads the network. checked() is the same verify() as a
context manager, so the wiring can place it inside the lock's `with` statement before sync_playwright is entered.
"""
import contextlib, hashlib, os, re, stat
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HOME = Path.home()

J6115_EVID = HOME / '_desk/J6115/evidence'
J6115_OUT = Path('/Volumes/MiniWork/scratch/J6115/media/04_Generated-Clips/J6115_p3_08b_still_v07')
PINNED = {  # path -> sha256 (J6158 READ_ONLY_EVIDENCE.json, 16:24Z)
    J6115_EVID / 'P3_08b.attempt.json': '2f81ac5c36ebfa46ff11994529e69bc2d3be9d4f79167e4ac2b61ec0c9077446',
    HOME / '_desk/logs/J6115-still-v07.log': '2557fa36dab85b501322852e0173f9d275ded56ba659cf2805718a525d408ebf',
    ROOT / 'jobs/reviews/J6115_EXEC_v03/still_driver.py': 'ca8f847b32e82fc1af627789958dea00dde552a6bcf1f2031a69eeba8e999fa1',
}
J6115_DONE = HOME / '_desk/logs/J6115-still-v07.done'
J6115_DONE_BYTES = b'1\n'
J6115_EVID_EXPECTED = {'P3_08b.attempt.json'}

S1_EVID = HOME / '_desk/J6158-S1/evidence'
S1_OUT = Path('/Volumes/MiniWork/scratch/J6158-S1/media/04_Generated-Clips/J6158_S1_p3_08b_still_v07')


class PredecessorMismatch(SystemExit):
    pass


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _kind(p):
    """lstat every component of absolute path p from / to the leaf without following any link.
    Returns (kind, detail): kind is 'absent' (a component, possibly the leaf, does not exist and no earlier component
    is a link), 'dir', 'file', 'link' (detail = the linked component), 'other' (device/FIFO/socket or a non-directory
    parent) or 'error' (relative path or an OS error other than absence)."""
    p = Path(p)
    if not p.is_absolute(): return 'error', f'relative path {p}'
    cur = Path(p.anchor); parts = p.parts[1:]
    for i, part in enumerate(parts):
        cur = cur / part
        try: st = os.lstat(cur)
        except FileNotFoundError: return 'absent', str(cur)
        except OSError as e: return 'error', f'{cur}: {e.__class__.__name__}'
        if stat.S_ISLNK(st.st_mode): return 'link', str(cur)
        if i < len(parts) - 1:
            if not stat.S_ISDIR(st.st_mode): return 'other', f'non-directory component {cur}'
            continue
        if stat.S_ISDIR(st.st_mode): return 'dir', str(cur)
        if stat.S_ISREG(st.st_mode): return 'file', str(cur)
        return 'other', str(cur)
    return 'dir', str(cur)  # p is the root itself


def _entries(d):
    """Sorted names in real directory d, or None. Callers check _kind(d) == 'dir' first."""
    try: return sorted(os.listdir(d))
    except OSError: return None


def _regular_file_sha(p):
    """sha256 of p if it is a regular file reached with no link component and unchanged across the read, else None."""
    k, _ = _kind(p)
    if k != 'file': return None
    try:
        a = os.lstat(p); got = _sha(p); b = os.lstat(p)
    except OSError: return None
    if (a.st_dev, a.st_ino, a.st_size, a.st_mtime_ns) != (b.st_dev, b.st_ino, b.st_size, b.st_mtime_ns): return None
    return got


ATTEMPT_NAME = re.compile(r'[A-Za-z0-9_]+\.attempt\.json')


def verify(acc_snapshot, *, successor_attempt=None, pinned=None, done=None, done_bytes=None, j6115_evid=None,
           j6115_out=None, s1_evid=None, s1_out=None):
    """Return a JSON-safe record of what was checked, or raise PredecessorMismatch.
    successor_attempt=dict(name=..., sha256=...) is the reviewed live mode for the in-lock second check: it allows
    exactly that one no-clobber attempt record in the real successor evidence directory. The other keyword overrides
    exist only for offline tests; the proposed wiring passes none of them."""
    pinned = PINNED if pinned is None else pinned
    done = J6115_DONE if done is None else done
    done_bytes = J6115_DONE_BYTES if done_bytes is None else done_bytes
    j6115_evid = J6115_EVID if j6115_evid is None else j6115_evid
    j6115_out = J6115_OUT if j6115_out is None else j6115_out
    s1_evid = S1_EVID if s1_evid is None else s1_evid
    s1_out = S1_OUT if s1_out is None else s1_out
    fail = []
    rec = dict(pinned={}, mode='successor_attempt' if successor_attempt is not None else 'fresh')
    # 1. pinned predecessor bytes: regular files at their real paths
    for p, want in pinned.items():
        k, det = _kind(p)
        if k != 'file':
            fail.append(f'missing predecessor artefact {p} ({k}: {det})'); continue
        got = _regular_file_sha(p); rec['pinned'][str(p)] = got
        if got is None: fail.append(f'missing predecessor artefact {p} (unreadable or changed during read)')
        elif got != want: fail.append(f'predecessor artefact changed {p}')
    k, det = _kind(done)
    if k != 'file':
        fail.append(f'predecessor exit record missing or changed {done} ({k}: {det})')
    else:
        try: ok = Path(done).read_bytes() == done_bytes and _kind(done)[0] == 'file'
        except OSError: ok = False
        if not ok: fail.append(f'predecessor exit record missing or changed {done}')
    # 2. old evidence dir: a real directory holding exactly the attempt, as a regular file
    k, det = _kind(j6115_evid); ev = _entries(j6115_evid) if k == 'dir' else None; rec['j6115_evidence'] = ev
    if k != 'dir' or ev is None: fail.append(f'predecessor evidence dir missing {j6115_evid} ({k}: {det})')
    else:
        if set(ev) != J6115_EVID_EXPECTED:
            fail.append(f'predecessor evidence differs: extra={sorted(set(ev) - J6115_EVID_EXPECTED)} '
                        f'missing={sorted(J6115_EVID_EXPECTED - set(ev))}')
        for n in sorted(set(ev) & J6115_EVID_EXPECTED):
            kn, dn = _kind(Path(j6115_evid) / n)
            if kn != 'file': fail.append(f'predecessor evidence differs: {n} is not a regular file ({kn}: {dn})')
    # 3. old output dir: a real, empty directory
    k, det = _kind(j6115_out); out = _entries(j6115_out) if k == 'dir' else None; rec['j6115_output'] = out
    if k != 'dir' or out is None: fail.append(f'predecessor output dir missing {j6115_out} ({k}: {det})')
    elif out: fail.append(f'predecessor output not empty: {out}')
    # 4. successor targets: genuinely absent or a real empty directory (or, in successor_attempt mode, the evidence
    #    directory holds exactly this invocation's attempt record with the expected bytes)
    for label, d in (('evidence', s1_evid), ('output', s1_out)):
        k, det = _kind(d); ents = _entries(d) if k == 'dir' else None
        rec[f's1_{label}'] = dict(kind=k, entries=ents)
        if k == 'absent' or (k == 'dir' and ents == []):
            if label == 'evidence' and successor_attempt is not None:
                fail.append(f'successor evidence missing the expected attempt {successor_attempt.get("name")!r}')
            continue
        if k != 'dir' or ents is None:
            fail.append(f'successor {label} not fresh: {d} is {k} ({det})'); continue
        if label == 'evidence' and successor_attempt is not None:
            name, want = successor_attempt.get('name'), successor_attempt.get('sha256')
            if not (isinstance(name, str) and ATTEMPT_NAME.fullmatch(name) and isinstance(want, str) and len(want) == 64):
                fail.append(f'successor attempt identity malformed: {successor_attempt!r}'); continue
            if ents != [name]:
                fail.append(f'successor evidence not fresh: {ents} (only {name} allowed)'); continue
            got = _regular_file_sha(Path(d) / name)
            if got is None: fail.append(f'successor evidence not fresh: {name} is not a regular file')
            elif got != want: fail.append(f'successor attempt bytes differ: {name}')
            continue
        fail.append(f'successor {label} not fresh: {ents}')
    # 5. accounting through the held lock
    s = acc_snapshot
    active = sorted(k for k, v in s.get('reservations', {}).items() if v.get('active'))
    named = sorted(k for k in list(s.get('reservations', {})) + list(s.get('charges', {})) if 'J6115' in k)
    rec['accounting'] = dict(pending=s.get('pending'), liability=s.get('liability'), active=active, j6115_keys=named)
    if s.get('pending') is not False: fail.append('pending charge or unreadable pending state')
    if s.get('liability') != 0: fail.append(f"liability not zero: {s.get('liability')!r}")
    if active: fail.append(f'unidentified active reservation(s): {active}')
    if named: fail.append(f'J6115 ledger entries present: {named}')
    if fail:
        raise PredecessorMismatch('STOP: J6158-S1 predecessor check failed (Chief review, no retry, nothing cleared): '
                                  + '; '.join(fail))
    rec['ok'] = True
    return rec


@contextlib.contextmanager
def checked(acc, **kw):
    """verify(acc.snapshot(), **kw) on entry, so that in `with base.SharedFlowAccounting() as acc,
    predecessor_check.checked(acc, ...) as pred, sync_playwright() as pw:` the check runs with the writer lock held and
    a mismatch stops before sync_playwright is entered (no browser, attachment or Create)."""
    yield verify(acc.snapshot(), **kw)
