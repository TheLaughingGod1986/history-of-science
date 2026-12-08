"""J5207: safety tests for _mint_flow_v01_retake8.py (HOS 013 rows 10, 58, 61, 64, 65).

Offline only. Mocks cannot reach Flow, a browser or a paid operation: every create() test runs
against a temporary SharedFlowAccounting ledger and a Mock page. Each pre-Create gate is tested
on its pass path and on every fail path."""
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('r8', HERE / '_mint_flow_v01_retake8.py')
r8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r8)
G = r8.GuardError
ROWS = (10, 58, 61, 64, 65)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class Pins(unittest.TestCase):
    def test_board_and_row_pins_match_the_brief(self):
        self.assertEqual(r8.BOARD, 'RETAKE_BOARD_v08_j4861.json')
        self.assertEqual(r8.BOARD_SHA, '9089e17f4ea794d30711e52ec1f9cebef509a8be43be320825927fc22d59b1dd')
        self.assertEqual(sha(HERE / r8.BOARD), r8.BOARD_SHA)
        brief = {10: ('cd3a3396', '87e61f0e', 'HOS013_R10_T3', 3), 58: ('a3c236e1', '5b07893a', 'HOS013_R58_T2', 2),
                 61: ('3fd30d54', '7e7cd47c', 'HOS013_R61_T2', 2), 64: ('c7f22b26', 'e3cb9675', 'HOS013_R64_T2', 2),
                 65: ('ca1b1177', 'f43eeaf1', 'HOS013_R65_T2', 2)}
        self.assertEqual(sorted(r8.ROWS), list(ROWS))
        for n, (p, s, res, take) in brief.items():
            self.assertTrue(r8.ROWS[n]['prompt_sha'].startswith(p))
            self.assertTrue(r8.ROWS[n]['still_sha'].startswith(s))
            self.assertEqual(r8.reservation(n), res)
            self.assertEqual(r8.video_intent(n), res + '_VIDEO')
            self.assertEqual(r8.ROWS[n]['take'], take)

    def test_board_pins_match_the_j5206_board_pass(self):
        data = json.loads((r8.p1.repo_root_from(HERE) / r8.BOARD_PASS_REL).read_text())
        for n in ROWS:
            pin = data['row_pins'][str(n)]
            self.assertEqual(pin['row_id'], r8.ROWS[n]['row_id'])
            self.assertEqual(pin['take'], r8.ROWS[n]['take'])
            self.assertEqual(pin['prompt_retake_sha256'], r8.ROWS[n]['prompt_sha'])
            self.assertEqual(pin['start_still_sha256'], r8.ROWS[n]['still_sha'])
            self.assertEqual(pin['reservation'], r8.reservation(n))
            self.assertEqual(Path(pin['start_still']).name, r8.ROWS[n]['still'])

    def test_route_budget_and_state(self):
        self.assertEqual((r8.VIDEO_MODEL, r8.VIDEO_CREDITS, r8.TOTAL_CAP, r8.FLOOR), ('Omni 1.2 Flash', 24, 120, 3000))
        self.assertEqual(r8.MODES, ('video',))
        self.assertEqual(r8.STATE, Path.home() / '_desk/state/flow/hos013-j4861-retake8')
        self.assertEqual(r8.ARCHIVE.name, 'archive_v01_retake8')

    def test_new_filenames_only(self):
        board = r8.load_board()
        names = {n: r8.paths(board, n)[2].name for n in ROWS}
        self.assertEqual(names[10], 'P01_07_darwin_1837_desk_t3.mp4')
        for n in (58, 61, 64, 65):
            self.assertTrue(names[n].endswith('_t2.mp4'))
        for n in ROWS:
            last = r8.board_row(board, n)['last_take'].split()[0]
            self.assertNotEqual(names[n], last)
            self.assertNotEqual(r8.paths(board, n)[3].name, last)
            self.assertEqual(r8.paths(board, n)[1], r8.ARCHIVE)

    def test_dependency_list_pins_retake7_and_pass1(self):
        self.assertEqual(r8.DEPENDENCIES, ('_mint_flow_v01_retake8.py', '_mint_flow_v01_retake7.py', '_mint_flow_v01_pass1.py'))
        self.assertIn(Path('04_Audio/tools/orbit_flow_veo_ui.py'), r8.SHARED_DEPENDENCIES)


