"""No network or generation. Exercise hybrid refusal boundaries and real accounting."""
import copy
import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest
from datetime import datetime, timezone, timedelta

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / '02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project'
sys.path.insert(0, str(HERE))
import prepare_hybrid_v01 as prep
import hybrid_runner_v01 as runner

class Plan(unittest.TestCase):
    def setUp(self):
        self.old = prep.read(HERE / 'PICTURE_PLAN_v03.json')
        self.new = prep.read(HERE / 'PICTURE_PLAN_v04.json')
        self.ruling = prep.read(HERE / 'J4636_PICTURE_SCOPE.json')
    def test_exact_plan_and_pinned_boards(self):
        scope = prep.build()
        self.assertEqual(len(scope['rows']), 67)
        self.assertEqual(len(scope['free_row_ids']), 26)
        self.assertFalse(scope['generation_authorized'])
        self.assertEqual(sum(r['max_credits'] for r in scope['rows']), 886)
    def test_timing_drift_refused(self):
        self.new['rows'][0]['out_s'] += .01
        with self.assertRaises(prep.GuardError): prep.validate_plans(self.old, self.new, self.ruling)
    def test_free_source_drift_refused(self):
        row = next(r for r in self.new['rows'] if r['source_kind'] == 'free_archive')
        row['archive_credit'] = 'changed'
        with self.assertRaises(prep.GuardError): prep.validate_plans(self.old, self.new, self.ruling)
    def test_real_person_prompt_refused(self):
        self.new['rows'][0]['prompt'] += ' Morton'
        with self.assertRaises(prep.GuardError): prep.validate_plans(self.old, self.new, self.ruling)
    def test_closing_reuse_refused(self):
        next(r for r in self.new['rows'] if r['row_id'] == prep.CLOSING)['reuses_row'] = 'P1:07b'
        with self.assertRaises(prep.GuardError): prep.validate_plans(self.old, self.new, self.ruling)

class Guards(unittest.TestCase):
    def setUp(self):
        self.row = dict(row_id='P1:01a', model='Veo 3.1 - Lite', max_credits=5)
        self.kw = dict(now=prep.CUTOVER, model=self.row['model'], credits=5, balance=5, shared_liability=0,
                       pending=False, attempted=set(), total_reserved=0, phase_reserved=0, pilot_kept=[])
    def check(self, **changes):
        return prep.check_submission(self.row, **dict(self.kw, **changes))
    def test_exact_cutover_zero_floor(self): self.assertEqual(self.check(), 5)
    def test_before_cutover(self):
        with self.assertRaises(prep.GuardError): self.check(now=prep.CUTOVER-timedelta(microseconds=1))
    def test_wrong_model_price_balance_pending_and_duplicate(self):
        for changes in [dict(model='Veo 3.1 - Quality'), dict(model='Omni 1.1 Flash'),dict(credits=6),dict(credits=0),dict(credits=True),dict(balance=4),dict(shared_liability=1),dict(pending=True),dict(attempted={'P1:01a'}),dict(balance=None)]:
            with self.subTest(changes=changes), self.assertRaises(prep.GuardError): self.check(**changes)
    def test_caps(self):
        for changes in [dict(total_reserved=882),dict(phase_reserved=54)]:
            with self.subTest(changes=changes), self.assertRaises(prep.GuardError): self.check(**changes)
        self.assertEqual(self.check(total_reserved=881,phase_reserved=53),5)
    def test_remaining_requires_every_pilot_keep_and_828_cap(self):
        self.row = dict(row_id='P1:02a', model='Veo 3.1 - Lite', max_credits=5)
        with self.assertRaises(prep.GuardError): self.check()
        self.assertEqual(self.check(pilot_kept=prep.PILOT,phase_reserved=823),5)
        with self.assertRaises(prep.GuardError): self.check(pilot_kept=prep.PILOT,phase_reserved=824)
    def test_omni_exact_price(self):
        self.row = dict(row_id='P1:02b', model='Omni 1.2 Flash', max_credits=24)
        self.assertEqual(self.check(model=self.row['model'],credits=24,balance=24),24)
    def test_unarmed_run_cannot_open_flow(self):
        from unittest.mock import patch
        with patch.dict('os.environ', {}, clear=True), self.assertRaises(prep.GuardError):
            runner.run_batch(['P1:01a'],None,None)

