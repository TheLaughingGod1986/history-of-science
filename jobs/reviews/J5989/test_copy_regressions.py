"""Synthetic local fixtures only. Never reads a production root or mount."""
import datetime as dt
import os
from pathlib import Path
import shutil
import tempfile
import unittest
import sweep_unified as s
import paired_proposal as pp

UTC = dt.timezone.utc
T = lambda h, m=0: dt.datetime(2026, 12, 16, h, m, tzinfo=UTC)


class Base(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='J5991-fixture-')
        self.addCleanup(self.temp.cleanup)
        self.base = Path(os.path.realpath(self.temp.name))
        self.root = self.base / 'source'
        self.archive = self.base / 'archive'
        self.dest = self.archive / 'ns' / 'J0000__fixture'
        self.root.mkdir(); self.archive.mkdir()
        (self.root / 'file').write_bytes(b'payload')
        (self.root / 'nested').mkdir()
        (self.root / 'nested' / 'other').write_bytes(b'other')
        (self.root / 'link').symlink_to('file')
        self.row = dict(root=str(self.root), files=[str(self.root / 'file')],
                        archive_destination_id='J0000__fixture')
        self.now = T(2)
        self.probes = dict(window=lambda: True, mounted=lambda: True, now=lambda: self.now,
                           usage=lambda *a: [], preservation=lambda *a: [])

    def run_copy(self, **kw):
        kw.setdefault('row_budget', 1800); kw.setdefault('timeout', 600); kw.setdefault('latest_start_s', 1800)
        return s.prepare_copy(self.row, str(self.dest), str(self.archive), self.probes, **kw)

    def assert_stop(self, msg=None, **kw):
        with self.assertRaises(s.Stop) as cm:
            self.run_copy(**kw)
        if msg:
            self.assertIn(msg, str(cm.exception))
        self.assertEqual((self.root / 'file').read_bytes(), b'payload')
        self.assertFalse((self.root / 'MOVED_TO_NAS.txt').exists())
        return cm.exception


class SumsRequired(Base):
    def test_happy_path_real_rsync(self):
        rec = self.run_copy()
        self.assertEqual(rec['status'], 'proposal_verified_only')
        self.assertFalse(rec['cleanup_authorized'])
        self.assertEqual((self.dest / s.pf.SUMS).read_bytes(), s.pf.sums_text(rec['payload']).encode())
        self.assertEqual(rec['copy']['exit'], 0)

    def test_sums_deleted_after_write_stops(self):
        real = s.verify
        def tamper(row, dest, archive, baseline, deadline):
            os.unlink(os.path.join(dest, s.pf.SUMS))
            return real(row, dest, archive, baseline, deadline)
        s.verify = tamper
        self.addCleanup(setattr, s, 'verify', real)
        self.assert_stop('payload or sums mismatch')

    def test_sums_never_written_stops(self):
        real = os.fsync
        # Simulate a sums write that silently produced nothing: remove right after creation.
        def vanish(fd):
            real(fd)
            if (self.dest / s.pf.SUMS).exists(): os.unlink(self.dest / s.pf.SUMS)
        s.os.fsync = vanish
        self.addCleanup(setattr, s.os, 'fsync', real)
        self.assert_stop()

    def test_verify_alone_requires_sums(self):
        self.run_copy()
        os.unlink(self.dest / s.pf.SUMS)
        base = s.payload(self.row)
        with self.assertRaises(s.Stop) as cm:
            s.verify(self.row, str(self.dest), str(self.archive), base, pp.Deadline(lambda:self.now,row_budget=60))
        self.assertIn('payload or sums mismatch', str(cm.exception))

    def test_wrong_sums_bytes_stop_and_not_replaced(self):
        self.dest.mkdir(parents=True)
        (self.dest / s.pf.SUMS).write_bytes(b'wrong')
        self.assert_stop()
        self.assertEqual((self.dest / s.pf.SUMS).read_bytes(), b'wrong')

    def test_sums_as_symlink_stops(self):
        def copy(row, dest, t):
            r = s.rsync_once(row, dest, t)
            os.symlink('file', os.path.join(dest, s.pf.SUMS))
            return r
        self.assert_stop(copy_once=copy)


