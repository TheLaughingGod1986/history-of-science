#!/usr/bin/env python3
"""J5754 offline tests: pre-Create accounting receipt is durable (file AND parent directory synced) BEFORE the Create
callback; every durability failure stops before Create and leaves evidence for review. No browser, Flow, CDP or spend.
usage: test_durability.py [HOS root]   (child mode is internal)"""
import importlib.util, json, os, stat, subprocess, sys, tempfile
from pathlib import Path
from unittest.mock import patch

HOS = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] != '--child' else '/Users/benjaminoats/YouTube/History Of Science'
CHILD = '--child' in sys.argv
sys.argv = ['still_driver.py', 'test', HOS]
spec = importlib.util.spec_from_file_location('drv', Path(__file__).with_name('still_driver.py'))
drv = importlib.util.module_from_spec(spec); spec.loader.exec_module(drv)
SNAP = dict(pending=False, liability=0, live_balance=10030, active_reservations={'TEST': {'active': True}}, read_at='2026-12-13T00:00:00Z')

if CHILD:  # real process exit at the Create boundary
    drv.EVID = Path(os.environ['J5754_EVID'])
    drv.gated_create('crash', SNAP, lambda: os._exit(73))
    raise AssertionError('unreachable')

res = {}
def check(name, cond): res[name] = bool(cond); print('PASS' if cond else 'FAIL', name)
real_fsync, real_open = os.fsync, os.open

def kind(fd): return 'dir' if stat.S_ISDIR(os.fstat(fd).st_mode) else 'file'

def run(tag, create=None, **patches):
    """gated_create with patches; returns (guard_error, callback_count, events)."""
    events, called = [], []
    def cb():
        events.append(('callback', None)); called.append(1); return {'ok': 1}
    def fsync(fd):
        k = kind(fd); events.append(('fsync', k, os.fstat(fd).st_ino))
        if patches.get('fail_dir_sync') and k == 'dir': raise OSError('injected directory fsync failure')
        if patches.get('fail_parent_sync_after_file') and k == 'dir' and patches['fail_parent_sync_after_file'].exists():
            raise OSError('injected parent-directory fsync failure after file write')
        if patches.get('fail_file_sync') and k == 'file': raise OSError('injected file fsync failure')
        return real_fsync(fd)
    def oopen(p, flags, *a):
        if patches.get('fail_dir_open') and os.path.isdir(p): raise OSError('injected directory open failure')
        return real_open(p, flags, *a)
    err = None
    with patch.object(os, 'fsync', fsync), patch.object(os, 'open', oopen):
        ctx = patch.object(drv.base, 'immutable_bytes', patches['writer']) if 'writer' in patches else None
        if ctx: ctx.__enter__()
        try: drv.gated_create(tag, SNAP, create or cb)
        except drv.base.GuardError as e: err = e
        finally:
            if ctx: ctx.__exit__(None, None, None)
    return err, len(called), events