class Board(unittest.TestCase):
    def setUp(self):
        self.board = r8.load_board()

    def test_load_board_passes_and_tampered_file_refuses(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / r8.BOARD
            bad.write_bytes((HERE / r8.BOARD).read_bytes() + b' ')
            with self.assertRaisesRegex(G, 'board hash mismatch'):
                r8.load_board(bad)

    def test_scope_refuses_every_pin_drift(self):
        for n in ROWS:
            for key, value in (('row_id', 'X'), ('take', 9), ('model', 'Veo 3.1 - Lite'), ('credits', 25),
                               ('prompt_retake_sha256', '0' * 64)):
                board = copy.deepcopy(self.board)
                r8.board_row(board, n)[key] = value
                with self.assertRaises(G):
                    r8.validate_scope(board)
            board = copy.deepcopy(self.board)
            r8.board_row(board, n)['stage1']['start_still_sha256'] = '0' * 64
            with self.assertRaises(G):
                r8.validate_scope(board)
            board = copy.deepcopy(self.board)
            r8.board_row(board, n)['prompt_retake'] += ' '
            with self.assertRaises(G):
                r8.validate_scope(board)
        board = copy.deepcopy(self.board)
        board['rows_in_board'] = [10, 58, 61, 64]
        with self.assertRaises(G):
            r8.validate_scope(board)
        board = copy.deepcopy(self.board)
        board['rows'].append(copy.deepcopy(board['rows'][0]))
        with self.assertRaises(G):
            r8.validate_scope(board)

    def test_row65_prompt_edit_must_be_the_approved_wording(self):
        board = copy.deepcopy(self.board)
        r8.board_row(board, 65)['prompt_edit']['new'] = 'a brass key slides into the lock.'
        with self.assertRaisesRegex(G, 'row 65 prompt_edit'):
            r8.validate_scope(board)

    def test_exact_prompt_per_row(self):
        for n in ROWS:
            prompt = r8.board_row(self.board, n)['prompt_retake']
            self.assertEqual(r8.exact_prompt(self.board, n, prompt), prompt)
            for bad in ('wrapped ' + prompt, prompt.strip() + '\n', None, ''):
                with self.assertRaises(G):
                    r8.exact_prompt(self.board, n, bad)
        with self.assertRaises(G):  # another row's prompt never passes
            r8.exact_prompt(self.board, 10, r8.board_row(self.board, 58)['prompt_retake'])

    def test_unknown_row_refuses(self):
        for n in (63, 49, 0, '10', None):
            with self.assertRaises(G):
                r8.row_spec(n)


class Gates(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.repo = r8.p1.repo_root_from(HERE)
        self.board_pass_data = json.loads((self.repo / r8.BOARD_PASS_REL).read_text())

    def write(self, rel, data):
        path = self.dir / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data))
        return path

    # board_pass -------------------------------------------------------------------------
    def test_board_pass_real_file_passes(self):
        self.assertEqual(r8.board_pass()['verdict'], 'BOARD_PASS')

    def test_board_pass_fail_paths(self):
        for change in (dict(verdict='BOARD_FAIL'), dict(board_json_sha256='0' * 64),
                       dict(row_65_prompt_edit_approved=False), dict(row_65_prompt_edit_approved='true'),
                       dict(reviewer='claudecode'), dict(reviewer='claude'), dict(reviewer='anyone'),
                       dict(film='HOS:012'), dict(rows=[10, 58])):
            with self.subTest(change=change), self.assertRaises(G):
                r8.board_pass(self.write('bp.json', self.board_pass_data | change))
        data = dict(self.board_pass_data); data.pop('row_65_prompt_edit_approved')
        with self.assertRaises(G):
            r8.board_pass(self.write('bp.json', data))
        with self.assertRaisesRegex(G, 'missing approval'):
            r8.board_pass(self.dir / 'absent.json')
        (self.dir / 'torn.json').write_text('{')
        with self.assertRaises(G):
            r8.board_pass(self.dir / 'torn.json')

    # runner_pass ------------------------------------------------------------------------
    def runner_data(self, **change):
        return dict(status='PASS', kind='runner', job='J5208', reviewer='gemini', board_sha256=r8.BOARD_SHA,
                    ref='J5208 independent review', commit='a' * 40) | change

    def same_bytes(self, args, **kw):
        rel = args[2].split(':', 1)[1]
        return (self.repo / rel).read_bytes()

    def test_runner_pass_passes_for_each_non_claude_chief(self):
        for reviewer in ('gemini', 'codex', 'grok'):
            with patch.object(r8, '_on_origin_main'), patch.object(r8.subprocess, 'check_output', side_effect=self.same_bytes):
                self.assertEqual(r8.runner_pass(self.write('rp.json', self.runner_data(reviewer=reviewer)))['reviewer'], reviewer)

    def test_runner_pass_fail_paths(self):
        for change in (dict(status='FAIL'), dict(kind='still'), dict(reviewer='claude'), dict(reviewer='claudecode'),
                       dict(reviewer='ben-ish'), dict(board_sha256='0' * 64), dict(ref=''), dict(job='J5207')):
            with self.subTest(change=change), self.assertRaises(G), \
                 patch.object(r8, '_on_origin_main'), patch.object(r8.subprocess, 'check_output', side_effect=self.same_bytes):
                r8.runner_pass(self.write('rp.json', self.runner_data(**change)))
        with self.assertRaises(G):
            r8.runner_pass(self.dir / 'absent.json')

    def test_runner_pass_commit_must_be_on_origin_main(self):
        for commit in ('abc', 'A' * 40, 'g' * 40, None):
            with self.assertRaisesRegex(G, 'invalid reviewed commit'):
                r8._on_origin_main(self.repo, commit)
        with patch.object(r8.subprocess, 'run', side_effect=subprocess.CalledProcessError(1, 'git')):
            with self.assertRaisesRegex(G, 'not available on origin/main'):
                r8.runner_pass(self.write('rp.json', self.runner_data()))

    def test_runner_pass_refuses_dependency_drift_or_missing(self):
        def drift(args, **kw):
            data = self.same_bytes(args)
            return data + b'#' if args[2].endswith('_mint_flow_v01_retake7.py') else data
        with patch.object(r8, '_on_origin_main'), patch.object(r8.subprocess, 'check_output', side_effect=drift):
            with self.assertRaisesRegex(G, 'unreviewed runner dependency'):
                r8.runner_pass(self.write('rp.json', self.runner_data()))
        with patch.object(r8, '_on_origin_main'), \
             patch.object(r8.subprocess, 'check_output', side_effect=subprocess.CalledProcessError(128, 'git')):
            with self.assertRaisesRegex(G, 'reviewed dependency unavailable'):
                r8.runner_pass(self.write('rp.json', self.runner_data()))

    # style_uat_pass ---------------------------------------------------------------------
    def uat(self, job='J5202', **change):
        data = dict(kind='style_uat', film='HOS:013', option='B1', model='Omni 1.2 Flash', style_uat='ACCEPTED',
                    reviewer='claude', maker='gemini', ref='J5201 row 63 take 8') | change
        path = self.repo / 'jobs' / 'reviews' / job / 'STYLE_UAT_RULING.json'
        return path, json.dumps(data).encode()

    def check_uat(self, path, body, merged=None):
        real_read = Path.read_bytes
        real_text = Path.read_text
        real_file = Path.is_file
        fake = {str(path): body}
        with patch.object(Path, 'is_file', lambda p: str(p) in fake or real_file(p)), \
             patch.object(Path, 'read_text', lambda p, *a, **k: fake[str(p)].decode() if str(p) in fake else real_text(p, *a, **k)), \
             patch.object(Path, 'read_bytes', lambda p: fake[str(p)] if str(p) in fake else real_read(p)), \
             patch.object(r8.subprocess, 'check_output', return_value=body if merged is None else merged) as git:
            result = r8.style_uat_pass(path)
            self.assertEqual(git.call_args[0][0][:2], ['git', 'show'])
            self.assertTrue(git.call_args[0][0][2].startswith('origin/main:jobs/reviews/'))
            return result

    def test_style_uat_passes_for_accepted_or_pass_on_origin_main(self):
        for status, job in (('ACCEPTED', 'J5202'), ('PASS', 'J5202'), ('accepted', 'J5230')):
            path, body = self.uat(job=job, style_uat=status)
            self.assertEqual(self.check_uat(path, body)['model'], 'Omni 1.2 Flash')
        path, body = self.uat(style_uat=None, verdict='PASS')
        self.check_uat(path, body)

    def test_style_uat_fail_paths(self):
        for change in (dict(style_uat='PENDING'), dict(style_uat='FAIL'), dict(style_uat=None), dict(model='Veo 3.1 - Lite'),
                       dict(model='Omni 1.1 Flash'), dict(option='A'), dict(film='HOS:012'), dict(kind='runner'),
                       dict(reviewer='gemini'), dict(reviewer='nobody'), dict(ref='')):
            path, body = self.uat(**change)
            with self.subTest(change=change), self.assertRaises(G):
                self.check_uat(path, body)

    def test_style_uat_must_be_j5202_or_later_and_on_origin_main(self):
        for job in ('J5201', 'J4517', 'X5202'):
            path, body = self.uat(job=job)
            with self.subTest(job=job), self.assertRaisesRegex(G, 'style UAT ruling must be'):
                self.check_uat(path, body)
        with self.assertRaisesRegex(G, 'missing style UAT ruling'):
            r8.style_uat_pass(None)
        path, body = self.uat()
        with self.assertRaisesRegex(G, 'differs from origin/main'):
            self.check_uat(path, body, merged=b'{}')
        with patch.object(Path, 'is_file', return_value=True), patch.object(Path, 'read_text', return_value=body.decode()), \
             patch.object(r8.subprocess, 'check_output', side_effect=subprocess.CalledProcessError(128, 'git')):
            with self.assertRaisesRegex(G, 'not on origin/main'):
                r8.style_uat_pass(path)

    def test_style_uat_absent_today_refuses(self):
        """No J5202 ruling exists yet; the gate must refuse rather than pass by default."""
        missing = self.repo / 'jobs/reviews/J5202/STYLE_UAT_RULING.json'
        if not missing.exists():
            with self.assertRaises(G):
                r8.style_uat_pass(missing)


