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
        self.publish_probes()
    def publish_probes(self, cfg=None):
        cfg = cfg or self.cfg
        (self.root/'probes.json').write_text(json.dumps(cfg['probes']))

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
                    c.probes(cfg,c.utc(cfg),lambda _:cfg['probes'])
            cfg=copy.deepcopy(self.cfg); del cfg['probes'][name]
            with self.assertRaises(c.Stop): c.probes(cfg,c.utc(cfg),lambda _:cfg['probes'])
    def test_coverage_flags_fail_closed(self):
        for name,field in [('prs','pagination_exhausted'),('queue','all_references'),
             ('preservation','quarantine_commit_map_origin'),('file_pins','exact_file_only')]:
            cfg=copy.deepcopy(self.cfg); cfg['probes'][name][field]=False
            with self.assertRaises(c.Stop): c.probes(cfg,c.utc(cfg),lambda _:cfg['probes'])
    def test_probe_exception_is_terminal(self):
        self.cfg['probes']['ps']['at']='bad'; self.publish_probes()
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
        self.cfg['probes']['ps']['clear']=False; self.publish_probes()
        self.assertEqual(c.supervise(self.cfg),'STOP')
        first=(self.root/'evidence'/'STOP.json').read_bytes()
        self.cfg['probes']['ps']['clear']=True; self.publish_probes()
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