with tempfile.TemporaryDirectory() as d:
    root = Path(d)
    # 1 success: file sync, then parent-dir sync of EVID, both BEFORE the callback; receipt bytes on disk
    drv.EVID = root / 'evid'; drv.EVID.mkdir()
    err, n, ev = run('ok')
    f = drv.EVID / 'ok.pre_create_accounting.json'
    cbi = ev.index(('callback', None))
    file_ino, dir_ino = os.stat(f).st_ino, os.stat(drv.EVID).st_ino
    fsyncs = [(e[1], e[2]) for e in ev[:cbi] if e[0] == 'fsync']
    fi = max(i for i, x in enumerate(fsyncs) if x == ('file', file_ino))
    check('file_sync_before_callback', err is None and n == 1 and ('file', file_ino) in fsyncs)
    check('parent_dir_sync_after_file_sync_before_callback', any(x == ('dir', dir_ino) for x in fsyncs[fi + 1:]))
    check('nothing_synced_after_callback_needed', all(e[0] == 'callback' for e in ev[cbi:]))
    check('receipt_content', json.loads(f.read_text())['read_at'] == SNAP['read_at'] and json.loads(f.read_text())['row_tag'] == 'ok')

    # 2 evidence dir does not exist yet: every new component created and its parent synced before the callback
    drv.EVID = root / 'new' / 'a' / 'b'
    err, n, ev = run('nd')
    inos = {('dir', os.stat(p).st_ino) for p in (root, root / 'new', root / 'new' / 'a', drv.EVID)}
    synced = {(e[1], e[2]) for e in ev[:ev.index(('callback', None))] if e[0] == 'fsync'}
    check('new_ancestor_entries_synced_before_callback', err is None and n == 1 and inos <= synced)

    drv.EVID = root / 'evid'
    # 3 directory-open failure -> GuardError, no callback
    err, n, ev = run('diropen', fail_dir_open=True)
    check('dir_open_failure_no_callback', err is not None and n == 0)
    # 4 directory-sync failure -> GuardError, no callback (injector reached)
    err, n, ev = run('dirsync', fail_dir_sync=True)
    check('dir_sync_failure_no_callback', err is not None and n == 0 and any(e[0] == 'fsync' and e[1] == 'dir' for e in ev))
    # 4b parent-dir sync fails after the receipt file is written -> GuardError, no callback, file left for review
    err, n, ev = run('parentsync', fail_parent_sync_after_file=drv.EVID / 'parentsync.pre_create_accounting.json')
    check('parent_dir_sync_failure_after_write_no_callback', err is not None and n == 0 and (drv.EVID / 'parentsync.pre_create_accounting.json').exists())
    # 5 file-sync failure -> GuardError, no callback, partial evidence left
    err, n, ev = run('filesync', fail_file_sync=True)
    check('file_sync_failure_no_callback', err is not None and n == 0 and (drv.EVID / 'filesync.pre_create_accounting.json').exists())
    # 6 partial write (disk full) -> GuardError, no callback, partial left in place
    def partial(path, data): path.write_bytes(data[:12]); raise OSError('injected short write / disk full')
    err, n, ev = run('partial', writer=partial)
    check('partial_write_no_callback_evidence_kept', err is not None and n == 0 and (drv.EVID / 'partial.pre_create_accounting.json').read_bytes() != b'')
    # 7 invalid readback (writer returns but bytes differ) -> GuardError, no callback
    def corrupt(path, data): path.write_text('{invalid JSON')
    err, n, ev = run('readback', writer=corrupt)
    check('invalid_readback_no_callback', err is not None and n == 0)
    # 8 conflict: pre-existing receipt (different, and identical-looking) never overwritten, no callback
    old = drv.EVID / 'conflict.pre_create_accounting.json'; old.write_bytes(b'{"prior":"keep"}\n'); before = old.read_bytes()
    err, n, ev = run('conflict')
    check('conflict_no_callback_original_kept', err is not None and n == 0 and old.read_bytes() == before)
    err, n, ev = run('ok')  # receipt from test 1 already exists: no clobber even for the same row
    check('existing_same_row_no_callback', err is not None and n == 0)
    # 9 restart after any partial/failed write stops (no automatic retry)
    for t in ('filesync', 'partial', 'readback', 'parentsync'):
        if (drv.EVID / f'{t}.pre_create_accounting.json').exists():
            try: drv.recovery_check(t); stopped = False
            except SystemExit: stopped = True
            check(f'restart_stops_{t}', stopped)
    # 10 real process exit at the Create boundary keeps the durable receipt and blocks retry
    env = dict(os.environ, J5754_EVID=str(drv.EVID))
    child = subprocess.run([sys.executable, __file__, '--child', HOS], env=env)
    try: drv.recovery_check('crash'); stopped = False
    except SystemExit: stopped = True
    check('process_exit_receipt_kept_retry_blocked', child.returncode == 73 and stopped and
          json.loads((drv.EVID / 'crash.pre_create_accounting.json').read_text())['active_reservations'] == SNAP['active_reservations'])
    # 11 helper untouched: the shared base module is the reviewed one
    import hashlib
    check('base_helper_sha_bound', hashlib.sha256(drv.BASE.read_bytes()).hexdigest() == 'aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec')

print(json.dumps(dict(all_pass=all(res.values()), n=len(res), results=res)))
sys.exit(0 if all(res.values()) else 1)
