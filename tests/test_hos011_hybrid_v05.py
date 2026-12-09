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
import test_hos011_hybrid_batch as batch_mod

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

class P101aSubmission(batch_mod.Batch):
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

import ast
import os
from unittest.mock import Mock
T7_DIR = ROOT / '02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project'
sys.path.insert(0, str(T7_DIR))


def retake7_frame_slots():
    tree = ast.parse((T7_DIR / '_mint_flow_v01_retake7.py').read_text())
    return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                and getattr(n.targets[0], 'id', '') == 'FRAME_SLOTS_JS')


class Slots(unittest.TestCase):
    """ATTACHMENT_JS over the retake7 J5135/J5183 minimal DOM harness (real Node)."""
    @classmethod
    def setUpClass(cls):
        import test_mint_flow_v01_retake7 as t7test
        name = next(n for n in dir(t7test) if hasattr(getattr(t7test, n), 'slot_dom'))
        cls.h = getattr(t7test, name)('test_j5183_live_populated_start_chip_passes_frames_and_attached')

    def dom(self, cases):
        return self.h.slot_dom(runner.ATTACHMENT_JS, cases)

    def ok(self, value):
        return value.get('frames') is True and value.get('end_empty') is True and bool(value.get('src'))

    def test_frame_slots_identical_to_live_verified_retake7(self):
        self.assertEqual(runner.FRAME_SLOTS_JS, retake7_frame_slots())

    def test_j5180_live_populated_start_chip(self):
        live = self.dom([{'bar': self.h.live_bar()}])[0]
        self.assertEqual(live, {'frames': True, 'end_empty': True, 'src': 'blob:img0'})
        for inside in ('flow-image-tile', 'flow-tile-container', 'flow-grid-tile-container',
                       '.cdk-overlay-pane', '[role="dialog"]'):
            with self.subTest(inside=inside):
                case = {'bar': self.h.live_bar(),
                        'buttons': [dict(self.h.LIVE_CHIP, inside=inside), dict(self.h.SWAP, inside=inside),
                                    dict(self.h.LIVE_EMPTY_END, inside=inside, imgs=1)]}
                self.assertTrue(self.ok(self.dom([case])[0]))

    def test_refusals(self):
        h = self.h
        cases = {
            'populated_end': {'bar': h.live_bar(end=dict(h.LIVE_EMPTY_END, imgs=1))},
            'end_is_chip': {'bar': h.live_bar(end=h.LIVE_CHIP)},
            'empty_start': {'bar': h.live_bar(start={'text': ' Start ', 'cls': 'empty-chip'})},
            'two_start_images': {'bar': h.live_bar(start=dict(h.LIVE_CHIP, imgs=2))},
            'dialog_only': {'buttons': [{'text': 'Start', 'imgs': 1, 'inside': '[role="dialog"]'}, h.LIVE_END]},
            'gallery_only': {'buttons': [{'text': 'Start', 'imgs': 1, 'inside': 'flow-image-tile'}, h.LIVE_END]},
            'overlay_only': {'buttons': [{'text': 'Start', 'imgs': 1, 'inside': '.cdk-overlay-pane'}, h.LIVE_END]},
            'end_with_image': {'buttons': [{'text': 'Start', 'imgs': 1}, {'text': 'End', 'imgs': 1}]},
            'frames_disabled': {'bar': h.live_bar(), 'selected': [{'text': 'crop_free Frames', 'disabled': True}]},
            'ingredients': {'bar': h.live_bar(), 'selected': [{'text': 'Ingredients'}]},
        }
        for name, value in zip(cases, self.dom(list(cases.values()))):
            with self.subTest(case=name):
                self.assertFalse(self.ok(value), value)


class ModelScope(unittest.TestCase):
    """attach_image_to_prompt re-selects Frames with ORBIT_FLOW_VEO_MODEL and no allow_omni."""
    def run_scope(self, model, call):
        flow = types_ns(configure_veo_settings=Mock(return_value='ok'))
        original = flow.configure_veo_settings
        before = os.environ.get('ORBIT_FLOW_VEO_MODEL')
        with runner.model_scope(flow, dict(model=model)):
            self.assertEqual(os.environ['ORBIT_FLOW_VEO_MODEL'], model)
            call(flow)
        self.assertIs(flow.configure_veo_settings, original)
        self.assertEqual(os.environ.get('ORBIT_FLOW_VEO_MODEL'), before)
        return original

    def test_attach_shape_preserves_model_and_allow_omni(self):
        for model, omni in (('Veo 3.1 - Lite', False), ('Omni 1.2 Flash', True)):
            with self.subTest(model=model):
                attach = lambda f: f.configure_veo_settings('page', model=os.environ['ORBIT_FLOW_VEO_MODEL'],
                                                            frames_mode=True, ingredients_mode=False)
                original = self.run_scope(model, attach)
                original.assert_called_once_with('page', model=model, frames_mode=True,
                                                 ingredients_mode=False, allow_omni=omni)

    def test_model_switch_or_allow_omni_drift_refused(self):
        bad = [('Veo 3.1 - Lite', dict(model='Veo 3.1 - Quality')), ('Omni 1.2 Flash', dict(model='Veo 3.1 - Lite')),
               ('Omni 1.2 Flash', dict(model='Omni 1.2 Flash', allow_omni=False)),
               ('Veo 3.1 - Lite', dict(model='Veo 3.1 - Lite', allow_omni=True))]
        for model, kw in bad:
            with self.subTest(model=model, kw=kw), self.assertRaises(runner.GuardError):
                self.run_scope(model, lambda f: f.configure_veo_settings('page', **kw))

    def test_unapproved_model_refused(self):
        with self.assertRaises(runner.GuardError):
            with runner.model_scope(types_ns(configure_veo_settings=Mock()), dict(model='Veo 3.1 - Quality')):
                pass

    def test_env_restored_after_error(self):
        os.environ['ORBIT_FLOW_VEO_MODEL'] = 'sentinel'
        self.addCleanup(os.environ.pop, 'ORBIT_FLOW_VEO_MODEL', None)
        with self.assertRaises(RuntimeError):
            with runner.model_scope(types_ns(configure_veo_settings=Mock()), dict(model='Omni 1.2 Flash')):
                raise RuntimeError('boom')
        self.assertEqual(os.environ['ORBIT_FLOW_VEO_MODEL'], 'sentinel')


def types_ns(**kw):
    import types
    return types.SimpleNamespace(**kw)


for name in [n for n in dir(batch_mod.Batch) if n.startswith('test_')]:
    if not hasattr(P101aSubmission, name) or name not in P101aSubmission.__dict__:
        setattr(P101aSubmission, name, None)

if __name__ == '__main__':
    unittest.main()
