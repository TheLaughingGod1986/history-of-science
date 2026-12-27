"""Synthetic local fixtures only; no mounted archive, API, shell usage probe or cleanup runner."""
import datetime as dt
import math
import os
from pathlib import Path
import shutil
import signal
import sys
import time
import unittest
from unittest.mock import patch

import controller as c
import sweep_unified as sweep
import paired_proposal as pp
from test_paired_proposal import fixture

NOW = dt.datetime(2026, 12, 27, 2, tzinfo=c.UTC)


def empty_fetch(repo, kind, token):
    return dict(items=[], next=None, total=0, snapshot='fixture-1', complete=True, observed_at=NOW.isoformat())


def empty_view(name):
    return dict(complete=True, fields=sorted(c.Coverage.FIELDS[name]), references=[], observed_at=NOW.isoformat())


class Base(unittest.TestCase):
    def setUp(self):
        self.lab = c.Lab()
        # Only synthetic fixture cleanup is permitted, explicitly owned by the test harness.
        self.addCleanup(shutil.rmtree, self.lab.root)
        (self.lab.source/'file').write_bytes(b'fixture payload')
        (self.lab.source/'sub').mkdir()
        (self.lab.source/'sub'/'data').write_bytes(b'fixture nested payload')
        self.row = dict(root=str(self.lab.source), files=[str(self.lab.source/'file')],
                        date='2026-12-27', namespace='fixture-sweep', archive_destination_id='fixture-row')
        self.clock = lambda: NOW
        self.mount = lambda: dict(mounted=True, identity=c.directory_identity(self.lab.archive))
        self.coverage = c.Coverage(empty_fetch, empty_view, self.clock)
        self.controller = c.Controller(self.lab, self.coverage, self.mount, lambda r: True, self.clock)

    @property
    def dest(self):
        return self.lab.archive/self.row['date']/self.row['namespace']/self.row['archive_destination_id']

    def run_row(self, **kwargs):
        return c.supervise(self.controller, self.row, **kwargs)

    def events(self): return c.Journal(self.lab).read()


class Happy(Base):
    def test_real_rsync_two_inventories_and_external_receipts(self):
        events = self.run_row()
        self.assertEqual(events[-1]['kind'], 'row_verified')
        self.assertEqual((self.dest/'file').read_bytes(), b'fixture payload')
        self.assertEqual((self.lab.source/'file').read_bytes(), b'fixture payload')
        self.assertEqual((self.dest/pp.SUMS).read_bytes(), pp.sums_bytes(sweep.payload(self.row)))
        self.assertFalse((self.lab.source/'MOVED_TO_NAS.txt').exists())
        kinds = [e['kind'] for e in events]
        self.assertEqual(kinds.count('creation'), 3)
        self.assertGreaterEqual(kinds.count('namespace'), 9)
        self.assertGreaterEqual(kinds.count('guard'), 3)
        receipt = events[-1]['data']['receipt']
        self.assertFalse(receipt['cleanup_authorized'])
        self.assertFalse(receipt['production_authorized'])
        self.assertEqual(set(self.dest.iterdir()), {self.dest/'file', self.dest/'sub', self.dest/pp.SUMS})
        lease = self.lab.state/c.LEASE_NAME
        ino = lease.stat().st_ino
        with c.studio_lease(self.lab): pass
        self.assertEqual(ino, lease.stat().st_ino)

    def test_literal_sub_dotunderscore_is_payload(self):
        (self.lab.source/'sub'/'._').write_bytes(b'literal file')
        rec = self.run_row()[-1]['data']['receipt']
        self.assertIn('sub/._', rec['payload'])
        self.assertNotIn('sub/._', rec['metadata'])
        self.assertEqual((self.dest/'sub'/'._').read_bytes(), b'literal file')

    def test_actual_ambiguous_pair_still_rejected(self):
        (self.lab.source/'._file').write_bytes(b'x')
        with self.assertRaises(c.Stop): self.run_row()
        self.assertFalse(self.dest.exists())

    def test_file_only_does_not_copy_siblings(self):
        self.row.update(file_only=True, move_only=[str(self.lab.source/'file')],
                        sha256={'file': pp.digest(b'fixture payload')})
        rec = self.run_row()[-1]['data']['receipt']
        self.assertEqual(set(rec['payload']), {'file'})
        self.assertFalse((self.dest/'sub').exists())


