import copy
import datetime as dt
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

import controller as c

class Controller(unittest.TestCase):
    def setUp(self):
        # Kept as evidence; no fixture deletion by this proposal.
        self.root = Path(tempfile.mkdtemp(prefix='J6476-fixture-', dir='/private/tmp'))
        (self.root/'SYNTHETIC_ONLY').write_text('J6476 local fixture\n')
        for name in ('source','archive','evidence'):
            (self.root/name).mkdir()
        (self.root/'source'/'payload.txt').write_text('synthetic payload\n')
        (self.root/'mount-token').write_text('fixture-mount-v1')
        self.cfg = dict(fixture=str(self.root), now='2026-12-20T02:00:00+00:00',budget=10,reserve=300)
        self.cfg['probes'] = {n:dict(exit=0,complete=True,clear=True,scope='whole-studio',
            at=self.cfg['now'],pagination_exhausted=True,all_references=True,
            quarantine_commit_map_origin=True,exact_file_only=True) for n in c.PROBES}
    def terminal(self):
        return json.loads((self.root/'evidence'/'TERMINAL.json').read_text())['status']
    def test_success_is_synthetic_and_keeps_stop(self):
        self.assertEqual(c.supervise(self.cfg),'synthetic_verified_only')
        self.assertEqual(self.terminal(),'synthetic_verified_only')
        self.assertTrue((self.root/'evidence'/'STOP.json').exists())
        self.assertFalse(json.loads((self.root/'evidence'/'TERMINAL.json').read_text())['production_authorized'])
        self.assertEqual(len(list((self.root/'evidence').glob('edge-*-owned.json'))),3)
    def test_all_failed_partial_missing_unknown_probes_stop(self):
        for name in c.PROBES:
            for field,value in [('exit',1),('exit',False),('complete',False),('clear',None),('scope','subset'),('at','2026-12-19T02:00:00+00:00')]:
                cfg=copy.deepcopy(self.cfg); cfg['probes'][name][field]=value
                with self.subTest(name=name,field=field), self.assertRaises((c.Stop,ValueError)):
                    c.probes(cfg,c.utc(cfg))
            cfg=copy.deepcopy(self.cfg); del cfg['probes'][name]
            with self.assertRaises(c.Stop): c.probes(cfg,c.utc(cfg))
    def test_coverage_flags_fail_closed(self):
        for name,field in [('prs','pagination_exhausted'),('queue','all_references'),
             ('preservation','quarantine_commit_map_origin'),('file_pins','exact_file_only')]:
            cfg=copy.deepcopy(self.cfg); cfg['probes'][name][field]=False
            with self.assertRaises(c.Stop): c.probes(cfg,c.utc(cfg))
    def test_probe_exception_is_terminal(self):
        self.cfg['probes']['ps']['at']='bad'
        self.assertEqual(c.supervise(self.cfg),'STOP'); self.assertEqual(self.terminal(),'STOP')
        self.assertFalse(list((self.root/'archive').iterdir()))
    def test_admission_bounds(self):
        for now in ['2026-12-20T00:59:59+00:00','2026-12-20T06:00:00+00:00',
                    '2026-12-20T05:55:00+00:00','2026-12-20T02:00:00']:
            cfg=dict(self.cfg,now=now)
            with self.assertRaises(c.Stop): c.admission(cfg)
        for key,value in [('budget',float('nan')),('budget',float('inf')),('budget',True),
                          ('budget',0),('reserve',299),('reserve',float('inf'))]:
            with self.assertRaises(c.Stop): c.admission(dict(self.cfg,**{key:value}))
    def test_dual_source_scan_detects_change(self):
        row={'root':str(self.root/'source')}
        d=c.pp.Deadline(lambda:c.utc(self.cfg),row_budget=10)
        first=c.snapshot(row,d)
        (self.root/'source'/'payload.txt').write_text('changed')
        self.assertNotEqual(first,c.snapshot(row,d))
    def test_inventory_change_stops_real_worker(self):
        original=c.snapshot; calls=[]
        def changing(*a):
            result=original(*a); calls.append(1)
            if len(calls)==1: (self.root/'source'/'payload.txt').write_text('changed')
            return result
        with patch.object(c,'snapshot',side_effect=changing),self.assertRaises(c.Stop): c.worker(self.cfg)
        self.assertFalse(list((self.root/'archive').iterdir()))
    def test_source_root_replacement_detected(self):
        d=c.pp.Deadline(lambda:c.utc(self.cfg),row_budget=10)
        row={'root':str(self.root/'source')}; first=c.snapshot(row,d)
        (self.root/'source').rename(self.root/'preserved-source')
        (self.root/'source').mkdir(); (self.root/'source'/'payload.txt').write_text('synthetic payload\n')
        self.assertNotEqual(first,c.snapshot(row,d))
    def test_owned_edge_replacement_between_guards_stops(self):
        original=c.kernel.parent_twins; calls=[]
        def swapping(parent, children, deadline, **kw):
            result=original(parent,children,deadline,**kw); calls.append(1)
            if len(calls)==3:
                target=Path(parent)/'fixture-row'
                target.rename(Path(parent)/'preserved-row'); target.mkdir()
            return result
        with patch.object(c.kernel,'parent_twins',side_effect=swapping),self.assertRaises(c.Stop):
            c.worker(self.cfg)
        self.assertFalse((self.root/'evidence'/'worker-result.json').exists())
    def test_literal_dotunderscore_before_copy(self):
        (self.root/'source'/'sub').mkdir(); (self.root/'source'/'sub'/'._').write_text('payload')
        self.assertEqual(c.supervise(self.cfg),'STOP')
        self.assertFalse(list((self.root/'archive').iterdir()))
    def test_changed_mount_stops(self):
        original=c.mount_identity; n=[]
        def changed(root):
            n.append(1)
            return original(root) if len(n)<3 else ['different']
        with patch.object(c,'mount_identity',side_effect=changed):
            self.assertEqual(c.supervise(self.cfg),'STOP')
    def test_concurrent_studio_lease_rejected(self):
        c.CONTROL.mkdir(exist_ok=True)
        with c.pp.Anchor(str(c.CONTROL)) as anchor,c.pp.lease(anchor,c.LEASE):
            with self.assertRaises(BlockingIOError): c.supervise(self.cfg)
        self.assertFalse((self.root/'evidence'/'config.json').exists())
    def test_existing_namespace_never_adopted(self):
        (self.root/'archive'/'2026-12-20').mkdir()
        self.assertEqual(c.supervise(self.cfg),'STOP')
        self.assertFalse(list((self.root/'archive'/'2026-12-20').iterdir()))
    def test_parent_swap_in_real_edge_helper(self):
        parent=self.root/'archive'; (parent/'owned').mkdir()
        d=c.pp.Deadline(lambda:c.utc(self.cfg),row_budget=10)
        def swap():
            (parent/'owned').rename(parent/'preserved'); (parent/'owned').mkdir()
        with self.assertRaises(c.Stop): c.kernel.parent_twins(str(parent),{'owned'},d,between=swap)
    def test_no_terminal_stop_retry(self):
        self.cfg['probes']['ps']['clear']=False
        self.assertEqual(c.supervise(self.cfg),'STOP')
        first=(self.root/'evidence'/'STOP.json').read_bytes()
        self.cfg['probes']['ps']['clear']=True
        with self.assertRaises(FileExistsError): c.supervise(self.cfg)
        self.assertEqual(first,(self.root/'evidence'/'STOP.json').read_bytes())
    def test_external_stop_precedes_worker(self):
        original=c.subprocess.Popen
        def launch(*a,**kw):
            self.assertTrue((self.root/'evidence'/'STOP.json').exists())
            return original(*a,**kw)
        with patch.object(c.subprocess,'Popen',side_effect=launch): self.assertEqual(c.supervise(self.cfg),'synthetic_verified_only')
    def test_hung_copy_and_verification_killed_by_budget(self):
        for fault in ('hung-copy','hung-verification'):
            with self.subTest(fault=fault):
                if fault=='hung-verification': self.setUp()
                self.cfg.update(budget=0.8,fault=fault)
                for p in self.cfg['probes'].values(): p['at']=self.cfg['now']
                start=time.monotonic()
                self.assertEqual(c.supervise(self.cfg),'STOP')
                self.assertLess(time.monotonic()-start,5)
                self.assertGreater(time.monotonic()-start,0.7)
                self.assertTrue((self.root/'evidence'/f'{fault}.json').exists())
                self.assertFalse((self.root/'evidence'/'worker-result.json').exists())
    def test_absolute_0555_kills_hung_copy_and_verification(self):
        for fault in ('hung-copy','hung-verification'):
            if fault == 'hung-verification': self.setUp()
            self.cfg.update(fault=fault)
            def wall(elapsed):
                if (self.root/'evidence'/f'{fault}.json').exists():
                    return c.utc(self.cfg).replace(hour=5,minute=55)
                return c.utc(self.cfg,elapsed)
            with patch.object(c.os,'killpg',wraps=os.killpg) as kill:
                self.assertEqual(c.supervise(self.cfg,wall_now=wall),'STOP')
                self.assertTrue((self.root/'evidence'/f'{fault}.json').exists())
                self.assertTrue(any(call.args[1] == signal.SIGKILL for call in kill.call_args_list))
    def test_interrupted_worker_stops(self):
        original=c.subprocess.Popen
        def launch(*a,**kw):
            p=original(*a,**kw); os.kill(p.pid,signal.SIGKILL); return p
        with patch.object(c.subprocess,'Popen',side_effect=launch): self.assertEqual(c.supervise(self.cfg),'STOP')
    def test_no_import_execution(self):
        result=subprocess.run([sys.executable,'-c','import controller'],capture_output=True,cwd=c.HERE)
        self.assertEqual(result.returncode,0); self.assertEqual(result.stdout,b'')
    def test_production_path_refused(self):
        with self.assertRaises(c.Stop): c.fixture(dict(self.cfg,fixture='/Volumes/forbidden'))
    def test_bound_helpers(self): c.bindings()

