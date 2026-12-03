"""Safety boundary tests: mocks cannot perform browser or paid operations."""
import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('t4', HERE / '_mint_flow_v01_retake3.py')
t4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t4)

class Guards(unittest.TestCase):
    def setUp(self):
        self.board = t4.load_board()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.state = Path(self.tmp.name)
        self.frame = self.state / Path(self.board['row']['still']['file']).name
        self.frame.write_bytes(b'fake reviewed still')
        self.approval = self.state / 'pass.json'
        self.pass_data = dict(status='PASS', kind='still', row_id=t4.ROW, take=4,
            board_sha256=t4.BOARD_SHA, sha256=t4.p1.sha256_file(self.frame),
            maker='codex', reviewer='gemini', ref='independent desk review',
            acceptance={str(i): 'PASS' for i in range(1,9)})
        self.approval.write_text(json.dumps(self.pass_data))

    def test_scope_and_exact_bytes(self):
        for mode in ('still','video'):
            prompt = self.board['row'][mode]['prompt']
            self.assertEqual(t4.exact_prompt(self.board, mode, prompt), prompt)
            for bad in (prompt+' ', 'Warm light. '+prompt, prompt.replace('grey','gold')):
                with self.assertRaises(t4.GuardError): t4.exact_prompt(self.board, mode, bad)
        for key,value in [('n',49),('row_id','P4:12_lyell_hooker_bundle')]:
            bad = copy.deepcopy(self.board); bad['row'][key] = value
            with self.assertRaises(t4.GuardError): t4.validate_scope(bad)

    def test_board_hash_drift(self):
        path = self.state / 'board.json'
        path.write_text(json.dumps(self.board))
        with self.assertRaises(t4.GuardError): t4.load_board(path)

    def test_still_approval(self):
        self.assertEqual(t4.still_pass(self.board,self.frame,self.approval),self.pass_data['sha256'])
        for key,value in [('sha256','0'*64),('reviewer','codex'),('take',3),('status','REVIEW'),
                          ('board_sha256','wrong'),('acceptance',{}),('ref','')]:
            bad = self.pass_data | {key:value}; self.approval.write_text(json.dumps(bad))
            with self.assertRaises(t4.GuardError): t4.still_pass(self.board,self.frame,self.approval)
        with self.assertRaises(t4.GuardError): t4.still_pass(self.board,self.frame,None)

    def test_cutoff(self):
        t4.cutoff(datetime(2026,12,4,23,59,59,tzinfo=timezone.utc))
        for when in (t4.CUTOFF, datetime(2026,12,6,tzinfo=timezone.utc)):
            with self.assertRaises(t4.GuardError): t4.cutoff(when)

    def test_frames_settings(self):
        good=dict(frames=True,resolution=['720p'],start=True,end_empty=True)
        t4.frame_settings(good)
        for key,value in [('frames',False),('resolution',[]),('start',False),('end_empty',False)]:
            with self.assertRaises(t4.GuardError): t4.frame_settings(good | {key:value})

    def test_atomic_duplicate_and_uncertain(self):
        t4.intent_once(self.state,'still',{'status':'SUBMITTING'})
        with self.assertRaises(t4.GuardError): t4.intent_once(self.state,'still',{})
        # Partial/torn intent is occupied too; an uncertain click must never be retried.
        (self.state/'video_t4.intent.json').write_bytes(b'{')
        with self.assertRaises(t4.GuardError): t4.intent_once(self.state,'video',{})

    def test_accounting_floor_all_reservations_price_and_cap(self):
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct:
            acct.reserve('OTHER','OWB:030',500,live=5000,floor=3000)
            with self.assertRaises(t4.GuardError): acct.reserve(t4.RESERVATION,'HOS:013',100,live=3599,floor=3000)
            acct.reserve(t4.RESERVATION,'HOS:013',100,live=3600,floor=3000)
            acct.intent('ONE',t4.RESERVATION,100,live=3600,floor=3000)
            with self.assertRaises(t4.GuardError): acct.intent('TWO',t4.RESERVATION,100,live=5000,floor=3000)
            with self.assertRaises(t4.GuardError): acct.reserve('NEW','HOS:008',100,live=5000,floor=3000)
            acct.resolve('ONE',submitted=True,evidence={'test':'confirmed'})
            with self.assertRaises(t4.GuardError): acct.intent('TWO',t4.RESERVATION,100,live=5000,floor=3000)

    def valid_raw(self, mode):
        raw = dict(host=t4.p1.FLOW_HOST, models=['Nano Banana 2.1' if mode=='still' else 'Veo 3.1 - Quality'],
            outputs=['x1'],aspects=['16:9'],prices=[f'Generating will use {0 if mode=="still" else 100} credits'],
            accounts=['redacted'],balances=[5000],ultra=True,create_count=1)
        if mode=='video': raw['durations']=[t4.p1.REQUIRED_DURATION]
        return raw

    def test_live_wrong_price_account_and_unknown_settings_refuse(self):
        with patch.object(t4.p1,'verify_account_list',return_value='digest'):
            for mode in ('still','video'):
                validate = (t4.p1._read_and_validate_live_still_evidence if mode=='still'
                            else t4.p1._read_and_validate_live_evidence)
                for key,value in [('prices',['Generating will use 5 credits']),('models',['Veo 3.1 - Lite']),
                                  ('outputs',['x2']),('aspects',['9:16']),('ultra',False),('balances',[])]:
                    page=Mock(); page.evaluate.return_value=self.valid_raw(mode) | {key:value}
                    with self.assertRaises(t4.GuardError): validate(page)
                page=Mock(); page.evaluate.return_value=self.valid_raw(mode) | {'unexpected':True}
                with self.assertRaises(t4.GuardError): validate(page)
        with patch.object(t4.p1,'verify_account_list',side_effect=t4.GuardError('wrong account')):
            page=Mock(); page.evaluate.return_value=self.valid_raw('still')
            with self.assertRaises(t4.GuardError): t4.p1._read_and_validate_live_still_evidence(page)

    def test_dry_run_never_create(self):
        with patch.object(t4,'create',side_effect=AssertionError('Create forbidden')):
            result=t4.dry_run(self.board)
        self.assertEqual(result['create_clicks'],0)
        self.assertFalse(result['generation_armed'])
        self.assertFalse(result['keep'])

    def test_create_timeout_durable_and_no_retry(self):
        page=Mock()
        raw=self.valid_raw('still')
        def evaluate(script,*args):
            if script==t4.PROMPT_JS: return self.board['row']['still']['prompt']
            return {'ready':True,'target':{'x':100,'y':200}}
        page.evaluate.side_effect=evaluate
        page.mouse.click.side_effect=TimeoutError('uncertain click')
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, \
             patch.object(t4,'cutoff'), \
             patch.object(t4.p1,'read_live_balance',return_value=5000), \
             patch.object(t4.p1,'read_live_still_evidence',return_value=raw), \
             patch.object(t4.p1,'_read_and_validate_live_still_evidence',return_value=(raw,raw)):
            with self.assertRaises(TimeoutError): t4.create(page,acct,self.board,'still',self.state)
            self.assertTrue((self.state/'still_t4.intent.json').exists())
            with self.assertRaises(t4.GuardError): t4.create(page,acct,self.board,'still',self.state)
        self.assertEqual(page.mouse.click.call_count,1)

    def test_video_guard_cannot_click_without_still_pass(self):
        page=Mock()
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, patch.object(t4,'cutoff'):
            with self.assertRaises(t4.GuardError):
                t4.create(page,acct,self.board,'video',self.state,frame=self.frame,approval=None)
        page.mouse.click.assert_not_called()
        self.assertFalse((self.state/'video_t4.intent.json').exists())

    def test_wrong_price_cannot_click_or_log_submit(self):
        page=Mock(); page.evaluate.return_value=self.board['row']['still']['prompt']
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, \
             patch.object(t4,'cutoff'), \
             patch.object(t4.p1,'read_live_balance',return_value=5000), \
             patch.object(t4.p1,'read_live_still_evidence',side_effect=t4.GuardError('price changed')):
            with self.assertRaises(t4.GuardError): t4.create(page,acct,self.board,'still',self.state)
        page.mouse.click.assert_not_called()
        self.assertFalse((self.state/'still_t4.intent.json').exists())

    def test_no_arm_without_independent_runner_review(self):
        with self.assertRaises(t4.GuardError): t4.runner_pass(None)
        with patch.dict('os.environ',{},clear=True):
            with self.assertRaises(t4.GuardError): t4.run('still',self.board,None,None)

if __name__=='__main__': unittest.main()
