#!/usr/bin/env python3
"""J5743 tests: pre-Create accounting persisted before EACH Create; write failure stops before Create; crash recovery stops."""
import importlib.util, json, sys, tempfile
from pathlib import Path
HOS = '/Users/benjaminoats/YouTube/History Of Science'
sys.argv = ['still_driver.py', 'test', HOS]
spec = importlib.util.spec_from_file_location('drv', Path(__file__).with_name('still_driver.py'))
drv = importlib.util.module_from_spec(spec); spec.loader.exec_module(drv)
SNAP = dict(pending=False, liability=0, live_balance=10030, active_reservations={}, read_at='2026-12-13T00:00:00Z')
res = {}
def check(name, cond): res[name] = bool(cond); print('PASS' if cond else 'FAIL', name)

with tempfile.TemporaryDirectory() as d:
    drv.EVID = Path(d)
    # 1 success: snapshot on disk before create is called
    seen = []
    def create(): seen.append((Path(d) / 'R1.pre_create_accounting.json').exists()); return {'ok': 1}
    out = drv.gated_create('R1', SNAP, create)
    check('persist_before_create', seen == [True] and out == {'ok': 1})
    check('snapshot_content', json.loads((Path(d) / 'R1.pre_create_accounting.json').read_text())['read_at'] == SNAP['read_at'])
    # 2 each Create: second row gets its own file
    drv.gated_create('R2', SNAP, lambda: {})
    check('per_row_file', (Path(d) / 'R2.pre_create_accounting.json').exists())
    # 3 write failure -> GuardError, create never called
    called = []
    orig = drv.base.immutable_bytes
    def boom(*a, **k): raise OSError('disk full (simulated)')
    drv.base.immutable_bytes = boom
    try: drv.gated_create('R3', SNAP, lambda: called.append(1)); err = None
    except drv.base.GuardError as e: err = e
    drv.base.immutable_bytes = orig
    check('write_failure_stops_before_create', err is not None and called == [])
    # 4 conflicting earlier snapshot (immutable) -> GuardError, no create
    called.clear()
    try: drv.gated_create('R1', dict(SNAP, read_at='other'), lambda: called.append(1)); err = None
    except drv.base.GuardError as e: err = e
    check('immutable_conflict_stops', err is not None and called == [])
    # 5 crash recovery: traces without receipt stop; receipt = done; nothing = fresh
    check('recovery_fresh', drv.recovery_check('R9') == 'fresh')
    for trace in ('attempt.json', 'pre_ids.json', 'pre_create_accounting.json', 'create_evidence.json'):
        f = Path(d) / f'C.{trace}'; f.write_text('{}\n')
        try: drv.recovery_check('C'); stopped = False
        except SystemExit: stopped = True
        check(f'recovery_stops_on_{trace}', stopped); f.unlink()
    (Path(d) / 'C.receipt.json').write_text('{}\n')
    check('recovery_receipt_done', drv.recovery_check('C') == 'done')
    # 6 J5729 P4_09b real case: crashed after Create leaves attempt+pre_ids+create_evidence -> STOP
    drv.EVID = Path.home() / '_desk/J5729/evidence'
    import shutil; tmp = Path(d) / 'j5729'; tmp.mkdir()
    for n in ('P4_09b.attempt.json', 'P4_09b.pre_ids.json', 'P4_09b.create_evidence.json'): shutil.copy2(drv.EVID / n, tmp / n)
    drv.EVID = tmp
    try: drv.recovery_check('P4_09b'); stopped = False
    except SystemExit: stopped = True
    check('j5729_p4_crash_state_stops', stopped)
print(json.dumps(dict(all_pass=all(res.values()), n=len(res), results=res)))
sys.exit(0 if all(res.values()) else 1)