class ModelAndModes(unittest.TestCase):
    def test_retired_and_fallback_models_refuse(self):
        for label in ('Veo 3.1 - Quality', 'Veo 3.1 - Fast', 'Omni 1.1 Flash', 'Veo 3.1 - Lite',
                      'Veo 3.1 - Lite [Lower Priority]', 'Omni 1.2', None):
            with self.assertRaises(G):
                r8.video_model(label)
        self.assertEqual(r8.video_model('Omni 1.2 Flash'), 'Omni 1.2 Flash')

    def test_still_mode_absent(self):
        for mode in ('still', 'image', '', None):
            with self.assertRaisesRegex(G, 'still mode refused'):
                r8.video_only(mode)
        with self.assertRaises(G):
            r8.main(['--mode', 'still'])

    def test_default_is_dry_run_and_creates_nothing(self):
        with patch.object(r8.p1.SharedFlowAccounting, 'peek_readonly', return_value=dict(pending=[], liability=0)), \
             patch.object(r8, 'run') as run, patch('builtins.print'):
            for argv in ([], ['--dry-run'], ['--row', '65']):
                result = r8.main(argv)
                self.assertEqual((result['create_clicks'], result['spend_credits'], result['generation_armed']), (0, 0, False))
            run.assert_not_called()
        self.assertEqual(list(r8.main.__defaults__ or ()), [None])

    def test_live_needs_a_row_and_arming(self):
        with patch.object(r8, 'run') as run, self.assertRaisesRegex(G, 'exactly one --row'):
            r8.main(['--live'])
        run.assert_not_called()
        with self.assertRaises(SystemExit), patch('sys.stderr'):
            r8.main(['--live', '--row', '63'])
        board = r8.load_board()
        with patch.object(r8, 'gates') as gates:
            with self.assertRaisesRegex(G, 'not armed: pass --live'):
                r8.run(board, 10, None, None, maker='claudecode', live=False)
            with patch.dict(os.environ, {'HOS013_J4861_R8_SUBMIT': '0'}), self.assertRaisesRegex(G, 'submit not armed'):
                r8.run(board, 10, None, None, maker='claudecode', live=True)
            with patch.dict(os.environ, {'HOS013_J4861_R8_SUBMIT': '1'}), self.assertRaisesRegex(G, 'worker identity'):
                r8.run(board, 10, None, None, maker=None, live=True)
            gates.assert_not_called()

    def test_each_gate_failure_stops_run_before_any_flow_or_ledger(self):
        board = r8.load_board()
        for failing in ('board_pass', 'runner_pass', 'style_uat_pass'):
            mocks = {name: patch.object(r8, name) for name in ('board_pass', 'runner_pass', 'style_uat_pass')}
            started = {name: m.start() for name, m in mocks.items()}
            started[failing].side_effect = G(f'{failing} refused')
            try:
                with patch.dict(os.environ, {'HOS013_J4861_R8_SUBMIT': '1'}), \
                     patch.object(r8.p1, 'SharedFlowAccounting') as acct, patch.object(r8, 'prepare_archive') as arch, \
                     self.assertRaisesRegex(G, f'{failing} refused'):
                    r8.run(board, 65, Path('rp.json'), Path('uat.json'), maker='claudecode', live=True)
                acct.assert_not_called(); arch.assert_not_called()
            finally:
                for m in mocks.values():
                    m.stop()
        # The real style gate refuses today (no J5202 ruling) even with the other two mocked.
        with patch.dict(os.environ, {'HOS013_J4861_R8_SUBMIT': '1'}), patch.object(r8, 'runner_pass'), \
             patch.object(r8.p1, 'SharedFlowAccounting') as acct, self.assertRaises(G):
            r8.run(board, 10, Path('rp.json'), None, maker='claudecode', live=True)
        acct.assert_not_called()


