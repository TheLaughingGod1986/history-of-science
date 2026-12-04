"""J4682: temporary-copy replay and crash/retry tests; no live writes."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / 'jobs/reviews/J4682'))
import guarded_apply as guard
from readers import replay, digest, require_compatible

READERS = [next((REPO / '02_Video-Projects').glob(pattern)) for pattern in (
    '009*/07_Edit-Project/_mint_flow_v05_tranche2.py',
    '010*/07_Edit-Project/_mint_flow_twelve_plates_j2268.py',
    '013*/07_Edit-Project/_mint_flow_v01_pass1.py')]


def deployment(a, b):
    return dict(coverage_complete=True, errors=[], processes=[], readers=[
        dict(path=str(p), actual=replay(p,a), candidate=replay(p,b)) for p in READERS])


class Correction(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.state = Path(self.tmp.name) / 'shared'
        self.state.mkdir()
        self.account = self.state / 'account.jsonl'
        self.spend = Path(self.tmp.name) / 'spend.jsonl'
        self.runner, proposal = guard.modules()
        self.key = proposal.KEY
        events = [dict(kind='reserve', id='J2241', cap=900, film='HOS:008'),
                  dict(kind='intent', id=self.key, reservation='J2241', amount=100),
                  dict(kind='charged', id=self.key, evidence={'balance':12690}),
                  dict(kind='release', id='J2241')]
        self.a = b''.join(guard.encode(e) for e in events)
        self.s = guard.encode(dict(kind='spend',pool='flow',id='flow:spend:'+self.key,
                                  charge=self.key,amount=100,film='HOS:008'))
        self.account.write_bytes(self.a)
        self.spend.write_bytes(self.s)
        self.plan, self.aa, self.sa = guard.prepare(self.a,self.s,at='2026-12-04T00:00:00+00:00',by='codex')

    def execute(self, apply=False, dep=deployment):
        return guard.execute(self.state,self.spend,self.plan,apply=apply,deployment=dep)

    def test_dry_run_preserves_bytes(self):
        self.assertEqual(self.execute()['mode'],'dry-run')
        self.assertEqual(self.account.read_bytes(),self.a)
        self.assertEqual(self.spend.read_bytes(),self.s)

    def test_apply_and_retry(self):
        self.execute(True)
        self.assertEqual(self.account.read_bytes(),self.aa)
        self.assertEqual(self.spend.read_bytes(),self.sa)
        self.execute(True)
        self.assertEqual(self.account.read_bytes(),self.aa)
        self.assertEqual(self.spend.read_bytes(),self.sa)

    def test_crash_after_account_append_resumes_once(self):
        with patch.object(guard,'append_exact',side_effect=OSError('simulated crash')):
            with self.assertRaises(OSError): self.execute(True)
        self.assertEqual(self.account.read_bytes(),self.aa)
        self.assertEqual(self.spend.read_bytes(),self.s)
        self.execute(True)
        self.assertEqual(self.spend.read_bytes(),self.sa)

    def test_deployment_refuses_before_write(self):
        for report in [dict(coverage_complete=False,errors=['denied'],processes=[],readers=[]),
                       dict(coverage_complete=True,errors=[],processes=[{'pid':'1'}],readers=[]),
                       dict(coverage_complete=True,errors=[],processes=[],readers=[dict(actual={'result':'OK'},candidate={'result':'REFUSE'})])]:
            with self.assertRaises(ValueError): self.execute(True,lambda a,b:report)
            self.assertEqual(self.account.read_bytes(),self.a)
            self.assertEqual(self.spend.read_bytes(),self.s)

    def test_hash_and_proof_drift_refuse(self):
        self.plan['event']['evidence']={}
        with self.assertRaises(Exception): self.execute(True)
        self.assertEqual(self.account.read_bytes(),self.a)
        self.assertEqual(self.spend.read_bytes(),self.s)

    def test_unknown_event_and_invalid_session_block_refuse(self):
        key=self.key
        for event in [dict(kind='future_unknown',id=key),dict(kind='session_blocked',id=key,evidence={})]:
            for p in READERS:
                self.assertEqual(replay(p,self.a+guard.encode(event))['result'],'REFUSE')
        for p in READERS:
            state=replay(p,self.a+guard.encode(dict(kind='session_blocked',id=key,evidence={'checked':True})))
            self.assertEqual(state['result'],'OK')
            self.assertEqual(state['liability'],0)

    def test_bad_session_amount_posted_and_repeat_refuse(self):
        for p in READERS:
            for amount in (99, 101):
                events = [dict(kind='reserve',id='R',cap=900,film='HOS:008'),
                          dict(kind='intent',id='C',reservation='R',amount=amount),
                          dict(kind='charged',id='C',evidence={'checked':True}),
                          dict(kind='session_blocked',id='C',evidence={'checked':True})]
                self.assertEqual(replay(p,b''.join(guard.encode(e) for e in events))['result'],'REFUSE')
            posted=self.a+guard.encode(dict(kind='posted',id=self.key,evidence={'checked':True}))
            event=guard.encode(dict(kind='session_blocked',id=self.key,evidence={'checked':True}))
            self.assertEqual(replay(p,posted+event)['result'],'REFUSE')
            self.assertEqual(replay(p,self.a+event+event)['result'],'REFUSE')

    def test_spend_only_and_unpinned_changes_refuse(self):
        for account,spend in ((self.a,self.sa),(self.a+b' ',self.s),(self.aa,self.s+b' ')):
            self.account.write_bytes(account)
            self.spend.write_bytes(spend)
            with self.assertRaises(Exception): self.execute(True)
            self.assertEqual(self.account.read_bytes(),account)
            self.assertEqual(self.spend.read_bytes(),spend)

    def test_real_account_copies(self):
        # Session-created immutable snapshots, never the live account in tests.
        a=Path('/private/tmp/j4682-account-copy.jsonl')
        s=Path('/private/tmp/j4682-spend-copy.jsonl')
        if not a.exists() or not s.exists():
            self.skipTest('real account snapshot only available on production Mini')
        actual, spend = a.read_bytes(), s.read_bytes()
        plan, candidate, after_spend=guard.prepare(actual,spend,at='2026-12-04T00:00:00+00:00',by='codex')
        for p in READERS:
            self.assertEqual(replay(p,actual)['result'],'OK',str(p))
            self.assertEqual(replay(p,candidate)['result'],'OK',str(p))
            self.assertEqual(replay(p,actual+guard.encode(dict(kind='unknown',id='bad')))['result'],'REFUSE')
        self.account.write_bytes(actual)
        self.spend.write_bytes(spend)
        self.plan=plan
        self.execute(True)
        self.assertEqual(self.account.read_bytes(),candidate)
        self.assertEqual(self.spend.read_bytes(),after_spend)
        self.execute(True)
        self.assertEqual(a.read_bytes(),actual)
        self.assertEqual(s.read_bytes(),spend)

if __name__=='__main__': unittest.main()
