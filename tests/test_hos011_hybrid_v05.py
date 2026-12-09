"""J5251: hybrid runner repointed to J4959 v02 scope / v05 plan. No network, no generation."""
import copy
from pathlib import Path
import sys
import unittest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tests'))
sys.path.insert(0, str(ROOT / '02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project'))
import prepare_hybrid_v01 as prep
import hybrid_runner_v02 as runner
from test_hos011_hybrid_batch import Batch

AFTER = '9c81ee95462df8c0f5c72601bfe19229c756bd2f429dbbfdcfc07f3e7dce9bed'

class Repoint(unittest.TestCase):
    def setUp(self):
        self.v04 = prep.read(prep.HERE / 'PICTURE_PLAN_v04.json')
        self.v05 = prep.read(prep.HERE / 'PICTURE_PLAN_v05.json')
        self.correction = prep.read(prep.HERE / prep.CORRECTION)
    def test_runner_points_at_v02_scope(self):
        self.assertEqual(runner.SCOPE.name, 'HYBRID_SCOPE_v02_J4959.json')
    def test_build_reproduces_v02_scope(self):
        scope, built = prep.read(runner.SCOPE), prep.build()
        self.assertEqual(scope['rows'], built['rows'])
        self.assertEqual(scope['pins'], built['pins'])
        self.assertEqual(len(built['rows']), 67)
        self.assertEqual(len(built['free_row_ids']), 26)
        self.assertEqual(sum(r['model'] == 'Veo 3.1 - Lite' for r in built['rows']), 38)
        self.assertEqual(sum(r['model'] == 'Omni 1.2 Flash' for r in built['rows']), 29)
        self.assertEqual(sum(r['max_credits'] for r in built['rows']), 886)
        self.assertEqual(built['caps']['pilot_credits'], 58)
        self.assertEqual(built['caps']['remaining_credits'], 828)
        self.assertFalse(built['generation_authorized'])
        row = next(r for r in built['rows'] if r['row_id'] == 'P1:01a')
        self.assertEqual(row['prompt_sha256'], AFTER)
        self.assertNotIn('parts/part-01_plates_v04.json', built['pins'])
        self.assertIn('parts/part-01_plates_v05.json', built['pins'])
    def test_other_66_prompts_match_pass1(self):
        historical = {r['row_id']: r for r in prep.read(prep.HERE / 'PASS1_SCOPE_J3736.json')['rows']}
        rows = [r for r in prep.build()['rows'] if r['row_id'] != 'P1:01a']
        self.assertEqual(len(rows), 66)
        for r in rows:
            self.assertEqual(r['prompt_sha256'], historical[r['row_id']]['prompt_sha256'])
    def test_correction_valid(self):
        prep.validate_correction(self.v04, self.v05, self.correction)
    def test_v04_snaps_open_refused_as_v05(self):
        with self.assertRaises(prep.GuardError):
            prep.validate_correction(self.v04, copy.deepcopy(self.v04) | {'plan_version': 'v05'}, self.correction)
    def test_extra_prompt_edit_refused(self):
        row = next(r for r in self.v05['rows'] if r['row_id'] == 'P1:01a')
        row['prompt'] = row['prompt'].replace('push-in', 'pull-out')
        with self.assertRaises(prep.GuardError):
            prep.validate_correction(self.v04, self.v05, self.correction)
    def test_other_row_drift_refused(self):
        self.v05['rows'][5]['prompt'] += ' extra'
        with self.assertRaises(prep.GuardError):
            prep.validate_correction(self.v04, self.v05, self.correction)
    def test_runner_prompts_hash_to_scope(self):
        prompts = {r['row_id']: r['prompt'] for r in self.v05['rows']}
        for r in prep.read(runner.SCOPE)['rows']:
            self.assertEqual(prep.prompt_hash(prompts[r['row_id']]), r['prompt_sha256'])

class P101aSubmission(Batch):
    """The live editor must carry the corrected v05 prompt; stale v04 text is refused before Create."""
    def test_v05_prompt_submitted(self):
        self.run_batch()
        prompt = self.flow.generate_clip.call_args.args[1]
        self.assertIn('already-open', prompt)
        self.assertNotIn('snaps open', prompt)
        self.assertEqual(prep.prompt_hash(prompt), AFTER)
    def test_v04_editor_text_refused(self):
        stale = next(r['prompt'] for r in runner.read(runner.HERE / 'PICTURE_PLAN_v04.json')['rows'] if r['row_id'] == 'P1:01a')
        self.flow._editor_prompt_text = lambda _: stale
        with self.assertRaises(runner.GuardError):
            self.run_batch()
        self.page.mouse.click.assert_not_called()

for name in [n for n in dir(Batch) if n.startswith('test_')]:
    if not hasattr(P101aSubmission, name) or name not in P101aSubmission.__dict__:
        setattr(P101aSubmission, name, None)

if __name__ == '__main__':
    unittest.main()
