"""Synthetic regression tests for independent findings; never access the NAS."""
import datetime as dt
import os
from pathlib import Path
import struct
import unittest
from unittest.mock import patch
import paired_proposal as p
import sweep_unified as s
import appledouble as ad
import test_paired_proposal as original
fixture = original.fixture

class Fixes(original.Proposal):
    def test_double_close_does_not_close_reused_fd(self):
        a=p.Anchor(str(self.dest)); a.close()
        fd=os.open(self.dest/'f',os.O_RDONLY)
        try:
            a.close(); self.assertEqual(os.read(fd,7),b'payload')
        finally: os.close(fd)
    def test_double_slash_anchor(self):
        with self.assertRaises(p.Stop): p.Anchor('/'+str(self.dest))
    def test_lease_swap_after_open(self):
        with p.Anchor(str(self.root)) as a:
            real=p.fcntl.flock
            def swap(fd, flags):
                (self.root/'proposal.lock').rename(self.root/'old.lock')
                (self.root/'proposal.lock').write_bytes(b'')
                return real(fd,flags)
            with patch.object(p.fcntl,'flock',side_effect=swap), self.assertRaises(p.Stop):
                with p.lease(a): self.fail('detached lease accepted')
    def test_budget_and_reserve_validation(self):
        for reserve in (0,False,-3600,float('-inf'),float('nan')):
            with self.subTest(reserve=reserve), self.assertRaises(p.Stop):
                p.Deadline(lambda:self.now,reserve=reserve,row_budget=60)
        for budget in (False,0,-1,float('inf'),float('nan')):
            with self.assertRaises(p.Stop): p.Deadline(lambda:self.now,row_budget=budget)
        self.now=self.now.replace(hour=5,minute=54,second=59)
        with self.assertRaises(p.Stop): p.Deadline(lambda:self.now,row_budget=60)
    def test_wall_forward_and_previous_day(self):
        d=self.deadline(); self.now=self.now.replace(hour=5,minute=56)
        with self.assertRaises(p.Stop): d.check()
        self.now=self.now.replace(hour=2,minute=0); d=self.deadline()
        self.now-=dt.timedelta(days=1); self.now=self.now.replace(hour=15)
        with self.assertRaises(p.Stop): d.check()
    def test_payload_owned_twin_not_metadata(self):
        for name,data in [('._large',bytes(5000)),('._small',b'x')]:
            (self.dest/name).write_bytes(data); self.expected[name]=('file',p.digest(data))
        (self.dest/p.SUMS).write_bytes(p.sums_bytes(self.expected))
        with patch.object(p,'MAX_SIDECARS',0): self.assertEqual(self.verify()['metadata'],{})
    def test_hardlinked_symlink(self):
        os.link(self.dest/'link',self.dest/'link2',follow_symlinks=False)
        with self.assertRaises(p.Stop): self.verify()
    def test_nul_and_surrogate(self):
        for path in ('a\x00b','bad\udcff'):
            with self.assertRaises(p.Stop): p.canonical(path)
    def test_split_checks_deadline(self):
        d=self.deadline(); self.now=self.now.replace(hour=6)
        with self.assertRaises(p.Stop): p.split({}, {}, self.expected,d)
    def test_receipt_overlap(self):
        with p.Anchor(str(self.dest)) as a, self.assertRaises(p.Stop):
            p.save_receipt(a,{},name='r.json',deadline=self.deadline(),source=str(self.root/'src'),destination=str(self.dest))
    def test_copy_and_required_sums(self):
        source=self.root/'source'; source.mkdir(); (source/'f').write_bytes(b'payload')
        archive=self.root/'archive'; archive.mkdir(); dest=archive/'row'
        row=dict(root=str(source),files=[str(source/'f')],archive_destination_id='row')
        probes=dict(now=lambda:self.now,window=lambda:True,mounted=lambda:True,usage=lambda *a:[],preservation=lambda *a:[])
        rec=s.prepare_copy(row,str(dest),str(archive),probes,timeout=60,latest_start_s=600,row_budget=120)
        self.assertFalse(rec['production_authorized']); self.assertTrue((dest/p.SUMS).is_file())
        (dest/p.SUMS).unlink()
        with self.assertRaises(p.Stop): s.verify(row,str(dest),str(archive),rec['payload'],self.deadline())
    def test_ancestor_equal_outside_and_archive_file(self):
        row=dict(root=str(self.dest))
        for dest in (str(self.root), '/', str(self.root.parent/'outside')):
            with self.assertRaises(s.Stop): s.check_ancestors(row,dest,str(self.root))
        f=self.root/'file'; f.write_bytes(b'x')
        with self.assertRaises(s.Stop):s.check_ancestors(row,str(f/'row'),str(f))
    def test_bounded_parent_twins(self):
        parent=self.root/'namespace'; parent.mkdir(); (parent/'row').mkdir()
        (parent/'._row').write_bytes(fixture())
        r=s.parent_twins(str(parent),{'row'},self.deadline()); self.assertEqual(r['._row']['partner'],'row')
        (parent/'unknown').write_bytes(b'')
        with self.assertRaises(s.Stop):s.parent_twins(str(parent),{'row'},self.deadline())
    def test_parent_twin_symlink_rejected(self):
        parent=self.root/'namespace'; parent.mkdir(); (parent/'row').mkdir()
        (parent/'._row').symlink_to('row')
        with self.assertRaises(OSError):s.parent_twins(str(parent),{'row'},self.deadline())

    def test_parent_twin_changed_between_passes(self):
        parent=self.root/'ns'; parent.mkdir(); (parent/'row').mkdir()
        (parent/'._row').write_bytes(fixture())
        def change():
            data=bytearray(fixture()); data[152]=1
            (parent/'._row').write_bytes(data)
        with self.assertRaises(s.Stop): s.parent_twins(str(parent),{'row'},self.deadline(),change)
    def test_destination_binding_and_single_attempt_stop(self):
        source=self.root/'source'; source.mkdir(); (source/'f').write_bytes(b'payload')
        archive=self.root/'archive'; archive.mkdir(); dest=archive/'row'
        row=dict(root=str(source),files=[str(source/'f')],archive_destination_id='other')
        probes=dict(now=lambda:self.now,window=lambda:True,mounted=lambda:True,usage=lambda *a:[],preservation=lambda *a:[])
        with self.assertRaises(s.Stop):
            s.prepare_copy(row,str(dest),str(archive),probes,timeout=60,latest_start_s=600,row_budget=120)
        self.assertFalse(dest.exists())
        row['archive_destination_id']='row'; calls=[]
        def fail(*a):
            calls.append(1); (dest/'truncated').write_bytes(b'x')
            return dict(exit=1,timed_out=False,stderr='redacted')
        with self.assertRaises(s.Stop):
            s.prepare_copy(row,str(dest),str(archive),probes,timeout=60,latest_start_s=600,row_budget=120,copy_once=fail)
        self.assertEqual(len(calls),1); self.assertEqual((dest/'truncated').read_bytes(),b'x')
        with self.assertRaises((s.Stop,p.Stop)):
            s.prepare_copy(row,str(dest),str(archive),probes,timeout=60,latest_start_s=600,row_budget=120)
    def test_sanitized_diagnostics(self):
        self.assertEqual(s.sanitize(b'private arbitrary stderr'), 'stderr present (redacted)')

class ParserFixes(unittest.TestCase):
    def test_all_fields_and_truncations(self):
        good=fixture()
        for start,end in ((8,24),(30,34),(34,38),(42,46),(46,50),(50,84),(84,88),(88,92),(92,96),(96,100),(100,104),(104,116),(116,118),(118,120),(120,124),(124,128),(128,130),(130,131),(131,152),(163,3810),(3810,4096)):
            for offset in range(start,end):
                bad=bytearray(good); bad[offset]^=1
                with self.subTest(offset=offset),self.assertRaises(ad.Reject):ad.parse(bad)
        for size in range(4096):
            with self.assertRaises(ad.Reject): ad.parse(good[:size])

if __name__=='__main__':unittest.main(verbosity=2)