if __name__=='__main__': unittest.main(verbosity=2)

class Revisions(unittest.TestCase):
    setUp = Controller.setUp
    def test_naive_and_non_utc_probe_stop(self):
        for stamp in ('2026-12-20T02:00:00', '2026-12-20T03:00:00+01:00'):
            self.cfg['probes']['ps']['at'] = stamp
            with self.assertRaises(c.Stop): c.probes(self.cfg, c.utc(self.cfg))

    def test_refresh_file_rechecked(self):
        path = self.root/'probes.json'
        path.write_text(json.dumps(self.cfg['probes']))
        c.probes(self.cfg, c.utc(self.cfg))
        data = copy.deepcopy(self.cfg['probes']); data['ps']['clear'] = False
        path.write_text(json.dumps(data))
        with self.assertRaises(c.Stop): c.probes(self.cfg, c.utc(self.cfg))

    def test_final_clock_cutoff(self):
        def wall(elapsed):
            if (self.root/'evidence'/'worker-result.json').exists():
                return c.utc(self.cfg).replace(hour=5, minute=55)
            return c.utc(self.cfg, elapsed)
        self.assertEqual(c.supervise(self.cfg, wall_now=wall), 'STOP')
        self.assertIn('cutoff', json.loads((self.root/'evidence'/'TERMINAL.json').read_text())['error'])

    def test_no_signal_after_reap(self):
        with patch.object(c.os, 'killpg', wraps=os.killpg) as kill:
            self.assertEqual(c.supervise(self.cfg), 'synthetic_verified_only')
        kill.assert_not_called()
