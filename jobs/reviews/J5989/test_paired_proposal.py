import datetime as dt
import json
import os
from pathlib import Path
import struct
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import appledouble as ad
import paired_proposal as p

# Synthetic value only: no real provenance value is published.
def fixture():
    value = bytes(11)
    start = 152
    end = 3810
    hdr = struct.pack('>II16sH', ad.MAGIC, ad.VERSION, ad.FILLER, 2)
    hdr += struct.pack('>III', 9, 50, end-50) + struct.pack('>III', 2, end, 286)
    body = bytes(34) + ad.ATTR_HDR.pack(b'ATTR', 0, end, start, len(value), bytes(12), 0, 1)
    body += ad.ATTR_ENT.pack(start, len(value), 0, len(ad.PROVENANCE)) + ad.PROVENANCE
    body += bytes(start-50-len(body)) + value
    return hdr + body + bytes(end-50-len(body)) + ad.BLANK_RSRC

class Proposal(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='J5989-')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(os.path.realpath(self.tmp.name))
        self.dest = self.root/'dest'; self.dest.mkdir()
        (self.dest/'f').write_bytes(b'payload')
        (self.dest/'sub').mkdir()
        (self.dest/'sub'/'g').write_bytes(b'other')
        (self.dest/'link').symlink_to('external-target')
        self.expected = {'f':('file',p.digest(b'payload')), 'sub':('dir',''),
                         'sub/g':('file',p.digest(b'other')),
                         'link':('symlink',p.digest(b'external-target'))}
        (self.dest/p.SUMS).write_bytes(p.sums_bytes(self.expected))
        self.now = dt.datetime(2026,12,15,2,tzinfo=dt.timezone.utc)
    def deadline(self): return p.Deadline(lambda:self.now, row_budget=60)
    def verify(self, between=lambda:None):
        with p.Anchor(str(self.dest)) as a:
            return p.verify_proposal(a, self.expected, self.deadline(), between)
    def twin(self, rel='._f', data=None):
        (self.dest/rel).write_bytes(fixture() if data is None else data)
    def test_exact_payload_and_sums(self):
        self.assertEqual(self.verify()['metadata'], {})
    def test_files_directories_links_and_sums_pairs(self):
        for x in ('._f','._sub','._link','sub/._g','._SHA256SUMS.txt'): self.twin(x)
        r=self.verify()
        self.assertEqual(len(r['metadata']),5)
        self.assertEqual(r['metadata']['._sub']['partner'],'sub')
        self.assertFalse(r['cleanup_authorized'])
    def test_orphan_and_unknown_extra(self):
        for rel in ('._orphan','extra','._._f'):
            with self.subTest(rel=rel):
                self.twin(rel)
                with self.assertRaises(p.Stop): self.verify()
                (self.dest/rel).unlink()
    def test_sidecar_link_and_directory(self):
        (self.dest/'._f').symlink_to('f')
        with self.assertRaises(p.Stop): self.verify()
        (self.dest/'._f').unlink(); (self.dest/'._f').mkdir()
        with self.assertRaises(p.Stop): self.verify()
    def test_oversize_bounded_before_parse(self):
        self.twin(data=bytes(4097))
        with patch.object(ad,'parse',side_effect=AssertionError('must not parse')):
            with self.assertRaises(p.Stop): self.verify()
    def test_missing_and_wrong_sums(self):
        (self.dest/p.SUMS).unlink()
        with self.assertRaises(p.Stop): self.verify()
        (self.dest/p.SUMS).write_bytes(b'wrong')
        with self.assertRaises(p.Stop): self.verify()
    def test_changed_and_removed_sums_final(self):
        with self.assertRaises(p.Stop): self.verify(lambda:(self.dest/p.SUMS).unlink())
    def test_changed_sidecar_final(self):
        self.twin()
        changed=bytearray(fixture()); changed[152]=1
        with self.assertRaises(p.Stop): self.verify(lambda:self.twin(data=changed))
    def test_sidecar_added_or_deleted_final(self):
        with self.assertRaises(p.Stop): self.verify(lambda:self.twin())
        with self.assertRaises(p.Stop): self.verify(lambda:(self.dest/'._f').unlink())
    def test_same_bytes_replaced_final(self):
        def change():
            (self.dest/'f').unlink(); (self.dest/'f').write_bytes(b'payload')
        with self.assertRaises(p.Stop): self.verify(change)
    def test_payload_changed_and_target_changed(self):
        with self.assertRaises(p.Stop): self.verify(lambda:(self.dest/'f').write_bytes(b'bad'))
        (self.dest/'f').write_bytes(b'payload')
        def relink():
            (self.dest/'link').unlink(); (self.dest/'link').symlink_to('other')
        with self.assertRaises(p.Stop): self.verify(relink)
    def test_path_aliases(self):
        for rel in ('a/../f','./f','sub//g','/f','f/','sub/./g','a\\b'):
            with self.subTest(rel=rel), self.assertRaises(p.Stop): p.canonical(rel)
    def test_ambiguous_payload_namespace(self):
        self.twin()
        self.expected['._f']=('file',p.digest(fixture()))
        (self.dest/p.SUMS).write_bytes(p.sums_bytes(self.expected))
        with self.assertRaises(p.Stop): self.verify()
    def test_duplicate_alias_pairing(self):
        expected={'f':('file','hash'),p.SUMS:('file','sum')}
        have=dict(expected, **{'._f':('file',p.digest(fixture())), './._f':('file',p.digest(fixture()))})
        with self.assertRaises(p.Stop): p.split(have,{'._f':fixture(),'./._f':fixture()},expected)
    def test_hardlink_rejected(self):
        os.link(self.dest/'f',self.dest/'hard')
        with self.assertRaises(p.Stop): self.verify()
    def test_limits(self):
        self.twin()
        with patch.object(p,'MAX_ENTRIES',2), self.assertRaises(p.Stop): self.verify()
        with patch.object(p,'MAX_SIDECARS',0), self.assertRaises(p.Stop): self.verify()
        with patch.object(p,'MAX_METADATA_BYTES',0), self.assertRaises(p.Stop): self.verify()
    def test_ancestor_swapped_no_redirect(self):
        outside=self.root/'outside'; outside.mkdir()
        with p.Anchor(str(self.dest)) as a:
            self.dest.rename(self.root/'held'); self.dest.symlink_to(outside,target_is_directory=True)
            with self.assertRaises(p.Stop): a.create_exclusive('new',b'data')
            self.assertFalse((outside/'new').exists())
            with self.assertRaises(p.Stop): p.scan(a,self.deadline())
    def test_swap_between_recheck_and_create_is_anchored(self):
        outside=self.root/'outside'; outside.mkdir()
        with p.Anchor(str(self.dest)) as a:
            real=a.revalidate; calls=[]
            def swap():
                real(); calls.append(1)
                if len(calls)==1:
                    self.dest.rename(self.root/'held'); self.dest.symlink_to(outside,target_is_directory=True)
            with patch.object(a,'revalidate',side_effect=swap), self.assertRaises(p.Stop):
                a.create_exclusive('new',b'data')
            self.assertFalse((outside/'new').exists())
            self.assertEqual((self.root/'held'/'new').read_bytes(),b'data')
    def test_anchor_initial_link_rejected(self):
        alias=self.root/'alias'; alias.symlink_to(self.dest,target_is_directory=True)
        with self.assertRaises(OSError): p.Anchor(str(alias))
    def test_exclusive_write_and_lease(self):
        with p.Anchor(str(self.root)) as a:
            with p.lease(a):
                with self.assertRaises(BlockingIOError):
                    with p.lease(a): pass
            a.create_exclusive('new',b'one')
            with self.assertRaises(FileExistsError): a.create_exclusive('new',b'two')
    def test_durable_receipt_external(self):
        store=self.root/'receipts'; store.mkdir()
        r=self.verify()
        with p.Anchor(str(store)) as a: p.save_receipt(a,r,name='receipt.json',deadline=self.deadline(),source=str(self.root/'source'),destination=str(self.dest))
        self.assertEqual(json.loads((store/'receipt.json').read_text())['sums_sha256'],r['sums_sha256'])
        self.assertFalse((self.dest/'receipt.json').exists())
    def test_deadline_and_cutoff(self):
        d=self.deadline(); self.now=self.now.replace(hour=6)
        with self.assertRaises(p.Stop): d.check()
        with self.assertRaises(p.Stop): self.deadline()
        self.now=self.now.replace(hour=5,minute=56)
        with self.assertRaises(p.Stop): self.deadline()
    def test_clock_rollback_monotonic_guard(self):
        clock=[0]
        d=p.Deadline(lambda:self.now,monotonic=lambda:clock[0], row_budget=60)
        clock[0]=15000; self.now=self.now.replace(hour=1)
        with self.assertRaises(p.Stop):d.check()
    @unittest.skipUnless(os.uname().sysname == "Darwin", "macOS xattr observation")
    def test_complete_xattr_observation(self):
        subprocess.run(['xattr','-w','com.example.j5989','synthetic',str(self.dest/'f')],check=True)
        observed={}
        for name in ('.','f','sub','sub/g','link',p.SUMS):
            result=subprocess.run(['xattr','-s',str(self.dest/name)],capture_output=True,text=True,check=True)
            observed[name]=sorted(result.stdout.splitlines())
        self.assertIn('com.example.j5989', observed['f'])
        print('LOCAL_XATTR_NAMES='+json.dumps(observed,sort_keys=True))
        self.assertEqual(set(observed),{'.','f','sub','sub/g','link',p.SUMS})

class Parser(unittest.TestCase):
    def test_only_observed_shape(self):
        self.assertEqual(len(fixture()),4096)
        self.assertEqual(ad.parse(fixture())['value'],bytes(11))
    def test_adversarial(self):
        good=fixture()
        mutations=[(0,b'FAKE'),(4,bytes(4)),(24,b'\x00\x03'),(26,struct.pack('>I',2)),
                   (38,struct.pack('>I',9)),(42,struct.pack('>I',51)),(50,b'X'),
                   (88,b'X'),(120,b'\x00\x02'),(141,b'X'),(163,b'X'),(4095,b'X')]
        for offset,data in mutations:
            with self.subTest(offset=offset),self.assertRaises(ad.Reject):
                ad.parse(good[:offset]+data+good[offset+len(data):])
        for size in (0,4,163,214,509,707,2559,2885,4085,4095,4097):
            with self.subTest(size=size),self.assertRaises(ad.Reject):ad.parse((good+bytes(1))[:size])

if __name__=='__main__':unittest.main(verbosity=2)
