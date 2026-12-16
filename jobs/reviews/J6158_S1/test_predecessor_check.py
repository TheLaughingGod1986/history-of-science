"""J6158-S1 NEW tests: proposed predecessor check (mismatch / missing / additional artefacts) and successor-binding
collisions. Temp dirs and synthetic ledger snapshots only; no browser, attachment, Create, credit or NAS write."""
import ast, importlib.util, os, tempfile, unittest
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('j6158_s1', HERE / 'still_driver.py')
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
pspec = importlib.util.spec_from_file_location('j6158_s1_pred', HERE / 'predecessor_check.py')
P = importlib.util.module_from_spec(pspec); pspec.loader.exec_module(P)

CLEAN = dict(reservations={'none:J6109-old': dict(cap=0, film='HOS:011', active=False)}, charges={}, unposted=0,
             remaining_reservations=0, liability=0, pending=False)


class Fixture:
    def __init__(self, td):
        t = Path(td); self.t = t
        self.evid = t / 'J6115/evidence'; self.evid.mkdir(parents=True)
        self.attempt = self.evid / 'P3_08b.attempt.json'; self.attempt.write_bytes(b'{"row_id":"P3:08b"}\n')
        self.log = t / 'J6115-still-v07.log'; self.log.write_bytes(b'Traceback ... GuardError\n')
        self.armed = t / 'armed_still_driver.py'; self.armed.write_bytes(b'# armed\n')
        self.done = t / 'J6115-still-v07.done'; self.done.write_bytes(b'1\n')
        self.out = t / 'J6115_p3_08b_still_v07'; self.out.mkdir()
        self.s1e = t / 'J6158-S1/evidence'; self.s1o = t / 'J6158_S1_p3_08b_still_v07'
        self.pinned = {p: P._sha(p) for p in (self.attempt, self.log, self.armed)}

    def run(self, snap=CLEAN):
        return P.verify(snap, pinned=self.pinned, done=self.done, j6115_evid=self.evid, j6115_out=self.out,
                        s1_evid=self.s1e, s1_out=self.s1o)