class DestinationId(Base):
    def test_mismatched_basename_stops_before_write(self):
        self.row['archive_destination_id'] = 'J0000__other'
        self.assert_stop('archive_destination_id', copy_once=lambda *a: self.fail('copy'))
        self.assertFalse(self.dest.exists())

    def test_missing_or_bad_id_stops(self):
        for bad in (None, '', '..', 'a/b', 7):
            with self.subTest(bad=bad):
                self.row['archive_destination_id'] = bad
                self.assert_stop(copy_once=lambda *a: self.fail('copy'))
                self.assertFalse(self.dest.exists())


class Ancestors(Base):
    def test_ancestor_substituted_before_copy(self):
        elsewhere = self.base / 'elsewhere'; elsewhere.mkdir()
        orig = s.copy_budget
        def swap(*a):
            r = orig(*a)
            (self.archive / 'ns').mkdir(exist_ok=True)
            os.rename(self.archive / 'ns', self.base / 'ns_moved')
            os.symlink(elsewhere, self.archive / 'ns')
            return r
        s.copy_budget = swap
        self.addCleanup(setattr, s, 'copy_budget', orig)
        self.assert_stop('unsafe ancestor type', copy_once=lambda *a: self.fail('copy'))
        self.assertEqual(list(elsewhere.iterdir()), [])

    def test_ancestor_substituted_before_sums(self):
        elsewhere = self.base / 'elsewhere'; elsewhere.mkdir()
        def copy(row, dest, t):
            r = s.rsync_once(row, dest, t)
            shutil.copytree(self.archive / 'ns', elsewhere / 'ns', symlinks=True)
            os.rename(self.archive / 'ns', self.base / 'ns_moved')
            os.symlink(elsewhere / 'ns', self.archive / 'ns')
            return r
        self.assert_stop('unsafe ancestor type', copy_once=copy)
        self.assertFalse((elsewhere / 'ns' / 'J0000__fixture' / s.pf.SUMS).exists())
        self.assertFalse((self.base / 'ns_moved' / 'J0000__fixture' / s.pf.SUMS).exists())

    def test_archive_root_symlink_stops(self):
        real = self.base / 'real_archive'; os.rename(self.archive, real)
        os.symlink(real, self.archive)
        self.assert_stop(copy_once=lambda *a: self.fail('copy'))


class TimeAndDiagnostics(Base):
    def test_outside_window_stops(self):
        for now in (T(0, 59), T(6), T(12)):
            with self.subTest(now=now):
                self.now = now
                self.assert_stop(copy_once=lambda *a: self.fail('copy'))

    def test_latest_start_cutoff(self):
        self.now = T(5, 40)
        self.assert_stop('admission cutoff', copy_once=lambda *a: self.fail('copy'))

    def test_budget_capped_by_0600(self):
        self.assertEqual(s.copy_budget(T(5, 0), 7200, 1800), 3600 - s.SAFETY_MARGIN_S)
        self.assertEqual(s.copy_budget(T(2, 0), 900, 1800), 900)

    def test_invalid_timeouts(self):
        for bad in (0, 59, s.MAX_TIMEOUT_S + 1, 600.0, None, True):
            with self.subTest(bad=bad), self.assertRaises(s.Stop):
                s.copy_budget(T(2), bad, 1800)

    def test_naive_or_non_utc_clock_stops(self):
        for now in (dt.datetime(2026, 12, 16, 2), dt.datetime(2026, 12, 16, 2, tzinfo=dt.timezone(dt.timedelta(hours=1)))):
            with self.subTest(now=now), self.assertRaises(s.Stop):
                s.window_end(now)

    def test_window_closes_during_copy(self):
        def copy(row, dest, t):
            r = s.rsync_once(row, dest, t); self.now = T(6, 0); return r
        self.assert_stop(copy_once=copy)
        self.assertFalse((self.dest / s.pf.SUMS).exists())

    def test_timeout_and_nonzero_exit_stop_with_diagnostics(self):
        for diag in (dict(exit=23, timed_out=False, stderr='rsync: partial'),
                     dict(exit=None, timed_out=True, stderr='')):
            with self.subTest(diag=diag):
                e = self.assert_stop('copy failed', copy_once=lambda *a, d=diag: d)
                self.assertIn(repr(diag['exit']), str(e))

    def test_real_timeout_passes_budget(self):
        seen = []
        self.run_copy(copy_once=lambda r, d, t: (seen.append(t), s.rsync_once(r, d, t))[1])
        self.assertEqual(seen, [600])

    def test_sanitize(self):
        home = os.path.expanduser('~')
        out = s.sanitize((home + '/x\x1b[31m\nok').encode() + b'\xff')
        self.assertNotIn(home, out); self.assertEqual(out, 'stderr present (redacted)')
        self.assertLessEqual(len(s.sanitize(b'a' * 10000)), s.STDERR_KEEP)


