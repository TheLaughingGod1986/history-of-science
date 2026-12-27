"""J7201 defect regressions; synthetic local storage and injected faults only."""
import datetime as dt
import os
from pathlib import Path
import time
import unittest
from unittest.mock import patch
import controller as c
from test_controller import Base, NOW, empty_fetch, empty_view


class Corrections(Base):
    def test_large_literal_payload_is_not_metadata(self):
        payload = b'x'*8193
        (self.lab.source/'sub'/'._').write_bytes(payload)
        result = self.run_row()
        self.assertEqual((self.dest/'sub'/'._').read_bytes(), payload)
        self.assertIn('sub/._', result[-1]['data']['receipt']['payload'])

    def test_multi_row_siblings_are_committed_not_unowned(self):
        self.run_row()
        self.row['archive_destination_id'] = 'fixture-row-2'
        events = self.run_row()
        self.assertEqual(sum(e['kind']=='creation' for e in events), 4)
        self.assertEqual(sum(e['kind']=='row_verified' for e in events), 2)

    def test_unsafe_root_sibling_rejected_before_mkdir(self):
        (self.lab.archive/'unsafe').symlink_to(self.lab.source)
        with self.assertRaises(c.Stop): self.run_row()
        self.assertFalse(any(e['kind']=='creation' for e in self.events()))
        self.assertEqual(set(os.listdir(self.lab.archive)), {'unsafe'})

    def test_unowned_regular_root_entry_rejected_before_mkdir(self):
        (self.lab.archive/'unsafe').write_bytes(b'not a shared directory')
        with self.assertRaises(c.Stop): self.run_row()
        self.assertFalse(any(e['kind']=='creation' for e in self.events()))

    def test_shared_prior_date_and_backup_metadata_left_alone(self):
        for name in ('repo-backups','2026-12-26'):
            (self.lab.archive/name).mkdir()
            (self.lab.archive/('._'+name)).write_bytes(b'unowned metadata')
        self.run_row()
        self.assertEqual((self.lab.archive/'._repo-backups').read_bytes(), b'unowned metadata')

    def test_namespace_disappearance_is_stop(self):
        original = c.pp.Anchor
        def anchor(path):
            if path == str(self.lab.archive): raise FileNotFoundError('injected')
            return original(path)
        with patch.object(c.pp, 'Anchor', side_effect=anchor), self.assertRaises(c.Stop):
            self.run_row()

    def test_parent_identity_checked_again(self):
        self.run_row()
        parent = self.dest.parent
        parent.rename(parent.with_name('retained'))
        parent.mkdir()
        with self.assertRaises(c.Stop): self.run_row()
        self.assertFalse((parent/self.dest.name).exists())

    def test_receipt_non_dicts_raise_stop(self):
        for value in (None, 42, ['bad'], 'bad'):
            path = self.lab.receipts/'00000000.json'
            path.write_bytes(c.encoded(value))
            with self.subTest(value=value), self.assertRaises(c.Stop): c.Journal(self.lab)

    def test_receipt_cap_enforced_before_write(self):
        j = c.Journal(self.lab)
        with self.assertRaises(c.Stop): j.append('oversize', {'blob':'x'*4_000_000})
        self.assertEqual(os.listdir(self.lab.receipts), [])
        j.append('small', {})
        self.assertEqual(len(j.read()), 1)

    def test_io_error_writes_complete_sticky_emergency_stop(self):
        original = c.Journal.append
        def append(j, kind, data):
            if kind=='STOP': raise OSError('injected disk fault')
            return original(j, kind, data)
        with patch.object(c.Journal, 'append', append), self.assertRaises(c.Stop):
            self.run_row(copy_once=lambda *args: {'exit':23,'timed_out':False})
        marker, = self.lab.state.glob('STOP-*.json')
        data = c.json.loads(marker.read_bytes())
        self.assertEqual(set(data), {'attempt','row','reason','exitcode','cleanup'})
        self.assertFalse(data['cleanup'])
        before = len(self.events())
        with self.assertRaises(c.Stop): self.run_row()
        self.assertEqual(len(self.events()), before)

    def test_unreapable_worker_gets_durable_sticky_stop(self):
        drain = c.drain_worker
        def fault(p, pgid):
            drain(p, pgid)
            raise c.Stop('injected unreapable worker')
        with patch.object(c, 'drain_worker', side_effect=fault), self.assertRaises(c.Stop): self.run_row()
        self.assertEqual(self.events()[-1]['kind'], 'STOP')
        self.assertTrue(list(self.lab.state.glob('STOP-*.json')))
        self.assertFalse(any(e['kind']=='row_verified' for e in self.events()))

    def test_post_exit_deadline_never_promotes_candidate(self):
        state={'now':NOW}
        self.controller.now=lambda:state['now']
        self.coverage.now=self.controller.now
        drain=c.drain_worker
        def deadline(p,pgid):
            drain(p,pgid)
            state['now']=NOW.replace(hour=5,minute=55)
        with patch.object(c, 'drain_worker', side_effect=deadline), self.assertRaises(c.Stop): self.run_row()
        self.assertTrue(any(e['kind']=='row_candidate' for e in self.events()))
        self.assertFalse(any(e['kind']=='row_verified' for e in self.events()))
        self.assertEqual(self.events()[-1]['kind'],'STOP')

    def test_lease_replaced_prevents_parent_promotion(self):
        drain=c.drain_worker
        def replace(p,pgid):
            drain(p,pgid)
            lease=self.lab.state/c.LEASE_NAME
            lease.rename(self.lab.state/'retained-lock')
            lease.write_bytes(b'')
        with patch.object(c,'drain_worker',side_effect=replace),self.assertRaises(c.Stop): self.run_row()
        self.assertFalse(any(e['kind']=='row_verified' for e in self.events()))

    def test_budget_rejects_last_59_seconds_before_creation(self):
        for second in (1,30,59):
            self.controller.now=lambda:NOW.replace(hour=5,minute=54,second=second)
            with self.subTest(second=second), self.assertRaises(c.Stop): self.run_row(row_seconds=60)
            self.assertEqual(os.listdir(self.lab.archive), [])

    def test_timeout_above_60_is_not_truncated(self):
        real=c.sweep.prepare_copy
        def prepare(*a,**kw):
            assert kw['timeout']==120
            assert a[3]['monotonic'] is not None
            return real(*a,**kw)
        def copy(row,dest,timeout):
            assert 100 < timeout <= 120
            return c.sweep.rsync_once(row,dest,timeout)
        with patch.object(c.sweep,'prepare_copy',side_effect=prepare): self.run_row(row_seconds=120,copy_once=copy)

    def test_positive_subsecond_timeout_is_preserved(self):
        prepare = c.sweep.prepare_copy
        def limited(*a, **kw):
            guarded = kw['copy_once']
            kw['copy_once'] = lambda r,d,t: guarded(r,d,min(t,0.25))
            return prepare(*a,**kw)
        def copy(r,d,t):
            assert 0 < t <= 0.25
            return c.sweep.rsync_once(r,d,t)
        with patch.object(c.sweep,'prepare_copy',side_effect=limited): self.run_row(copy_once=copy)

    def test_admission_journal_io_failure_records_emergency_stop(self):
        original = c.Journal.append
        def append(j, kind, data):
            if kind in ('supervisor_attempt','STOP'): raise OSError('injected')
            return original(j,kind,data)
        with patch.object(c.Journal,'append',append),self.assertRaises(OSError): self.run_row()
        marker, = self.lab.state.glob('STOP-*.json')
        self.assertEqual(c.json.loads(marker.read_bytes())['reason'],'admission_journal_STOP')
        self.assertEqual(os.listdir(self.lab.archive),[])

    def test_failed_process_start_records_stop(self):
        ctx = c.mp.get_context('fork')
        with patch.object(ctx.Process,'start',side_effect=OSError('injected')),self.assertRaises(OSError):
            self.run_row()
        self.assertEqual(self.events()[-1]['kind'],'STOP')
        self.assertEqual(self.events()[-1]['data']['reason'],'worker_start_STOP')

    def test_expired_subsecond_guard_never_rounds_up(self):
        # Shared monotonic injection drives all budget users, including accepted prepare_copy.
        clock=[0.0]
        real=c.Budget
        class Injected(real):
            def __init__(self,*a,**kw): super().__init__(*a,**kw,mono=lambda:clock[0])
        prepare=c.sweep.prepare_copy
        def expire(*a,**kw):
            clock[0]=60.01
            return prepare(*a,**kw)
        with patch.object(c,'Budget',Injected),patch.object(c.sweep,'prepare_copy',side_effect=expire),self.assertRaises(c.Stop):
            self.run_row(copy_once=lambda *a:self.fail('expired copy started'))
        self.assertFalse(any(e['kind']=='copy_started' for e in self.events()))


