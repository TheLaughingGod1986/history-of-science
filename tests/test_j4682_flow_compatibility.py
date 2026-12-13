"""J4682: temporary-copy replay and crash/retry tests; no live writes."""
import importlib.util
import inspect
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / 'jobs/reviews/J4682'))
import guarded_apply as guard
import readers as rd
from readers import replay, digest, require_compatible

READERS = [next((REPO / '02_Video-Projects').glob(pattern)) for pattern in (
    '009*/07_Edit-Project/_mint_flow_v05_tranche2.py',
    '010*/07_Edit-Project/_mint_flow_twelve_plates_j2268.py',
    '013*/07_Edit-Project/_mint_flow_v01_pass1.py')]


def deployment(a, b, state=None):
    rows = [dict(path=str(p), actual=replay(p, a), candidate=replay(p, b)) for p in READERS]
    for r in rows:
        ok = r['actual']['result'] == r['candidate']['result'] == 'OK'
        r['class'] = 'implementation' if ok else 'incompatible_implementation'
    return dict(coverage_complete=True, errors=[], processes=[], readers=rows)


def load_runner(path):
    spec = importlib.util.spec_from_file_location('j4688_' + path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    mod.require_active_spend_destination = lambda target: None
    return mod


def approve(plan, **changes):
    return dict(dict(decision='APPROVE', reviewer='gemini',
                     reference='https://github.com/TheLaughingGod1986/history-of-science/pull/916#issuecomment-1',
                     approved_at=datetime.now(timezone.utc).isoformat(), pins=guard.pins(plan)), **changes)


# J5771 (Chief ruling on J5768): J5249 posted the J2241 target on 9 Dec 2026, so a current ledger copy no longer
# holds the unposted state guard.prepare needs. The real-copy tests accept exactly two target states: the exact
# unposted target (the apply path runs), or the exact J5249 posted state, proven against its committed receipt
# (guard.prepare must then refuse with its exact reason). Any other state fails the test.
J5249_RECEIPT = REPO / 'jobs/reviews/J5249/APPLIED.json'
PREPARE_REFUSAL = 'needs exact unposted target CHARGED 100 and no pending charge'
UNPOSTED = dict(reservation='J2241', amount=100, status='CHARGED', posted=False)
POSTED = dict(UNPOSTED, posted=True)


def target_state(account, spend, receipt=None):
    """Return 'unposted' or 'posted' for the J2241 target in these ledger bytes; raise ValueError otherwise."""
    runner, proposal = guard.modules()
    key = proposal.KEY
    try:
        state = runner.SharedFlowAccounting._parse_ledger_bytes(account)
        events = guard.rows(account)
        spent = guard.rows(spend)
    except Exception as exc:  # the parser's GuardError is a RuntimeError; keep one refusal type
        raise ValueError(f'ledger copy does not parse: {exc}') from exc
    kinds = [e.get('kind') for e in events if e.get('id') == key]
    charge = state['charges'].get(key)
    if state['pending']:
        raise ValueError('a pending charge is present')
    if kinds == ['intent', 'charged'] and charge == UNPOSTED:
        return 'unposted'
    if kinds != ['intent', 'charged', 'posted'] or charge != POSTED:
        raise ValueError(f'target is neither exactly unposted nor exactly posted once: {kinds}')
    receipt = json.loads(J5249_RECEIPT.read_text()) if receipt is None else receipt
    lines = account.splitlines(keepends=True)
    at = next(i for i, e in enumerate(events) if e.get('id') == key and e.get('kind') == 'posted')
    event = events[at]
    expected = dict(job='J5249', applied=key, event_kind='posted', target_after=POSTED)
    if {k: receipt.get(k) for k in expected} != expected:
        raise ValueError('J5249 receipt does not describe this posting')
    if event.get('evidence') != receipt.get('evidence'):
        raise ValueError('posted event evidence differs from the J5249 receipt')
    if (digest(b''.join(lines[:at])), digest(b''.join(lines[:at + 1]))) != (
            receipt.get('account_before_sha256'), receipt.get('account_after_sha256')):
        raise ValueError('ledger prefix around the posted event does not match the J5249 receipt hashes')
    export = 'flow:spend:' + key
    if (event['evidence'].get('job'), event['evidence'].get('spend_already_exported'),
            event['evidence'].get('spend_export_id')) != ('J5249', True, export):
        raise ValueError('posted event evidence does not name J5249 and its spend export')
    rows = [r for r in spent if r.get('id') == export]
    if len(rows) != 1 or (rows[0].get('charge'), rows[0].get('amount')) != (key, 100):
        raise ValueError('posted target needs exactly one matching spend row of 100')
    return 'posted'


class Correction(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.state = Path(self.tmp.name) / 'shared'
        self.state.mkdir()
        self.account = self.state / 'account.jsonl'
        self.spend = Path(self.tmp.name) / '05_Analytics/ai_spend/ledger.jsonl'
        self.spend.parent.mkdir(parents=True)
        home = patch.object(Path, 'home', return_value=Path(self.tmp.name))
        home.start()
        self.addCleanup(home.stop)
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
        with patch.object(guard, 'inventory', dep):
            return guard.execute(self.state,self.spend,self.plan,apply=apply,
                                 approval=approve(self.plan) if apply else None)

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
                       dict(coverage_complete=True,errors=[],processes=[],readers=[dict({'class':'unresolved'})])]:
            with self.assertRaises(ValueError): self.execute(True,lambda a,b,state=None:report)
            self.assertEqual(self.account.read_bytes(),self.a)
            self.assertEqual(self.spend.read_bytes(),self.s)

    def test_hash_and_proof_drift_refuse(self):
        self.plan['event']['evidence']={}
        with self.assertRaises((ValueError, RuntimeError)): self.execute(True)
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
            with self.assertRaises((ValueError, RuntimeError)): self.execute(True)
            self.assertEqual(self.account.read_bytes(),account)
            self.assertEqual(self.spend.read_bytes(),spend)

    def test_real_account_copies(self):
        # Session-created immutable snapshots, never the live account in tests.
        a, s = real_copies(self)
        actual, spend = a.read_bytes(), s.read_bytes()
        state, prepared = current_state_checks(self, a, s)
        if state == 'unposted':  # the apply path runs on temporary copies only
            plan, candidate, after_spend = prepared
            self.account.write_bytes(actual)
            self.spend.write_bytes(spend)
            self.plan = plan
            self.execute(True)
            self.assertEqual(self.account.read_bytes(), candidate)
            self.assertEqual(self.spend.read_bytes(), after_spend)
            self.execute(True)
        self.assertEqual((a.read_bytes(), s.read_bytes()), (actual, spend))

    def test_current_state_checks_in_both_valid_states(self):
        """J5782: the shared real-copy checks run in full on both valid target states (synthetic snapshots)."""
        # Real ledger events carry timestamps, which the exporters need; the shared fixture omits them.
        base = b''.join(guard.encode(e) for e in (
            dict(kind='reserve', id='J2241', cap=900, film='HOS:008', at='2026-12-01T00:00:00+00:00'),
            dict(kind='intent', id=self.key, reservation='J2241', amount=100, at='2026-12-01T00:01:00+00:00'),
            dict(kind='charged', id=self.key, evidence={'balance': 12690}, at='2026-12-01T00:02:00+00:00'),
            dict(kind='release', id='J2241', at='2026-12-01T00:03:00+00:00')))
        posted, receipt = self.posted_fixture(base)
        added, spend = export_all(self, base, None)  # the spend ledger as the exporters themselves write it
        self.assertEqual(added, 1)
        for name, account, rec, want in (('unposted', base, None, 'unposted'), ('posted', posted, receipt, 'posted')):
            with self.subTest(name):
                a, s = Path(self.tmp.name) / f'snap_{name}_account', Path(self.tmp.name) / f'snap_{name}_spend'
                a.write_bytes(account)
                s.write_bytes(spend)
                state, prepared = current_state_checks(self, a, s, rec)
                self.assertEqual(state, want)
                self.assertEqual(prepared is None, want == 'posted')
                self.assertEqual((a.read_bytes(), s.read_bytes()), (account, spend))

    def posted_fixture(self, base=None):
        """Synthetic ledgers in the J5249 posted state, with a receipt built the way post_entry8.py builds one."""
        base = self.a if base is None else base
        evidence = dict(job='J5249', spend_already_exported=True, spend_export_id='flow:spend:' + self.key, quoted_charge=100)
        posted = guard.encode(dict(kind='posted', id=self.key, evidence=evidence, at='2026-12-09T15:40:00+00:00'))
        receipt = dict(job='J5249', applied=self.key, event_kind='posted', evidence=evidence, target_after=POSTED,
                       account_before_sha256=digest(base), account_after_sha256=digest(base + posted))
        return base + posted, receipt

    def test_target_state_valid_states(self):
        self.assertEqual(target_state(self.a, self.s), 'unposted')
        account, receipt = self.posted_fixture()
        self.assertEqual(target_state(account, self.s, receipt), 'posted')
        later = account + guard.encode(dict(kind='reserve', id='R9', cap=900, film='HOS:013'))
        self.assertEqual(target_state(later, self.s, receipt), 'posted')
        with self.assertRaises(ValueError) as refused:
            guard.prepare(account, self.s, at='2026-12-04T00:00:00+00:00', by='codex')
        self.assertEqual(str(refused.exception), PREPARE_REFUSAL)

    def test_target_state_invalid_states_refuse(self):
        account, receipt = self.posted_fixture()
        posted_line = account[len(self.a):]
        spend_row = self.s
        bad = {
            'duplicate posted event': (account + posted_line, self.s, receipt),
            'posted with no receipt match': (account, self.s, dict(receipt, account_after_sha256='0' * 64)),
            'event inserted before the posting': (self.a + guard.encode(dict(kind='reserve', id='R9', cap=900,
                                                  film='HOS:013')) + posted_line, self.s, receipt),
            'evidence differs from receipt': (account, self.s, dict(receipt, evidence=dict(receipt['evidence'], quoted_charge=99))),
            'receipt for another job': (account, self.s, dict(receipt, job='J9999')),
            'no spend row': (account, b'', receipt),
            'duplicate spend row': (account, spend_row + spend_row, receipt),
            'spend row of another amount': (account, spend_row.replace(b'"amount": 100', b'"amount": 50'), receipt),
            'reversed instead of posted': (self.aa, self.sa, receipt),
            'pending charge': (account + guard.encode(dict(kind='reserve', id='R9', cap=900, film='HOS:013'))
                               + guard.encode(dict(kind='intent', id='P', reservation='R9', amount=100)), self.s, receipt),
            'torn ledger': (self.a[:-1], self.s, receipt),
        }
        for name, (acc, spend, rec) in bad.items():
            with self.subTest(name), self.assertRaises(ValueError):
                target_state(acc, spend, rec)

    def refuses(self, text, **kw):
        with patch.object(guard, 'inventory', deployment), self.assertRaisesRegex(Exception, text):
            guard.execute(kw.get('state', self.state), kw.get('spend', self.spend), kw.get('plan', self.plan),
                          apply=kw.get('apply', True), approval=kw.get('approval', approve(self.plan)))
        self.assertEqual(self.account.read_bytes(), self.a)
        self.assertEqual(self.spend.read_bytes(), self.s)

    def test_approval_is_bound_and_required_programmatically(self):
        old = (datetime.now(timezone.utc) - timedelta(hours=25)).isoformat()
        for bad in (None, '', '   ', 'PR 916', {}, approve(self.plan, decision='  '), approve(self.plan, reviewer='claudecode'),
                    approve(self.plan, reviewer='codex'), approve(self.plan, reviewer=''), approve(self.plan, reference='ok'),
                    approve(self.plan, approved_at=old), approve(self.plan, approved_at='2099-01-01T00:00:00+00:00'),
                    approve(self.plan, approved_at='2026-12-04T00:00:00'), approve(self.plan, pins={}),
                    approve(self.plan, pins=dict(guard.pins(self.plan), tool_sha256='0' * 64)),
                    approve(self.plan, pins=dict(guard.pins(self.plan), plan_sha256='0' * 64)),
                    dict(approve(self.plan), extra=1)):
            with self.subTest(bad=bad):
                self.refuses('appro|pin|fields', approval=bad)
        self.assertNotIn('deployment', inspect.signature(guard.execute).parameters)

    def test_receipt_records_approval_plan_and_pins(self):
        receipt = self.execute(True)
        self.assertEqual(receipt['approval']['pins'], guard.pins(self.plan))
        self.assertEqual(receipt['plan'], self.plan)
        self.assertEqual(len(receipt['approval']['approval_sha256']), 64)

    def test_approval_expiring_during_scan_refuses_before_write(self):
        record = approve(self.plan)

        def slow(a, b, state=None):
            record['approved_at'] = '2020-01-01T00:00:00+00:00'
            return deployment(a, b)
        with patch.object(guard, 'inventory', slow), self.assertRaisesRegex(ValueError, 'stale'):
            guard.execute(self.state, self.spend, self.plan, apply=True, approval=record)
        self.assertEqual(self.account.read_bytes(), self.a)

    def test_proposal_pin(self):
        self.refuses('dependency pin', plan=dict(self.plan, proposal_sha256='0' * 64))
        with patch.object(guard, 'PROPOSAL_SHA', '0' * 64):
            self.refuses('proposal')

    def test_symlink_lock_contention(self):
        link = Path(self.tmp.name) / 'alias/05_Analytics/ai_spend'
        link.mkdir(parents=True)
        (link / 'ledger.jsonl').symlink_to(self.spend)
        with self.runner.WriterLock(self.spend.with_name('ledger.jsonl.lock')):
            self.refuses('writer lock held', spend=link / 'ledger.jsonl')
            self.refuses('writer lock held')
        self.assertEqual(list(link.iterdir()), [link / 'ledger.jsonl'])
        with self.runner.WriterLock(self.state / 'writer.lock'):
            self.refuses('writer lock held')

    def test_invalid_destinations(self):
        other = Path(self.tmp.name) / 'other.jsonl'
        other.write_bytes(self.s)
        self.refuses('not an ai_spend ledger', spend=other)
        self.refuses('not an ai_spend ledger|aliases', spend=self.account)
        self.refuses('No such file', spend=other.with_name('missing'))
        base = Path(self.tmp.name) / 'hard/05_Analytics/ai_spend'
        base.mkdir(parents=True)
        os.link(self.account, base / 'ledger.jsonl')
        self.refuses('aliases', spend=base / 'ledger.jsonl')
        (base / 'ledger.jsonl').unlink()
        os.link(self.spend, base / 'ledger.jsonl')
        self.refuses('hard-linked')
        (base / 'ledger.jsonl').unlink()
        marker = Path(self.tmp.name) / '_desk/state/active-studio.json'
        marker.parent.mkdir(parents=True)
        marker.write_text('{"version":1,"github":"owner/studio"}')
        self.refuses('not the active studio ledger')


def real_copies(case):
    """Explicit snapshots with a hash and freshness manifest; never the live ledgers."""
    names = [os.environ.get(k) for k in ('J4682_ACCOUNT_SNAPSHOT', 'J4682_SPEND_SNAPSHOT', 'J4682_SNAPSHOT_MANIFEST')]
    if not all(names):
        if os.environ.get('J4682_REQUIRE_REAL') == '1':
            case.fail('production review requires explicit ledger snapshots')
        case.skipTest('no ledger snapshot supplied; production review must use review_check.py')
    a, s, m = map(Path, names)
    manifest = json.loads(m.read_text())
    case.assertEqual((digest(a.read_bytes()), digest(s.read_bytes())), (manifest['account_sha256'], manifest['spend_sha256']))
    age = datetime.now(timezone.utc) - datetime.fromisoformat(manifest['captured_at'])
    case.assertTrue(timedelta(0) <= age < timedelta(hours=6), 'ledger snapshot is stale')
    return a, s


def export_all(case, account, spend, repeat=True):
    """Export through 009, 010 and pinned 013 on temporary copies; all three must agree (J5782: shared by both
    real-copy tests)."""
    results = []
    for path in READERS:
        mod = load_runner(path)
        with tempfile.TemporaryDirectory() as tmp:
            state, target = Path(tmp) / 'shared', Path(tmp) / 'ledger.jsonl'
            state.mkdir()
            (state / 'account.jsonl').write_bytes(account)
            if spend is not None:
                target.write_bytes(spend)
            try:
                with mod.SharedFlowAccounting(state) as acc:
                    added = acc.export_ai_spend(target, by='test')
                    again = acc.export_ai_spend(target, by='other') if repeat else 0
                case.assertEqual(again, 0, path.name)
                results.append((added, target.read_bytes() if target.exists() else b''))
            except RuntimeError as exc:
                results.append(str(exc))
                case.assertEqual(target.read_bytes() if target.exists() else None, spend)
            case.assertEqual((state / 'account.jsonl').read_bytes(), account)
    case.assertEqual(results[0], results[2], '009 differs from pinned 013')
    case.assertEqual(results[1], results[2], '010 differs from pinned 013')
    return results[2]


UNKNOWN_EVENT = dict(kind='unknown', id='bad')
PREPARE_AT = dict(at='2026-12-04T00:00:00+00:00', by='codex')


def current_state_checks(case, a, s, receipt=None):
    """J5782: the four J5771 real-copy checks, run in full whatever the valid target state is, by BOTH
    Correction.test_real_account_copies and Export.test_real_copies:
      1. current-state replay: every READERS runner replays the current ledger as OK;
      2. unknown-event refusal: every READERS runner refuses the current ledger plus an unknown event, and the
         export refuses it too;
      3. current-state export no-duplicate: exporting the current ledger into the current spend ledger adds 0 rows
         (and a repeat adds 0) in 009, 010 and pinned 013;
      4. immutability: the snapshot files are byte-identical after every check.
    Then the state-specific proof: posted (receipt-bound by target_state) needs guard.prepare to refuse with its
    exact reason; unposted needs the prepared candidate to replay OK and export with no duplicate. Any other state
    raises ValueError from target_state, which fails the test. Returns (state, (plan, candidate, after) or None)."""
    actual, spend = a.read_bytes(), s.read_bytes()
    state = target_state(actual, spend, receipt)
    unknown = actual + guard.encode(UNKNOWN_EVENT)
    for p in READERS:
        case.assertEqual(replay(p, actual)['result'], 'OK', f'current-state replay: {p}')
        case.assertEqual(replay(p, unknown)['result'], 'REFUSE', f'unknown-event refusal: {p}')
    case.assertIsInstance(export_all(case, unknown, spend), str, 'export must refuse an unknown event')
    case.assertEqual(export_all(case, actual, spend)[0], 0, 'current-state export must add no duplicate')
    prepared = None
    if state == 'posted':
        with case.assertRaises(ValueError) as refused:
            guard.prepare(actual, spend, **PREPARE_AT)
        case.assertEqual(str(refused.exception), PREPARE_REFUSAL)
    else:
        prepared = guard.prepare(actual, spend, **PREPARE_AT)
        _, candidate, after = prepared
        for p in READERS:
            case.assertEqual(replay(p, candidate)['result'], 'OK', f'candidate replay: {p}')
        case.assertEqual(export_all(case, candidate, after)[0], 0, 'candidate export must add no duplicate')
    case.assertEqual((a.read_bytes(), s.read_bytes()), (actual, spend), 'snapshot copies must not change')
    return state, prepared


class Export(unittest.TestCase):
    """009 and 010 must export byte-identically to pinned 013."""
    KEY = 'HOS:013:P05:08a_wallace_opens_origin:t1'

    def run_all(self, account, spend, repeat=True):
        return export_all(self, account, spend, repeat)

    def events(self):
        return [dict(kind='reserve', id='R', cap=900, film='HOS:013'),
                dict(kind='intent', id=self.KEY, reservation='R', amount=100),
                dict(kind='charged', id=self.KEY, at='t1', evidence={'ui': {'balances': [4990]}}),
                dict(kind='session_blocked', id=self.KEY, at='t2', evidence={'checked': True}),
                dict(kind='intent', id='OK', reservation='R', amount=100),
                dict(kind='charged', id='OK', at='t3', evidence={'balance': 1})]

    def test_synthetic(self):
        ev = self.events()
        account = b''.join(guard.encode(e) for e in ev)
        added, data = self.run_all(account, None)
        self.assertEqual(added, 1)
        self.assertNotIn(self.KEY.encode(), data)
        self.assertEqual(self.run_all(account, b'')[0], 1)
        spent = guard.encode(dict(kind='spend', id='flow:spend:' + self.KEY, charge=self.KEY, amount=100, film='HOS:013'))
        added, data = self.run_all(account, spent)
        self.assertEqual(added, 2)
        self.assertIn(b'"amount": -100', data)
        for fix in (dict(kind='spend', id='x', amount=-100, what='by hand ' + self.KEY),
                    dict(kind='spend', id='flow:reversal:' + self.KEY, amount=-100, charge=self.KEY)):
            self.assertEqual(self.run_all(account, spent + guard.encode(fix))[0], 1)
        no_film = guard.encode(dict(kind='spend', id='flow:spend:' + self.KEY, charge=self.KEY, amount=100))
        self.assertIn(b'"film": "HOS:013"', self.run_all(account, no_film)[1])
        half = guard.encode(dict(kind='spend', id='flow:spend:' + self.KEY, charge=self.KEY, amount=50, film='HOS:013'))
        self.assertEqual(self.run_all(account, half)[0], 1)
        # A session_blocked charge whose spend row arrived as amount 100 exports once.
        self.assertEqual(self.run_all(b''.join(guard.encode(e) for e in ev[:3]), None)[0], 2)

    def test_refusals(self):
        account = b''.join(guard.encode(e) for e in self.events())
        self.assertIn('unknown', self.run_all(account + guard.encode(dict(kind='future', id='x')), b'')
                      .replace('unreadable shared Flow ledger; no Create permitted', 'unknown'))
        self.assertIn('torn', self.run_all(account, b'{"id":"x"}'))
        self.assertIn('collision', self.run_all(account, guard.encode(dict(id='flow:spend:OK', amount=1))))

    def test_real_copies(self):
        a, s = real_copies(self)
        actual, spend = a.read_bytes(), s.read_bytes()
        current_state_checks(self, a, s)
        added, data = self.run_all(actual, None)
        self.assertGreater(added, 0)
        self.assertNotIn(self.KEY.encode(), data)
        self.assertNotIsInstance(self.run_all(actual, b''), str)
        self.assertEqual((a.read_bytes(), s.read_bytes()), (actual, spend))

    def test_pinned_013(self):
        # J4845: the reviewed runner is frozen beside the tool; the live 013 runner may take
        # still-control fixes only while its accounting code stays identical.
        self.assertEqual(digest(guard.RUNNER.read_bytes()), guard.RUNNER_SHA)
        self.assertEqual(guard.LIVE_RUNNER.resolve(), READERS[2].resolve())
        self.assertEqual(guard.accounting_surface(READERS[2].read_bytes()),
                         guard.accounting_surface(guard.RUNNER.read_bytes()))

class RunnerPin(unittest.TestCase):
    """J4845: frozen reviewed runner vs live 013 runner."""
    setUp = Correction.setUp

    def _swap(self, attr, data):
        tmp = Path(self.tmp.name) / f'swap_{attr}.py'
        tmp.write_bytes(data)
        return patch.object(guard, attr, tmp)

    def test_frozen_runner_change_refuses(self):
        with self._swap('RUNNER', guard.RUNNER.read_bytes() + b'\n'):
            with self.assertRaisesRegex(ValueError, 'pinned 013 runner changed'):
                guard.modules()

    def test_live_runner_accounting_drift_refuses(self):
        live = READERS[2].read_bytes()
        for old, new in ((b'kind == "session_blocked"', b'kind == "gone"'),
                         (b'def now_iso()', b'def now_iso(_=0)'),
                         (b'class WriterLock', b'class WriterLock(object)')):
            self.assertIn(old, live)
            with self.subTest(old=old), self._swap('LIVE_RUNNER', live.replace(old, new, 1)):
                with self.assertRaisesRegex(ValueError, 'accounting differs'):
                    guard.modules()
        with self._swap('LIVE_RUNNER', live + b'\nSTILL_UI_ONLY = 1\n'):
            guard.modules()  # a change outside the accounting code is allowed

    def test_plan_and_approval_bind_live_runner(self):
        plan, _, _ = guard.prepare(self.a, self.s, at='2026-12-04T00:00:00+00:00', by='codex')
        self.assertEqual(plan['live_runner_sha256'], digest(READERS[2].read_bytes()))
        self.assertEqual(guard.pins(plan)['live_runner_sha256'], plan['live_runner_sha256'])
        approval = approve(plan)
        with self._swap('LIVE_RUNNER', READERS[2].read_bytes() + b'\nSTILL_UI_ONLY = 1\n'):
            with self.assertRaisesRegex(ValueError, 'does not pin'):
                guard.check_approval(approval, plan)
            with self.assertRaisesRegex(ValueError, 'dependency pin changed'):
                guard.execute(self.state, self.spend, plan)


class Tree:
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.ledger = guard.encode(dict(kind='reserve', id='R', cap=900, film='HOS:008'))

    def put(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text) if isinstance(text, str) else p.write_bytes(text)
        return p

    def scan(self):
        with patch.object(rd, 'scan_processes', return_value=[]):
            return rd.inventory(self.ledger, self.ledger, roots=[self.root])

    def classes(self):
        return {Path(r['path']).name: r['class'] for r in self.scan()['readers']}


class Inventory(Tree, unittest.TestCase):
    def test_hostile_code_never_runs(self):
        flag = self.root / 'ran'
        boom = f"open({str(flag)!r},'w').write('x')"
        good = 'def snapshot(self):\n  return {"liability":0,"pending":False}\n'
        for i, text in enumerate((
                f'class SharedFlowAccounting:\n x={boom}\n {good}',
                f'class SharedFlowAccounting({boom}):\n {good}',
                f'class SharedFlowAccounting:\n def snapshot(self, a={boom}):\n  return {{}}',
                f'class SharedFlowAccounting:\n @({boom})\n def snapshot(self):\n  return {{}}',
                f'class SharedFlowAccounting:\n def snapshot(self):\n  {boom}\n  return {{"liability":0,"pending":False}}',
                'class SharedFlowAccounting:\n def snapshot(self):\n  return self.path.write_text("x")',
                'class SharedFlowAccounting:\n def snapshot(self):\n  return ().__class__.__bases__',
                f'class SharedFlowAccounting:\n def snapshot(self):\n  import os\n  return {{}}',
                f'if True:\n class SharedFlowAccounting:\n  x={boom}')):
            self.put(f'h{i}.py', text)
        self.assertTrue(all(c == 'incompatible_implementation' for c in self.classes().values()))
        self.assertEqual(len(self.classes()), 9)
        self.assertFalse(flag.exists())

    def test_exporter_mismatch_is_incompatible(self):
        old = READERS[0].read_text().replace("('POLICY_REFUSED', 'SESSION_BLOCKED', 'GENERATION_FAILED')", "('POLICY_REFUSED', 'GENERATION_FAILED')")
        self.put('old.py', old)
        self.put('new.py', READERS[0].read_bytes())
        self.assertEqual(self.classes(), {'old.py': 'incompatible_implementation', 'new.py': 'implementation'})

    def test_dynamic_dependency_resolved_hashed_and_refused(self):
        rel = '02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/hybrid_runner_v02.py'
        self.put(rel, (REPO / rel).read_bytes())
        self.assertEqual(self.classes(), {'hybrid_runner_v02.py': 'unresolved'})
        dep = self.put(str(READERS[2].relative_to(REPO)), READERS[2].read_bytes())
        report = self.scan()
        row = next(r for r in report['readers'] if 'hybrid' in r['path'])
        # J4845: the dependency hash recorded is that of the live runner actually resolved.
        self.assertEqual((row['class'], row['dependencies'][0]['sha256']),
                         ('dynamic_consumer', digest(READERS[2].read_bytes())))
        require_compatible(report)
        dep.write_text(dep.read_text().replace('kind == "session_blocked"', 'kind == "gone"').replace('kind == "reserve"', 'kind == "x"'))
        self.assertEqual(self.classes()['hybrid_runner_v02.py'], 'incompatible_consumer')
        with self.assertRaises(ValueError):
            require_compatible(self.scan())

    def test_tests_are_pinned_by_content_not_name(self):
        src = (REPO / 'tests/test_flow_policy_refusal.py').read_bytes()
        self.put('anything.py', src)
        self.put('test_flow_policy_refusal.py', src + b'\nX = 1\n')
        self.put('test_new.py', 'def test_a():\n SharedFlowAccounting()\n')
        self.put('note.py', '# account.jsonl is mentioned\nX = 1\n')
        self.put('tool.sh', 'cat account.jsonl\n')
        self.assertEqual(self.classes(), {'anything.py': 'read_only_test', 'test_flow_policy_refusal.py': 'unresolved',
                                          'test_new.py': 'unresolved', 'note.py': 'reference_only', 'tool.sh': 'unresolved'})

    def test_missing_root_blocks(self):
        with patch.object(rd, 'scan_processes', return_value=[]):
            report = rd.inventory(b'', b'', roots=[self.root / 'gone'])
        self.assertFalse(report['coverage_complete'])
        with self.assertRaises(ValueError):
            require_compatible(report)



class RegisteredConsumers(Tree, unittest.TestCase):
    """J4984 (J4981 ruling step 6): current HOS-main consumers that load the 013 runner by repo path."""
    DEP = '02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py'
    NEW = ('02_Video-Projects/009_The-Falling-Moon-Gravity/08_Thumbnail/_mint_hos_009_thumbs_flow_v01.py',
           'jobs/reviews/J4653/audit.py', 'jobs/reviews/J4725/post_entry9.py')

    def test_entries_pin_current_content_and_name_the_loaded_runner(self):
        registry = rd.load_registry()
        for rel in self.NEW:
            data = (REPO / rel).read_bytes()
            entry = registry[digest(data)]
            self.assertEqual(entry, {'class': 'dynamic_consumer', 'dependencies': [self.DEP], 'source': rel})
            # The entry must describe what the script really loads: the 013 runner, relative to this repo.
            self.assertIn(b'013_Darwin-Wallace-Evolution/07_Edit-Project', data, rel)
            self.assertIn(b'_mint_flow_v01_pass1', data, rel)
            self.assertNotIn(b'/Users/', data, rel)
            self.assertNotIn(b'/Volumes/', data, rel)

    def test_dependency_resolved_replayed_and_refused(self):
        for rel in self.NEW:
            self.put(rel, (REPO / rel).read_bytes())
        names = {Path(rel).name for rel in self.NEW}
        self.assertEqual(set(self.classes().values()), {'unresolved'})
        dep = self.put(self.DEP, (REPO / self.DEP).read_bytes())
        report = self.scan()
        rows = {Path(r['path']).name: r for r in report['readers']}
        for name in names:
            self.assertEqual(rows[name]['class'], 'dynamic_consumer', name)
            self.assertEqual(rows[name]['dependencies'][0]['sha256'], digest((REPO / self.DEP).read_bytes()))
        require_compatible(report)
        # A dependency that no longer replays session_blocked makes every consumer incompatible.
        dep.write_text(dep.read_text().replace('kind == "session_blocked"', 'kind == "gone"').replace('kind == "reserve"', 'kind == "x"'))
        classes = self.classes()
        self.assertEqual({classes[n] for n in names}, {'incompatible_consumer'})
        with self.assertRaises(ValueError):
            require_compatible(self.scan())

    def test_edited_copy_is_not_registered(self):
        for rel in self.NEW:
            self.put(rel, (REPO / rel).read_bytes() + b'\n# edited\n')
        self.put(self.DEP, (REPO / self.DEP).read_bytes())
        classes = self.classes()
        self.assertEqual({classes[Path(rel).name] for rel in self.NEW}, {'unresolved'})

    def test_consumers_with_a_missing_guard_stay_blocking(self):
        # J4987: J2642's reconcile_chained.py loaded a deleted /Volumes/MiniWork runner copy. It is retired from
        # the tree (original bytes in git history, see jobs/reviews/J2642/RETIRED.md) and was never registered.
        self.assertFalse((REPO / 'jobs/reviews/J2642/reconcile_chained.py').exists())
        self.assertNotIn(J2642_RETIRED_SHA, rd.load_registry())
        # A J2598-shaped runner copy away from its dependency (as in _desk/state/flow/hos008-j2241) is unresolved.
        self.put('state/flow/hos008-j2241/j2598_t4.py', J2598_FIXTURE)
        report = self.scan()
        row = next(r for r in report['readers'] if r['path'].endswith('j2598_t4.py'))
        self.assertEqual(row['class'], 'unresolved')
        with self.assertRaises(ValueError):
            require_compatible(report)


J2598 = '02_Video-Projects/008_Lightning-Franklin/07_Edit-Project/J2598/runner.py'
J2598_DECLARED = '02_Video-Projects/009_The-Falling-Moon-Gravity/07_Edit-Project/_mint_flow_v05_tranche2.py'
J2598_OLD_SHA = '9f9ed98a394647ba149b7d2fe091b98ccfd55020d83914bfc1ef0fb18f161fa3'
# J4994: the real J2598 runner is retired from the tree (bytes in git history, see J2598/RETIRED.md). This inline
# fixture keeps its loader shape verbatim: an absolute deleted-worktree REPO, the declared tranche-2 guard loaded under
# it, no path.parents, and a SharedFlowAccounting use. It is never executed.
J2598_FIXTURE = (
    b"import importlib.util,sys\n"
    b"from pathlib import Path\n"
    b"REPO=Path('/Users/benjaminoats/_desk/wt/hos-J2241')\n"
    b"def load(name,path):\n"
    b" s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);"
    b"sys.modules[name]=m;s.loader.exec_module(m);return m\n"
    b"g=load('j2241_guard',REPO/'" + J2598_DECLARED.encode() + b"')\n"
    b"def main():\n"
    b" with g.SharedFlowAccounting() as accounting:\n"
    b"  assert not accounting.snapshot()['pending'],'Shared pending submission blocks work'\n")
J2642_RETIRED_SHA = '4b36a66c51e150ffbe15e154231058555bc42ff2a13c5d0398bf5043bbb518fc'
# A loader root (repo, runner or base) pinned to an absolute machine path instead of the script's own location.
ABSOLUTE_LOADER = re.compile(rb"""^(?:REPO|ROOT|RUNNER|BASE|HOS)\s*=\s*Path\(\s*['"]/(?:Users|Volumes|private|tmp)/""", re.M)


class AbsoluteLoaderMismatch(Tree, unittest.TestCase):
    """J4987 (J4985 ruling): a consumer whose real loader is an absolute (deleted-worktree) path is not accepted
    through a registry entry that declares a repo-relative dependency."""

    def test_j2598_runner_is_retired_and_unregistered(self):
        # J4994: removed from the tree, not repointed or registered; its evidence files stay.
        self.assertFalse((REPO / J2598).exists())
        self.assertTrue((REPO / J2598).with_name('RETIRED.md').is_file())
        for name in ('CREATE.json', 'REPORT.md', 'TAKE.json'):
            self.assertTrue((REPO / J2598).with_name(name).is_file(), name)
        registry = rd.load_registry()
        self.assertNotIn(J2598_OLD_SHA, registry)
        self.assertNotIn(digest(J2598_FIXTURE), registry)
        self.assertNotIn(J2598, [e['source'] for e in registry.values()])
        self.assertIn(J2598_OLD_SHA, (REPO / J2598).with_name('RETIRED.md').read_text())

    def test_j2598_runner_loads_an_absolute_worktree_not_its_old_declaration(self):
        data = J2598_FIXTURE
        # The declared file name appears, but it is resolved under a fixed absolute (now deleted) worktree,
        # not relative to the runner's own repository, so the repo-relative declaration did not describe it.
        self.assertIn(b"REPO=Path('/Users/benjaminoats/_desk/wt/hos-J2241')", data)
        self.assertIn(b"load('j2241_guard',REPO/'" + J2598_DECLARED.encode() + b"')", data)
        self.assertNotIn(b'Path(__file__).resolve().parents', data)

    def test_false_j2598_entry_is_gone_and_runner_stays_unresolved_next_to_its_old_dependency(self):
        registry = rd.load_registry()
        self.assertNotIn(J2598_OLD_SHA, registry)
        self.assertNotIn(J2598, [e['source'] for e in registry.values()])
        data = J2598_FIXTURE
        # Even with the formerly declared repo-relative dependency present and replaying OK, the runner is refused.
        self.put(J2598, data)
        self.put(J2598_DECLARED, (REPO / J2598_DECLARED).read_bytes())
        report = self.scan()
        row = next(r for r in report['readers'] if r['path'].endswith('J2598/runner.py'))
        self.assertEqual((row['class'], row['reason']), ('unresolved', 'consumer not in the hash-pinned registry'))
        with self.assertRaises(ValueError):
            require_compatible(report)

    def test_the_old_entry_would_have_accepted_it(self):
        # Why the entry had to go: classify trusts the declared dependency, so the mismatch passed as compatible.
        data = J2598_FIXTURE
        self.put(J2598, data)
        self.put(J2598_DECLARED, (REPO / J2598_DECLARED).read_bytes())
        old = dict(rd.load_registry(), **{digest(data): {
            'class': 'dynamic_consumer', 'dependencies': [J2598_DECLARED], 'source': J2598}})
        ok = lambda *_: ({'result': 'OK'},) * 2
        kind, _ = rd.classify(self.root / J2598, data, ok, old, set())
        self.assertEqual(kind, 'dynamic_consumer')
        kind, details = rd.classify(self.root / J2598, data, ok, rd.load_registry(), set())
        self.assertEqual((kind, details['reason']), ('unresolved', 'consumer not in the hash-pinned registry'))

    def test_every_registered_consumer_loads_what_it_declares(self):
        # Registry-wide: a dynamic_consumer present in this repo at its pinned hash must not load an absolute
        # /Users or /Volumes path and must name each declared dependency in its own bytes.
        checked = 0
        for sha, entry in rd.load_registry().items():
            if entry['class'] != 'dynamic_consumer' or not (REPO / entry['source']).is_file():
                continue
            data = (REPO / entry['source']).read_bytes()
            if digest(data) != sha:
                continue
            checked += 1
            self.assertIsNone(ABSOLUTE_LOADER.search(data), entry['source'])
            for dep in entry['dependencies']:
                self.assertIn(Path(dep).stem.encode(), data, (entry['source'], dep))
        self.assertGreaterEqual(checked, 3)

    def test_registered_absolute_loader_with_relative_declaration_is_caught(self):
        # The invariant above fails on a synthetic copy of the J2642/J2598 pattern.
        loader = (b"from pathlib import Path\nimport importlib.util\n"
                  b"RUNNER=Path('/Volumes/MiniWork/scratch/gone/02_Video-Projects/013_Darwin-Wallace-Evolution/"
                  b"07_Edit-Project/_mint_flow_v01_pass1.py')\n"
                  b"spec=importlib.util.spec_from_file_location('runner',RUNNER)\n")
        self.assertIsNotNone(ABSOLUTE_LOADER.search(loader))
        self.assertIsNotNone(ABSOLUTE_LOADER.search(J2598_FIXTURE))
        retired = loader.replace(b'/Volumes/MiniWork/scratch/gone/', b'')
        self.assertIsNone(ABSOLUTE_LOADER.search(retired))


@unittest.skipUnless(shutil.which('lsof'), 'process guard needs lsof (the Mini has it)')
class ProcessGuard(Tree, unittest.TestCase):
    """Real subprocesses on a temporary .../flow/shared path."""

    def setUp(self):
        super().setUp()
        self.state = self.root / 'state/flow/shared'
        self.state.mkdir(parents=True)
        self.runner, proposal = guard.modules()
        events = [dict(kind='reserve', id='J2241', cap=900, film='HOS:008'),
                  dict(kind='intent', id=proposal.KEY, reservation='J2241', amount=100),
                  dict(kind='charged', id=proposal.KEY, evidence={'balance': 12690}), dict(kind='release', id='J2241')]
        self.a = b''.join(guard.encode(e) for e in events)
        (self.state / 'account.jsonl').write_bytes(self.a)
        self.spend = self.put('05_Analytics/ai_spend/ledger.jsonl', guard.encode(dict(
            kind='spend', pool='flow', id='flow:spend:' + proposal.KEY, charge=proposal.KEY, amount=100, film='HOS:008')))
        self.s = self.spend.read_bytes()
        plan, _, _ = guard.prepare(self.a, self.s, at='2026-12-04T00:00:00+00:00', by='codex')
        self.plan = plan
        self.planfile = self.put('plan.json', json.dumps(plan))
        # Only the scan roots are narrowed, to keep the test off the real tree; every gate runs.
        tree = self.root / 'tree'
        tree.mkdir()
        shutil.copy(READERS[2], tree / 'reader.py')
        self.harness = self.put('harness.py', f"""import sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, {str(REPO / 'jobs/reviews/J4682')!r})
import readers
readers.ROOTS[:] = [Path({str(tree)!r})]
import guarded_apply
guarded_apply.main()
""")

    def cli(self, *extra, shell=False):
        cmd = [sys.executable, str(self.harness), '--state', str(self.state), '--spend', str(self.spend), '--plan', str(self.planfile), *extra]
        if shell:
            import shlex
            cmd = ['/bin/sh', '-c', shlex.join(cmd) + '; exit $?']
        return subprocess.run(cmd, capture_output=True, text=True, env=dict(os.environ, HOME=str(self.root)), timeout=90)

    def test_cli_dry_run_and_shell_do_not_self_match(self):
        for shell in (False, True):
            out = self.cli(shell=shell)
            self.assertEqual(out.returncode, 0, out.stderr[-600:])
            self.assertEqual(json.loads(out.stdout)['mode'], 'dry-run')
        self.assertEqual((self.state / 'account.jsonl').read_bytes(), self.a)
        for extra in (['--apply'], ['--apply', '--approval', str(self.put('blank.json', '"  "'))]):
            self.assertNotEqual(self.cli(*extra).returncode, 0)
        self.assertEqual((self.state / 'account.jsonl').read_bytes(), self.a)

    def test_cli_apply_records_receipt(self):
        out = self.cli('--apply', '--approval', str(self.put('ok.json', json.dumps(approve(self.plan)))))
        self.assertEqual(out.returncode, 0, out.stderr[-600:])
        self.assertEqual(json.loads(out.stdout)['approval']['reviewer'], 'gemini')
        self.assertEqual(digest(self.spend.read_bytes()), self.plan['spend_after'])

    def test_real_concurrent_writers_refuse(self):
        wait = 'import time\nprint("up", flush=True)\ntime.sleep(60)\n'
        text = 'X = "SharedFlowAccounting"\n' + wait
        copy = self.put('innocent name.py', text)
        bare = self.put('innocent', text)
        named = self.put('_mint_other.py', wait)
        script = self.put('tool.sh', '# account.jsonl\necho up\nsleep 60\n:\n')
        holder = self.put('plain.py', f'f = open({str(self.state / "account.jsonl")!r}, "a")\n' + wait)
        for argv in ([str(copy)], [copy.name], [str(bare)], [str(named)], [str(holder)],
                     ['-c', '"flow/shared"\n' + wait],
                     ['-c', '"account.jsonl"\n' + wait, str(REPO / 'jobs/reviews/J4682/readers.py')],
                     ['/bin/sh', str(script)]):
            with self.subTest(argv=argv):
                proc = subprocess.Popen(argv if argv[0] == '/bin/sh' else [sys.executable, *argv], cwd=self.root, stdout=subprocess.PIPE, text=True, start_new_session=True)
                try:
                    proc.stdout.readline()
                    out = self.cli()
                    self.assertNotEqual(out.returncode, 0)
                    self.assertIn('possible active writer', out.stderr)
                finally:
                    os.killpg(proc.pid, signal.SIGKILL)
                    proc.wait()
                    proc.stdout.close()
        self.assertEqual((self.state / 'account.jsonl').read_bytes(), self.a)


if __name__=='__main__': unittest.main()