class Revisions(unittest.TestCase):
    setUp = Controller.setUp
    publish_probes = Controller.publish_probes
    def test_naive_and_non_utc_probe_stop(self):
        for stamp in ('2026-12-20T02:00:00', '2026-12-20T03:00:00+01:00'):
            self.cfg['probes']['ps']['at'] = stamp
            with self.assertRaises(c.Stop): c.probes(self.cfg, c.utc(self.cfg), lambda _:self.cfg['probes'])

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

    def test_probe_timestamp_failures(self):
        for stamp in (None, 'bad', '2026-12-20T02:00:01+00:00',
                      '2026-12-20T02:00:00', '2026-12-20T03:00:00+01:00'):
            data = copy.deepcopy(self.cfg['probes']); data['ps']['at'] = stamp
            with self.subTest(stamp=stamp), self.assertRaises(c.Stop):
                c.probes(self.cfg, c.utc(self.cfg), lambda _: data)
        data['ps'].pop('at')
        with self.assertRaises(c.Stop): c.probes(self.cfg, c.utc(self.cfg), lambda _:data)

    def test_missing_collector_has_no_static_fallback(self):
        (self.root/'probes.json').rename(self.root/'preserved-probes.json')
        with self.assertRaises(c.Stop): c.probes(self.cfg,c.utc(self.cfg))

    def test_refreshed_probe_supports_rows_beyond_30_seconds(self):
        self.cfg['budget'] = 120
        c.admission(self.cfg)
        now = c.utc(self.cfg, 31)
        for probe in self.cfg['probes'].values(): probe['at'] = now.isoformat()
        self.publish_probes()
        c.probes(self.cfg, now)
        self.cfg['probes']['preservation']['clear'] = False
        self.publish_probes()
        with self.assertRaises(c.Stop): c.probes(self.cfg, now)

    def test_copy_fault_enters_bound_kernel_and_copier(self):
        self.cfg.update(budget=0.4, fault='hung-copy')
        self.assertEqual(c.supervise(self.cfg), 'STOP')
        data = json.loads((self.root/'evidence'/'hung-copy.json').read_text())
        self.assertTrue(data['entered_prepare_copy'])
        self.assertGreater(data['timeout'], 0)
        # The descendant is killed with the worker, not allowed to finish sleep(60).
        result = subprocess.run(['ps', '-o', 'stat=', '-p', str(data['descendant'])], capture_output=True)
        self.assertTrue(not result.stdout.strip() or result.stdout.strip().startswith(b'Z'))

    def test_kernel_budget_reserve_and_callbacks(self):
        self.cfg.update(budget=120,reserve=600)
        original = c.kernel.prepare_copy
        def inspect(row, dest, archive, hooks, **kw):
            self.assertEqual(kw['timeout'], 120)
            self.assertEqual(kw['latest_start_s'], 600)
            self.assertEqual(kw['row_budget'], 120)
            self.assertTrue(hooks['window']())
            self.assertEqual(hooks['preservation'](row,row['root']), [])
            self.cfg['probes']['file_pins']['clear'] = False; self.publish_probes()
            with self.assertRaises(c.Stop): hooks['preservation'](row,row['root'])
            self.cfg['probes']['file_pins']['clear'] = True; self.publish_probes()
            return original(row,dest,archive,hooks,**kw)
        with patch.object(c.kernel,'prepare_copy',side_effect=inspect): c.worker(self.cfg)
        self.assertTrue((self.root/'evidence'/'worker-result.json').exists())

    def test_earlier_reserve_cutoff_admission(self):
        for now in ('2026-12-20T05:49:55+00:00','2026-12-20T05:50:00+00:00'):
            with self.assertRaises(c.Stop): c.admission(dict(self.cfg,now=now,reserve=600))
        with self.assertRaises(c.Stop): c.admission(dict(self.cfg,budget=c.kernel.MAX_TIMEOUT_S+1))

    def test_final_exit_lease_replacement_is_not_signalled(self):
        class Exited:
            returncode = 0
            def poll(self): return self.returncode
        def launch(*a, **kw):
            (self.root/'evidence'/'worker-result.json').write_text(json.dumps(dict(status='synthetic_verified_only')))
            (c.CONTROL/c.LEASE).rename(self.root/'preserved-lease')
            (c.CONTROL/c.LEASE).touch()
            return Exited()
        with patch.object(c.subprocess,'Popen',side_effect=launch), patch.object(c,'kill_group') as kill:
            self.assertEqual(c.supervise(self.cfg),'STOP')
        kill.assert_not_called()
        self.assertIn('lease replaced',json.loads((self.root/'evidence'/'TERMINAL.json').read_text())['error'])

    def test_timeout_expired_releases_lease_and_keeps_diagnostics(self):
        class Hung:
            pid = 99999999
            returncode = None
            def poll(self): return None
            def wait(self, timeout): raise subprocess.TimeoutExpired('synthetic',timeout)
        self.cfg['budget'] = 0.02
        with patch.object(c.subprocess,'Popen',return_value=Hung()), patch.object(c.os,'killpg') as kill:
            self.assertEqual(c.supervise(self.cfg),'STOP')
        self.assertEqual(kill.call_count,1)
        terminal = json.loads((self.root/'evidence'/'TERMINAL.json').read_text())
        self.assertIn('TimeoutExpired', terminal['error'])
        self.assertTrue(any('supervisor deadline' in cause for cause in terminal['causes']))
        with c.pp.Anchor(str(c.CONTROL)) as anchor,c.pp.lease(anchor,c.LEASE): pass
        self.assertTrue((self.root/'evidence'/'worker-stderr.txt').exists())

    def test_failed_worker_traceback_retained(self):
        (self.root/'source'/'._').write_text('payload')
        self.assertEqual(c.supervise(self.cfg),'STOP')
        self.assertIn('literal dotunderscore', (self.root/'evidence'/'worker-stderr.txt').read_text())

    def test_nonzero_exit_not_signalled(self):
        class Exited:
            returncode = 2
            def poll(self): return 2
        with patch.object(c.subprocess,'Popen',return_value=Exited()), patch.object(c,'kill_group') as kill:
            self.assertEqual(c.supervise(self.cfg),'STOP')
        kill.assert_not_called()

    def test_larger_reserve_final_clock(self):
        self.cfg['reserve'] = 600
        def wall(elapsed):
            if (self.root/'evidence'/'worker-result.json').exists():
                return c.utc(self.cfg).replace(hour=5,minute=50)
            return c.utc(self.cfg,elapsed)
        self.assertEqual(c.supervise(self.cfg,wall_now=wall),'STOP')
        self.assertIn('cutoff',json.loads((self.root/'evidence'/'TERMINAL.json').read_text())['error'])

    def test_window_callback_enforces_larger_reserve(self):
        self.cfg.update(budget=120,reserve=600)
        original_utc = c.utc
        def inspect(row,dest,archive,hooks,**kw):
            with patch.object(c,'utc',return_value=original_utc(self.cfg).replace(hour=5,minute=50)):
                with self.assertRaises(c.Stop): hooks['window']()
            raise c.Stop('synthetic inspection complete')
        with patch.object(c.kernel,'prepare_copy',side_effect=inspect), self.assertRaises(c.Stop): c.worker(self.cfg)

if __name__=='__main__': unittest.main(verbosity=2)
