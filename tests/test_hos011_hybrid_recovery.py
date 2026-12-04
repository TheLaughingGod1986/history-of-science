"""Real temporary shared accounting: never connects to Flow or generates media."""
from pathlib import Path
import json
import tempfile
import unittest
from unittest.mock import Mock, patch
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project'))
import hybrid_runner_v02 as runner

class ClickTransaction(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.account = runner.base.SharedFlowAccounting(self.root / 'shared')
        self.account.__enter__()
        self.addCleanup(self.account.__exit__, None, None, None)
        self.page = Mock()
        self.page.evaluate.side_effect = [{'src': 'approved'}, {'ready': True, 'target': {'x': 3, 'y': 4}}]
        self.intent = self.root / 'P1_01a.intent.json'
        self.kw = dict(current=self.page, row=dict(row_id='P1:01a',max_credits=5,phase='pilot'),
                       charge='row',live=5,intent_path=self.intent,create_path=self.root/'create.json',
                       raw={},clean={'models':['Veo 3.1 - Lite']},attached={'src':'approved'},frame_sha='frame')
    def run_click(self):
        return runner.reserve_and_click(self.account, **self.kw)
    def test_reservation_refusal_does_not_consume_local_attempt(self):
        self.kw['live'] = 4
        with self.assertRaises(runner.base.GuardError): self.run_click()
        self.assertFalse(self.intent.exists())
        self.assertEqual(self.account.snapshot()['charges'], {})
        self.page.mouse.click.assert_not_called()
    def test_success_charges_once(self):
        self.run_click()
        self.assertEqual(self.account.snapshot()['charges']['row']['status'], 'CHARGED')
        self.page.mouse.click.assert_called_once_with(3.,4.)
        with self.assertRaises(runner.GuardError): self.run_click()
        self.page.mouse.click.assert_called_once()
    def test_proven_no_click_resolves_and_releases(self):
        for final in ({'ready':False}, {'ready':True,'target':None}, None):
            # Separate accounts keep immutable row identity meaningful.
            with self.subTest(final=final), tempfile.TemporaryDirectory() as d:
                with runner.base.SharedFlowAccounting(Path(d)/'shared') as account:
                    self.page.evaluate.side_effect = [{'src':'approved'}, final]
                    kw=dict(self.kw,intent_path=Path(d)/'row.intent.json',create_path=Path(d)/'create.json')
                    with self.assertRaises(runner.GuardError): runner.reserve_and_click(account,**kw)
                    state=account.snapshot()
                    self.assertFalse(state['pending'])
                    self.assertEqual(state['liability'],0)
                    self.assertEqual(state['charges']['row']['status'],'NOT_SUBMITTED')
                    self.assertTrue(kw['intent_path'].with_suffix('.no_click.json').exists())
        self.page.mouse.click.assert_not_called()
    def test_attachment_drift_is_proven_no_click(self):
        self.page.evaluate.side_effect=[{'src':'different'}]
        with self.assertRaises(runner.GuardError): self.run_click()
        self.assertEqual(self.account.snapshot()['liability'],0)
        self.page.mouse.click.assert_not_called()
    def test_mouse_exception_keeps_pending_and_liability(self):
        self.page.mouse.click.side_effect=RuntimeError('ambiguous transport')
        with self.assertRaises(RuntimeError): self.run_click()
        state=self.account.snapshot()
        self.assertTrue(state['pending'])
        self.assertEqual(state['liability'],5)
        self.assertFalse(self.intent.with_suffix('.no_click.json').exists())
    def test_intent_write_failure_releases_unused_reservation(self):
        with patch.object(runner,'write_record',side_effect=OSError('disk full')):
            with self.assertRaises(OSError): self.run_click()
        self.assertEqual(self.account.snapshot()['liability'],0)
        self.page.mouse.click.assert_not_called()

class Recovery(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.state=self.root/'state'; self.state.mkdir()
        self.media=self.root/'media'
        self.dest=self.media/'04_Generated-Clips/hybrid_v01/P1_01a_t01.mp4'
        self.dest.parent.mkdir(parents=True); self.dest.write_bytes(b'silent output')
        self.intent=dict(row_id='P1:01a',charge='row',max_credits=5,frame_sha256='frame')
        runner.write_record(self.state/'P1_01a.intent.json',self.intent)
        self.shared=self.root/'shared'
        with runner.base.SharedFlowAccounting(self.shared) as a:
            a.reserve('row','HOS:011',5,live=5,floor=0)
            a.intent('row','row',5,live=5,floor=0)
            a.resolve('row',submitted=True,evidence={'test':True})
        self.approval=self.root/'approval.json'; self.approval.write_text('{}')
        self.review=dict(row_id='P1:01a',charge='row',output_sha256=runner.digest(self.dest),
                         provider_debit=dict(charge='row',credits=5,ref='provider evidence'))
        cls=runner.base.SharedFlowAccounting
        for name, val in [('STATE',self.state),('MEDIA',self.media)]:
            p=patch.object(runner,name,val); p.start(); self.addCleanup(p.stop)
        for target, kw in [(patch.object(runner,'approval',return_value=self.review),None),
                           (patch.object(runner.base,'SharedFlowAccounting',side_effect=lambda:cls(self.shared)),None),
                           (patch.object(runner.base,'strip_audio'),None),
                           (patch.object(runner.base,'technical_report',return_value={'ok':True}),None),
                           (patch.object(runner.base,'canonical_spend_ledger',return_value=self.root/'spend.jsonl'),None)]:
            target.start(); self.addCleanup(target.stop)
        self.real_cls=cls
    def test_late_settlement_records_receipt_and_is_idempotent(self):
        receipt=runner.recover_output('P1:01a',self.approval)
        self.assertEqual(receipt['status'],'PENDING_REVIEW')
        self.assertIsNone(receipt['raw_download_sha256'])
        self.assertEqual(receipt['adapter_output_sha256'],runner.digest(self.dest))
        with self.real_cls(self.shared) as a:
            self.assertEqual(a.snapshot()['liability'],0)
            self.assertTrue(a.snapshot()['charges']['row']['posted'])
        before=(self.shared/'account.jsonl').read_bytes()
        runner.recover_output('P1:01a',self.approval)
        self.assertEqual(before,(self.shared/'account.jsonl').read_bytes())
    def test_receipt_survives_missing_settlement_evidence(self):
        self.review.pop('provider_debit')
        with self.assertRaises(runner.GuardError): runner.recover_output('P1:01a',self.approval)
        self.assertTrue((self.state/'P1_01a.receipt.json').exists())
        with self.real_cls(self.shared) as a:
            self.assertEqual(a.snapshot()['liability'],5)
            self.assertFalse(a.snapshot()['charges']['row']['posted'])
    def test_changed_output_cannot_recover(self):
        self.dest.write_bytes(b'changed')
        with self.assertRaises(runner.GuardError): runner.recover_output('P1:01a',self.approval)
        self.assertFalse((self.state/'P1_01a.receipt.json').exists())
    def test_ambiguous_click_cannot_be_promoted(self):
        # Fresh pending row, not inferred submitted from the presence of a file.
        with tempfile.TemporaryDirectory() as d:
            with self.real_cls(Path(d)) as a:
                a.reserve('row','HOS:011',5,live=5,floor=0)
                a.intent('row','row',5,live=5,floor=0)
            with patch.object(runner.base,'SharedFlowAccounting',side_effect=lambda:self.real_cls(Path(d))):
                with self.assertRaises(runner.GuardError): runner.recover_output('P1:01a',self.approval)
            with self.real_cls(Path(d)) as a: self.assertTrue(a.snapshot()['pending'])