class Ownership(Base):
    def test_existing_namespace_not_adopted(self):
        date = self.lab.archive/self.row['date']; date.mkdir()
        (date/'keep').write_bytes(b'unowned')
        with self.assertRaises(c.Stop): self.run_row()
        self.assertEqual((date/'keep').read_bytes(), b'unowned')
        self.assertFalse(any(e['kind']=='creation' for e in self.events()))

    def test_shared_unowned_directories_preserved(self):
        unowned = self.lab.archive/'repo-backups'; unowned.mkdir()
        (unowned/'keep').write_bytes(b'leave me')
        self.run_row()
        self.assertEqual((unowned/'keep').read_bytes(), b'leave me')
        self.assertTrue(any(e['kind']=='namespace' and e['data']['unowned_count'] for e in self.events()))

    def test_valid_parent_twins_each_edge_are_verified_and_retained(self):
        real = os.mkdir
        def mkdir(path, mode=0o777, *, dir_fd=None):
            real(path, mode, dir_fd=dir_fd)
            if dir_fd is not None:
                fd = os.open('._'+path, os.O_CREAT|os.O_EXCL|os.O_WRONLY, 0o600, dir_fd=dir_fd)
                with os.fdopen(fd, 'wb') as f: f.write(fixture())
        with patch.object(c.os, 'mkdir', side_effect=mkdir):
            events = self.run_row()
        namespaces = [e['data'] for e in events if e['kind']=='namespace']
        self.assertTrue(all(len(n['twins'])==1 for n in namespaces))
        self.assertTrue((self.dest.parent/('._'+self.dest.name)).exists())

    def test_malformed_parent_twin_stops(self):
        real = os.mkdir
        def mkdir(path, mode=0o777, *, dir_fd=None):
            real(path, mode, dir_fd=dir_fd)
            if dir_fd is not None:
                fd = os.open('._'+path, os.O_CREAT|os.O_EXCL|os.O_WRONLY, 0o600, dir_fd=dir_fd)
                with os.fdopen(fd, 'wb') as f: f.write(bytes(4096))
        with patch.object(c.os, 'mkdir', side_effect=mkdir), self.assertRaises(c.Stop): self.run_row()
        self.assertTrue((self.lab.archive/('._'+self.row['date'])).exists())
        self.assertFalse(self.dest.exists())

    def test_interrupted_creation_receipt_never_grants_ownership(self):
        j = c.Journal(self.lab)
        j.append('creation_intent', dict(attempt='old', edge='unknown'))
        date = self.lab.archive/self.row['date']; date.mkdir()
        with self.assertRaises(c.Stop): self.run_row()
        self.assertTrue(date.is_dir())
        self.assertFalse(any(e['kind']=='creation' for e in self.events()))

    def test_committed_creation_ownership_recovered_on_retry(self):
        self.run_row()
        before = (self.dest/'file').read_bytes()
        self.run_row()
        self.assertEqual((self.dest/'file').read_bytes(), before)
        self.assertEqual(sum(e['kind']=='row_verified' for e in self.events()), 2)
        self.assertEqual(sum(e['kind']=='ownership_recovered' for e in self.events()), 3)
        self.assertEqual(sum(e['kind']=='creation' for e in self.events()), 3)

    def test_matching_partial_resumes_only_with_committed_ownership(self):
        def partial(row,dest,budget):
            Path(dest,'file').write_bytes(b'fixture payload')
            return dict(exit=23,timed_out=False,stderr='redacted')
        with self.assertRaises(c.Stop): self.run_row(copy_once=partial)
        self.run_row()
        self.assertEqual((self.dest/'sub'/'data').read_bytes(),b'fixture nested payload')
        self.assertEqual(sum(e['kind']=='ownership_recovered' for e in self.events()),3)

    def test_replaced_owned_namespace_cannot_resume(self):
        self.run_row()
        self.dest.rename(self.dest.parent/'retained-original')
        self.dest.mkdir()
        with self.assertRaises(c.Stop): self.run_row()
        self.assertTrue((self.dest.parent/'retained-original'/'file').exists())