class PartialAndUnknown(Base):
    def test_unknown_entry_stops_without_delete(self):
        self.dest.mkdir(parents=True)
        for name in ('.rsync-tmp.file.XYZ', '._file', 'unknown'):
            (self.dest / name).write_bytes(b'x')
        self.assert_stop(copy_once=lambda *a: self.fail('copy'))
        self.assertEqual(sorted(p.name for p in self.dest.iterdir()), ['._file', '.rsync-tmp.file.XYZ', 'unknown'])

    def test_partial_mismatch_never_overwritten(self):
        self.dest.mkdir(parents=True)
        (self.dest / 'file').write_bytes(b'truncated')
        self.assert_stop(copy_once=lambda *a: self.fail('copy'))
        self.assertEqual((self.dest / 'file').read_bytes(), b'truncated')

    def test_interrupted_then_matching_subset_retry(self):
        def interrupted(row, dest, t):
            os.makedirs(os.path.join(dest, 'nested'), exist_ok=True)
            Path(dest, 'file').write_bytes(b'payload')
            return dict(exit=20, timed_out=False, stderr='interrupted')
        self.assert_stop('copy failed', copy_once=interrupted)
        self.assertEqual(self.run_copy()['status'], 'proposal_verified_only')

    def test_interrupted_with_temp_entry_cannot_retry(self):
        def interrupted(row, dest, t):
            Path(dest, '.file.Ab12Cd').write_bytes(b'pay')
            return dict(exit=None, timed_out=True, stderr='')
        self.assert_stop(copy_once=interrupted)
        self.assert_stop(copy_once=lambda *a: self.fail('copy'))
        self.assertTrue((self.dest / '.file.Ab12Cd').exists())

    def test_sidecar_during_copy_stops_before_sums(self):
        def copy(row, dest, t):
            r = s.rsync_once(row, dest, t)
            Path(dest, '._file').write_bytes(bytes.fromhex('00051607'))
            return r
        self.assert_stop(copy_once=copy)
        self.assertFalse((self.dest / s.pf.SUMS).exists())

    def test_guard_probe_failure_after_copy(self):
        state = dict(n=0)
        def usage(*a):
            state['n'] += 1
            return [] if state['n'] == 1 else ['opened by pid 1']
        self.probes['usage'] = usage
        self.assert_stop('usage')
        self.assertFalse((self.dest / s.pf.SUMS).exists())

    def test_probes_must_be_strict(self):
        for k, bad in (('window', lambda: 1), ('mounted', lambda: 'yes'), ('usage', lambda *a: None),
                       ('preservation', lambda *a: ())):
            with self.subTest(k=k):
                saved = self.probes[k]; self.probes[k] = bad
                self.assert_stop(copy_once=lambda *a: self.fail('copy'))
                self.probes[k] = saved


class XattrClaims(Base):
    """J5987 N: enumerate observed xattrs; APFS has no sidecars so this proves nothing about NFS."""
    def test_observed_destination_xattrs_are_recorded(self):
        import subprocess
        if os.uname().sysname != 'Darwin' or not shutil.which('xattr'):
            self.skipTest('no xattr tool')
        subprocess.run(['xattr', '-w', 'com.example.j5991', 'm', str(self.root / 'file')], check=True)
        self.run_copy()
        names = lambda p: sorted(subprocess.run(['xattr', '-s', str(p)], capture_output=True, text=True,
                                                check=True).stdout.split())
        self.assertIn('com.example.j5991', names(self.root / 'file'))
        observed = {p: names(self.dest / p) for p in ('.', 'file', 'nested', 'nested/other', 'link', s.pf.SUMS)}
        for got in observed.values():
            self.assertNotIn('com.example.j5991', got)            # source xattr not copied
            self.assertTrue(set(got) <= {'com.apple.provenance'}, got)
        # Not asserted empty: this Mini attaches com.apple.provenance on write (J5987). On APFS it is
        # stored natively, so no ._ file appears here; that says nothing about NFS, where it becomes ._ twins.
        print('\nOBSERVED_XATTRS', observed)

if __name__ == '__main__':
    unittest.main()