class Budget(unittest.TestCase):
    def shared(self, **kw):
        return dict(pending=[], reservations={}, charges={}, liability=0) | kw

    def test_pass_at_the_floor_edge(self):
        self.assertTrue(r8.budget(self.shared(), 10, 3024))
        self.assertTrue(r8.budget(self.shared(liability=48), 58, 3072))

    def test_fail_paths(self):
        cases = [(self.shared(), 3023), (self.shared(liability=48), 3071), (self.shared(pending=['x']), 9000),
                 (self.shared(charges={'HOS013_R10_T3_VIDEO': {}}), 9000),
                 (self.shared(reservations={'HOS013_R10_T3': dict(cap=24, film='HOS:013', active=False)}), 9000),
                 (self.shared(reservations={'HOS013_R10_T3': dict(cap=24, film='HOS:013', active=True)}), 9000),
                 (self.shared(), None), (self.shared(), '9000'), (self.shared(), 9000.0), (self.shared(), True)]
        for shared, live in cases:
            with self.subTest(shared=shared, live=live), self.assertRaises(G):
                r8.budget(shared, 10, live)

    def test_total_cap_120_across_rows(self):
        held = {r8.reservation(n): dict(cap=24, film='HOS:013', active=False) for n in (58, 61, 64, 65)}
        self.assertTrue(r8.budget(self.shared(reservations=held), 10, 9000))
        held = {r8.reservation(n): dict(cap=30, film='HOS:013', active=False) for n in (58, 61, 64, 65)}
        with self.assertRaisesRegex(G, '120 credits'):
            r8.budget(self.shared(reservations=held), 10, 9000)


