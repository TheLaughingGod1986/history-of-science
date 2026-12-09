"""Exercise real run_batch callback and shared accounting with a fake Flow adapter."""
from pathlib import Path
import sys
import types
import tempfile
import unittest
from unittest.mock import Mock, patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project'))
import hybrid_runner_v02 as runner

class Batch(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);self.state=self.root/'state';self.media=self.root/'media'
        self.shared=self.root/'shared';self.frame=self.root/'frame.png';self.frame.write_bytes(b'frame')
        self.scope=runner.read(runner.SCOPE);self.row=next(r for r in self.scope['rows'] if r['row_id']=='P1:01a')
        self.page=Mock();self.page.evaluate.side_effect=lambda js,*_: {'src':'approved'} if js==runner.ATTACHMENT_JS else {'ready':True,'target':{'x':1,'y':2}}
        self.raw=dict(models=[self.row['model']]);self.live=5;self.after=0
        self.failure=None
        self.flow=types.ModuleType('orbit_flow_veo_ui');self.flow.FLOW_HOME='https://flow.google.com'
        self.flow.flow_prompt=lambda prompt,**_:prompt
        self.flow.configure_veo_settings=Mock()
        self.flow._editor_prompt_text=lambda _: next(r['prompt'] for r in runner.read(runner.HERE/'PICTURE_PLAN_v05.json')['rows'] if r['row_id']=='P1:01a')
        def generate(page,prompt,dest,**kw):
            kw['create_guard'](page)
            if self.failure: raise self.failure
            dest.write_bytes(b'silent output')
        self.flow.generate_clip=Mock(side_effect=generate)
        play=Mock();play.__enter__=Mock(return_value=Mock());play.__exit__=Mock(return_value=False)
        sync=types.ModuleType('playwright.sync_api');sync.sync_playwright=lambda:play
        cls=runner.base.SharedFlowAccounting;self.cls=cls
        self.release={'phases':['pilot']}
        patches=[patch.dict(sys.modules,{'orbit_flow_veo_ui':self.flow,'playwright.sync_api':sync}),
          patch.dict('os.environ',{'HOS011_HYBRID_SUBMIT':'1'}),
          patch.object(runner,'STATE',self.state),patch.object(runner,'MEDIA',self.media),
          patch.object(runner,'datetime'),patch.object(runner,'approval',return_value=self.release),
          patch.object(runner,'build',return_value=self.scope),
          patch.object(runner,'reference_approval'),patch.object(runner,'references_for',return_value={'P1:01a':self.frame}),
          patch.object(runner,'read_configured_ui',side_effect=lambda *_:(self.raw,self.live,{'safe':'evidence'})),
          patch.object(runner,'attached_reference',return_value={'src':'approved'}),
          patch.object(runner.base,'SharedFlowAccounting',side_effect=lambda:cls(self.shared)),
          patch.object(runner.base,'open_flow_page',return_value=self.page),
          patch.object(runner.base,'read_live_balance',side_effect=lambda _:self.after),
          patch.object(runner.base,'strip_audio'),patch.object(runner.base,'technical_report',return_value={'ok':True}),
          patch.object(runner.base,'canonical_spend_ledger',return_value=self.root/'spend.jsonl')]
        for p in patches:p.start();self.addCleanup(p.stop)
        runner.datetime.now.return_value=runner.CUTOVER
    def run_batch(self):runner.run_batch(['P1:01a'],Path('runner-pass'),Path('refs'),references_pass=Path('refs-pass'))
    def snapshot(self):
        with self.cls(self.shared) as a:return a.snapshot()
    def test_output_receipt_and_settled_charge(self):
        self.run_batch()
        receipt=runner.read(self.state/'P1_01a.receipt.json')
        self.assertEqual(receipt['status'],'PENDING_REVIEW')
        self.assertIsNone(receipt['raw_download_sha256'])
        self.assertEqual(receipt['adapter_output_sha256'],receipt['sha256'])
        self.assertEqual(self.snapshot()['liability'],0)
        self.page.mouse.click.assert_called_once()
        with self.assertRaises(runner.GuardError):self.run_batch()
        self.page.mouse.click.assert_called_once()
    def test_lagged_balance_retains_receipt_and_liability(self):
        self.after=5
        with self.assertRaises(runner.GuardError):self.run_batch()
        self.assertTrue((self.state/'P1_01a.receipt.json').exists())
        self.assertEqual(self.snapshot()['liability'],5)
        self.assertEqual(runner.read(self.state/'P1_01a.recovery.json')['status'],'RECEIPT_OR_SETTLEMENT_REQUIRED')
    def test_harvest_timeout_records_recovery_without_second_create(self):
        self.failure=TimeoutError('download timeout')
        with self.assertRaises(TimeoutError):self.run_batch()
        self.assertEqual(runner.read(self.state/'P1_01a.recovery.json')['status'],'HARVEST_REQUIRED')
        self.assertEqual(self.snapshot()['liability'],5)
        with self.assertRaises(runner.GuardError):self.run_batch()
        self.page.mouse.click.assert_called_once()
    def test_no_click_releases_without_consuming_submission(self):
        self.page.evaluate.side_effect=lambda js,*_: {'src':'approved'} if js==runner.ATTACHMENT_JS else {'ready':False}
        with self.assertRaises(runner.GuardError):self.run_batch()
        self.assertEqual(self.snapshot()['liability'],0)
        self.assertFalse(self.snapshot()['pending'])
        self.page.mouse.click.assert_not_called()
        with self.cls(self.shared) as a:self.assertEqual(runner.prior_intents(self.state,a),[])
    def test_ambiguous_click_keeps_pending(self):
        self.page.mouse.click.side_effect=RuntimeError('connection lost during click')
        with self.assertRaises(RuntimeError):self.run_batch()
        self.assertTrue(self.snapshot()['pending'])
        self.assertEqual(self.snapshot()['liability'],5)
    def test_insufficient_live_balance_leaves_no_attempt(self):
        self.live=4
        with self.assertRaises(runner.GuardError):self.run_batch()
        self.assertEqual(list(self.state.glob('*.intent.json')),[])
        self.page.mouse.click.assert_not_called()
    def test_phase_gate_precedes_flow(self):
        self.release={'phases':['remaining']}
        # Mock return_value holds the earlier object; mutate it in place.
        runner.approval.return_value['phases']=['remaining']
        with self.assertRaises(runner.GuardError):self.run_batch()
        self.flow.generate_clip.assert_not_called()
    def test_reference_gate_precedes_flow(self):
        runner.reference_approval.side_effect=runner.GuardError('changed reference')
        with self.assertRaises(runner.GuardError):self.run_batch()
        self.flow.generate_clip.assert_not_called()
    def test_independently_approved_no_click_retry_preserves_original(self):
        self.test_no_click_releases_without_consuming_submission()
        original=(self.state/'P1_01a.intent.json').read_bytes()
        intent=self.state/'P1_01a.intent.json';proof=intent.with_suffix('.no_click.json')
        retry=self.root/'retry-pass.json';retry.write_text('{"review":"independent"}')
        value=dict(row_id='P1:01a',prior_tag='P1_01a',intent_sha256=runner.digest(intent),proof_sha256=runner.digest(proof))
        runner.approval.side_effect=lambda p,kind: value if kind=='no_click_retry' else {'phases':['pilot']}
        self.page.evaluate.side_effect=lambda js,*_: {'src':'approved'} if js==runner.ATTACHMENT_JS else {'ready':True,'target':{'x':1,'y':2}}
        runner.run_batch(['P1:01a'],Path('runner-pass'),Path('refs'),references_pass=Path('refs-pass'),retry_pass=retry)
        self.assertEqual(original,intent.read_bytes())
        self.assertEqual(len(list(self.state.glob('*.intent.json'))),2)
        with self.cls(self.shared) as a:self.assertEqual(len(runner.prior_intents(self.state,a)),1)
        receipt=runner.read(self.state/'P1_01a.receipt.json')
        self.assertIn('.retry_',receipt['path'])
        self.assertEqual(self.snapshot()['liability'],0)
        self.page.mouse.click.assert_called_once()
    def test_pre_cutover_cannot_open_flow(self):
        from datetime import timedelta
        runner.datetime.now.return_value=runner.CUTOVER-timedelta(seconds=1)
        with self.assertRaises(runner.GuardError):self.run_batch()
        self.flow.generate_clip.assert_not_called()
    def test_unposted_shared_charge_blocks_batch(self):
        with self.cls(self.shared) as a:
            a.reserve('other','HOS:008',5,live=10,floor=0)
            a.intent('other','other',5,live=10,floor=0)
            a.resolve('other',submitted=True,evidence={'test':True})
        self.live=10
        with self.assertRaises(runner.GuardError):self.run_batch()
        self.page.mouse.click.assert_not_called()
    def test_timeout_harvest_and_recover_never_generate_again(self):
        self.failure=TimeoutError('download timed out')
        with self.assertRaises(TimeoutError):self.run_batch()
        dest=self.media/'04_Generated-Clips/hybrid_v01/P1_01a_t01.mp4'
        # A Create-free download of the existing generation is independently
        # checked before recovery; it is never regenerated to fill the gap.
        dest.write_bytes(b'harvested existing output')
        review=self.root/'recovery-pass.json';review.write_text('{}')
        charge='HOS:011:hybrid-v01:P1:01a'
        runner.approval.return_value=dict(row_id='P1:01a',charge=charge,output_sha256=runner.digest(dest),
            provider_debit=dict(charge=charge,credits=5,ref='exact provider debit'))
        receipt=runner.recover_output('P1:01a',review)
        self.assertEqual(receipt['status'],'PENDING_REVIEW')
        self.assertEqual(self.snapshot()['liability'],0)
        self.flow.generate_clip.assert_called_once()
        self.page.mouse.click.assert_called_once()
    def test_retry_cannot_release_ambiguous_click(self):
        self.page.mouse.click.side_effect=RuntimeError('uncertain click')
        with self.assertRaises(RuntimeError):self.run_batch()
        retry=self.root/'retry.json';retry.write_text('{}')
        runner.approval.return_value=dict(row_id='P1:01a',prior_tag='P1_01a',phases=['pilot'])
        with self.cls(self.shared) as a:
            with self.assertRaises(runner.GuardError):runner.attempt_identity('P1:01a',retry,a)
        self.assertTrue(self.snapshot()['pending'])
