"""J6158-S1 PROPOSED predecessor check. DISABLED: still_driver.py does not import or call this module.

Status: proposal for independent elected-Chief review (J6158 DECISION: "If enforcing this requires code beyond binding
changes, deliver its precise proposed diff and tests disabled"). The wiring is in PROPOSED_WIRING.diff and is NOT applied.

verify(acc_snapshot) fails closed (raises PredecessorMismatch) unless ALL of these hold:
  1. The stopped J6115 invocation is exactly as published: attempt record, stop log, exit code file and the armed driver
     copy each exist with the pinned bytes (no reset, deletion, edit or move-aside of the old stop).
  2. The J6115 evidence directory holds exactly the attempt record and nothing else (no pre_ids, preupload, chips,
     pre_create_accounting, create_evidence, attribution, receipt or quarantine artefact). AppleDouble '._' twins count
     as additional artefacts too: any extra entry is a change that needs Chief review.
  3. The J6115 output directory exists and is empty, and no J6115 quarantine file exists anywhere under it.
  4. The successor scope is fresh: no J6158-S1 evidence file, no output file, no quarantine file.
  5. The shared ledger (read through the HELD writer lock: SharedFlowAccounting.snapshot() raises if the lock is not
     held) has no pending charge, zero liability, no active reservation at all, and no charge or reservation whose key
     names J6115. Any active reservation is an unidentified active generation and stops.
Nothing here writes, moves, deletes, imports a browser or reads the network.
"""
import hashlib, os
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


def _entries(d):
    return sorted(os.listdir(d)) if os.path.isdir(d) else None


def verify(acc_snapshot, *, pinned=None, done=None, done_bytes=None, j6115_evid=None, j6115_out=None,
           s1_evid=None, s1_out=None):
    """Return a JSON-safe record of what was checked, or raise PredecessorMismatch. Keyword overrides exist only for
    offline tests; the proposed wiring calls verify(acc.snapshot()) with no overrides."""
    pinned = PINNED if pinned is None else pinned
    done = J6115_DONE if done is None else done
    done_bytes = J6115_DONE_BYTES if done_bytes is None else done_bytes
    j6115_evid = J6115_EVID if j6115_evid is None else j6115_evid
    j6115_out = J6115_OUT if j6115_out is None else j6115_out
    s1_evid = S1_EVID if s1_evid is None else s1_evid
    s1_out = S1_OUT if s1_out is None else s1_out
    fail = []
    rec = dict(pinned={})
    # 1. pinned predecessor bytes
    for p, want in pinned.items():
        if not os.path.isfile(p) or os.path.islink(p):
            fail.append(f'missing predecessor artefact {p}'); continue
        got = _sha(p); rec['pinned'][str(p)] = got
        if got != want: fail.append(f'predecessor artefact changed {p}')
    if not os.path.isfile(done) or Path(done).read_bytes() != done_bytes:
        fail.append(f'predecessor exit record missing or changed {done}')
    # 2. old evidence dir: exactly the attempt
    ev = _entries(j6115_evid); rec['j6115_evidence'] = ev
    if ev is None: fail.append(f'predecessor evidence dir missing {j6115_evid}')
    elif set(ev) != J6115_EVID_EXPECTED:
        fail.append(f'predecessor evidence differs: extra={sorted(set(ev) - J6115_EVID_EXPECTED)} '
                    f'missing={sorted(J6115_EVID_EXPECTED - set(ev))}')
    # 3. old output dir exists and is empty
    out = _entries(j6115_out); rec['j6115_output'] = out
    if out is None: fail.append(f'predecessor output dir missing {j6115_out}')
    elif out: fail.append(f'predecessor output not empty: {out}')
    # 4. successor fresh
    s1e, s1o = _entries(s1_evid), _entries(s1_out)
    rec.update(s1_evidence=s1e, s1_output=s1o)
    if s1e: fail.append(f'successor evidence not fresh: {s1e}')
    if s1o: fail.append(f'successor output not fresh: {s1o}')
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
