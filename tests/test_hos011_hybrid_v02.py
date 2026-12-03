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
                        omni_lengths=[dict(value=5,min=0,max=7,displayed_s=[8])],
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

    def test_settings_reopened_after_balance_menu(self):
        events = []
        page = Mock()
        page.evaluate.side_effect = lambda *_: events.append('probe') or self.raw
        with patch.object(runner.base, 'read_live_balance', side_effect=lambda _: events.append('balance-menu') or 24), \
             patch.object(runner.base, '_open_settings_trigger_if_needed', side_effect=lambda _: events.append('reopen-settings') or True):
            raw, live, _ = runner.read_configured_ui(page, self.row)
        self.assertEqual(events, ['balance-menu', 'reopen-settings', 'probe'])
        self.assertEqual(live, 24)

    def test_overlay_still_closed_refuses(self):
        page = Mock()
        page.evaluate.return_value = dict(self.raw, models=[], outputs=[], prices=[])
        with patch.object(runner.base, 'read_live_balance', return_value=24), \
             patch.object(runner.base, '_open_settings_trigger_if_needed', return_value=False), \
             self.assertRaises(runner.GuardError):
            runner.read_configured_ui(page, self.row)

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
        for changes in ({'value': 4}, {'min': 3}, {'displayed_s': []}, {'displayed_s': [7]}, {'displayed_s': [8, 7]}):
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

    def test_checkpoint_cannot_submit_even_when_armed(self):
        with patch.dict('os.environ', {'HOS011_HYBRID_SUBMIT': '1'}), \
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
Object.assign(slider,{value:'5',min:'0',max:'7',parentElement:{parentElement:{innerText:'Length\n8s'}}});
global.location={hostname:'flow.google.com'};global.innerWidth=1000;global.innerHeight=1000;
global.getComputedStyle=()=>({visibility:'visible',display:'block'});
global.document={body:{innerText:'ULTRA\nGenerating will use 24 credits\n'},elementFromPoint:()=>hit,
 querySelectorAll:q=>q==='button'?nodes:q.startsWith('input[')?[slider]:q.includes('[aria-selected')?nodes.filter(n=>n.getAttribute('aria-selected')==='true'):[]};
const ev=fn(null);const target=fn(ev);
// A trigger labelled 720p cannot substitute for missing selected resolution.
nodes[3].getAttribute=()=>null;nodes[4].innerText='Video 720p 8s';
const missing=fn(null);
process.stdout.write(JSON.stringify({ev,target,missing}));
'''
        value=json.loads(subprocess.check_output(['node','-e',script],input=json.dumps({'js':runner.EVIDENCE_JS}).encode()))
        self.assertEqual(value['ev']['omni_lengths'],[dict(value=5,min=0,max=7,displayed_s=[8])])
        self.assertEqual(value['ev']['durations'],[])
        self.assertEqual(value['ev']['resolution'],['720p'])
        self.assertTrue(value['target']['ready'])
        self.assertEqual(value['missing']['resolution'],[])