class Predecessor(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.TemporaryDirectory(); self.f = Fixture(self.td.name)
    def tearDown(self): self.td.cleanup()
    def stops(self, pattern, snap=CLEAN):
        with self.assertRaisesRegex(P.PredecessorMismatch, pattern): self.f.run(snap)

    def test_clean_state_passes(self):
        r = self.f.run(); self.assertTrue(r['ok']); self.assertEqual(r['j6115_evidence'], ['P3_08b.attempt.json'])
    def test_attempt_changed(self):
        self.f.attempt.write_bytes(b'{"row_id":"P3:08b","reset":true}\n'); self.stops('predecessor artefact changed')
    def test_attempt_deleted(self):
        self.f.attempt.unlink(); self.stops('missing predecessor artefact')
    def test_attempt_moved_aside(self):
        self.f.attempt.rename(self.f.evid / 'P3_08b.attempt.json.bak'); self.stops('missing predecessor artefact')
    def test_attempt_symlink_refused(self):
        real = self.f.t / 'real.json'; real.write_bytes(self.f.attempt.read_bytes()); self.f.attempt.unlink()
        os.symlink(real, self.f.attempt); self.stops('missing predecessor artefact')
    def test_stop_log_changed(self):
        self.f.log.write_bytes(b'edited\n'); self.stops('predecessor artefact changed')
    def test_armed_copy_changed(self):
        self.f.armed.write_bytes(b'# armed, edited\n'); self.stops('predecessor artefact changed')
    def test_exit_record_changed_or_missing(self):
        self.f.done.write_bytes(b'0\n'); self.stops('exit record')
        self.f.done.unlink(); self.stops('exit record')
    def test_additional_predecessor_artifacts(self):
        for n in ('P3_08b.pre_ids.json', 'P3_08b.pre_create_accounting.json', 'P3_08b.create_evidence.json',
                  'P3_08b.attribution.json', 'P3_08b.receipt.json', 'P3_08b.quarantine.json', 'P3_08b.chips.json',
                  'preupload.json', 'preupload_before.json', '._P3_08b.attempt.json'):
            with self.subTest(n=n):
                x = self.f.evid / n; x.write_bytes(b'{}\n'); self.stops('predecessor evidence differs'); x.unlink()
    def test_predecessor_evidence_dir_missing(self):
        self.f.attempt.unlink(); self.f.evid.rmdir(); self.stops('evidence dir missing')
    def test_predecessor_output_or_quarantine_present(self):
        for n in ('P3_08b_still_v07.png', 'P3_08b_still_v07.REJECTED_ATTRIBUTION.png'):
            with self.subTest(n=n):
                x = self.f.out / n; x.write_bytes(b'png'); self.stops('predecessor output not empty'); x.unlink()
    def test_predecessor_output_dir_missing(self):
        self.f.out.rmdir(); self.stops('predecessor output dir missing')
    def test_successor_evidence_collision(self):
        self.f.s1e.mkdir(parents=True); self.f.run()  # empty dir is fresh
        for n in ('P3_08b.attempt.json', 'P3_08b.receipt.json', 'P3_08b.pre_create_accounting.json'):
            with self.subTest(n=n):
                x = self.f.s1e / n; x.write_bytes(b'{}\n'); self.stops('successor evidence not fresh'); x.unlink()
    def test_successor_output_collision(self):
        self.f.s1o.mkdir(parents=True)
        for n in ('P3_08b_still_v07.png', 'P3_08b_still_v07.REJECTED_ATTRIBUTION.png'):
            with self.subTest(n=n):
                x = self.f.s1o / n; x.write_bytes(b'png'); self.stops('successor output not fresh'); x.unlink()
    def test_accounting_pending_liability_active_and_j6115(self):
        cases = [(dict(CLEAN, pending=True), 'pending'), (dict(CLEAN, pending=None), 'pending'),
                 (dict(CLEAN, liability=1), 'liability'),
                 (dict(CLEAN, reservations={'x:unknown': dict(cap=0, film='HOS:011', active=True)}), 'active reservation'),
                 (dict(CLEAN, reservations={'none:J6115-zero-credit-still': dict(cap=0, film='HOS:011', active=False)}), 'J6115 ledger'),
                 (dict(CLEAN, charges={'J6115:P3_08b': dict(status='CHARGED', amount=0)}), 'J6115 ledger')]
        for snap, pat in cases:
            with self.subTest(pat=pat): self.stops(pat, snap)
    def test_all_failures_reported_together(self):
        self.f.log.write_bytes(b'x'); (self.f.evid / 'P3_08b.receipt.json').write_bytes(b'{}')
        with self.assertRaises(P.PredecessorMismatch) as cm: self.f.run(dict(CLEAN, pending=True))
        m = str(cm.exception)
        for s in ('artefact changed', 'evidence differs', 'pending'): self.assertIn(s, m)

    def test_check_is_read_only_and_disabled(self):
        src = (HERE / 'predecessor_check.py').read_text(); tree = ast.parse(src)
        calls = {n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, 'id', '')
                 for n in ast.walk(tree) if isinstance(n, ast.Call)}
        for bad in ('write_bytes', 'write_text', 'unlink', 'rename', 'replace', 'rmdir', 'mkdir', 'remove', 'link',
                    'symlink', 'open', 'immutable_bytes', 'sync_playwright', 'urlopen'):
            self.assertNotIn(bad, calls)
        drv = (HERE / 'still_driver.py').read_text()
        self.assertNotIn('predecessor_check', drv)  # proposal only; not wired (see PROPOSED_WIRING.diff)

    def test_real_pins_match_published_j6158_evidence(self):
        import json
        ev = json.loads((HERE.parent / 'J6158/READ_ONLY_EVIDENCE.json').read_text())
        pins = {p.name: h for p, h in P.PINNED.items()}
        self.assertEqual(pins['P3_08b.attempt.json'], ev['attempt_sha256'])
        self.assertEqual(pins['J6115-still-v07.log'], ev['stop_log_sha256'])
        self.assertEqual(pins['still_driver.py'], ev['armed_driver_sha256'])
        self.assertEqual(P._sha(HERE.parent / 'J6115_EXEC_v03/still_driver.py'), ev['armed_driver_sha256'])


