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


class VeoLitePromptPillOrder(unittest.TestCase):
    """J5252 Defect 1: configure_veo_settings must try prompt Settings trigger first."""

    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT / '04_Audio/tools'))
        import orbit_flow_veo_ui as flow
        cls.flow = flow

    def test_configure_veo_settings_uses_prompt_pill_first_for_veo_lite(self):
        from unittest.mock import patch
        events = []
        page = Mock()
        page.keyboard = Mock()
        with patch.object(self.flow, 'dismiss_banners', side_effect=lambda _: events.append('dismiss')), \
             patch.object(self.flow, '_ensure_create_prompt_mode', side_effect=lambda _: events.append('create_mode')), \
             patch.object(self.flow, '_prompt_settings_popover_open', return_value=False), \
             patch.object(self.flow, '_has_prompt_settings_pill', return_value=True), \
             patch.object(self.flow, '_open_prompt_settings_pill', side_effect=lambda _: events.append('open_pill')), \
             patch.object(self.flow, '_select_video_tab', side_effect=lambda _: events.append('video_tab')), \
             patch.object(self.flow, '_select_veo_from_dropdown', side_effect=lambda p, m, **kw: events.append(('dropdown', m, kw)) or m), \
             patch.object(self.flow, '_set_video_aspect_and_outputs', side_effect=lambda p, **kw: events.append(('aspect', kw))), \
             patch.object(self.flow, '_lock_veo_in_agent_settings', side_effect=AssertionError('top-right Settings / Agent drawer must not run first')) as agent_lock, \
             patch.object(self.flow, '_open_agent_settings_drawer', side_effect=AssertionError('top-right Settings must not be clicked')) as agent_drawer:
            self.flow.configure_veo_settings(
                page,
                model='Veo 3.1 - Lite',
                frames_mode=True,
                aspect='16:9',
                duration_s=8,
                resolution='720p',
                allow_omni=False,
            )
        agent_lock.assert_not_called()
        agent_drawer.assert_not_called()
        self.assertEqual(
            [e[0] if isinstance(e, tuple) else e for e in events],
            ['dismiss', 'create_mode', 'open_pill', 'video_tab', 'dropdown', 'aspect'],
        )
        page.keyboard.press.assert_called_once_with('Escape')

    def test_configure_veo_settings_falls_back_to_agent_drawer_only_when_pill_absent(self):
        from unittest.mock import patch
        page = Mock()
        with patch.object(self.flow, 'dismiss_banners'), \
             patch.object(self.flow, '_ensure_create_prompt_mode'), \
             patch.object(self.flow, '_prompt_settings_popover_open', return_value=False), \
             patch.object(self.flow, '_has_prompt_settings_pill', return_value=False), \
             patch.object(self.flow, '_open_prompt_settings_pill') as open_pill, \
             patch.object(self.flow, '_lock_veo_in_agent_settings', return_value='Veo 3.1 - Lite') as agent_lock:
            self.flow.configure_veo_settings(
                page, model='Veo 3.1 - Lite', aspect='16:9', duration_s=8, allow_omni=False
            )
        open_pill.assert_not_called()
        agent_lock.assert_called_once()

    def test_open_prompt_settings_pill_prefers_settings_trigger_and_verifies_open(self):
        import json
        import subprocess

        def run_node(js, state):
            script = r'''
const inp = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const fn = eval('(' + inp.js + ')');
const mk = (o) => ({
  innerText: o.text || '',
  disabled: !!o.disabled,
  getAttribute: (k) => k === 'aria-label' ? (o.aria || null) : k === 'role' ? (o.role || null) : k === 'aria-disabled' ? (o.ariaDisabled || null) : null,
  getBoundingClientRect: () => o.rect || { left: 0, top: 0, x: 0, y: 0, width: 80, height: 24 },
});
const nodes = (inp.state.nodes || []).map(mk);
global.getComputedStyle = () => ({ visibility: 'visible', display: 'block' });
global.document = {
  querySelectorAll: (q) => {
    if (q === 'button') return nodes.filter((n, i) => (inp.state.nodes[i].tag || 'button') === 'button');
    if (q === 'button[aria-label="Select model family"]') {
      return nodes.filter((n, i) => (inp.state.nodes[i].tag || 'button') === 'button' && n.getAttribute('aria-label') === 'Select model family');
    }
    if (q.includes('role=tab') || q.includes('role=radio')) {
      return nodes.filter((n) => ['tab', 'radio'].includes(n.getAttribute('role')));
    }
    return [];
  }
};
process.stdout.write(JSON.stringify({ result: fn() }));
'''
            out = subprocess.check_output(
                ['node', '-e', script],
                input=json.dumps({'js': js, 'state': state}).encode(),
            )
            return json.loads(out)['result']

        # Case 1: distracting crop_16_9 button comes BEFORE Settings trigger; must click Settings trigger and verify open.
        state = {
            'nodes': [
                {'text': 'settings_2', 'aria': 'Settings', 'rect': {'x': 900, 'y': 10, 'width': 40, 'height': 40}},
                {'text': 'crop_16_9 distractor', 'rect': {'x': 50, 'y': 50, 'width': 120, 'height': 30}},
                {'text': 'Video · 720p · 8s\ncrop_16_9\nx1', 'aria': 'Settings trigger', 'rect': {'x': 400, 'y': 700, 'width': 160, 'height': 40}},
            ]
        }
        clicks = []
        page = Mock()
        page.evaluate.side_effect = lambda js, *_: run_node(js, state)

        def on_click(x, y):
            clicks.append((x, y))
            state['nodes'].append({'text': 'Veo 3.1 - Lite arrow_drop_down', 'aria': 'Select model family', 'rect': {'x': 400, 'y': 500, 'width': 180, 'height': 36}})

        page.mouse.click.side_effect = on_click
        self.flow._open_prompt_settings_pill(page)
        self.assertEqual(clicks, [(480.0, 720.0)])

        # Case 2: already open -> does not click again (won't toggle closed).
        self.flow._open_prompt_settings_pill(page)
        self.assertEqual(len(clicks), 1)

        # Case 3: click intercepted by backdrop -> popover never opens -> RuntimeError.
        blocked_state = {
            'nodes': [
                {'text': 'Video · 720p · 8s\ncrop_16_9\nx1', 'aria': 'Settings trigger', 'rect': {'x': 400, 'y': 700, 'width': 160, 'height': 40}},
            ]
        }
        blocked_page = Mock()
        blocked_page.evaluate.side_effect = lambda js, *_: run_node(js, blocked_state)
        with self.assertRaisesRegex(RuntimeError, 'popover did not open'):
            self.flow._open_prompt_settings_pill(blocked_page)
        blocked_page.mouse.click.assert_called_once_with(480.0, 720.0)