class Create(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.state = self.dir / 'state'
        self.board = r8.load_board()
        self.frame = self.dir / 'P06_07_key_in_lock_t1.png'
        self.frame.write_bytes(b'start')
        self.prompt = r8.board_row(self.board, 65)['prompt_retake']
        self.ui = dict(balances=[5000])
        self.ready = [True, True]
        for name, kw in (('cutoff', {}), ('start_frame', dict(return_value=r8.ROWS[65]['still_sha'])),
                         ('attached_identity', dict(return_value=dict(src='blob:x', evidence={'distance': 0.5})))):
            p = patch.object(r8, name, **kw); p.start(); self.addCleanup(p.stop)
        for name, kw in (('video_evidence', dict(return_value=({'raw': 1}, self.ui))), ('frame_settings', {}), ('video_settings', {})):
            p = patch.object(r8.r7, name, **kw); p.start(); self.addCleanup(p.stop)
        for name, kw in (('read_live_balance', dict(return_value=5000)),
                         ('_extract_trusted_click_target', dict(side_effect=lambda t: (t['x'], t['y']) if t else None))):
            p = patch.object(r8.p1, name, **kw); p.start(); self.addCleanup(p.stop)
        self.page = Mock()
        self.page.evaluate.side_effect = self.evaluate

    def evaluate(self, script, *args):
        if script == r8.r7.PROMPT_JS:
            return self.prompt
        if script == r8.r7.VIDEO_EVIDENCE_JS:
            return dict(ready=self.ready.pop(0), target=dict(x=10, y=20))
        return {}

    def test_one_click_writes_intent_reserve_and_charge(self):
        with r8.p1.SharedFlowAccounting(self.dir / 'shared') as acct:
            record = r8.create(self.page, acct, self.board, 65, self.state, maker='claudecode', frame=self.frame)
            self.page.mouse.click.assert_called_once_with(10, 20)
            snap = acct.snapshot()
            self.assertEqual(snap['reservations']['HOS013_R65_T2']['cap'], 24)
            self.assertEqual(snap['charges']['HOS013_R65_T2_VIDEO']['amount'], 24)
            self.assertFalse(record['keep'])
            self.assertEqual((record['row'], record['take'], record['maker']), (65, 2, 'claudecode'))
            self.assertEqual(record['prompt_sha256'], r8.ROWS[65]['prompt_sha'])
            self.assertTrue((self.state / 'r65_video_t2.intent.json').is_file())
            self.assertTrue((self.state / 'r65_video_t2.clicked.json').is_file())
            # One take per row: a second Create for the same row refuses without clicking.
            self.ready = [True, True]
            with self.assertRaises(G):
                r8.create(self.page, acct, self.board, 65, self.state, maker='claudecode', frame=self.frame)
            self.page.mouse.click.assert_called_once()

    def test_drift_after_intent_releases_and_never_clicks(self):
        self.ready = [True, False]
        with r8.p1.SharedFlowAccounting(self.dir / 'shared') as acct:
            with self.assertRaisesRegex(G, 'UI drift after intent'):
                r8.create(self.page, acct, self.board, 65, self.state, maker='claudecode', frame=self.frame)
            self.page.mouse.click.assert_not_called()
            snap = acct.snapshot()
            self.assertFalse(snap['reservations']['HOS013_R65_T2']['active'])
            self.assertTrue((self.state / 'r65_video_t2.not_submitted.json').is_file())
            self.assertTrue((self.state / 'r65_video_t2.intent.json').is_file())  # never erased
            self.ready = [True, True]
            with self.assertRaises(G):  # uncertain/failed intent never resubmits
                r8.create(self.page, acct, self.board, 65, self.state, maker='claudecode', frame=self.frame)
            self.page.mouse.click.assert_not_called()

    def test_floor_or_price_failure_never_reserves(self):
        with r8.p1.SharedFlowAccounting(self.dir / 'shared') as acct:
            self.ui['balances'] = [3023]
            with self.assertRaisesRegex(G, '3,000 floor'):
                r8.create(self.page, acct, self.board, 65, self.state, maker='claudecode', frame=self.frame)
            r8.r7.video_evidence.side_effect = G('price is not 24 credits')
            with self.assertRaisesRegex(G, '24 credits'):
                r8.create(self.page, acct, self.board, 65, self.state, maker='claudecode', frame=self.frame)
            self.assertEqual(acct.snapshot()['reservations'], {})
            self.page.mouse.click.assert_not_called()
            self.assertFalse((self.state / 'r65_video_t2.intent.json').exists())

    def test_wrong_prompt_or_maker_refuses_before_ledger(self):
        with r8.p1.SharedFlowAccounting(self.dir / 'shared') as acct:
            self.prompt = 'wrapped ' + self.prompt
            with self.assertRaises(G):
                r8.create(self.page, acct, self.board, 65, self.state, maker='claudecode', frame=self.frame)
            self.prompt = r8.board_row(self.board, 65)['prompt_retake']
            with self.assertRaises(G):
                r8.create(self.page, acct, self.board, 65, self.state, maker='someone', frame=self.frame)
            self.assertEqual(acct.snapshot()['reservations'], {})
            self.page.mouse.click.assert_not_called()

    def test_abandoned_row_refuses(self):
        self.state.mkdir()
        (self.state / 'r65_video_t2.abandoned.json').write_text('{}')
        with r8.p1.SharedFlowAccounting(self.dir / 'shared') as acct, self.assertRaisesRegex(G, 'abandoned'):
            r8.create(self.page, acct, self.board, 65, self.state, maker='claudecode', frame=self.frame)


class Frames(unittest.TestCase):
    def test_start_frame_path_and_hash(self):
        board = copy.deepcopy(r8.load_board())
        with tempfile.TemporaryDirectory() as tmp:
            frame = Path(tmp) / r8.ROWS[58]['still']
            frame.write_bytes(b'not the pinned still')
            r8.board_row(board, 58)['stage1']['start_still'] = str(frame)
            with self.assertRaisesRegex(G, 'hash mismatch'):
                r8.start_frame(board, 58, frame)
            with patch.dict(r8.ROWS[58], still_sha=sha(frame)):
                self.assertEqual(r8.start_frame(board, 58, frame), sha(frame))
                with self.assertRaisesRegex(G, 'missing row 58 start frame'):
                    r8.start_frame(board, 58, Path(tmp) / 'other.png')
                with self.assertRaises(G):
                    r8.start_frame(board, 58, None)

    def test_lookalikes_are_the_folders_other_stills(self):
        with tempfile.TemporaryDirectory() as tmp:
            names = ['A_t1.png', 'A_t1.armed.png', 'B_t1.png', '._B_t1.png', 'C_t1.png']
            for name in names:
                (Path(tmp) / name).write_bytes(b'x')
            got = [p.name for p in r8.lookalikes('video', Path(tmp) / 'A_t1.png')]
            self.assertEqual(got, ['B_t1.png', 'C_t1.png'])
            with self.assertRaises(G):
                r8.lookalikes('still', Path(tmp) / 'A_t1.png')

    def test_identity_uses_retake7_check_with_this_look_alike_set_and_restores(self):
        original = r8.r7.lookalikes
        seen = {}
        def fake(page, mode, approved, *, src=None):
            seen['fn'] = r8.r7.lookalikes
            return 'ok'
        with patch.object(r8.r7, 'attached_identity', side_effect=fake):
            self.assertEqual(r8.attached_identity(Mock(), 'video', Path('x.png')), 'ok')
        self.assertIs(seen['fn'], r8.lookalikes)
        self.assertIs(r8.r7.lookalikes, original)


class Ledger(unittest.TestCase):
    def test_intent_once_is_exclusive(self):
        with tempfile.TemporaryDirectory() as tmp:
            r8.intent_once(Path(tmp), 10, {'a': 1})
            with self.assertRaisesRegex(G, 'never retry'):
                r8.intent_once(Path(tmp), 10, {'a': 2})
            self.assertEqual(json.loads((Path(tmp) / 'r10_video_t3.intent.json').read_text()), {'a': 1})

    def test_abandon_needs_a_written_chief_decision_and_unspent_reserve(self):
        board = r8.load_board()
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            decision = tmp / 'd.json'
            good = dict(status='ABANDON', kind='reservation', row=61, row_id=r8.ROWS[61]['row_id'], take=2,
                        board_sha256=r8.BOARD_SHA, ref='J9999', by='gemini')
            for change in (dict(status='KEEP'), dict(row=58), dict(take=3), dict(by='x'), dict(ref='')):
                decision.write_text(json.dumps(good | change))
                with self.assertRaises(G):
                    r8.abandon(board, 61, decision, state=tmp)
            decision.write_text(json.dumps(good))
            with patch.object(r8.p1, 'shared_flow_state_dir', return_value=tmp / 'shared', create=True):
                acct_cls = r8.p1.SharedFlowAccounting
                with patch.object(r8.p1, 'SharedFlowAccounting', lambda: acct_cls(tmp / 'shared')):
                    with self.assertRaisesRegex(G, 'no active reservation'):
                        r8.abandon(board, 61, decision, state=tmp)
                    with acct_cls(tmp / 'shared') as a:
                        a.reserve('HOS013_R61_T2', 'HOS:013', 24, live=5000, floor=3000)
                    r8.abandon(board, 61, decision, state=tmp)
                    self.assertTrue((tmp / 'r61_video_t2.abandoned.json').is_file())


if __name__ == '__main__':
    unittest.main()