class Drain(unittest.TestCase):
    def test_signal_before_join_no_post_reap_signal(self):
        calls=[]
        class Worker:
            pid=12345
            exitcode=None
            def join(self,timeout): calls.append('join'); self.exitcode=-9
        responses=iter([None, None, ProcessLookupError()])
        def killpg(pid,sig):
            calls.append(sig)
            value=next(responses)
            if isinstance(value,Exception): raise value
        with patch.object(c.os,'killpg',side_effect=killpg): c.drain_worker(Worker(),12345)
        self.assertEqual(calls,[c.signal.SIGKILL,'join',0,0])

    def test_group_that_does_not_drain_fails_closed(self):
        class Worker:
            pid=12345
            exitcode=-9
            def join(self,timeout): pass
        ticks=iter([0,3])
        with patch.object(c.os,'killpg'),self.assertRaises(c.Stop):
            c.drain_worker(Worker(),12345,mono=lambda:next(ticks))

    def test_unreaped_worker_is_a_lock_fault(self):
        class Worker:
            pid=12345
            exitcode=None
            def join(self,timeout): pass
        with patch.object(c.os,'killpg'),self.assertRaises(c.Stop): c.drain_worker(Worker(),12345)


class Freshness(unittest.TestCase):
    def budget(self): return c.Budget(lambda:NOW,60)
    def test_every_page_and_view_requires_fresh_utc_observation(self):
        bad=(None,'bad',NOW.replace(tzinfo=None).isoformat(),
             (NOW+dt.timedelta(seconds=1)).isoformat(),(NOW-dt.timedelta(seconds=11)).isoformat(),
             NOW.astimezone(dt.timezone(dt.timedelta(hours=1))).isoformat())
        for stamp in bad:
            for mode in ('page','view'):
                def fetch(*a):
                    v=empty_fetch(*a)
                    if mode=='page': v['observed_at']=stamp
                    return v
                def view(name):
                    v=empty_view(name)
                    if mode=='view': v['observed_at']=stamp
                    return v
                with self.subTest(stamp=stamp,mode=mode),self.assertRaises(c.Stop):
                    c.Coverage(fetch,view,lambda:NOW).clear('/synthetic/root',self.budget())
        for mode in ('page','view'):
            def fetch(*a):
                v=empty_fetch(*a)
                if mode=='page': del v['observed_at']
                return v
            def view(name):
                v=empty_view(name)
                if mode=='view': del v['observed_at']
                return v
            with self.subTest(missing=mode),self.assertRaises(c.Stop):
                c.Coverage(fetch,view,lambda:NOW).clear('/synthetic/root',self.budget())

    def test_parent_targeted_archiver_blocks_both_adapters(self):
        for mode in ('page','view'):
            def fetch(*a):
                v=empty_fetch(*a)
                if mode=='page': v.update(items=[dict(id='archiver',active=True,references=['/synthetic'])],total=1)
                return v
            def view(name):
                v=empty_view(name)
                if mode=='view': v['references']=['/synthetic']
                return v
            with self.subTest(mode=mode),self.assertRaises(c.Stop):
                c.Coverage(fetch,view,lambda:NOW).clear('/synthetic/root',self.budget())
        for raw in ('tar -cf output /synthetic', '../synthetic', '//synthetic', '/synthetic/../root'):
            with self.subTest(raw=raw),self.assertRaises(c.Stop): c.references_path('/synthetic/root',raw)
        self.assertFalse(c.references_path('/synthetic/root','/synthetic/root-other'))
        self.assertTrue(c.references_path('/synthetic/root','/synthetic/root/x'))


if __name__=='__main__': unittest.main(verbosity=2)
