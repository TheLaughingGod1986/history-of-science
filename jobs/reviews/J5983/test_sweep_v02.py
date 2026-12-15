"""Synthetic fixtures only. Never read a production root or mount."""
import os
from pathlib import Path
import tempfile
import unittest
import sweep_v02 as s


class SweepTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='J5983-fixture-')
        self.addCleanup(self.temp.cleanup)
        self.base = Path(os.path.realpath(self.temp.name))
        self.root = self.base / 'source'
        self.archive = self.base / 'archive'
        self.dest = self.archive / 'destination'
        self.root.mkdir(); self.archive.mkdir()
        (self.root / 'file').write_bytes(b'payload')
        (self.root / 'nested').mkdir()
        (self.root / 'nested' / 'other').write_bytes(b'other')
        (self.root / 'link').symlink_to('file')
        self.row = dict(root=str(self.root), files=[str(self.root / 'file')])
        self.calls = []
        self.probes = dict(window=lambda: True, mounted=lambda: True,
                           usage=lambda *a: self.probe('usage'),
                           preservation=lambda *a: self.probe('preservation'))

    def probe(self, name):
        self.calls.append(name)
        return []

    def run_copy(self, **kw):
        return s.prepare_copy(self.row, str(self.dest), str(self.archive), self.probes, **kw)

    def assert_stop(self, **kw):
        with self.assertRaises(s.Stop):
            self.run_copy(**kw)
        self.assertTrue((self.root / 'file').exists())
        self.assertFalse((self.root / 'MOVED_TO_NAS.txt').exists())

    def test_real_rsync_observed_metadata_fixture(self):
        # Enumerate all destination attributes; no APFS result proves NFS suppression.
        if os.uname().sysname == 'Darwin':
            import subprocess
            subprocess.run(['xattr', '-w', 'com.example.j5983', 'metadata', str(self.root / 'file')], check=True)
        if hasattr(os, 'setxattr'):
            os.setxattr(self.root / 'file', 'com.example.j5983' if os.uname().sysname == 'Darwin'
                        else 'user.j5983', b'metadata')
        rec = self.run_copy()
        self.assertEqual(rec['status'], 'copy_verified_only')
        self.assertFalse(rec['cleanup_authorized'])
        self.assertEqual(s.pf.inventory(str(self.dest))[0],
                         {**rec['inventory'], s.pf.SUMS: ('file', rec['sums_sha256'])})
        self.assertEqual(os.readlink(self.dest / 'link'), 'file')
        if hasattr(os, 'listxattr'):
            self.assertNotIn('com.example.j5983', os.listxattr(self.dest / 'file'))
            self.assertNotIn('user.j5983', os.listxattr(self.dest / 'file'))
        if os.uname().sysname == 'Darwin':
            attrs = {}
            for path in sorted(self.dest.rglob('*')):
                result = subprocess.run(['xattr', '-s', str(path)], capture_output=True, text=True, check=True)
                attrs[str(path.relative_to(self.dest))] = sorted(result.stdout.splitlines())
            print('LEGACY_FIXTURE_ALL_XATTR_NAMES=' + repr(attrs))
            self.assertNotIn('com.example.j5983', attrs['file'])
        self.assertEqual((self.dest / s.pf.SUMS).read_bytes(), s.pf.sums_text(rec['inventory']).encode())
        self.assertTrue((self.root / 'file').exists())

    def test_all_unexpected_sidecars_stop_before_copy(self):
        for content in (bytes.fromhex('00051607') + b'real-looking', b'fake magic'):
            with self.subTest(content=content):
                self.dest.mkdir(exist_ok=True)
                sidecar = self.dest / '._file'
                sidecar.write_bytes(content)
                self.assert_stop(copy_once=lambda *a: self.fail('copy after STOP'))
                self.assertEqual(sidecar.read_bytes(), content)

    def test_sidecar_generated_during_copy_stops(self):
        def copy(row, dest):
            s.rsync_once(row, dest)
            (self.dest / '._file').write_bytes(bytes.fromhex('00051607'))
            return True
        self.assert_stop(copy_once=copy)
        self.assertFalse((self.dest / s.pf.SUMS).exists())

    def test_partial_matching_copy_resumes(self):
        self.dest.mkdir()
        (self.dest / 'file').write_bytes(b'payload')
        self.assertEqual(self.run_copy()['attempts'], 1)

    def test_partial_mismatch_never_overwrites(self):
        self.dest.mkdir(); (self.dest / 'file').write_bytes(b'wrong')
        self.assert_stop(copy_once=lambda *a: self.fail('copy after STOP'))
        self.assertEqual((self.dest / 'file').read_bytes(), b'wrong')

    def test_retry_repeats_all_guards(self):
        n = []
        def copy(row, dest):
            n.append(1)
            if len(n) == 1:
                (self.dest / 'file').write_bytes(b'payload')
                return False
            self.assertEqual(self.calls[:4], ['usage', 'preservation'] * 2)
            return s.rsync_once(row, dest)
        self.assertEqual(self.run_copy(copy_once=copy)['attempts'], 2)

    def test_failed_retry_exhaustion(self):
        n = []
        def fail(*a):
            n.append(1); return False
        self.assert_stop(copy_once=fail)
        self.assertEqual(len(n), 3)
        self.assertEqual(self.calls, ['usage', 'preservation'] * 3)

    def test_stop_on_retry_is_terminal(self):
        n = []
        def fail(*a):
            n.append(1)
            (self.dest / '._file').write_bytes(b'fake')
            return False
        self.assert_stop(copy_once=fail)
        self.assertEqual(len(n), 1)

    def test_usage_and_preservation_change_between_attempts(self):
        for probe in ('usage', 'preservation'):
            with self.subTest(probe=probe):
                n = []
                self.probes[probe] = lambda *a: ['became active'] if n else []
                def fail(*a):
                    n.append(1); return False
                self.assert_stop(copy_once=fail)
                self.assertEqual(len(n), 1)
                self.probes[probe] = lambda *a: []

    def test_source_changes_between_attempts(self):
        def fail(*a):
            (self.root / 'file').write_bytes(b'changed'); return False
        self.assert_stop(copy_once=fail)

    def test_source_changes_during_successful_copy(self):
        def copy(row, dest):
            s.rsync_once(row, dest)
            (self.root / 'file').write_bytes(b'changed'); return True
        self.assert_stop(copy_once=copy)

    def test_changed_symlink_target_stops(self):
        def copy(row, dest):
            s.rsync_once(row, dest)
            (self.dest / 'link').unlink()
            (self.dest / 'link').symlink_to('nested/other')
            return True
        self.assert_stop(copy_once=copy)

    def test_missing_mount_and_closed_window(self):
        for probe in ('mounted', 'window'):
            self.probes[probe] = lambda: False
            self.assert_stop(copy_once=lambda *a: self.fail('copy without mount/window'))
            self.probes[probe] = lambda: True

    def test_symlink_source_ancestor(self):
        alias = self.base / 'source-alias'; alias.symlink_to(self.base, target_is_directory=True)
        self.row['root'] = str(alias / 'source')
        self.assert_stop()

    def test_symlink_destination_ancestor(self):
        alias = self.archive / 'alias'; alias.symlink_to(self.base, target_is_directory=True)
        self.dest = alias / 'destination'
        self.assert_stop()

    def test_symlink_archive_ancestor(self):
        alias = self.base / 'alias'; alias.symlink_to(self.base, target_is_directory=True)
        self.archive = alias / 'archive'; self.dest = self.archive / 'destination'
        self.assert_stop()

    def test_file_only_keeps_siblings(self):
        self.row.update(file_only=True, move_only=[str(self.root / 'file')],
                        sha256={'file': s.pf.sha256(b'payload')})
        rec = self.run_copy()
        self.assertEqual(set(rec['inventory']), {'file'})
        self.assertEqual(set(os.listdir(self.dest)), {'file', s.pf.SUMS})
        self.assertTrue((self.root / 'nested' / 'other').exists())

    def test_file_only_pin_mismatch(self):
        self.row.update(file_only=True, move_only=[str(self.root / 'file')], sha256={'file': '0' * 64})
        self.assert_stop()

    def test_interrupted_run_restart_rechecks(self):
        def interrupt(*a):
            (self.dest / 'file').write_bytes(b'pay')
            raise KeyboardInterrupt()
        with self.assertRaises(KeyboardInterrupt):
            self.run_copy(copy_once=interrupt)
        self.assert_stop(copy_once=lambda *a: self.fail('restart bypassed partial mismatch'))
        self.assertEqual((self.dest / 'file').read_bytes(), b'pay')

    def test_matching_interrupted_run_can_resume(self):
        def interrupt(*a):
            (self.dest / 'file').write_bytes(b'payload')
            raise KeyboardInterrupt()
        with self.assertRaises(KeyboardInterrupt):
            self.run_copy(copy_once=interrupt)
        self.assertEqual(self.run_copy()['status'], 'copy_verified_only')

    def test_wrong_or_truncated_sums_stops(self):
        self.dest.mkdir(); (self.dest / s.pf.SUMS).write_bytes(b'partial')
        self.assert_stop()
        self.assertEqual((self.dest / s.pf.SUMS).read_bytes(), b'partial')

    def test_partial_failed_copy_does_not_write_sums(self):
        def fail(*a):
            (self.dest / 'file').write_bytes(b'payload'); return False
        self.assert_stop(copy_once=fail, attempts=1)
        self.assertFalse((self.dest / s.pf.SUMS).exists())

    def test_missing_mount_on_retry(self):
        n = []
        self.probes['mounted'] = lambda: not n
        def fail(*a):
            n.append(1); return False
        self.assert_stop(copy_once=fail)
        self.assertEqual(len(n), 1)

    def test_incomplete_inventory_stops(self):
        from unittest.mock import patch
        real = s.pf.inventory
        def incomplete(root, *a, **kw):
            if str(root) == str(self.dest):
                return {}, ['synthetic unreadable directory']
            return real(root, *a, **kw)
        self.dest.mkdir()
        with patch.object(s.pf, 'inventory', side_effect=incomplete):
            self.assert_stop(copy_once=lambda *a: self.fail('copy after incomplete inventory'))

    def test_symlink_target_bytes_not_referent(self):
        outside = self.base / 'outside'; outside.write_bytes(b'secret fixture')
        (self.root / 'external').symlink_to(outside)
        rec = self.run_copy()
        self.assertEqual(rec['inventory']['external'], ('symlink', s.pf.sha256(os.fsencode(str(outside)))))
        self.assertTrue((self.dest / 'external').is_symlink())

    def test_reserved_sums_in_source_stops(self):
        (self.root / s.pf.SUMS).write_bytes(b'existing source work')
        self.assert_stop()

    def test_exception_is_not_retryable(self):
        n = []
        def error(*a):
            n.append(1); raise OSError('synthetic IO failure')
        with self.assertRaises(OSError):
            self.run_copy(copy_once=error)
        self.assertEqual(len(n), 1)


if __name__ == '__main__':
    unittest.main(verbosity=2)