class Guards(Base):
    def test_mount_change_before_copy(self):
        calls = [0]
        def mount():
            calls[0]+=1
            return dict(mounted=True, identity=[1 if calls[0]<3 else 2])
        self.controller.mount = mount
        with self.assertRaises(c.Stop): self.run_row(copy_once=lambda *a: self.fail('copy ran'))
        self.assertFalse(any(e['kind']=='row_verified' for e in self.events()))

    def test_mount_change_after_copy(self):
        state = {'id':1}
        self.controller.mount = lambda: dict(mounted=True, identity=[state['id']])
        def copy(*args):
            result = sweep.rsync_once(*args); state['id']=2; return result
        with self.assertRaises(c.Stop): self.run_row(copy_once=copy)
        self.assertTrue((self.dest/'file').exists())
        self.assertFalse((self.dest/pp.SUMS).exists())

    def test_inventory_disagreement_before_creation(self):
        with patch.object(c, 'independent_inventory', return_value=({}, {})), self.assertRaises(c.Stop):
            self.run_row()
        self.assertFalse(self.dest.exists())

    def test_source_mutation_during_copy(self):
        def copy(*args):
            result = sweep.rsync_once(*args)
            (self.lab.source/'file').write_bytes(b'changed')
            return result
        with self.assertRaises(c.Stop): self.run_row(copy_once=copy)
        self.assertFalse((self.dest/pp.SUMS).exists())

    def test_preservation_strict_true(self):
        self.controller.preservation = lambda row: 1
        with self.assertRaises(c.Stop): self.run_row()
        self.assertFalse(self.dest.exists())

    def test_lease_contention(self):
        with c.studio_lease(self.lab), self.assertRaises(c.Stop): self.run_row()
        self.assertFalse(self.dest.exists())

    def test_stop_propagates_nonzero_copy_and_keeps_partial(self):
        def copy(row, dest, budget):
            Path(dest, 'partial').write_bytes(b'partial')
            return dict(exit=23, timed_out=False, stderr='redacted')
        with self.assertRaises(c.Stop): self.run_row(copy_once=copy)
        self.assertEqual((self.dest/'partial').read_bytes(), b'partial')
        self.assertEqual(self.events()[-1]['kind'], 'STOP')
        self.assertFalse((self.dest/pp.SUMS).exists())


class Receipts(Base):
    def test_partial_receipt_stops_recovery(self):
        (self.lab.receipts/'00000000.json').write_bytes(b'{')
        with self.assertRaises(c.Stop): self.run_row()
        self.assertEqual((self.lab.receipts/'00000000.json').read_bytes(), b'{')
        self.assertFalse(self.dest.exists())

    def test_receipt_replaced_with_symlink_stops(self):
        (self.lab.receipts/'00000000.json').symlink_to(self.lab.source/'file')
        with self.assertRaises(c.Stop): self.run_row()
        self.assertEqual((self.lab.source/'file').read_bytes(), b'fixture payload')

    def test_chain_tamper_detected(self):
        j=c.Journal(self.lab); j.append('attempt', {}); j.append('STOP', {})
        p=self.lab.receipts/'00000000.json'
        event=c.json.loads(p.read_bytes()); event['kind']='tampered'; p.write_bytes(c.encoded(event))
        with self.assertRaises(c.Stop): j.read()

    def test_interrupted_write_records_emergency_stop_outside_payload(self):
        append=c.Journal.append
        def fail(j, kind, data):
            if kind=='creation':
                n=len(j.read())
                (j.lab.receipts/f'{n:08d}.json').write_bytes(b'{')
                raise c.Stop('receipt interrupted')
            return append(j, kind, data)
        with patch.object(c.Journal, 'append', fail), self.assertRaises(c.Stop): self.run_row()
        self.assertTrue(list(self.lab.state.glob('STOP-*.json')))
        self.assertTrue((self.lab.archive/self.row['date']).is_dir())
        self.assertFalse(self.dest.exists())