class VeoLiteLiveResolution(unittest.TestCase):
    """J5252 Defect 2: Veo 3.1 - Lite Settings trigger 720p fallback vs strict Omni overlay 720p."""

    def setUp(self):
        self.lite_row = dict(model='Veo 3.1 - Lite', max_credits=5)
        self.omni_row = dict(model='Omni 1.2 Flash', max_credits=24)
        self.entitlement = dict(
            account_sha256=runner.base.REQUIRED_ACCOUNT_SHA256,
            ultra=True,
            balance=22452,
            read_at='2026-12-09T17:01:42Z',
            monotonic=runner.time.monotonic(),
        )
        self.lite_raw = dict(
            host='flow.google.com',
            models=['Veo 3.1 - Lite'],
            outputs=['x1'],
            aspects=['16:9'],
            durations=['8s'],
            resolution=[],
            resolution_controls=[],
            trigger_resolution=['720p'],
            omni_lengths=[],
            prices=['Generating will use 5 credits'],
            ultra=False,
            create_count=1,
            accounts=[runner.base.REQUIRED_ACCOUNT_SHA256],
            balances=[],
        )
        self.omni_raw = dict(
            host='flow.google.com',
            models=['Omni 1.2 Flash'],
            outputs=['x1'],
            aspects=['16:9'],
            durations=[],
            resolution=['720p'],
            resolution_controls=['360p', '720p'],
            trigger_resolution=['720p'],
            omni_lengths=[dict(value=5, min=0, max=12, raw=['0', '12', '5'], disabled=False, displayed_s=[8], labels=[8])],
            prices=['Generating will use 24 credits'],
            ultra=False,
            create_count=1,
            accounts=[runner.base.REQUIRED_ACCOUNT_SHA256],
            balances=[],
        )

    def test_validate_ui_accepts_live_veo_lite_trigger_720p(self):
        bal, clean = runner.validate_ui(self.lite_raw, self.lite_row, entitlement=self.entitlement)
        self.assertEqual(bal, 22452)
        self.assertEqual(clean['trigger_resolution'], ['720p'])
        self.assertEqual(clean['resolution'], [])
        # Also still accepts checked overlay 720p radio if Flow adds one later.
        bal2, _ = runner.validate_ui(
            dict(self.lite_raw, resolution=['720p'], resolution_controls=['360p', '720p'], trigger_resolution=[]),
            self.lite_row,
            entitlement=self.entitlement,
        )
        self.assertEqual(bal2, 22452)

    def test_validate_ui_refuses_bad_lite_trigger_or_non_720p_controls(self):
        bad_cases = [
            {'trigger_resolution': []},
            {'trigger_resolution': ['360p']},
            {'trigger_resolution': ['1080p']},
            {'trigger_resolution': ['720p', '360p']},
            {'trigger_resolution': ['AMBIGUOUS']},
            {'resolution_controls': ['360p']},
            {'resolution_controls': ['360p', '720p']},
            {'resolution_controls': ['1080p']},
            {'resolution_controls': None},
            {'resolution': ['360p']},
            {'resolution': ['1080p']},
        ]
        for changes in bad_cases:
            with self.subTest(changes=changes), self.assertRaises(runner.GuardError):
                runner.validate_ui(dict(self.lite_raw, **changes), self.lite_row, entitlement=self.entitlement)

    def test_omni_still_requires_overlay_720p_even_when_trigger_shows_720p(self):
        bal, _ = runner.validate_ui(self.omni_raw, self.omni_row, entitlement=self.entitlement)
        self.assertEqual(bal, 22452)
        for changes in (
            {'resolution': [], 'resolution_controls': [], 'trigger_resolution': ['720p']},
            {'resolution': ['360p'], 'trigger_resolution': ['720p']},
        ):
            with self.subTest(changes=changes), self.assertRaises(runner.GuardError):
                runner.validate_ui(dict(self.omni_raw, **changes), self.omni_row, entitlement=self.entitlement)

    def test_live_js_probe_veo_lite_and_omni_resolution_and_trigger(self):
        import json
        import subprocess

        def probe(nodes, body, sliders=(), labels=()):
            script = r'''
const inp = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const fn = eval('(' + inp.js + ')');
const hit = {};
const mk = (o) => ({
  innerText: o.text || '',
  disabled: !!o.disabled,
  value: o.value, min: o.min, max: o.max,
  parentElement: o.parentText ? { parentElement: { innerText: o.parentText } } : null,
  getAttribute: (k) => {
    if (k === 'aria-label') return o.aria || null;
    if (k === 'role') return o.role || null;
    if (k === 'aria-checked') return o.checked ? 'true' : (o.role === 'radio' ? 'false' : null);
    if (k === 'aria-selected') return o.selected ? 'true' : null;
    if (k === 'aria-disabled') return o.ariaDisabled ? 'true' : null;
    return null;
  },
  closest: (sel) => o.inside && sel.includes(o.inside) ? {} : null,
  getBoundingClientRect: () => ({ left: 100, top: 100, width: 40, height: 40 }),
  contains: (x) => x === hit,
});
const nodes = inp.nodes.map(mk);
const sliders = inp.sliders.map(mk);
const labels = inp.labels.map(mk);
global.location = { hostname: 'flow.google.com' };
global.innerWidth = 1000; global.innerHeight = 1000;
global.getComputedStyle = () => ({ visibility: 'visible', display: 'block' });
global.document = {
  body: { innerText: inp.body },
  elementFromPoint: () => hit,
  querySelectorAll: (q) => {
    if (q === 'button') return nodes.filter((n, i) => (inp.nodes[i].tag || 'button') === 'button');
    if (q.startsWith('input[')) return sliders;
    if (q === 'div,span') return labels;
    if (q === '[aria-label]') return nodes.filter((n) => n.getAttribute('aria-label'));
    if (q.includes('[aria-selected="true"]')) return nodes.filter((n) => n.getAttribute('aria-selected') === 'true' || n.getAttribute('aria-checked') === 'true');
    if (q.includes('[role="radio"]')) return nodes.filter((n) => ['radio', 'tab', 'menuitemradio'].includes(n.getAttribute('role')));
    return [];
  }
};
const ev = fn(null);
const check = fn(ev);
process.stdout.write(JSON.stringify({ ev, check }));
'''
            return json.loads(subprocess.check_output(
                ['node', '-e', script],
                input=json.dumps({'js': runner.EVIDENCE_JS, 'nodes': nodes, 'body': body, 'sliders': sliders, 'labels': labels}).encode(),
            ))

        # Exact post-5-Dec Veo 3.1 - Lite DOM from MINI_DOM_VEO_LITE.json
        base_lite_nodes = [
            {'role': 'radio', 'text': 'videocam Video', 'checked': True},
            {'role': 'radio', 'text': 'crop_free Frames', 'checked': True},
            {'role': 'radio', 'text': 'crop_16_9 16:9', 'checked': True},
            {'aria': 'Select model family', 'text': 'Veo 3.1 - Lite arrow_drop_down'},
            {'role': 'radio', 'text': '4s', 'checked': False},
            {'role': 'radio', 'text': '6s', 'checked': False},
            {'role': 'radio', 'text': '8s', 'checked': True},
            {'role': 'radio', 'text': 'x1', 'checked': True},
            {'aria': 'Settings trigger', 'text': 'Video · 720p · 8s\ncrop_16_9\nx1'},
            {'text': 'Create'},
        ]
        lite_body = 'Generating will use 5 credits\n'
        out = probe(base_lite_nodes, lite_body)
        ev = dict(out['ev'], accounts=[runner.base.REQUIRED_ACCOUNT_SHA256])
        self.assertEqual(ev['resolution'], [])
        self.assertEqual(ev['resolution_controls'], [])
        self.assertEqual(ev['trigger_resolution'], ['720p'])
        self.assertEqual(ev['durations'], ['8s'])
        self.assertEqual(ev['prices'], ['Generating will use 5 credits'])
        self.assertTrue(out['check']['ready'])
        self.assertEqual(runner.validate_ui(ev, self.lite_row, entitlement=self.entitlement)[0], 22452)

        # Gallery tile button showing 1080p must not pollute overlay resolution_controls.
        with_gallery = probe(base_lite_nodes + [{'text': '1080p', 'inside': 'flow-image-tile'}], lite_body)
        self.assertEqual(with_gallery['ev']['resolution_controls'], [])
        runner.validate_ui(dict(with_gallery['ev'], accounts=[runner.base.REQUIRED_ACCOUNT_SHA256]), self.lite_row, entitlement=self.entitlement)

        # Trigger showing 360p -> refused.
        bad_360 = [dict(n, text='Video · 360p · 8s\ncrop_16_9\nx1') if n.get('aria') == 'Settings trigger' else n for n in base_lite_nodes]
        ev_360 = dict(probe(bad_360, lite_body)['ev'], accounts=[runner.base.REQUIRED_ACCOUNT_SHA256])
        self.assertEqual(ev_360['trigger_resolution'], ['360p'])
        with self.assertRaises(runner.GuardError):
            runner.validate_ui(ev_360, self.lite_row, entitlement=self.entitlement)

        # Duplicate Settings trigger -> AMBIGUOUS -> refused.
        dup_trigger = base_lite_nodes + [{'aria': 'Settings trigger', 'text': 'Video · 720p · 8s'}]
        ev_dup = dict(probe(dup_trigger, lite_body)['ev'], accounts=[runner.base.REQUIRED_ACCOUNT_SHA256])
        self.assertEqual(ev_dup['trigger_resolution'], ['AMBIGUOUS'])
        with self.assertRaises(runner.GuardError):
            runner.validate_ui(ev_dup, self.lite_row, entitlement=self.entitlement)

        # Visible unchecked 360p radio in overlay -> resolution_controls=['360p'] -> refused.
        with_360_radio = base_lite_nodes + [{'role': 'radio', 'text': '360p', 'checked': False}]
        ev_360_radio = dict(probe(with_360_radio, lite_body)['ev'], accounts=[runner.base.REQUIRED_ACCOUNT_SHA256])
        self.assertEqual(ev_360_radio['resolution_controls'], ['360p'])
        with self.assertRaises(runner.GuardError):
            runner.validate_ui(ev_360_radio, self.lite_row, entitlement=self.entitlement)

        # Omni with trigger showing 720p but unchecked overlay radio -> still refused.
        omni_nodes = [
            {'role': 'radio', 'text': 'crop_16_9 16:9', 'checked': True},
            {'aria': 'Select model family', 'text': 'Omni 1.2 Flash arrow_drop_down'},
            {'role': 'radio', 'text': 'x1', 'checked': True},
            {'aria': 'Settings trigger', 'text': 'Video · 720p · 8s\ncrop_16_9\nx1'},
            {'text': 'Create'},
        ]
        omni_out = probe(
            omni_nodes,
            'Generating will use 24 credits\n',
            sliders=[{'aria': 'Length', 'value': '5', 'min': '0', 'max': '12', 'parentText': 'Length\n8s'}],
            labels=[{'text': 'Length 8 sec'}],
        )
        ev_omni = dict(omni_out['ev'], accounts=[runner.base.REQUIRED_ACCOUNT_SHA256])
        self.assertEqual(ev_omni['resolution'], [])
        self.assertEqual(ev_omni['trigger_resolution'], ['720p'])
        with self.assertRaises(runner.GuardError):
            runner.validate_ui(ev_omni, self.omni_row, entitlement=self.entitlement)


for name in [n for n in dir(batch_mod.Batch) if n.startswith('test_')]:
    if not hasattr(P101aSubmission, name) or name not in P101aSubmission.__dict__:
        setattr(P101aSubmission, name, None)

if __name__ == '__main__':
    unittest.main()
