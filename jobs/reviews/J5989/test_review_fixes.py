"""J5998 A-D and H2-H3 regression fixtures; synthetic local data only."""
import os
from pathlib import Path
import shutil
import unittest
from unittest.mock import patch
import test_copy_regressions as base
from test_paired_proposal import fixture
import paired_proposal as pp
import sweep_unified as s

class CopyFixes(base.Base):
    def test_false_is_not_exit_zero(self):
        self.assert_stop('copy failed', copy_once=lambda *a: dict(exit=False, timed_out=False))

    def test_invalid_inventory_stops_before_write(self):
        valid = s.payload(self.row)
        cases = [dict(valid, **{'._file': ('file', pp.digest(b'x'))}),
                 dict(valid, **{'._'+pp.SUMS: ('file', pp.digest(b'x'))}),
                 {'/'.join(['d']*65): ('dir', '')},
                 {'a//b': ('file', pp.digest(b'x'))}]
        for inventory in cases:
            with self.subTest(paths=list(inventory)), patch.object(s.pf, 'source_payload', return_value=(inventory, [])):
                self.assert_stop(copy_once=lambda *a: self.fail('copy ran'))
                self.assertFalse(self.dest.exists())

    def test_inventory_count_bound_before_write(self):
        with patch.object(pp, 'MAX_ENTRIES', 2):
            self.assert_stop('entry bound', copy_once=lambda *a: self.fail('copy ran'))
        self.assertFalse(self.dest.exists())

    def test_double_slash_source_or_destination_rejected(self):
        original = self.row['root']
        for source, dest in [('//' + original.lstrip('/'), str(self.dest)),
                             (original, '//' + str(self.dest).lstrip('/'))]:
            self.row['root'] = source
            with self.assertRaises(s.Stop):
                s.prepare_copy(self.row, dest, str(self.archive), self.probes,
                               row_budget=60, timeout=60, latest_start_s=600,
                               copy_once=lambda *a: self.fail('copy ran'))
            self.assertFalse(self.dest.exists())

    def test_check_ancestors_rejects_aliases(self):
        for dest in (str(self.archive)+'/', str(self.archive/'sub'/'..'),
                     '//'+str(self.dest).lstrip('/')):
            with self.subTest(dest=dest), self.assertRaises(s.Stop):
                s.check_ancestors(self.row, dest, str(self.archive))

    def test_double_slash_source_overlap(self):
        self.dest.parent.mkdir()
        self.row['root'] = '//'+str(self.dest.parent).lstrip('/')
        with self.assertRaises(s.Stop): s.checked_paths(self.row, str(self.dest), str(self.archive))

    def test_monotonic_probe_is_used(self):
        values = iter([0, 20000])
        self.probes['monotonic'] = lambda: next(values)
        self.assert_stop('deadline STOP', copy_once=lambda *a: self.fail('copy ran'))
        self.assertFalse(self.dest.exists())

    def test_file_only_ignores_siblings(self):
        self.row.update(file_only=True, move_only=[str(self.root/'file')], sha256={'file': pp.digest(b'payload')})
        rec = self.run_copy()
        self.assertEqual(set(rec['payload']), {'file'})
        self.assertEqual(set(p.name for p in self.dest.iterdir()), {'file', pp.SUMS})

    def test_receipt_double_slash_boundary(self):
        self.dest.mkdir(parents=True)
        store = self.dest/'receipts'; store.mkdir()
        with pp.Anchor(str(store)) as anchor, self.assertRaises(pp.Stop):
            pp.save_receipt(anchor, {}, name='leak.json', deadline=pp.Deadline(lambda:self.now,row_budget=60),
                            source=str(self.root), destination='//'+str(self.dest).lstrip('/'))
        self.assertFalse((store/'leak.json').exists())

class ParentFixes(unittest.TestCase):
    def setUp(self):
        import tempfile
        self.tmp = tempfile.TemporaryDirectory(prefix='J5989-review-fixes-')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(os.path.realpath(self.tmp.name))
        self.parent = self.root/'ns'; self.parent.mkdir(); (self.parent/'row').mkdir()
        self.now = base.T(2)
    def deadline(self): return pp.Deadline(lambda:self.now, row_budget=60)
    def verify(self, between=lambda:None):
        return s.parent_twins(str(self.parent), {'row'}, self.deadline(), between)
    def test_twinless_child_swap(self):
        def swap():
            (self.parent/'row').rename(self.root/'oldrow'); (self.parent/'row').mkdir()
        with self.assertRaises(pp.Stop): self.verify(swap)
    def test_twinless_parent_swap(self):
        def swap():
            self.parent.rename(self.root/'oldns'); self.parent.mkdir(); (self.parent/'row').mkdir()
        with self.assertRaises(pp.Stop): self.verify(swap)
    def test_missing_component_stop(self):
        (self.parent/'row').rmdir()
        with self.assertRaises(pp.Stop): self.verify()
    def test_malformed_twin_stop(self):
        (self.parent/'._row').write_bytes(bytes(4096))
        with self.assertRaises(pp.Stop): self.verify()
    def test_short_reads_and_receipt_fields(self):
        (self.parent/'._row').write_bytes(fixture())
        read = os.read
        with patch.object(s.os, 'read', side_effect=lambda fd,n: read(fd,min(n,17))):
            r = self.verify()['._row']
        self.assertEqual(r['type'], 'AppleDouble-v2')
        self.assertEqual(r['attribute'], 'com.apple.provenance')
        self.assertEqual(r['value_sha256'], pp.digest(bytes(11)))
    def test_trailing_deadline(self):
        real = s._parent_twins_pass
        calls = []
        def expire(*a):
            result = real(*a); calls.append(1)
            if len(calls)==2: self.now = base.T(6)
            return result
        with patch.object(s, '_parent_twins_pass', side_effect=expire), self.assertRaises(pp.Stop): self.verify()

if __name__ == '__main__': unittest.main()