class Supervisor(Base):
    def assert_bounded(self, fn, **kw):
        start=time.monotonic()
        original = c.Budget
        class ShortBudget(original):
            def __init__(self, *a, **k):
                super().__init__(*a, **k)
                self.stop = self.mono()+0.25
        with patch.object(c, 'Budget', ShortBudget), self.assertRaises(c.Stop):
            self.run_row(copy_once=fn, **kw)
        self.assertLess(time.monotonic()-start, 5)
        self.assertEqual(self.events()[-1]['kind'], 'STOP')
        self.assertFalse(any(e['kind']=='row_verified' for e in self.events()))
        with c.studio_lease(self.lab): pass

    def test_hung_copy_process_group_killed(self):
        def hang(row,dest,budget):
            pid=os.fork()
            if pid==0:
                # A live descendant would write this after the supervisor has stopped.
                time.sleep(0.7)
                Path(dest,'escaped').write_bytes(b'bad')
                os._exit(0)
            Path(dest,'worker-entered').write_bytes(b'yes')
            time.sleep(60)
        self.assert_bounded(hang)
        self.assertTrue((self.dest/'worker-entered').exists())
        time.sleep(0.8)
        self.assertFalse((self.dest/'escaped').exists())

    def test_hung_verification_killed_after_copy(self):
        def hang(*args): time.sleep(60)
        with patch.object(sweep, 'verify', side_effect=hang):
            self.assert_bounded(sweep.rsync_once)
        self.assertTrue((self.dest/'file').exists())
        self.assertTrue((self.dest/pp.SUMS).exists())

    def test_wall_stop_0555_even_with_unused_row_budget(self):
        state={'clock': NOW}
        self.controller.now=lambda:state['clock']
        self.controller.coverage.now=self.controller.now
        def copy(*args):
            state['clock']=NOW.replace(hour=5,minute=55)
            return sweep.rsync_once(*args)
        with self.assertRaises(c.Stop): self.run_row(copy_once=copy)
        self.assertFalse(any(e['kind']=='row_verified' for e in self.events()))

    def test_parent_wall_deadline_kills_hung_worker(self):
        shared=c.mp.get_context('fork').Value('i',0)
        self.controller.now=lambda:NOW.replace(hour=5,minute=55) if shared.value else NOW
        def hang(*args):
            shared.value=1
            time.sleep(60)
        start=time.monotonic()
        with self.assertRaises(c.Stop): self.run_row(copy_once=hang)
        self.assertLess(time.monotonic()-start,3)
        self.assertEqual(self.events()[-1]['data']['reason'],'supervisor_STOP')

    def test_backwards_wall_clock_still_has_monotonic_row_limit(self):
        shared=c.mp.get_context('fork').Value('i',0)
        self.controller.now=lambda:NOW.replace(hour=1) if shared.value else NOW
        def hang(*args):
            shared.value=1
            time.sleep(60)
        self.assert_bounded(hang)

    def test_budget_reserve_date_and_nonfinite(self):
        for bad in (0,-1,True,float('inf'),float('nan')):
            with self.subTest(bad=bad), self.assertRaises(c.Stop): c.Budget(lambda:NOW,bad)
        with self.assertRaises(c.Stop): c.Budget(lambda:NOW.replace(hour=5,minute=54),61)
        state={'clock':NOW}
        budget=c.Budget(lambda:state['clock'],60)
        state['clock']=NOW+dt.timedelta(days=1)
        with self.assertRaises(c.Stop): budget.check()


