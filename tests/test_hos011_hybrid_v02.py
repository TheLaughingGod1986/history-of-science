"""Correction checkpoint: no browser connection, generation or accounting mutation."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project'))
import hybrid_runner_v02 as runner

class Corrections(unittest.TestCase):
    def setUp(self):
        self.row = dict(model='Omni 1.2 Flash', max_credits=24)
        self.raw = dict(host='flow.google.com', models=['Omni 1.2 Flash'], outputs=['x1'],
                        aspects=['16:9'], durations=[], resolution=['720p'], ultra=True,
                        omni_lengths=[dict(value=5,min=0,max=12,raw=['0','12','5'],disabled=False,displayed_s=[8],labels=[8])],
                        prices=['Generating will use 24 credits'], create_count=1,
                        accounts=[runner.base.REQUIRED_ACCOUNT_SHA256], balances=[])

    def test_account_menu_balance_fallback(self):
        live, clean = runner.validate_ui(self.raw, self.row, balance=24)
        self.assertEqual(live, 24)
        self.assertEqual(clean['balances'], [24])

    def test_conflicting_or_multiple_balances_refused(self):
        for balances in ([23], [24, 23], [True]):
            with self.subTest(balances=balances), self.assertRaises(runner.base.GuardError):
                runner.validate_ui(dict(self.raw, balances=balances), self.row, balance=24)

    def entitlement(self, **changes):
        return dict(dict(account_sha256=runner.base.REQUIRED_ACCOUNT_SHA256, ultra=True, balance=24,
                         read_at='2026-12-09T00:00:00Z', monotonic=runner.time.monotonic()), **changes)

    def test_settings_reopened_after_balance_menu(self):
        """J4806/J5134: Account-only read -> Settings-only (no backdrop) -> one snapshot."""
        events = []
        page = Mock()
        page.evaluate.side_effect = lambda *_: events.append('probe') or dict(self.raw, ultra=False)
        with patch.object(runner.base, '_read_still_entitlement', side_effect=lambda _: events.append('account') or self.entitlement()), \
             patch.object(runner.base, '_open_settings_trigger_if_needed', side_effect=lambda _: events.append('reopen-settings') or True), \
             patch.object(runner.base, '_overlay_state', side_effect=lambda _: events.append('overlay') or {'backdrops': 0, 'settings': 1}):
            raw, live, clean = runner.read_configured_ui(page, self.row)
        self.assertEqual(events, ['account', 'reopen-settings', 'overlay', 'probe'])
        self.assertEqual(live, 24)
        self.assertTrue(clean['ultra'])

    def test_overlay_still_closed_refuses(self):
        for state in ({'backdrops': 1, 'settings': 1}, {'backdrops': 0, 'settings': 0}, {'backdrops': 0, 'settings': 2}):
            page = Mock()
            page.evaluate.return_value = self.raw
            with self.subTest(state=state), patch.object(runner.base, '_read_still_entitlement', return_value=self.entitlement()), \
                 patch.object(runner.base, '_open_settings_trigger_if_needed', return_value=True), \
                 patch.object(runner.base, '_overlay_state', return_value=state), \
                 self.assertRaises(runner.GuardError):
                runner.read_configured_ui(page, self.row)
            page.evaluate.assert_not_called()

    def test_entitlement_refusals(self):
        raw = dict(self.raw, ultra=False)
        runner.validate_ui(raw, self.row, entitlement=self.entitlement())
        for bad in (self.entitlement(ultra=False), self.entitlement(account_sha256='0' * 64),
                    self.entitlement(monotonic=runner.time.monotonic() - 31), self.entitlement(balance=True), None):
            with self.subTest(bad=bad), self.assertRaises(runner.GuardError):
                runner.validate_ui(raw, self.row, entitlement=bad)
        with self.assertRaises(runner.GuardError):
            runner.validate_ui(dict(raw, ultra=None), self.row, entitlement=self.entitlement())
        with self.assertRaises((runner.GuardError, runner.base.GuardError)):
            runner.validate_ui(dict(raw, balances=[23]), self.row, entitlement=self.entitlement())

    def test_pilot_release_cannot_run_remainder(self):
        runner.phase_allowed({'phases': ['pilot']}, 'pilot')
        with self.assertRaises(runner.GuardError):
            runner.phase_allowed({'phases': ['pilot']}, 'remaining')
        runner.phase_allowed({'phases': ['pilot', 'remaining']}, 'remaining')

    def test_reference_changes_need_separate_approval(self):
        with tempfile.TemporaryDirectory() as d:
            manifest = Path(d) / 'refs.json'
            manifest.write_text('{}')
            value = dict(references_sha256=runner.digest(manifest), rows=['P1:01a'])
            with patch.object(runner, 'approval', return_value=value) as approval:
                runner.reference_approval(Path('pass.json'), manifest, ['P1:01a'])
                approval.assert_called_once_with(Path('pass.json'), 'references')
                with self.assertRaises(runner.GuardError):
                    runner.reference_approval(Path('pass.json'), manifest, ['P2:03a'])
                manifest.write_text('{"changed":true}')
                with self.assertRaises(runner.GuardError):
                    runner.reference_approval(Path('pass.json'), manifest, ['P1:01a'])

    def test_omni_slider_requires_value_and_display(self):
        for changes in ({'value': 4}, {'min': 3}, {'displayed_s': []}, {'displayed_s': [7]}, {'displayed_s': [8, 7]},
                        {'disabled': True}, {'disabled': None}, {'max': 7}, {'raw': ['0', '7', '5']}, {'labels': [9]}, {'labels': [8, 9]}):
            length = dict(self.raw['omni_lengths'][0], **changes)
            with self.subTest(changes=changes), self.assertRaises(runner.GuardError):
                runner.validate_ui(dict(self.raw, omni_lengths=[length]), self.row, balance=24)
        with self.assertRaises(runner.GuardError):
            runner.validate_ui(dict(self.raw, omni_lengths=[]), self.row, balance=24)

    def test_lite_requires_selected_resolution_and_duration(self):
        row = dict(model='Veo 3.1 - Lite', max_credits=5)
        raw = dict(self.raw, models=[row['model']], prices=['Generating will use 5 credits'],
                   durations=['8s'], omni_lengths=[])
        self.assertEqual(runner.validate_ui(raw,row,balance=24)[0],24)
        for changes in ({'resolution': []}, {'resolution': ['1080p']}, {'durations': []},
                        {'durations': ['6s']}, {'omni_lengths': self.raw['omni_lengths']}):
            with self.subTest(changes=changes), self.assertRaises(runner.GuardError):
                runner.validate_ui(dict(raw, **changes),row,balance=24)

    def test_unarmed_cannot_submit(self):
        with patch.dict('os.environ', {}, clear=True), \
             patch.object(runner, 'approval') as approval, self.assertRaises(runner.GuardError):
            runner.run_batch(['P1:01a'], None, None)
        approval.assert_not_called()

if __name__ == '__main__':
    unittest.main()

class BrowserProbe(unittest.TestCase):
    def test_omni_slider_and_selected_resolution_probe(self):
        import json
        import subprocess
        script = r'''
const input=JSON.parse(require('fs').readFileSync(0,'utf8'));
const fn=eval('('+input.js+')');
const hit={};
const node=(text,label,selected=false)=>({innerText:text,disabled:false,
 getAttribute:k=>k==='aria-label'?label:k==='aria-selected'&&selected?'true':null,
 getBoundingClientRect:()=>({left:100,top:100,width:40,height:40}),contains:x=>x===hit});
const nodes=[node('Omni 1.2 Flash','Select model family'),node('x1',null,true),
 node('16:9',null,true),node('720p',null,true),node('Video','Settings trigger'),node('Create',null)];
const slider=node('', 'Length');
Object.assign(slider,{value:'5',min:'0',max:'12',parentElement:{parentElement:{innerText:'Length\n8s'}}});
const lengthLabel=node('Length 8 sec',null);
global.location={hostname:'flow.google.com'};global.innerWidth=1000;global.innerHeight=1000;
global.getComputedStyle=()=>({visibility:'visible',display:'block'});
global.document={body:{innerText:'ULTRA\nGenerating will use 24 credits\n'},elementFromPoint:()=>hit,
 querySelectorAll:q=>q==='button'?nodes:q.startsWith('input[')?[slider]:q==='div,span'?[lengthLabel]:q.includes('[aria-selected')?nodes.filter(n=>n.getAttribute('aria-selected')==='true'):[]};
const ev=fn(null);const target=fn(ev);
// A trigger labelled 720p cannot substitute for missing selected resolution.
nodes[3].getAttribute=()=>null;nodes[4].innerText='Video 720p 8s';
const missing=fn(null);
slider.disabled=true;const disabled=fn(null);slider.disabled=false;
slider.getAttribute=k=>k==='aria-label'?'Length':k==='aria-disabled'?'true':null;const ariaDisabled=fn(null);
process.stdout.write(JSON.stringify({ev,target,missing,disabled,ariaDisabled}));
'''
        value=json.loads(subprocess.check_output(['node','-e',script],input=json.dumps({'js':runner.EVIDENCE_JS}).encode()))
        self.assertEqual(value['ev']['omni_lengths'],[dict(value=5,min=0,max=12,raw=['0','12','5'],disabled=False,displayed_s=[8],labels=[8])])
        self.assertTrue(value['disabled']['omni_lengths'][0]['disabled'])
        self.assertTrue(value['ariaDisabled']['omni_lengths'][0]['disabled'])
        row = dict(model='Omni 1.2 Flash', max_credits=24)
        for bad in (value['disabled'], value['ariaDisabled']):
            with self.assertRaises(runner.GuardError):
                runner.validate_ui(dict(bad, accounts=[runner.base.REQUIRED_ACCOUNT_SHA256], balances=[24]), row)
        self.assertEqual(value['ev']['durations'],[])
        self.assertEqual(value['ev']['resolution'],['720p'])
        self.assertTrue(value['target']['ready'])
        self.assertEqual(value['missing']['resolution'],[])


class PilotApprovalContract(unittest.TestCase):
    def test_j5262_pilot_approval_json_matches_j4641_and_waiver_contract(self):
        here = ROOT / '02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project'
        pilot_approval = runner.read(here / 'J5262_PILOT_APPROVAL_v01.json')
        source_review = runner.read(here / 'J4641_PILOT_REVIEW_v01.json')
        source_manifest = runner.read(here / 'J4640_PILOT_COMPLETE_v02.json')

        self.assertEqual(pilot_approval['kind'], 'pilot')
        self.assertEqual(pilot_approval['status'], 'PASS')
        self.assertEqual(pilot_approval['ref'], 'J5262')
        self.assertEqual(pilot_approval['chief_ruling_ref'], 'J5262')
        self.assertEqual(pilot_approval['reviewer'], source_review['reviewer'])
        self.assertEqual(pilot_approval['producer'], source_review['producer'])
        self.assertNotEqual(pilot_approval['reviewer'], pilot_approval['producer'])
        self.assertEqual(pilot_approval['film'], 'HOS:011')
        self.assertEqual(
            pilot_approval['source_review'],
            '02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J4641_PILOT_REVIEW_v01.json',
        )
        self.assertEqual(
            pilot_approval['source_manifest'],
            '02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J4640_PILOT_COMPLETE_v02.json',
        )
        self.assertEqual(set(pilot_approval['rows']), set(runner.PILOT))

        manifest_by_row = {r['row_id']: r for r in source_manifest['completed_rows']}
        for row_id in runner.PILOT:
            row = pilot_approval['rows'][row_id]
            verdict = source_review['verdicts'][row_id]
            manifest_row = manifest_by_row[row_id]
            self.assertEqual(row['status'], 'KEEP')
            self.assertEqual(verdict['verdict'], 'KEEP')
            self.assertEqual(row['sha256'], verdict['sha256'])
            self.assertEqual(row['sha256'], manifest_row['mp4_sha256'])
            self.assertEqual(row['used_window_s'], verdict['used_window_s'])
            self.assertIs(row['used_window_reviewed'], True)
            self.assertIs(row['motion_input'], False)
            self.assertIs(row['motion_carried_to_j4643_and_ben_watch'], True)

        self.assertIn('J4643', pilot_approval['notes'])
        self.assertIn('J5262', pilot_approval['notes'])

    def test_unmerged_pilot_approval_still_rejected_by_merged_bytes(self):
        unmerged = ROOT / '02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/NOT_MERGED_PILOT_v99.json'
        with self.assertRaises(runner.GuardError):
            runner.approval(unmerged, 'pilot')
