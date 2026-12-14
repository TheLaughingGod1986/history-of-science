#!/usr/bin/env python3
"""Offline receipt replay. No browser, account access, generation, or submit call."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
from unittest.mock import patch

p = argparse.ArgumentParser()
p.add_argument('--driver', required=True)
p.add_argument('--root', required=True)
p.add_argument('--child', action='store_true')
p.add_argument('--evidence')
a = p.parse_args()
sys.argv = ['still_driver.py', 'offline-test', a.root]
spec = importlib.util.spec_from_file_location('reviewed_driver', a.driver)
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)
snap = dict(pending=False, liability=0, live_balance=10030,
            active_reservations={'TEST': {'active': True, 'cap': 1}},
            read_at='2026-12-13T00:00:00Z')
if a.child:
    d.EVID = Path(a.evidence)
    d.gated_create('crash', snap, lambda: os._exit(73))
    raise AssertionError('unreachable')
results = {}
with tempfile.TemporaryDirectory() as tmp:
    d.EVID = Path(tmp)
    called = []
    original = d.base.immutable_bytes
    def call():
        called.append(True)
    def blocked(tag, mock):
        called.clear()
        with mock:
            try:
                d.gated_create(tag, snap, call)
            except d.base.GuardError:
                return not called
        return False
    def partial(path, data):
        path.write_bytes(data[:12])
        raise OSError('injected short write / disk full')
    results['partial_write_blocks_callback'] = blocked('partial', patch.object(d.base, 'immutable_bytes', partial))
    results['file_fsync_failure_blocks_callback'] = blocked('fsync', patch.object(d.base.os, 'fsync', side_effect=OSError('injected fsync failure')))
    def corrupt(path, data):
        path.write_text('{invalid JSON')
    results['invalid_readback_blocks_callback'] = blocked('readback', patch.object(d.base, 'immutable_bytes', corrupt))
    old = d.EVID / 'conflict.pre_create_accounting.json'
    old.write_text('{"prior":"do not overwrite"}')
    before = old.read_bytes()
    results['conflict_blocks_and_preserves_original'] = blocked('conflict', patch.object(d.base, 'immutable_bytes', original)) and old.read_bytes() == before
    for name in ('partial', 'fsync', 'readback'):
        try:
            d.recovery_check(name)
            results[name + '_restart_blocks'] = False
        except SystemExit:
            results[name + '_restart_blocks'] = True
    # Real child-process exit at the callback boundary, with only local files.
    child = subprocess.run([sys.executable, __file__, '--driver', a.driver,
                            '--root', a.root, '--child', '--evidence', tmp])
    try:
        d.recovery_check('crash')
        stopped = False
    except SystemExit:
        stopped = True
    results['abrupt_process_exit_retains_snapshot_and_blocks_retry'] = (
        child.returncode == 73 and stopped and
        json.loads((d.EVID / 'crash.pre_create_accounting.json').read_text())['active_reservations'] == snap['active_reservations'])
    # Observe actual fsync descriptors before the callback; inject directory-sync failure.
    syncs = []
    real_fsync = os.fsync
    def fsync(fd):
        kind = 'directory' if stat.S_ISDIR(os.fstat(fd).st_mode) else 'file'
        syncs.append(kind)
        if kind == 'directory':
            raise OSError('injected directory fsync failure')
        return real_fsync(fd)
    called.clear()
    caught = False
    with patch.object(d.base.os, 'fsync', fsync):
        try:
            d.gated_create('directory', snap, call)
        except d.base.GuardError:
            caught = True
    results['directory_durability_failure_blocks_callback'] = caught and not called and 'directory' in syncs
    observation = dict(fsync_descriptors=syncs, callback_count=len(called), guard_error=caught)
report = dict(driver_sha256=hashlib.sha256(Path(a.driver).read_bytes()).hexdigest(),
              imported_base_sha256=hashlib.sha256(d.BASE.read_bytes()).hexdigest(),
              results=results, directory_sync_observation=observation,
              passed=sum(results.values()), total=len(results), all_pass=all(results.values()),
              limitation='Offline fault injection and process-exit replay; no power-loss experiment or live Create.')
print(json.dumps(report, indent=2))
raise SystemExit(0 if report['all_pass'] else 1)
