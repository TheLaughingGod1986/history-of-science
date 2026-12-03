"""J4656: isolated accounting tests; never opens Flow or a live ledger."""
import copy
import json
import tempfile
import unittest
from pathlib import Path
from tests.test_flow_policy_refusal import load, RUNNERS


class GenerationFailedTests(unittest.TestCase):
    def seed(self, runner, state, *, amount=100, posted=False, pending=False, key=None):
        key = key or runner.GENERATION_FAILED_KEY
        with runner.SharedFlowAccounting(state) as a:
            a.reserve('J2241', 'HOS:008', 300, live=20000)
            a.intent(key, 'J2241', amount, live=20000)
            if not pending:
                a.resolve(key, submitted=True, evidence={'ui': {'balances': [12690]}})
                if posted:
                    a.reconcile_posted(key, evidence={'balance': 12590})
                a.release('J2241')
        return key

    def test_append_idempotence_replay_and_all_readers(self):
        for film in RUNNERS:
            r = load(film)
            with self.subTest(writer=film), tempfile.TemporaryDirectory() as tmp:
                state = Path(tmp)
                key = self.seed(r, state)
                with r.SharedFlowAccounting(state) as a:
                    self.assertEqual(a.snapshot()['liability'], 100)
                    history = a.path.read_bytes()
                    self.assertTrue(a.reverse_generation_failed(key, evidence=r.GENERATION_FAILED_EVIDENCE))
                    once = a.path.read_bytes()
                    self.assertTrue(once.startswith(history))
                    self.assertFalse(a.reverse_generation_failed(key, evidence=r.GENERATION_FAILED_EVIDENCE))
                    self.assertEqual(a.path.read_bytes(), once)
                    expected = a.snapshot()
                    self.assertEqual(expected['liability'], 0)
                    self.assertEqual(sum(c['amount'] for c in expected['charges'].values() if not c['posted']), 0)
                    self.assertFalse(expected['pending'])
                    self.assertEqual(expected['charges'][key]['status'], 'GENERATION_FAILED')
                for reader in RUNNERS:
                    with load(reader).SharedFlowAccounting(state) as a:
                        self.assertEqual({k: a.snapshot()[k] for k in ('charges', 'reservations', 'liability', 'pending')},
                                         {k: expected[k] for k in ('charges', 'reservations', 'liability', 'pending')})
                with self.assertRaises(r.GuardError):
                    r.SharedFlowAccounting(state).reverse_generation_failed(key, evidence=r.GENERATION_FAILED_EVIDENCE)

    def test_reject_bad_state_identity_amount_and_proof_without_writes(self):
        for film in RUNNERS:
            r = load(film)
            for options in ({'pending': True}, {'posted': True}, {'amount': 50}, {'key': 'wrong'}):
                with self.subTest(film=film, options=options), tempfile.TemporaryDirectory() as tmp:
                    state = Path(tmp)
                    key = self.seed(r, state, **options)
                    with r.SharedFlowAccounting(state) as a:
                        history = a.path.read_bytes()
                        with self.assertRaises(r.GuardError):
                            a.reverse_generation_failed(key, evidence=r.GENERATION_FAILED_EVIDENCE)
                        self.assertEqual(a.path.read_bytes(), history)
            with tempfile.TemporaryDirectory() as tmp:
                state = Path(tmp)
                key = self.seed(r, state)
                proofs = [{}, {'proof': True}]
                for field in r.GENERATION_FAILED_EVIDENCE:
                    proof = copy.deepcopy(r.GENERATION_FAILED_EVIDENCE)
                    del proof[field]
                    proofs.append(proof)
                    proof = copy.deepcopy(r.GENERATION_FAILED_EVIDENCE)
                    proof[field] = 'wrong'
                    proofs.append(proof)
                with r.SharedFlowAccounting(state) as a:
                    history = a.path.read_bytes()
                    for proof in proofs:
                        with self.assertRaises(r.GuardError):
                            a.reverse_generation_failed(key, evidence=proof)
                        self.assertEqual(a.path.read_bytes(), history)
                    with self.assertRaises(r.GuardError):
                        a.reverse_generation_failed('missing', evidence=r.GENERATION_FAILED_EVIDENCE)
                    with self.assertRaises(r.GuardError):
                        with r.SharedFlowAccounting(state):
                            pass

    def test_replay_rejects_forged_or_unknown_events(self):
        for film in RUNNERS:
            r = load(film)
            for posted, kind, proof in ((True, 'generation_failed', r.GENERATION_FAILED_EVIDENCE),
                                         (False, 'generation_failed', {}),
                                         (False, 'future_refund', r.GENERATION_FAILED_EVIDENCE)):
                with self.subTest(film=film, kind=kind, posted=posted), tempfile.TemporaryDirectory() as tmp:
                    state = Path(tmp)
                    key = self.seed(r, state, posted=posted)
                    path = state/'account.jsonl'
                    with path.open('a') as f:
                        f.write(json.dumps(dict(kind=kind, id=key, evidence=proof))+'\n')
                    with self.assertRaises(r.GuardError):
                        with r.SharedFlowAccounting(state):
                            pass

    def test_proof_pins_real_documents(self):
        import hashlib
        root = Path(__file__).resolve().parents[1]
        for film in RUNNERS:
            proof = load(film).GENERATION_FAILED_EVIDENCE
            for field in ('report', 'audit'):
                self.assertEqual(hashlib.sha256((root/proof[field]).read_bytes()).hexdigest(), proof[field+'_sha256'])


class SpendProposalTests(unittest.TestCase):
    def test_append_only_proposal_and_duplicate_guard(self):
        import importlib.util
        path = Path(__file__).resolve().parents[1]/'jobs/reviews/J4656/proposal.py'
        spec = importlib.util.spec_from_file_location('generation_failed_proposal', path)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        rows = [dict(amount=100, charge=m.KEY, id='flow:spend:'+m.KEY,
                     kind='spend', pool='flow', film='HOS:008')]
        before = copy.deepcopy(rows)
        correction = m.propose_spend_correction(rows, at='actual-apply-time', by='reviewer')
        self.assertEqual(rows, before)
        self.assertEqual(correction['amount'], -100)
        self.assertIsNone(m.propose_spend_correction(rows+[correction], at='later', by='reviewer'))
        alternate = dict(correction, id='older-correction')
        self.assertIsNone(m.propose_spend_correction(rows+[alternate], at='later', by='reviewer'))
        for bad in ([], rows+rows, [dict(rows[0], amount=50)],
                    rows+[dict(correction, amount=0)]):
            with self.assertRaises(ValueError):
                m.propose_spend_correction(bad, at='later', by='reviewer')


if __name__ == '__main__':
    unittest.main()