class LiveEvidence(unittest.TestCase):
    def setUp(self):
        self.row=dict(model='Omni 1.2 Flash',max_credits=24)
        self.raw=dict(host='flow.google.com',models=['Omni 1.2 Flash'],outputs=['x1'],aspects=['16:9'],durations=['8s'],resolution=['720p'],ultra=True,prices=['Generating will use 24 credits'],create_count=1,accounts=[runner.base.REQUIRED_ACCOUNT_SHA256],balances=[24])
    def test_exact_live_ui_and_redaction(self):
        balance, value=runner.validate_ui(self.raw,self.row)
        self.assertEqual(balance,24)
        self.assertEqual(value['accounts'],[runner.base.REQUIRED_ACCOUNT_SHA256])
    def test_ui_drift_ambiguity_and_wrong_account(self):
        for key,value in [('models',['Veo 3.1 - Quality']),('prices',['Generating will use 25 credits']),('resolution',['1080p']),('outputs',['x2']),('ultra',False),('create_count',2),('accounts',['unknown']),('balances',[]),('balances',[24,23])]:
            with self.subTest(key=key):
                with self.assertRaises((prep.GuardError,runner.base.GuardError)):
                    runner.validate_ui(dict(self.raw,**{key:value}),self.row)
    def test_js_knows_omni_and_checks_resolution(self):
        self.assertIn("'Omni 1.2 Flash'",runner.EVIDENCE_JS)
        self.assertIn('resolution:',runner.EVIDENCE_JS)

class SharedAccounting(unittest.TestCase):
    def test_reservation_pending_duplicate_and_zero_floor(self):
        with tempfile.TemporaryDirectory() as d:
            with runner.base.SharedFlowAccounting(Path(d)) as a:
                a.reserve('pilot','HOS:011',5,live=5,floor=0)
                a.intent('row','pilot',5,live=5,floor=0)
                self.assertTrue(a.snapshot()['pending'])
                with self.assertRaises(runner.base.GuardError): a.intent('row','pilot',5,live=5,floor=0)
                with self.assertRaises(runner.base.GuardError): a.reserve('other','HOS:011',5,live=5,floor=0)
                a.resolve('row',submitted=True,evidence={'test':True})
                self.assertEqual(a.snapshot()['liability'],5)
                a.reconcile_posted('row',evidence={'test':True})
                a.release('pilot')
                self.assertEqual(a.snapshot()['liability'],0)


class BrowserProbe(unittest.TestCase):
    def test_real_javascript_probe_and_trusted_target(self):
        import subprocess, json
        script = r'''
const fn = eval('(' + JSON.parse(require('fs').readFileSync(0,'utf8')).js + ')');
const hit={};
const node=(text,label,selected=false)=>({innerText:text,disabled:false,
 getAttribute:k=>k==='aria-label'?label:k==='aria-selected'&&selected?'true':null,
 getBoundingClientRect:()=>({left:100,top:100,width:40,height:40}),contains:x=>x===hit});
const nodes=[node('Omni 1.2 Flash','Select model family'),node('x1',null,true),node('16:9',null,true),node('8s',null,true),node('720p','Settings trigger'),node('Create',null)];
global.location={hostname:'flow.google.com'};
global.innerWidth=1000;global.innerHeight=1000;
global.getComputedStyle=()=>({visibility:'visible',display:'block'});
global.document={body:{innerText:'ULTRA\nGenerating will use 24 credits\n24 AI credits\n'},elementFromPoint:()=>hit,
 querySelectorAll:q=>q==='button'?nodes:q.includes('Settings trigger')?nodes.filter(n=>n.getAttribute('aria-label')==='Settings trigger'):q.includes('[aria-selected')?nodes.filter(n=>n.getAttribute('aria-selected')==='true'):[]};
const ev=fn(null);process.stdout.write(JSON.stringify({ev,target:fn(ev)}));
'''
        value=json.loads(subprocess.check_output(['node','-e',script],input=json.dumps({'js':runner.EVIDENCE_JS}).encode()))
        self.assertEqual(value['ev']['models'],['Omni 1.2 Flash'])
        self.assertEqual(value['ev']['resolution'],['720p'])
        self.assertEqual(value['ev']['prices'],['Generating will use 24 credits'])
        self.assertTrue(value['target']['ready'])
        self.assertEqual(value['target']['target'],{'x':120,'y':120})

@unittest.skipUnless(importlib.util.find_spec('PIL'), 'Pillow required; production tests use the Mini Homebrew Python')
class Attachment(unittest.TestCase):
    def test_wrong_pixels_and_changed_slots_refused(self):
        import base64, io
        from PIL import Image
        from unittest.mock import Mock
        with tempfile.TemporaryDirectory() as d:
            frame=Path(d)/'frame.png'
            Image.new('RGB',(160,90),'red').save(frame)
            buffer=io.BytesIO();Image.new('RGB',(160,90),'blue').save(buffer,format='PNG')
            page=Mock()
            page.evaluate.return_value=dict(frames=True,end_empty=True,src='data:image/png;base64,'+base64.b64encode(buffer.getvalue()).decode())
            with self.assertRaises(prep.GuardError):runner.attached_reference(page,frame,[])
            buffer=io.BytesIO();Image.new('RGB',(160,90),'red').save(buffer,format='PNG')
            page.evaluate.return_value=dict(frames=True,end_empty=True,src='data:image/png;base64,'+base64.b64encode(buffer.getvalue()).decode())
            self.assertEqual(runner.attached_reference(page,frame,[])['pixel_distance'],0)
            page.evaluate.return_value=dict(frames=True,end_empty=False,src='wrong')
            with self.assertRaises(prep.GuardError):runner.attached_reference(page,frame,[])

if __name__ == '__main__': unittest.main()