class SuccessorBindings(unittest.TestCase):
    def test_no_successor_path_reuses_j6115(self):
        for v in (D.WORK, D.MEDIA, D.OUT, D.PRIOR, D.EVID, D.GUIDES):
            self.assertNotIn('J6115', str(v), v); self.assertIn('J6158', str(v), v)
        self.assertEqual(D.WORK, Path('/Volumes/MiniWork/scratch/J6158-S1'))
        self.assertEqual(D.OUT.name, 'J6158_S1_p3_08b_still_v07')
        self.assertEqual(D.EVID, Path.home() / '_desk/J6158-S1/evidence')
        self.assertEqual(D.GUIDES, Path.home() / '_desk/J6158-S1/guides')
        self.assertEqual(D.SUBMIT_ENV, 'J6158_S1_STILLS_SUBMIT')
        self.assertIn("reservation='none:J6158-S1-zero-credit-still'", (HERE / 'still_driver.py').read_text())
        self.assertEqual(P.S1_EVID, D.EVID); self.assertEqual(P.S1_OUT, D.OUT); self.assertEqual(P.J6115_OUT, D.J6115_OUT)

    def test_successor_and_predecessor_paths_disjoint(self):
        old = [P.J6115_EVID, P.J6115_OUT, Path('/Volumes/MiniWork/scratch/J6115'), Path.home() / '_desk/J6115/guides']
        for new in (D.WORK, D.OUT, D.PRIOR, D.EVID, D.GUIDES):
            for o in old:
                self.assertFalse(new == o or o in new.parents or new in o.parents, (new, o))

    def test_old_submit_env_cannot_arm_successor(self):
        from unittest.mock import patch
        with patch.dict(os.environ, {'J6115_STILLS_SUBMIT': '1', 'J6158_S1_STILLS_SUBMIT': '1'}), \
             patch.object(D, 'setup_paths') as setup:
            with self.assertRaisesRegex(SystemExit, 'offline preparation'): D.submit()
            setup.assert_not_called()

    def test_successor_recovery_check_sees_own_traces_only(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as td, patch.object(D, 'EVID', Path(td)):
            self.assertEqual(D.recovery_check('P3_08b'), 'fresh')
            (Path(td) / 'P3_08b.attempt.json').write_bytes(b'{}\n')
            with self.assertRaisesRegex(SystemExit, 'without receipt'): D.recovery_check('P3_08b')

    def test_prior_discovery_includes_j6115_output_if_it_exists(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as td:
            j = Path(td) / 'J6115_p3_08b_still_v07'; j.mkdir()
            src = (HERE / 'still_driver.py').read_text()
            line = next(l for l in src.splitlines() if l.startswith('PRIOR_SRC += [J6115_OUT]'))
            ns = dict(J6115_OUT=j, PRIOR_SRC=[]); exec(line, ns); self.assertEqual(ns['PRIOR_SRC'], [])  # empty dir
            (j / 'P3_08b_still_v07.png').write_bytes(b'png')
            ns = dict(J6115_OUT=j, PRIOR_SRC=[]); exec(line, ns); self.assertEqual(ns['PRIOR_SRC'], [j])
            (j / 'P3_08b_still_v07.png').unlink(); (j / '._x.png').write_bytes(b'')
            ns = dict(J6115_OUT=j, PRIOR_SRC=[]); exec(line, ns); self.assertEqual(ns['PRIOR_SRC'], [])
        names = {d.name for d in D.PRIOR_SRC}
        self.assertFalse(any(n.startswith('J6158_S1') for n in names))


if __name__ == '__main__': unittest.main(verbosity=2)