class References(unittest.TestCase):
    def budget(self): return c.Budget(lambda:NOW,60)

    def test_all_repos_and_views_collected(self):
        seen=[]
        def fetch(repo,kind,token): seen.append((repo,kind)); return empty_fetch(repo,kind,token)
        views=[]
        def view(name): views.append(name); return empty_view(name)
        c.Coverage(fetch,view,lambda:NOW).clear('/synthetic/root',self.budget())
        self.assertEqual(set(seen), {(r,k) for r in c.REPOS for k in ('queue','pull_requests')})
        self.assertEqual(set(views),set(c.USAGE))

    def test_later_page_active_reference_blocks(self):
        def fetch(repo,kind,token):
            if repo!='hos' or kind!='pull_requests': return empty_fetch(repo,kind,token)
            item=dict(id='one' if token is None else 'two',active=True,
                      references=[] if token is None else ['/synthetic/root/work'])
            return dict(items=[item],next='page-2' if token is None else None,total=2,snapshot='x',complete=True, observed_at=NOW.isoformat())
        with self.assertRaises(c.Stop): c.Coverage(fetch,empty_view,lambda:NOW).clear('/synthetic/root',self.budget())

    def test_each_process_view_can_block(self):
        for target in c.USAGE:
            def view(name):
                v=empty_view(name)
                if name==target: v['references']=['/synthetic/root/x']
                return v
            with self.subTest(view=target), self.assertRaises(c.Stop):
                c.Coverage(empty_fetch,view,lambda:NOW).clear('/synthetic/root',self.budget())

    def test_coverage_missing_fields_or_permission_error_blocks(self):
        for target in c.USAGE:
            def view(name):
                v=empty_view(name)
                if name==target: v['fields']=[]
                return v
            with self.subTest(view=target),self.assertRaises(c.Stop):
                c.Coverage(empty_fetch,view,lambda:NOW).clear('/synthetic/root',self.budget())
        def denied(name): raise PermissionError('fixture')
        with self.assertRaises(PermissionError): c.Coverage(empty_fetch,denied,lambda:NOW).clear('/synthetic/root',self.budget())

    def test_truncation_snapshot_cycles_and_incomplete_fail(self):
        cases=[dict(items=[],next=None,total=1,snapshot='x',complete=True, observed_at=NOW.isoformat()),
               dict(items=[],next=None,total=0,snapshot='x',complete=False, observed_at=NOW.isoformat()),
               dict(items=[],next='loop',total=0,snapshot='x',complete=True, observed_at=NOW.isoformat())]
        for page in cases:
            with self.subTest(page=page),self.assertRaises(c.Stop):
                c.pages(lambda *args:page,'hos','queue',self.budget())
        n=[0]
        def changed(*args):
            n[0]+=1
            return dict(items=[],next='two' if n[0]==1 else None,total=0,snapshot=str(n[0]),complete=True, observed_at=NOW.isoformat())
        with self.assertRaises(c.Stop): c.pages(changed,'hos','queue',self.budget())

    def test_stale_coverage_fails(self):
        values=iter([NOW,NOW+dt.timedelta(seconds=11)])
        with self.assertRaises(c.Stop):
            c.Coverage(empty_fetch,empty_view,lambda:next(values)).clear('/synthetic/root',self.budget())


class Confinement(Base):
    def test_arbitrary_live_root_rejected_before_probe(self):
        self.row['root']='/Volumes/forbidden-fixture-name'
        self.controller.mount=lambda:self.fail('mount probe ran')
        with self.assertRaises(c.Stop): self.run_row()
        self.assertFalse(self.dest.exists())

    def test_escape_namespace_rejected(self):
        for component in ('../escape','._hidden','a/b'):
            self.row['namespace']=component
            with self.subTest(component=component),self.assertRaises(c.Stop): self.run_row()

    def test_symlink_fixture_ancestor_rejected(self):
        (self.lab.archive/self.row['date']).symlink_to(self.lab.source,target_is_directory=True)
        with self.assertRaises(c.Stop): self.run_row()
        self.assertFalse((self.lab.source/self.row['namespace']).exists())


if __name__=='__main__': unittest.main(verbosity=2)
