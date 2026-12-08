"""Safety boundary tests: mocks cannot perform browser or paid operations.

J5158: copy of test_mint_flow_v01_retake5.py (which stays byte-identical, as do the retake3
and retake4 tests) for the take-7 runner _mint_flow_v01_retake6.py. The module alias stays `t4`
so the inherited tests read the same as before; it loads the take-7 runner."""
import copy
from contextlib import ExitStack
import os
from types import SimpleNamespace
import importlib.util
import json
from pathlib import Path
import tempfile
import subprocess
import unittest
from unittest.mock import Mock, patch
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('t7', HERE / '_mint_flow_v01_retake6.py')
t4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t4)
REAL_IDENTITY = t4.attached_identity
REAL_NOREF = t4.no_ref_attached


def picture(path, seed, size=(1280, 720)):
    """Deterministic blocky test picture; different seeds look different."""
    import random
    from PIL import Image
    rnd = random.Random(seed)
    small = Image.new('RGB', (16, 9))
    small.putdata([tuple(rnd.randrange(256) for _ in range(3)) for _ in range(144)])
    path.parent.mkdir(parents=True, exist_ok=True)
    small.resize(size, Image.BICUBIC).save(path)
    return path


def data_uri(path, size=(320, 180), quality=70):
    """What Flow shows: a smaller, recompressed copy."""
    import base64, io
    from PIL import Image
    buf = io.BytesIO()
    with Image.open(path) as im:
        im.convert('RGB').resize(size).save(buf, 'JPEG', quality=quality)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()

B1 = dict(model='Omni 1.2 Flash', frames_mode=True, allow_omni=True)


def fresh_entitlement(digest, balance=5000, age=0.0):
    """What p1._read_still_entitlement returns from the Account-only step."""
    import time
    return dict(account_sha256=digest, ultra=True, balance=balance,
                read_at='2026-12-08T03:00:00Z', monotonic=time.monotonic() - age)


class Guards(unittest.TestCase):
    def setUp(self):
        self.board = t4.load_board()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.state = Path(self.tmp.name)
        self.frame = self.state / Path(self.board['row']['still']['file']).name
        self.frame.write_bytes(b'fake reviewed still')
        self.board = copy.deepcopy(self.board)
        self.board['row']['still']['file'] = str(self.frame)
        self.receipt = self.state / 'still_t7.receipt.json'
        self.receipt_data = dict(maker='codex', mode='still', row_id=t4.ROW, take=t4.TAKE,
            sha256=t4.p1.sha256_file(self.frame), record=dict(board_sha256=t4.BOARD_SHA, maker='codex'))
        self.receipt.write_text(json.dumps(self.receipt_data))
        self.state_patch = patch.object(t4, 'STATE', self.state)
        self.state_patch.start()
        # Guard-level tests stub identity; identity and run() tests use the real function.
        identity = patch.object(t4, 'attached_identity', return_value=dict(src='offline', evidence={}))
        identity.start(); self.addCleanup(identity.stop)
        noref = patch.object(t4, 'no_ref_attached', return_value=dict(src=None, evidence=dict(style_ref='none', attached=0)))
        noref.start(); self.addCleanup(noref.stop)
        self.addCleanup(self.state_patch.stop)
        self.approval = self.state / 'jobs' / 'reviews' / 'J9999' / 'STILL_PASS.json'
        self.approval.parent.mkdir(parents=True)
        self.pass_data = dict(status='PASS', kind='still', row_id=t4.ROW, take=t4.TAKE,
            board_sha256=t4.BOARD_SHA, still_sha256=t4.p1.sha256_file(self.frame),
            maker='codex', reviewer='gemini', ref='independent desk review',
            acceptance={str(i): 'PASS' for i in range(1,9)})
        self.approval.write_text(json.dumps(self.pass_data))

    def test_scoped_adapter_keeps_raw_bytes_and_restores_on_failure(self):
        raw = self.state / 'raw.mp4'; raw.write_bytes(b'original model bytes with audio')
        original_prompt = Mock(); original_strip = Mock()
        flow = SimpleNamespace(attach_image_to_prompt=Mock(), flow_prompt=original_prompt, configure_veo_settings=Mock(), veo=SimpleNamespace(strip_audio=original_strip))
        with patch.dict(os.environ, {'ORBIT_FLOW_VEO_MODEL':'ambient unsupported model'}):
            with self.assertRaisesRegex(RuntimeError, 'download failure'):
                with t4.exact_adapter_scope(flow, self.board, 'video', raw):
                    self.assertEqual(os.environ['ORBIT_FLOW_VEO_MODEL'], 'Omni 1.2 Flash')
                    prompt = self.board['row']['video']['prompt']
                    self.assertEqual(flow.flow_prompt(prompt, start_frame=self.frame), prompt)
                    with self.assertRaises(t4.GuardError): flow.flow_prompt('wrapped '+prompt)
                    flow.veo.strip_audio(raw)
                    self.assertEqual(raw.read_bytes(), b'original model bytes with audio')
                    with self.assertRaises(t4.GuardError): flow.veo.strip_audio(self.frame)
                    raise RuntimeError('download failure')
            self.assertEqual(os.environ['ORBIT_FLOW_VEO_MODEL'], 'ambient unsupported model')
        self.assertIs(flow.flow_prompt, original_prompt)
        self.assertIs(flow.veo.strip_audio, original_strip)
        original_strip.assert_not_called()

    def test_scoped_adapter_restores_absent_model(self):
        flow = SimpleNamespace(attach_image_to_prompt=Mock(), flow_prompt=Mock(), configure_veo_settings=Mock(), veo=SimpleNamespace(strip_audio=Mock()))
        with patch.dict(os.environ, {}, clear=True):
            with t4.exact_adapter_scope(flow, self.board, 'video', self.state/'raw.mp4'):
                self.assertEqual(os.environ['ORBIT_FLOW_VEO_MODEL'], 'Omni 1.2 Flash')
            self.assertNotIn('ORBIT_FLOW_VEO_MODEL', os.environ)

    def test_confirmed_charge_exports_without_posting_on_balance_failure(self):
        archive = self.state/'archive'; archive.mkdir()
        spend = self.state/'spend.jsonl'
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, \
             patch.object(t4.p1, 'canonical_spend_ledger', return_value=spend), \
             patch.object(t4.p1, 'require_active_spend_destination'):
            acct.reserve(t4.RESERVATION,'HOS:013',24,live=5000,floor=3000)
            acct.intent(t4.RESERVATION+'_VIDEO',t4.RESERVATION,24,live=5000,floor=3000)
            # An uncertain click is never exported, posted, or cleared by audit.
            t4.confirmed_charge_audit(acct,self.state,archive,maker='macbook')
            self.assertFalse(spend.exists())
            self.assertTrue(acct.snapshot()['pending'])
            acct.resolve(t4.RESERVATION+'_VIDEO',submitted=True,evidence={'ui':{'balances':[5000]}})
            t4.confirmed_charge_audit(acct,self.state,archive,maker='macbook',
                error={'type':'GuardError','message':'unexpected post-Create balance'})
            charge = acct.snapshot()['charges'][t4.RESERVATION+'_VIDEO']
            self.assertFalse(charge['posted'])
            self.assertEqual(acct.snapshot()['liability'],24)
            rows = [json.loads(line) for line in spend.read_text().splitlines()]
            self.assertEqual([r['amount'] for r in rows if r['kind']=='spend'],[24])
            self.assertTrue(all(r['by']=='macbook' for r in rows))
            audit = self.state/'video_t7.charge_audit.json'
            self.assertEqual(audit.read_bytes(),(archive/audit.name).read_bytes())
            data = json.loads(audit.read_text())
            self.assertEqual(data['charge']['status'],'CHARGED')
            self.assertFalse(data['keep'])
            with patch.object(t4,'paths',return_value=(self.frame,archive,archive/'clip.mp4')):
                self.assertIn(str(audit),t4.recover(self.board)['records'])

    def test_archive_failure_does_not_suppress_confirmed_spend_export(self):
        spend = self.state/'spend.jsonl'
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, \
             patch.object(t4.p1,'canonical_spend_ledger',return_value=spend), \
             patch.object(t4.p1,'require_active_spend_destination'), \
             patch.object(t4.p1,'archive_verified',side_effect=OSError('NAS unavailable')):
            acct.reserve(t4.RESERVATION,'HOS:013',24,live=5000,floor=3000)
            acct.intent(t4.RESERVATION+'_VIDEO',t4.RESERVATION,24,live=5000,floor=3000)
            acct.resolve(t4.RESERVATION+'_VIDEO',submitted=True,evidence={'ui':{'balances':[5000]}})
            with self.assertRaisesRegex(OSError,'NAS unavailable'):
                t4.confirmed_charge_audit(acct,self.state,self.state/'archive',maker='macbook')
            rows = [json.loads(line) for line in spend.read_text().splitlines()]
            self.assertEqual([r['amount'] for r in rows if r['kind']=='spend'],[24])
            self.assertTrue((self.state/'video_t7.charge_audit.json').is_file())
            self.assertFalse(acct.snapshot()['charges'][t4.RESERVATION+'_VIDEO']['posted'])

    def test_charge_audit_persisted_when_spend_export_fails(self):
        archive = self.state/'archive'; archive.mkdir()
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, \
             patch.object(t4.p1, 'canonical_spend_ledger',return_value=self.state/'spend'), \
             patch.object(acct,'export_ai_spend',side_effect=OSError('disk failure')):
            acct.reserve(t4.RESERVATION,'HOS:013',24,live=5000,floor=3000)
            acct.intent(t4.RESERVATION+'_VIDEO',t4.RESERVATION,24,live=5000,floor=3000)
            acct.resolve(t4.RESERVATION+'_VIDEO',submitted=True,evidence={'ui':{'balances':[5000]}})
            with self.assertRaises(OSError):
                t4.confirmed_charge_audit(acct,self.state,archive,maker='gemini')
            self.assertTrue((self.state/'video_t7.charge_audit.json').is_file())
            self.assertTrue((archive/'video_t7.charge_audit.json').is_file())
            self.assertEqual(acct.snapshot()['charges'][t4.RESERVATION+'_VIDEO']['status'],'CHARGED')

    def test_video_preclick_refusal_resolves_but_click_timeout_stays_pending(self):
        for uncertain in (False, True):
            state = self.state/str(uncertain); state.mkdir()
            page = Mock(); count = 0
            raw = self.valid_raw('video')
            def evaluate(script, *args):
                nonlocal count
                if script == t4.PROMPT_JS: return self.board['row']['video']['prompt']
                if script == t4.SETTINGS_JS: return self.valid_settings()
                if script == t4.FRAMES_JS:
                    return dict(frames=True, resolution=['720p'], start=True, end_empty=True)
                count += 1
                return dict(ready=uncertain or count == 1, target=dict(x=100,y=200))
            page.evaluate.side_effect = evaluate
            page.mouse.click.side_effect = TimeoutError('uncertain')
            with t4.p1.SharedFlowAccounting(state/'shared') as acct, \
                 patch.object(t4, 'cutoff'), \
                 patch.object(t4, 'still_pass', return_value='digest'), \
                 patch.object(t4.p1, 'read_live_balance', return_value=5000), \
                 patch.object(t4.p1, 'read_live_evidence', return_value=raw), \
                 patch.object(t4, 'video_evidence', return_value=(raw,raw)):
                with self.assertRaises(TimeoutError if uncertain else t4.GuardError):
                    t4.create(page, acct, self.board, 'video', state, maker='macbook', frame=self.frame)
                snapshot = acct.snapshot()
                self.assertEqual(snapshot['pending'], uncertain)
                self.assertEqual(snapshot['reservations'][t4.RESERVATION]['active'], uncertain)
                self.assertEqual(page.mouse.click.call_count, int(uncertain))
                self.assertTrue((state/'video_t7.intent.json').exists())
                self.assertEqual((state/'video_t7.not_submitted.json').exists(), not uncertain)
                with self.assertRaises(t4.GuardError):
                    t4.create(page, acct, self.board, 'video', state, maker='macbook')
                self.assertEqual(page.mouse.click.call_count, int(uncertain))

    def test_video_real_validator_overlay_order_and_charge(self):
        # Real validation/accounting/approval/submit path; only the browser DOM
        # transport and private account identity source are substituted.
        page = Mock()
        overlay = False
        # Live Flow: ULTRA is not in the Settings-only snapshot (J5133 MINI_PROBE_LIVE.json).
        raw = self.valid_raw('video') | dict(ultra=False)
        def evaluate(script, *args):
            if script == t4.PROMPT_JS:
                return self.board['row']['video']['prompt']
            if script == t4.SETTINGS_JS: return self.valid_settings()
            if script == t4.FRAMES_JS:
                self.assertTrue(overlay, 'Frames read before settings opened')
                return dict(frames=True, resolution=['720p'], start=True, end_empty=True)
            if script == t4.VIDEO_EVIDENCE_JS:
                if args and isinstance(args[0], dict):
                    return dict(ready=True, target=dict(x=100,y=200))
                return raw if overlay else raw | dict(models=[], prices=[])
            self.fail('unexpected DOM probe')
        def open_overlay(current):
            nonlocal overlay
            overlay = True
            return True
        page.evaluate.side_effect = evaluate
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, \
             patch.object(t4, 'cutoff'), \
             patch.object(t4.p1, 'read_live_balance', return_value=5000), \
             patch.object(t4.p1, 'verify_account_list', return_value='private-account-digest'), \
             patch.object(t4.p1, '_read_still_entitlement',
                          side_effect=lambda p: fresh_entitlement('private-account-digest')) as account, \
             patch.object(t4.p1, '_overlay_state', return_value={'backdrops': 0, 'settings': 1}), \
             patch.object(t4.p1, '_open_settings_trigger_if_needed', side_effect=open_overlay) as opened:
            record = t4.create(page, acct, self.board, 'video', self.state,
                maker='macbook', frame=self.frame, approval=self.approval)
            self.assertEqual(record['start_sha256'], self.pass_data['still_sha256'])
            self.assertEqual(record['maker'], 'macbook')
            self.assertNotIn('redacted', json.dumps(record))
            self.assertEqual(opened.call_count, 1)
            self.assertEqual(account.call_count, 1)
            self.assertTrue(record['ui']['ultra'])
            self.assertFalse(record['ui']['settings_snapshot_ultra'])
            page.mouse.click.assert_called_once_with(100,200)
            charge = acct.snapshot()['charges'][t4.RESERVATION+'_VIDEO']
            self.assertEqual(charge['status'], 'CHARGED')
            self.assertFalse(charge['posted'])
            acct.reconcile_posted(t4.RESERVATION+'_VIDEO', evidence={'before':5000,'after':4976})
            self.assertTrue(acct.snapshot()['charges'][t4.RESERVATION+'_VIDEO']['posted'])

    def test_intent_write_failure_releases_only_new_reservation(self):
        for existing in (False, True):
            state = self.state/str(existing); state.mkdir()
            page = Mock(); raw = self.valid_raw('still')
            page.evaluate.side_effect = lambda script,*args: (
                self.board['row']['still']['prompt'] if script == t4.PROMPT_JS
                else dict(ready=True,target=dict(x=100,y=200)))
            with t4.p1.SharedFlowAccounting(state/'shared') as acct, \
                 patch.object(t4,'cutoff'), \
                 patch.object(t4.p1,'read_live_balance',return_value=5000), \
                 patch.object(t4,'still_ready',return_value=(raw,raw,dict(ready=True,target=dict(x=100,y=200)))), \
                 patch.object(t4,'intent_once',side_effect=OSError('intent disk write failed')):
                if existing:
                    acct.reserve(t4.RESERVATION,'HOS:013',24,live=5000,floor=3000)
                with self.assertRaisesRegex(OSError,'intent disk write failed'):
                    t4.create(page,acct,self.board,'still',state,maker='macbook')
                self.assertFalse(acct.snapshot()['pending'])
                self.assertEqual(acct.snapshot()['reservations'][t4.RESERVATION]['active'],existing)
                page.mouse.click.assert_not_called()

    def test_deterministic_refusal_preserves_intended_existing_reservation(self):
        page = Mock(); raw = self.valid_raw('still'); count = 0
        def evaluate(script, *args):
            nonlocal count
            if script == t4.PROMPT_JS: return self.board['row']['still']['prompt']
            count += 1
            return dict(ready=count == 1, target=dict(x=100,y=200))
        page.evaluate.side_effect = evaluate
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, \
             patch.object(t4, 'cutoff'), \
             patch.object(t4.p1, 'read_live_balance', return_value=5000), \
             patch.object(t4.p1, 'read_live_still_evidence', return_value=raw), \
             patch.object(t4, 'still_ready', side_effect=[(raw,raw,dict(ready=True,target=dict(x=100,y=200))), t4.GuardError('live UI drift')]):
            acct.reserve(t4.RESERVATION, 'HOS:013', 24, live=5000, floor=3000)
            with self.assertRaises(t4.GuardError):
                t4.create(page, acct, self.board, 'still', self.state, maker='macbook')
            self.assertTrue(acct.snapshot()['reservations'][t4.RESERVATION]['active'])
            self.assertEqual(acct.snapshot()['liability'], 24)
        page.mouse.click.assert_not_called()

    def test_still_overlay_protocol_validates_and_closes_on_every_refusal(self):
        raw=self.valid_raw('still')
        for changed in ({}, {'ultra':False}, {'prices':['Generating will use 5 credits']},
                {'accounts':[]}, {'models':['Nano Banana 2']}, {'outputs':['x2']},
                {'aspects':['9:16']}, {'balances':[4999]}, {'unknown':True},
                {'qualities':['Low']}, {'unknown_controls':['Turbo']}):
            page=Mock(); events=[]
            def evaluate(script,*args):
                if script==t4.OPEN_ACCOUNT_JS: events.append('account');return True
                if script==t4.p1.STILL_EVIDENCE_JS:
                    events.append('settings-read');return raw | changed
                if script==t4.STILL_CLOSED_JS: events.append('target');return dict(ready=True,target=dict(x=1,y=2))
                raise AssertionError('unknown transport')
            page.evaluate.side_effect=evaluate
            with patch.object(t4.p1,'_close_flow_overlays',side_effect=lambda p:events.append('close')), \
                 patch.object(t4.p1,'_open_settings_trigger_if_needed',side_effect=lambda p:events.append('settings') or True), \
                 patch.object(t4.p1,'verify_account_list',side_effect=lambda a: 'digest' if a==['redacted'] else (_ for _ in ()).throw(t4.GuardError('account'))):
                if changed:
                    with self.assertRaises(t4.GuardError): t4.still_ready(page,balance=5000)
                    self.assertEqual(events[-1],'close')
                    self.assertNotIn('target',events)
                else:
                    t4.still_ready(page,balance=5000,expected=raw)
                    self.assertEqual(events,['close','account','settings','settings-read','close','target'])
            page.mouse.click.assert_not_called()

    def test_still_overlay_ambiguity_drift_and_target_refuse(self):
        raw=self.valid_raw('still');page=Mock()
        for account,settings,expected,ready in [(False,True,None,True),(True,False,None,True),
                (True,True,raw | {'balances':[5001]},True),(True,True,None,False)]:
            def evaluate(script,*args):
                if script==t4.OPEN_ACCOUNT_JS:return account
                if script==t4.STILL_CLOSED_JS:return dict(ready=ready)
                return raw
            page.evaluate.side_effect=evaluate
            with patch.object(t4.p1,'_close_flow_overlays') as close, \
                 patch.object(t4.p1,'_open_settings_trigger_if_needed',return_value=settings), \
                 patch.object(t4.p1,'verify_account_list',return_value='digest'):
                with self.assertRaises(t4.GuardError):t4.still_ready(page,balance=5000,expected=expected)
                self.assertEqual(close.call_count,2)
            page.mouse.click.assert_not_called()

    def test_prompt_drift_during_final_still_overlay_never_clicks(self):
        page=Mock();raw=self.valid_raw('still');prompt=[self.board['row']['still']['prompt']];calls=[]
        page.evaluate.side_effect=lambda script,*a:prompt[0] if script==t4.PROMPT_JS else None
        def ready(*a,**kw):
            calls.append(1)
            if len(calls)==3:prompt[0]+=' changed'
            return raw,raw,dict(ready=True,target=dict(x=1,y=2))
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, patch.object(t4,'cutoff'), \
             patch.object(t4.p1,'read_live_balance',return_value=5000),patch.object(t4,'still_ready',side_effect=ready):
            with self.assertRaisesRegex(t4.GuardError,'prompt differs'):
                t4.create(page,acct,self.board,'still',self.state,maker='codex')
            self.assertFalse(acct.snapshot()['reservations'][t4.RESERVATION]['active'])
        self.assertTrue((self.state/'still_t7.not_submitted.json').exists())
        page.mouse.click.assert_not_called()

    def test_closed_composer_javascript_refuses_real_dom_drift(self):
        # Execute production JS, including inherited target/hit testing, in Node.
        harness=r"""
const input=JSON.parse(require('fs').readFileSync(0,'utf8'));
const node=(text,attrs={})=>({innerText:text,disabled:false,
 getAttribute:k=>attrs[k]||null,getBoundingClientRect:()=>({left:10,top:10,width:100,height:40}),contains:()=>false});
const pill=node(input.pill||'🍌 Nano Banana 2.1 crop_16_9 x1');
const create=node('Create');
const account=node('',{'aria-label':'Account details: ('+(input.account||'studio@example.invalid')+')'});
global.location={hostname:input.host||'flow.google.com'};
global.innerWidth=1200;global.innerHeight=900;
global.getComputedStyle=()=>({visibility:'visible',display:'block'});
global.document={body:{innerText:''},elementFromPoint:()=>input.obstructed?{}:create,
 querySelectorAll:q=>{
 if(q==='button[aria-label="Settings trigger"]')return input.duplicate?[pill,pill]:[pill];
 if(q==='.cdk-overlay-backdrop')return input.overlay?[node('')]:[];
 if(q==='button[aria-label="Select model family"]')return input.settings?[node('')]:[];
 if(q==='button')return [pill,create];
 if(q==='[aria-label]')return [account];
 return [];
 }};
const fn=eval('('+input.js+')');
process.stdout.write(JSON.stringify(fn({host:'flow.google.com',accounts:['studio@example.invalid']})));
"""
        for drift in ({},{'pill':'🍌 Nano Banana 2.1 crop_9_16 x1'},
                {'pill':'🍌 Nano Banana 2.1 crop_16_9 x2'}, {'duplicate':True},
                {'account':'other@example.invalid'},{'obstructed':True},
                {'overlay':True},{'settings':True},{'host':'example.invalid'}):
            result=subprocess.run(['node','-e',harness],input=json.dumps({'js':t4.STILL_CLOSED_JS}|drift),
                text=True,capture_output=True,check=True)
            self.assertEqual(json.loads(result.stdout)['ready'],not bool(drift),drift)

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
        self.assertEqual(t4.still_pass(self.board,self.frame,self.approval),self.pass_data['still_sha256'])
        for key,value in [('still_sha256','0'*64),('sha256','0'*64),('reviewer','codex'),('take',3),('status','REVIEW'),
                          ('board_sha256','wrong'),('acceptance',{}),('ref','')]:
            bad = self.pass_data | {key:value}; self.approval.write_text(json.dumps(bad))
            with self.assertRaises(t4.GuardError): t4.still_pass(self.board,self.frame,self.approval)
        with self.assertRaises(t4.GuardError): t4.still_pass(self.board,self.frame,None)

    def test_cutoff(self):
        # J5133 Option B1 is post-cutoff only.
        for when in (t4.CUTOFF, datetime(2026,12,6,tzinfo=timezone.utc)):
            t4.cutoff(when)
        for when in (datetime(2026,12,4,23,59,59,tzinfo=timezone.utc), datetime(2026,11,1,tzinfo=timezone.utc)):
            with self.assertRaises(t4.GuardError): t4.cutoff(when)
        with self.assertRaises(t4.GuardError): t4.cutoff(datetime(2026,12,6))

    def test_frames_settings(self):
        good=dict(frames=True,resolution=['720p'],start=True,end_empty=True)
        t4.frame_settings(good)
        for key,value in [('frames',False),('resolution',[]),('start',False),('end_empty',False)]:
            with self.assertRaises(t4.GuardError): t4.frame_settings(good | {key:value})

    def test_atomic_duplicate_and_uncertain(self):
        t4.intent_once(self.state,'still',{'status':'SUBMITTING'})
        with self.assertRaises(t4.GuardError): t4.intent_once(self.state,'still',{})
        # Partial/torn intent is occupied too; an uncertain click must never be retried.
        (self.state/'video_t7.intent.json').write_bytes(b'{')
        with self.assertRaises(t4.GuardError): t4.intent_once(self.state,'video',{})

    def test_accounting_floor_all_reservations_price_and_cap(self):
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct:
            acct.reserve('OTHER','OWB:030',500,live=5000,floor=3000)
            with self.assertRaises(t4.GuardError): acct.reserve(t4.RESERVATION,'HOS:013',24,live=3523,floor=3000)
            acct.reserve(t4.RESERVATION,'HOS:013',24,live=3524,floor=3000)
            acct.intent('ONE',t4.RESERVATION,24,live=3524,floor=3000)
            with self.assertRaises(t4.GuardError): acct.intent('TWO',t4.RESERVATION,24,live=5000,floor=3000)
            with self.assertRaises(t4.GuardError): acct.reserve('NEW','HOS:008',100,live=5000,floor=3000)
            acct.resolve('ONE',submitted=True,evidence={'test':'confirmed'})
            with self.assertRaises(t4.GuardError): acct.intent('TWO',t4.RESERVATION,24,live=5000,floor=3000)

    def test_real_still_adapter_replaces_prompt_and_keeps_refusal_diagnostic_nonblocking(self):
        import sys
        from contextlib import ExitStack
        sys.path.insert(0, str(HERE.parents[2] / '04_Audio/tools'))
        sys.path.insert(0, str(HERE.parents[1] / '006_Trees-Are-Made-Of-Air/07_Edit-Project'))
        import orbit_flow_veo_ui as flow
        import _flow_still_v01 as tool
        page = Mock(); page.url='https://flow.google.com/project/offline'
        prompt = self.board['row']['still']['prompt']
        text = ['leftover prompt from an unrelated project']
        def key(key):
            if key in ('Backspace',): text[0]=''
        page.keyboard.press.side_effect=key
        page.keyboard.insert_text.side_effect=lambda value:text.__setitem__(0,text[0]+value)
        page.screenshot.side_effect=lambda *,path:Path(path).write_bytes(b'offline diagnostic')
        guard=Mock(side_effect=t4.GuardError('proven pre-submit refusal'))
        with ExitStack() as stack:
            for owner, name, value in [(tool,'resolve_style_refs',[self.frame]),
                    (tool,'infer_clips_root',self.state),(tool.v02,'close_overlays',None),
                    (tool.v02,'pill_text','Image'),(tool,'select_image_16x9',None),
                    (tool.v02,'clear_prompt_attachments',None),(tool,'attach_completed_style_ref',True),
                    (tool.v02,'ingredient_chip_count',1),(tool,'all_img_srcs',set()),
                    (flow,'ensure_agent_session',None),(flow,'editor_usable',True),
                    (flow,'editor_box',dict(x=0,y=0,w=500,h=80))]:
                stack.enter_context(patch.object(owner,name,return_value=value))
            stack.enter_context(patch.object(flow,'_editor_prompt_text',side_effect=lambda page:text[0]))
            for attempt in (1,2):
                diag=self.state/'diagnostics'/f'{attempt}.armed.png'
                with self.assertRaisesRegex(t4.GuardError,'pre-submit refusal'):
                    tool.make_still(page,prompt,self.state/'output.png',create_guard=guard,
                        style_refs=[self.frame],media_root=self.state,replace_prompt=True,
                        diagnostic_path=diag,exact_ref_count=True)
                self.assertEqual(text[0],prompt)
                self.assertTrue(diag.is_file())
                self.assertFalse((self.state/'output.armed.png').exists())
                self.assertFalse((self.state/'output.png').exists())
            self.assertEqual(guard.call_count,2)  # real v02.submit_create called the guard once per adapter call
            self.assertEqual(page.keyboard.insert_text.call_args_list,[unittest.mock.call(prompt)]*2)
            with patch.object(tool.v02,'ingredient_chip_count',return_value=2):
                with self.assertRaisesRegex(RuntimeError,'style refs not attached'):
                    tool.make_still(page,prompt,self.state/'output.png',create_guard=guard,
                        style_refs=[self.frame],media_root=self.state,replace_prompt=True,
                        diagnostic_path=self.state/'extra.png',exact_ref_count=True)
            self.assertEqual(guard.call_count,2)

    def test_run_still_through_real_adapter_guard_receipt_and_reservation(self):
        import sys
        from contextlib import ExitStack
        import struct,zlib
        def image_bytes():
            def chunk(kind,data):
                return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data))
            return (b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',1280,720,8,2,0,0,0))+
                    chunk(b'IDAT',zlib.compress((b'\x00'+b'\x20\x60\xa0'*1280)*720))+chunk(b'IEND',b''))
        sys.path.insert(0, str(HERE.parents[2] / '04_Audio/tools'))
        sys.path.insert(0, str(HERE.parents[1] / '006_Trees-Are-Made-Of-Air/07_Edit-Project'))
        import orbit_flow_veo_ui as flow
        import _flow_still_v01 as tool
        self.receipt.rename(self.state/'fixture_receipt.json')
        media=self.state/'media'
        ref=media/'04_Generated-Clips/_style_refs/10_mint_jar_v01.jpg'
        picture(ref.with_suffix('.png'),1).rename(ref)
        picture(ref.parent/'04_sunny_window_v01.jpg',2)
        attached_srcs=[]  # J5158: take 7 composer must hold zero reference images
        dest=media/'04_Generated-Clips/still_t7.png'
        archive=media/'04_Generated-Clips/archive'; archive.mkdir()
        board=copy.deepcopy(self.board);board['row']['still']['file']=str(dest)
        board['row']['video']['archive']=str(archive)
        page=Mock();page.url='https://flow.google.com/project/offline'
        text=['unrelated old text'];clicks=[]
        page.keyboard.press.side_effect=lambda key:text.__setitem__(0,'') if key=='Backspace' else None
        page.keyboard.insert_text.side_effect=lambda value:text.__setitem__(0,text[0]+value)
        page.mouse.click.side_effect=lambda *coords:clicks.append(coords)
        page.screenshot.side_effect=lambda *,path:Path(path).write_bytes(b'diagnostic')
        raw=self.valid_raw('still')
        def evaluate(script,*args):
            if script==t4.OPEN_ACCOUNT_JS:return True
            if script==t4.STILL_CLOSED_JS:return dict(ready=True,target=dict(x=100,y=200))
            if script==t4.PROMPT_JS:return text[0]
            if script==t4.ATTACHED_JS:return list(attached_srcs)
            if script==t4.p1.STILL_EVIDENCE_JS:
                return raw if not args or args[0] is None else dict(ready=True,target=dict(x=100,y=200))
            if script.startswith('() => { for (const b'):return None
            raise AssertionError('unexpected browser transport')
        page.evaluate.side_effect=evaluate
        def fetch(page,dest,before,**kwargs):
            dest.write_bytes(image_bytes());return True
        factory=t4.p1.SharedFlowAccounting
        original_resolve=tool.resolve_style_refs
        with ExitStack() as stack:
            stack.enter_context(patch.object(t4,'attached_identity',REAL_IDENTITY))
            stack.enter_context(patch.object(t4,'no_ref_attached',REAL_NOREF))
            attach=stack.enter_context(patch.object(tool,'attach_completed_style_ref',return_value=True))
            for owner,name,value in [(t4,'runner_pass',None),(t4,'cutoff',None),
                    (t4.p1,'verify_nas_archive_mounted',None),(t4.p1,'require_active_spend_destination',None),
                    (t4.p1,'canonical_spend_ledger',self.state/'spend.jsonl'),
                    (t4.p1,'DEFAULT_NAS_MEDIA',media)]:
                stack.enter_context(patch.object(owner,name,value if name=='DEFAULT_NAS_MEDIA' else Mock(return_value=value)))
            stack.enter_context(patch.object(t4.p1,'SharedFlowAccounting',side_effect=lambda:factory(self.state/'shared')))
            stack.enter_context(patch.object(t4.p1,'_open_settings_trigger_if_needed',return_value=True))
            stack.enter_context(patch.object(t4.p1,'read_live_balance',return_value=5000))
            stack.enter_context(patch.object(t4.p1,'verify_account_list',return_value='offline-account-digest'))
            stack.enter_context(patch.object(t4.p1,'open_flow_page',return_value=page))
            stack.enter_context(patch('playwright.sync_api.sync_playwright',return_value=Mock(__enter__=Mock(return_value=Mock()),__exit__=Mock(return_value=False))))
            for owner,name,value in [(tool.v02,'close_overlays',None),(tool.v02,'pill_text','Image'),
                    (tool,'select_image_16x9',None),(tool.v02,'clear_prompt_attachments',None),
                    (tool.v02,'ingredient_chip_count',0),
                    (flow,'ensure_agent_session',None),(flow,'editor_usable',True),
                    (flow,'editor_box',dict(x=0,y=0,w=500,h=80))]:
                stack.enter_context(patch.object(owner,name,return_value=value))
            stack.enter_context(patch.object(flow,'_editor_prompt_text',side_effect=lambda page:text[0]))
            stack.enter_context(patch.object(tool,'all_img_srcs',side_effect=[set(),{'new-image'}]))
            stack.enter_context(patch.object(tool,'_fetch_new_landscape',side_effect=fetch))
            stack.enter_context(patch.object(tool.time,'time',side_effect=[0,1,20,20]))
            stack.enter_context(patch.dict(os.environ,{'HOS013_ROW63_T7_SUBMIT':'1'}))
            receipt=t4.run('still',board,None,None,maker='codex')
            attach.assert_not_called()
        self.assertIs(tool.resolve_style_refs, original_resolve)
        self.assertEqual(text[0],board['row']['still']['prompt'])
        self.assertEqual(sum(coords==(100,200) for coords in clicks),1)
        self.assertEqual(receipt['maker'],'codex');self.assertFalse(receipt['keep'])
        self.assertEqual(receipt['sha256'],t4.p1.sha256_file(dest))
        self.assertEqual((archive/'still_t7.receipt.json').read_bytes(),self.receipt.read_bytes())
        self.assertTrue((self.state/'still_t7.intent.json').exists())
        self.assertFalse(dest.with_suffix('.armed.png').exists())
        self.assertEqual(len(list((self.state/'diagnostics').glob('*.armed.png'))),1)
        with factory(self.state/'shared') as acct:
            self.assertTrue(acct.snapshot()['reservations'][t4.RESERVATION]['active'])
            self.assertFalse(acct.snapshot()['pending'])
            self.assertEqual(acct.snapshot()['liability'],24)  # intended reserve survives still review

    def valid_settings(self):
        return dict(radios=sorted(['videocam Video', 'crop_free Frames', 'crop_16_9 16:9', '720p', 'x1']),
                    models=['Omni 1.2 Flash'], durations=['8s'], resolution=['720p'])

    def test_exact_settings_configures_popover_without_agent_fast_path(self):
        import sys
        sys.path.insert(0, str(HERE.parents[2] / '04_Audio/tools'))
        import orbit_flow_veo_ui as flow
        page = Mock()
        page.get_by_role.return_value.count.return_value = 1
        page.evaluate.return_value = self.valid_settings()
        names = ('dismiss_banners', '_ensure_create_prompt_mode', '_open_prompt_settings_pill',
                 '_select_video_tab', '_select_veo_from_dropdown', '_lock_veo_in_agent_settings')
        from contextlib import ExitStack
        with ExitStack() as stack:
            mocks = {name:stack.enter_context(patch.object(flow,name)) for name in names}
            mocks['_select_veo_from_dropdown'].return_value = 'Omni 1.2 Flash'
            t4.configure_exact_video(flow,page,**B1)
            self.assertEqual(page.get_by_role.call_count,4)
            self.assertTrue(all(c.args[0]=='radio' for c in page.get_by_role.call_args_list))
            self.assertEqual(page.get_by_role.return_value.click.call_count,4)
            mocks['_lock_veo_in_agent_settings'].assert_not_called()
            page.keyboard.press.assert_called_with('Escape')
            # Ambiguous controls and every observed setting drift refuse.
            for key, value in [('radios', ['videocam Video','chrome_extension Ingredients']),
                               ('models',['Veo 3.1 - Fast']),('resolution',[]),('resolution',['1080p'])]:
                page.evaluate.return_value=self.valid_settings() | {key:value}
                with self.assertRaises(t4.GuardError): t4.configure_exact_video(flow,page,**B1)
            page.get_by_role.return_value.count.return_value=2
            with self.assertRaises(t4.GuardError): t4.configure_exact_video(flow,page,**B1)
            page.keyboard.press.assert_called_with('Escape')
            with self.assertRaises(t4.GuardError): t4.configure_exact_video(flow,page,**(B1|dict(model='Veo 3.1 - Lite')))

    def valid_raw(self, mode):
        raw = dict(host=t4.p1.FLOW_HOST, models=['Nano Banana 2.1' if mode=='still' else 'Omni 1.2 Flash'],
            outputs=['x1'],aspects=['16:9'],prices=[f'Generating will use {0 if mode=="still" else 24} credits'],
            accounts=['redacted'],balances=[5000],ultra=True,create_count=1)
        if mode=='still': raw.update(qualities=['High'],unknown_controls=[])
        if mode=='video': raw.update(durations=[t4.p1.REQUIRED_DURATION], resolution=['720p'])
        return raw

    def test_live_wrong_price_account_and_unknown_settings_refuse(self):
        with patch.object(t4.p1,'verify_account_list',return_value='digest'):
            for mode in ('still','video'):
                validate = (t4.p1._read_and_validate_live_still_evidence if mode=='still'
                            else t4.video_evidence)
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
             patch.object(t4,'still_ready',return_value=(raw,raw,dict(ready=True,target=dict(x=100,y=200)))):
            with self.assertRaises(TimeoutError): t4.create(page,acct,self.board,'still',self.state,maker='macbook-2')
            self.assertTrue((self.state/'still_t7.intent.json').exists())
            with self.assertRaises(t4.GuardError): t4.create(page,acct,self.board,'still',self.state,maker='macbook-2')
        self.assertEqual(page.mouse.click.call_count,1)

    def test_video_guard_cannot_click_without_still_pass(self):
        page=Mock()
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, patch.object(t4,'cutoff'):
            with self.assertRaises(t4.GuardError):
                t4.create(page,acct,self.board,'video',self.state,frame=self.frame,approval=None,maker='macbook-2')
        page.mouse.click.assert_not_called()
        self.assertFalse((self.state/'video_t7.intent.json').exists())

    def test_wrong_price_cannot_click_or_log_submit(self):
        page=Mock(); page.evaluate.return_value=self.board['row']['still']['prompt']
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, \
             patch.object(t4,'cutoff'), \
             patch.object(t4.p1,'read_live_balance',return_value=5000), \
             patch.object(t4,'still_ready',side_effect=t4.GuardError('price changed')):
            with self.assertRaises(t4.GuardError): t4.create(page,acct,self.board,'still',self.state,maker='macbook-2')
        page.mouse.click.assert_not_called()
        self.assertFalse((self.state/'still_t7.intent.json').exists())

    def test_no_arm_without_independent_runner_review(self):
        with self.assertRaises(t4.GuardError): t4.runner_pass(None)
        with patch.dict('os.environ',{},clear=True):
            with self.assertRaises(t4.GuardError): t4.run('still',self.board,None,None,maker='macbook')

    def test_receipt_and_canonical_frame_required(self):
        for key, value in [('sha256', '0'*64), ('maker', 'gemini'), ('mode', 'video'), ('take', 3)]:
            self.receipt.write_text(json.dumps(self.receipt_data | {key:value}))
            with self.assertRaises(t4.GuardError):
                t4.still_pass(self.board, self.frame, self.approval)
        self.receipt.write_text(json.dumps(self.receipt_data))
        other = self.state / 'other' / self.frame.name
        other.parent.mkdir(); other.write_bytes(self.frame.read_bytes())
        with self.assertRaises(t4.GuardError):
            t4.still_pass(self.board, other, self.approval)

    def test_failover_maker_and_same_family_review(self):
        for maker, reviewer, allowed in [('gemini','claude',True), ('gemini','gemini',False),
                ('claudecode','claude',False), ('claudecode','gemini',True),
                ('macbook-2','claudecode',True)]:
            self.receipt.write_text(json.dumps(self.receipt_data | dict(maker=maker,
                record=dict(board_sha256=t4.BOARD_SHA, maker=maker))))
            self.approval.write_text(json.dumps(self.pass_data | dict(maker=maker,reviewer=reviewer)))
            if allowed:
                t4.still_pass(self.board, self.frame, self.approval)
            else:
                with self.assertRaises(t4.GuardError):
                    t4.still_pass(self.board, self.frame, self.approval)
        with self.assertRaises(t4.GuardError): t4.worker(None)
        with self.assertRaises(t4.GuardError): t4.worker('chief')

    def test_naive_cutoff_refuses(self):
        with self.assertRaises(t4.GuardError): t4.cutoff(datetime(2026,12,4))

    def test_archive_first_use_and_unmounted_parent(self):
        parent = self.state / 'mounted'; parent.mkdir()
        archive = parent / 'archive_v01_retake6'
        seen = []
        def verify(path):
            self.assertTrue(path.is_dir())
            seen.append(path)
        with patch.object(t4.p1, 'verify_nas_archive_mounted', side_effect=verify):
            t4.prepare_archive(archive)
            t4.prepare_archive(archive)
        self.assertEqual(seen, [parent,archive,parent,archive])
        absent = self.state / 'unmounted' / 'archive'
        with patch.object(t4.p1, 'verify_nas_archive_mounted', side_effect=t4.GuardError('unmounted')):
            with self.assertRaises(t4.GuardError): t4.prepare_archive(absent)
        self.assertFalse(absent.parent.exists())

    def test_recovery_torn_record_and_partial_outputs_is_readonly(self):
        archive = self.state / 'archive'; archive.mkdir()
        video = archive / 'clip.mp4'
        paths = [self.state/'video_t7.intent.json', archive/'video_t7.receipt.json',
            archive/'P06_06a_origin_fifth_edition_t7_download.mp4',
            self.frame.with_suffix('.armed.png'), video.with_suffix('.armed.png')]
        for path in paths: path.write_bytes(b'{')
        before = {str(p):p.read_bytes() for p in self.state.rglob('*') if p.is_file()}
        with patch.object(t4, 'paths', return_value=(self.frame,archive,video)):
            result = t4.recover(self.board, state=self.state)
        self.assertFalse(result['resubmit_allowed'])
        for path in paths[:2]:
            self.assertTrue(result['records'][str(path)]['corrupt_or_torn'])
            self.assertEqual(result['records'][str(path)]['sha256'],t4.p1.sha256_file(path))
        for path in paths[2:]: self.assertIn(str(path), result['outputs'])
        self.assertEqual(before, {str(p):p.read_bytes() for p in self.state.rglob('*') if p.is_file()})

    def test_review_git_ancestry_and_transitive_dependency_pins(self):
        repo = self.state / 'git'; repo.mkdir()
        subprocess.run(['git','init','-q',str(repo)], check=True)
        def git(*args):
            return subprocess.check_output(['git','-C',str(repo),*args],stderr=subprocess.DEVNULL).decode().strip()
        rels = ['film/_mint_flow_v01_retake6.py','film/_mint_flow_v01_pass1.py',
            '04_Audio/tools/orbit_flow_veo_ui.py','04_Audio/tools/orbit_gemini_veo.py',
            '02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/_mint_covers_live_v02_stills_cdp.py',
            '02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py']
        for rel in rels:
            path=repo/rel; path.parent.mkdir(parents=True,exist_ok=True); path.write_text(rel)
        commit_command = ('-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit')
        git('add','.'); git(*commit_command,'-qm','fixture')
        commit=git('rev-parse','HEAD'); git('update-ref','refs/remotes/origin/main',commit)
        approval=self.state/'runner.json'
        approval.write_text(json.dumps(dict(status='PASS',kind='runner',reviewer='gemini',
            board_sha256=t4.BOARD_SHA,ref='independent',commit=commit)))
        with patch.object(t4,'HERE',repo/'film'), patch.object(t4.p1,'repo_root_from',return_value=repo):
            t4.runner_pass(approval)
            good = json.loads(approval.read_text())
            for producer in ('codex', 'macbook', 'claude', 'claudecode'):
                approval.write_text(json.dumps(good | {'reviewer': producer}))
                with self.assertRaises(t4.GuardError): t4.runner_pass(approval)
            approval.write_text(json.dumps(good))
            for rel in rels:
                path=repo/rel; original=path.read_bytes(); path.write_bytes(original+b'changed')
                with self.assertRaises(t4.GuardError): t4.runner_pass(approval)
                path.write_bytes(original)
            # A valid existing commit outside origin/main must also refuse.
            git(*commit_command,'--allow-empty','-qm','unmerged review')
            other = git('rev-parse','HEAD')
            data = json.loads(approval.read_text())
            approval.write_text(json.dumps(data | {'commit': other}))
            with self.assertRaisesRegex(t4.GuardError, 'not available on origin/main'):
                t4.runner_pass(approval)
            approval.write_text(json.dumps(data))
            git('update-ref','-d','refs/remotes/origin/main')
            with self.assertRaises(t4.GuardError): t4.runner_pass(approval)

    def identity_page(self, *srcs):
        page = Mock(); page.evaluate.side_effect = lambda script, *a: list(srcs)
        return page

    def test_start_and_style_identity_is_pixels_not_names(self):
        d = self.state/'id'
        t4_png = picture(d/'P06_x_t7.png', 1); t3 = picture(d/'P06_x_t3.png', 2); picture(d/'P06_x_t1.png', 3)
        style = picture(d/'s'/'10_mint_jar_v01.png', 4); sunny = picture(d/'s'/'04_sunny.png', 5)
        for mode, good, bad in (('video', t4_png, t3), ('still', style, sunny)):
            ok = REAL_IDENTITY(self.identity_page(data_uri(good)), mode, good)
            self.assertEqual(ok['evidence']['approved_sha256'], t4.p1.sha256_file(good))
            for srcs in ([], [data_uri(bad)], [data_uri(good)]*2, [''], ['https://example.com/x.png'],
                         ['data:image/png;base64,AAAA'], [data_uri(good, (20, 12))]):
                with self.assertRaises(t4.GuardError, msg=srcs):
                    REAL_IDENTITY(self.identity_page(*srcs), mode, good)
            # A swap after verification refuses even for the same picture at another address.
            REAL_IDENTITY(self.identity_page(ok['src']), mode, good, src=ok['src'])
            with self.assertRaises(t4.GuardError):
                REAL_IDENTITY(self.identity_page(data_uri(bad)), mode, good, src=ok['src'])
        REAL_IDENTITY(self.identity_page(data_uri(style, (320, 180))), 'still', style)
        # An indistinguishable earlier take, or nothing to rule out, refuses.
        import shutil
        shutil.copy(t4_png, d/'P06_x_t2.png')
        with self.assertRaisesRegex(t4.GuardError, 'distinguishable'):
            REAL_IDENTITY(self.identity_page(data_uri(t4_png)), 'video', t4_png)
        lone = picture(self.state/'lone'/'P_t7.png', 6)
        with self.assertRaisesRegex(t4.GuardError, 'look-alikes'):
            REAL_IDENTITY(self.identity_page(data_uri(lone)), 'video', lone)
        page = self.identity_page('https://lh3.googleusercontent.com/x')
        page.context.request.get.return_value.ok = False
        with self.assertRaises(t4.GuardError): REAL_IDENTITY(page, 'video', t4_png)

    def test_attachment_mismatch_refuses_before_any_reserve(self):
        page = Mock(); raw = self.valid_raw('still')
        page.evaluate.side_effect = lambda script, *a: self.board['row']['still']['prompt']
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, patch.object(t4, 'cutoff'), \
             patch.object(t4.p1, 'read_live_balance', return_value=5000), \
             patch.object(t4, 'still_ready', return_value=(raw,raw,dict(ready=True,target=dict(x=100,y=200)))), \
             patch.object(t4, 'no_ref_attached', side_effect=t4.GuardError('ref attached')):
            with self.assertRaises(t4.GuardError):
                t4.create(page, acct, self.board, 'still', self.state, maker='gemini')
            self.assertEqual(acct.snapshot()['reservations'], {})
        self.assertFalse((self.state/'still_t7.intent.json').exists())
        page.mouse.click.assert_not_called()

    def test_reservation_abandonment_is_explicit_and_never_touches_paid_attempts(self):
        factory = t4.p1.SharedFlowAccounting
        decision = self.state/'decision.json'
        good = dict(status='ABANDON', kind='reservation', row_id=t4.ROW, take=t4.TAKE,
                    board_sha256=t4.BOARD_SHA, ref='desk', by='codex')
        decision.write_text(json.dumps(good))
        def status():
            with factory(self.state/'shared') as acct:
                return t4.reservation_status(acct.snapshot(), self.state)
        with patch.object(t4.p1, 'SharedFlowAccounting', side_effect=lambda: factory(self.state/'shared')):
            self.assertEqual(status(), 'none')
            with self.assertRaises(t4.GuardError): t4.abandon(self.board, decision)
            with factory(self.state/'shared') as acct:
                acct.reserve(t4.RESERVATION, 'HOS:013', 24, live=5000, floor=3000)
            self.assertEqual(status(), 'held_for_still_review')
            for key, value in [('status','PASS'), ('by','macbook'), ('ref',''), ('take',3), ('board_sha256','x')]:
                decision.write_text(json.dumps(good | {key: value}))
                with self.assertRaises(t4.GuardError): t4.abandon(self.board, decision)
            decision.write_text(json.dumps(good))
            video = self.state/'video_t7.intent.json'; video.write_bytes(b'{')
            self.assertEqual(status(), 'held_video_attempted')
            with self.assertRaises(t4.GuardError): t4.abandon(self.board, decision)
            video.unlink()
            t4.abandon(self.board, decision)
            self.assertEqual(status(), 'abandoned')
            with factory(self.state/'shared') as acct:
                self.assertEqual(acct.snapshot()['liability'], 0)
                page = Mock()
                with self.assertRaisesRegex(t4.GuardError, 'abandoned'):
                    t4.create(page, acct, self.board, 'still', self.state, maker='gemini')
                page.mouse.click.assert_not_called()

    def video_run(self, *, wired='t4', download='good', after=4976, click=None, asset='exact'):
        """run('video') through the real generate_clip, attach, settings, prompt, guard,
        accounting, download checks and delivery. Only the browser transport is synthetic."""
        import sys
        from contextlib import ExitStack
        sys.path.insert(0, str(HERE.parents[2] / '04_Audio/tools'))
        sys.path.insert(0, str(HERE.parents[1] / '006_Trees-Are-Made-Of-Air/07_Edit-Project'))
        import orbit_flow_veo_ui as flow
        media = self.state/'stills'
        good = picture(media/'P06_06a_origin_fifth_edition_t7.png', 1)
        stale = picture(media/'P06_06a_origin_fifth_edition_t3.png', 2)
        archive = self.state/'archive'; archive.mkdir()
        board = copy.deepcopy(self.board)
        board['row']['still']['file'] = str(good); board['row']['video']['archive'] = str(archive)
        sha = t4.p1.sha256_file(good)
        self.receipt.write_text(json.dumps(self.receipt_data | dict(sha256=sha)))
        self.approval.write_text(json.dumps(self.pass_data | dict(still_sha256=sha)))
        page = Mock(); page.url = 'https://flow.google.com/project/offline'
        text = ['']; seen = dict(clicks=[], scripts=[], attached=False)
        page.keyboard.press.side_effect = lambda k: text.__setitem__(0, '') if k == 'Backspace' else None
        page.keyboard.insert_text.side_effect = lambda v: text.__setitem__(0, text[0] + v)
        def mouse(*xy):
            if xy == (100, 200):
                seen['clicks'].append(xy)
                if click: raise click
        page.mouse.click.side_effect = mouse
        def locator(*a, **kw):
            loc = Mock(); loc.count.return_value = 1
            loc.last.inner_text.return_value = ''
            name = getattr(kw.get('name'), 'pattern', '')
            if 'agree' in name.lower(): loc.count.return_value = 0
            return loc
        page.get_by_role.side_effect = locator
        page.locator.side_effect = lambda *a, **kw: Mock(count=Mock(return_value=0))
        chooser = Mock(); page.expect_file_chooser.return_value = Mock(
            __enter__=Mock(return_value=chooser), __exit__=Mock(return_value=False))
        raw = self.valid_raw('video') | dict(ultra=False)
        def evaluate(script, *args):
            seen['scripts'].append(script)
            if script == flow.EXACT_ASSET_JS:
                self.assertEqual(args[0], good.stem.lower())  # complete stem, never 24 characters
                seen['attached'] = asset == 'exact'
                return asset
            if script == t4.PROMPT_JS: return text[0]
            if script == t4.SETTINGS_JS: return self.valid_settings()
            if script == t4.FRAMES_JS:
                return dict(frames=True, resolution=['720p'], start=seen['attached'], end_empty=True)
            if script == t4.ATTACHED_JS: return [data_uri(good if wired == 't4' else stale)]
            if script == t4.VIDEO_EVIDENCE_JS:
                return raw if not args or args[0] is None else dict(ready=True, target=dict(x=100, y=200))
            if 'Add to Prompt' in script: return dict(found=True, disabled=True)
            raise AssertionError('unexpected browser transport: ' + script[:80])
        page.evaluate.side_effect = evaluate
        def fetch(page, dest, **kw):
            if download == 'interrupted': raise RuntimeError('download interrupted')
            size = '1280x720' if download == 'good' else '640x360'
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', f'testsrc2=s={size}:r=24:d=8',
                '-f', 'lavfi', '-i', 'sine=d=8', '-c:v', 'libx264', '-b:v', '3M', '-preset', 'ultrafast',
                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-t', '8', str(dest)], check=True)
            return 'media'
        factory = t4.p1.SharedFlowAccounting
        balances = iter([5000, after])
        seen.update(good=good, archive=archive, chooser=chooser, error=None, flow=flow, text=text,
                    spend=self.state/'spend.jsonl', board=board)
        originals = (flow.flow_prompt, flow.veo.strip_audio)
        with ExitStack() as stack:
            E = lambda *a, **k: stack.enter_context(patch.object(*a, **k))
            E(t4, 'attached_identity', REAL_IDENTITY); E(t4, 'runner_pass'); E(t4, 'cutoff')
            E(t4.p1, 'verify_nas_archive_mounted'); E(t4.p1, 'require_active_spend_destination')
            E(t4.p1, 'canonical_spend_ledger', return_value=seen['spend'])
            E(t4.p1, 'SharedFlowAccounting', side_effect=lambda: factory(self.state/'shared'))
            E(t4.p1, 'read_live_balance', side_effect=lambda p: next(balances))
            E(t4.p1, 'verify_account_list', return_value='offline-account-digest')
            E(t4.p1, '_read_still_entitlement', side_effect=lambda p: fresh_entitlement('offline-account-digest'))
            E(t4.p1, '_overlay_state', return_value={'backdrops': 0, 'settings': 1})
            E(t4.p1, '_open_settings_trigger_if_needed', return_value=True)
            E(t4.p1, 'open_flow_page', return_value=page)
            stack.enter_context(patch('playwright.sync_api.sync_playwright', return_value=Mock(
                __enter__=Mock(return_value=Mock()), __exit__=Mock(return_value=False))))
            for name, value in dict(settle_after_nav=None, dismiss_banners=None, ensure_agent_session=None,
                    ensure_project=page.url, looks_logged_in=True, collect_media_ids=set(),
                    _open_create_picker=None, _prompt_attachment_count=0, _dismiss_asset_search_modal=None,
                    _ensure_create_prompt_mode=None, _open_prompt_settings_pill=None, _select_video_tab=None,
                    _select_veo_from_dropdown='Omni 1.2 Flash', editor_usable=True,
                    editor_box=dict(x=0, y=0, w=500, h=80)).items():
                E(flow, name, return_value=value)
            seen['drawer'] = E(flow, '_lock_veo_in_agent_settings')
            seen['animate'] = E(flow, 'try_context_animate')
            E(flow, '_start_frame_present', side_effect=lambda p: seen['attached'])
            E(flow, '_editor_prompt_text', side_effect=lambda p: text[0])
            E(flow, 'wait_and_download_passive', side_effect=fetch)
            stack.enter_context(patch.dict(os.environ, {'HOS013_ROW63_T7_SUBMIT': '1',
                                                        'ORBIT_FLOW_VEO_MODEL': 'Veo 3.1 - Lite'}))
            configured, attach = flow.configure_veo_settings, flow.attach_image_to_prompt
            try:
                seen['receipt'] = t4.run('video', board, None, self.approval, maker='gemini')
            except Exception as exc:
                seen['error'] = exc
            self.assertEqual(os.environ['ORBIT_FLOW_VEO_MODEL'], 'Veo 3.1 - Lite')
            self.assertEqual((flow.flow_prompt, flow.veo.strip_audio), originals)
            self.assertIs(flow.configure_veo_settings, configured)
            self.assertIs(flow.attach_image_to_prompt, attach)
            first = len(seen['clicks'])
            if first:
                with self.assertRaises(t4.GuardError):
                    t4.run('video', board, None, self.approval, maker='gemini')
                self.assertEqual(len(seen['clicks']), first)  # never a second Create
        seen['drawer'].assert_not_called(); seen['animate'].assert_not_called()
        with factory(self.state/'shared') as acct: seen['shared'] = acct.snapshot()
        return seen

    def spend_rows(self, seen):
        if not seen['spend'].exists(): return []
        return [r for r in map(json.loads, seen['spend'].read_text().splitlines()) if r['kind'] == 'spend']

    def test_run_video_through_real_adapter_to_receipt(self):
        seen = self.video_run()
        if seen['error']: raise seen['error']
        prompt = seen['board']['row']['video']['prompt']
        self.assertEqual(seen['text'][0], prompt)
        self.assertEqual(seen['clicks'], [(100, 200)])
        seen['chooser'].value.set_files.assert_called_once_with(str(seen['good'].resolve()))
        order = [s for s in seen['scripts'] if s in (seen['flow'].EXACT_ASSET_JS, t4.ATTACHED_JS)]
        self.assertEqual(order, [seen['flow'].EXACT_ASSET_JS, t4.ATTACHED_JS, t4.ATTACHED_JS])
        charge = seen['shared']['charges'][t4.RESERVATION + '_VIDEO']
        self.assertEqual((charge['status'], charge['posted']), ('CHARGED', True))
        rows = self.spend_rows(seen)
        self.assertEqual([(r['amount'], r['by']) for r in rows], [(24, 'gemini')])
        receipt = seen['receipt']
        self.assertEqual(receipt['record']['attached']['approved_sha256'], t4.p1.sha256_file(seen['good']))
        self.assertEqual(receipt['maker'], 'gemini'); self.assertFalse(receipt['keep'])
        # The raw download keeps its own sound; the delivery is a separate silent file.
        def audio(path): return subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'a',
            '-show_entries', 'stream=codec_name', '-of', 'csv=p=0', str(path)]).strip()
        self.assertTrue(audio(seen['archive']/'P06_06a_origin_fifth_edition_t7_download.mp4'))
        self.assertFalse(audio(t4.paths(seen['board'])[2]))

    def test_run_video_wrong_start_image_never_reserves_or_clicks(self):
        seen = self.video_run(wired='t3')
        self.assertRegex(str(seen['error']), 'not the approved file')
        self.assertEqual((seen['clicks'], seen['shared']['reservations'], self.spend_rows(seen)), ([], {}, []))
        self.assertFalse((self.state/'video_t7.intent.json').exists())

    def test_run_video_ambiguous_asset_refuses_without_fallback(self):
        seen = self.video_run(asset='matches:2')
        self.assertRegex(str(seen['error']), 'not uniquely selectable')
        self.assertEqual((seen['clicks'], seen['shared']['reservations']), ([], {}))

    def test_run_video_uncertain_click_stays_pending_and_unexported(self):
        seen = self.video_run(click=TimeoutError('uncertain'))
        self.assertIsInstance(seen['error'], TimeoutError)
        self.assertTrue(seen['shared']['pending']); self.assertEqual(self.spend_rows(seen), [])
        self.assertTrue(seen['shared']['reservations'][t4.RESERVATION]['active'])
        self.assertTrue((self.state/'video_t7.intent.json').exists())

    def test_run_video_post_create_failures_keep_the_charge(self):
        for number, (kw, posted) in enumerate([(dict(download='interrupted'), False),
                (dict(after=4800), False), (dict(download='small'), True)]):
            with self.subTest(kw):
                with tempfile.TemporaryDirectory() as tmp:
                    old, self.state = self.state, Path(tmp)
                    old_receipt, self.receipt = self.receipt, self.state/'still_t7.receipt.json'
                    old_pass, self.approval = self.approval, self.state/'jobs'/'reviews'/'J9999'/'STILL_PASS.json'; self.approval.parent.mkdir(parents=True, exist_ok=True)
                    with patch.object(t4, 'STATE', self.state):
                        seen = self.video_run(**kw)
                        self.assertIsNotNone(seen['error'])
                        charge = seen['shared']['charges'][t4.RESERVATION + '_VIDEO']
                        self.assertEqual((charge['status'], charge['posted']), ('CHARGED', posted))
                        self.assertEqual([r['amount'] for r in self.spend_rows(seen)], [24])
                        self.assertTrue((self.state/'video_t7.charge_audit.json').is_file())
                        self.assertFalse((self.state/'video_t7.receipt.json').exists())
                    self.state, self.receipt, self.approval = old, old_receipt, old_pass

    @unittest.skipUnless(os.environ.get('T4_LOCAL_CHROME') == '1', 'opt-in: throwaway offline headless Chrome')
    def test_probe_javascript_in_a_real_browser_engine(self):
        """Runs the probes on a local fixture page. Not evidence of Flow's live filled-slot DOM."""
        import sys
        sys.path.insert(0, str(HERE.parents[2] / '04_Audio/tools'))
        import orbit_flow_veo_ui as flow
        from playwright.sync_api import sync_playwright
        uri = data_uri(picture(self.state/'a.png', 1), (64, 36))
        img = f'<img width=64 height=36 src="{uri}">'
        with sync_playwright() as pw:
            browser = pw.chromium.launch(channel='chrome', headless=True)
            page = browser.new_page(); page.context.set_offline(True)
            page.set_content(f'<flow-image-tile>{img}</flow-image-tile>'
                f'<button aria-label="Start">{img}</button><button aria-label="End">e</button>'
                '<div contenteditable="true" role="textbox" style="width:300px"> exact  bytes</div>'
                '<div role="listbox"><button role="option">p06_x_t3.png</button>'
                '<button role="option" onclick="window.hit=1">P06_x_t7.png Image</button>'
                '<button role="option">P06_x_t7_old.png</button></div>')
            self.assertEqual(page.evaluate(t4.ATTACHED_JS, 'video'), [uri])
            self.assertEqual(page.evaluate(flow.EXACT_ASSET_JS, 'p06_x_t7'), 'exact')
            self.assertEqual(page.evaluate('window.hit'), 1)
            self.assertEqual(page.evaluate(flow.EXACT_ASSET_JS, 'p06_x'), 'matches:0')
            self.assertIsNotNone(page.evaluate(t4.PROMPT_JS))
            self.assertTrue(page.evaluate(t4.FRAMES_JS)['start'])
            blob = page.evaluate("async u => URL.createObjectURL(await (await fetch(u)).blob())", uri)
            self.assertTrue(t4.attached_bytes(page, blob).startswith(b'\xff\xd8'))
            page.set_content(f'{img}<img alt="Ingredient image" width=64 height=36 src="{uri}">'
                             f'<div role="dialog"><img alt="Ingredient image" width=64 height=36 src="{uri}"></div>')
            self.assertEqual(page.evaluate(t4.ATTACHED_JS, 'still'), [uri])
            self.assertIsNone(page.evaluate(t4.ATTACHED_JS, 'video'))
            browser.close()


class OptionB1(unittest.TestCase):
    """J5133: Chief Option B1 (Omni 1.2 Flash 720p, 24 credits) after the 5 Dec cutoff."""

    def raw(self, **changes):
        raw = dict(host=t4.p1.FLOW_HOST, models=['Omni 1.2 Flash'], outputs=['x1'], aspects=['16:9'],
                   durations=['8s'], resolution=['720p'], prices=['Generating will use 24 credits'],
                   accounts=['redacted'], balances=[5000], ultra=True, create_count=1)
        return raw | changes

    def test_pins_and_route_constants_unchanged(self):
        self.assertEqual(t4.BOARD, 'RETAKE_BOARD_v06_row63.json')
        self.assertEqual(t4.BOARD_SHA, '59f81132b96251b1f46914e280306cae7cdb475d5a881232f162d36234237fc7')
        self.assertEqual(t4.PINS, {'still': '956f96e1237b50940b1ef82373f82ff7e3d4a7dae43f3481eb30eff0cd855386',
                                   'video': 'aa852c74ec7ca88cd1b90fea11862bf98dc8ee87df8d9bbbbbff551143670bcf'})
        self.assertFalse(hasattr(t4, 'STYLE_SHA'))
        self.assertEqual((t4.TAKE, t4.RESERVATION, t4.STATE.name), (7, 'HOS013_ROW63_T7', 'hos013-row63-t7'))
        self.assertEqual((t4.VIDEO_MODEL, t4.VIDEO_CREDITS, t4.FLOOR), ('Omni 1.2 Flash', 24, 3000))
        self.assertEqual(t4.CUTOFF, datetime(2026, 12, 5, tzinfo=timezone.utc))

    def test_retired_models_and_lite_fallback_refuse(self):
        self.assertEqual(t4.video_model('Omni 1.2 Flash'), 'Omni 1.2 Flash')
        for label in ('Veo 3.1 - Quality', 'Veo 3.1 - Fast', 'Omni 1.1 Flash', 'Veo 3.1 - Lite',
                      'Veo 3.1 - Lite [Lower Priority]', 'Nano Banana 2.1', 'Omni Flash', '', None):
            with self.subTest(label=label), self.assertRaises(t4.GuardError):
                t4.video_model(label)

    def test_live_omni_evidence_exact_price_and_settings(self):
        with patch.object(t4.p1, 'verify_account_list', return_value='digest'):
            page = Mock(); page.evaluate.return_value = self.raw()
            raw, ui = t4.video_evidence(page)
            self.assertEqual(ui['balances'], [5000])
            page.evaluate.assert_called_with(t4.VIDEO_EVIDENCE_JS, None)
            for key, value in [('prices', ['Generating will use 100 credits']),
                               ('prices', ['Generating will use 23 credits']), ('prices', []),
                               ('models', ['Veo 3.1 - Quality']), ('models', ['Veo 3.1 - Lite']),
                               ('models', ['Omni 1.1 Flash']), ('models', []),
                               ('resolution', ['1080p']), ('resolution', []), ('durations', ['10s']),
                               ('outputs', ['x2']), ('aspects', ['9:16']), ('ultra', False),
                               ('create_count', 0), ('balances', [])]:
                with self.subTest(key=key, value=value):
                    page = Mock(); page.evaluate.return_value = self.raw(**{key: value})
                    with self.assertRaises(t4.GuardError): t4.video_evidence(page)
            page = Mock(); page.evaluate.return_value = self.raw(unexpected=True)
            with self.assertRaises(t4.GuardError): t4.video_evidence(page)

    def test_video_probe_extends_shared_probe_only_with_omni_and_resolution(self):
        js = t4.VIDEO_EVIDENCE_JS
        self.assertIn("'Veo 3.1 - Lite', 'Omni 1.2 Flash']", js)
        self.assertIn('resolution: unique(', js)
        self.assertIn('\\b\\d+p\\b', js)
        self.assertNotIn("'Omni 1.2 Flash'", t4.p1.CREATE_EVIDENCE_JS)
        self.assertIn('return omniLength();', js)
        self.assertIn('durations:omniLength()', t4.SETTINGS_JS)

    def test_omni_length_probe_in_real_javascript(self):
        import shutil
        node = shutil.which('node')
        if not node:
            self.skipTest('node not installed')
        # Minimal DOM: one Length slider plus its label, as observed on the Mini (J5133).
        harness = '''
const mk=(tag,props)=>Object.assign({tagName:tag,getBoundingClientRect:()=>({width:10,height:10})},props);
const run=(value,label,extra)=>{const slider=mk('INPUT',{min:'0',max:'12',value});
 const nodes=[mk('DIV',{innerText:'Length '+label+' sec'}),mk('SPAN',{innerText:'Length'})];
 global.document={querySelectorAll:q=>q.startsWith('input')?[slider,...(extra?[mk('INPUT',{min:'0',max:'12',value})]:[])]:nodes};
 return (()=>{%s return omniLength();})();};
console.log(JSON.stringify([run('5','8'),run('6','8'),run('7','10'),run('5','8',true)]));''' % t4.OMNI_LENGTH_JS
        out = subprocess.run([node, '-e', harness], capture_output=True, text=True, check=True).stdout
        self.assertEqual(json.loads(out), [['8s'], ['ambiguous-length'], ['10s'], ['ambiguous-length']])

    def test_video_settings_refuse_quality_and_need_720p(self):
        good = dict(radios=sorted(['videocam Video', 'crop_free Frames', 'crop_16_9 16:9', '720p', 'x1']),
                    models=['Omni 1.2 Flash'], durations=['8s'], resolution=['720p'])
        t4.video_settings(good)
        for key, value in [('models', ['Veo 3.1 - Quality']), ('models', ['Veo 3.1 - Lite']),
                           ('resolution', ['1080p']), ('radios', sorted(good['radios'] + ['x2'])),
                           ('durations', ['10s']), ('durations', ['ambiguous-length']), ('durations', [])]:
            with self.subTest(key=key), self.assertRaises(t4.GuardError):
                t4.video_settings(good | {key: value})

    def test_adapter_settings_require_explicit_omni_opt_in(self):
        flow, page = Mock(), Mock()
        for kwargs in (dict(B1, allow_omni=False), dict(B1, model='Veo 3.1 - Quality'),
                       dict(B1, frames_mode=False), dict(B1, resolution='1080p'),
                       dict(B1, lower_priority=True), dict(B1, duration_s=10)):
            with self.subTest(kwargs=kwargs), self.assertRaises(t4.GuardError):
                t4.configure_exact_video(flow, page, **kwargs)
        flow._select_veo_from_dropdown.assert_not_called()

    def test_adapter_scope_sets_omni_model(self):
        flow = SimpleNamespace(flow_prompt=None, veo=SimpleNamespace(strip_audio=None),
                               attach_image_to_prompt=None, configure_veo_settings=None)
        with tempfile.TemporaryDirectory() as tmp:
            raw = Path(tmp) / 'raw.mp4'; raw.write_bytes(b'x')
            with patch.dict(os.environ, {}, clear=False):
                os.environ.pop('ORBIT_FLOW_VEO_MODEL', None)
                with t4.exact_adapter_scope(flow, None, 'video', raw):
                    self.assertEqual(os.environ['ORBIT_FLOW_VEO_MODEL'], 'Omni 1.2 Flash')
                self.assertNotIn('ORBIT_FLOW_VEO_MODEL', os.environ)

    def test_delivered_take_must_be_silent(self):
        import shutil
        if not shutil.which('ffmpeg'):
            self.skipTest('ffmpeg not installed')
        with tempfile.TemporaryDirectory() as tmp:
            noisy, quiet = Path(tmp) / 'noisy.mp4', Path(tmp) / 'quiet.mp4'
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'color=c=gray:s=64x36:d=0.5',
                            '-f', 'lavfi', '-i', 'sine=d=0.5', '-shortest', str(noisy)], check=True)
            subprocess.run(['ffmpeg', '-v', 'error', '-n', '-i', str(noisy), '-map', '0:v:0',
                            '-c:v', 'copy', '-an', str(quiet)], check=True)
            self.assertEqual(t4.audio_streams(noisy), 1)
            self.assertEqual(t4.audio_streams(quiet), 0)

    def test_dry_run_reports_option_b1_and_never_creates(self):
        board = t4.load_board()
        with patch.object(t4, 'create', side_effect=AssertionError('Create forbidden')), \
             patch.object(t4.p1.SharedFlowAccounting, 'peek_readonly',
                          return_value=dict(pending=False, liability=0)):
            result = t4.dry_run(board)
        self.assertEqual((result['route'], result['video_model'], result['video_resolution'],
                          result['video_cap_credits'], result['still_model'], result['still_credits'],
                          result['create_clicks'], result['spend_credits']),
                         ('Option B1', 'Omni 1.2 Flash', '720p', 24, 'Nano Banana 2.1', 0, 0, 0))

    def test_j4806_pass1_compatibility(self):
        # J4806 (PR #928) still evidence: Nano Banana 2.1, High quality, 0 credits, x1, 16:9.
        self.assertEqual(t4.p1.REQUIRED_STILL_MODEL, 'Nano Banana 2.1')
        self.assertEqual(t4.p1.REQUIRED_STILL_QUALITY, 'High')
        self.assertEqual((t4.p1.REQUIRED_OUTPUTS, t4.p1.REQUIRED_ASPECT, t4.p1.REQUIRED_DURATION),
                         ('x1', '16:9', '8s'))
        for name in ('_read_and_validate_live_still_evidence', '_open_settings_trigger_if_needed',
                     '_close_flow_overlays', '_resolve_evidence_balances', '_scrub_evidence_accounts',
                     'verify_account_list', '_extract_trusted_click_target', 'read_live_balance',
                     'SharedFlowAccounting', 'STILL_EVIDENCE_JS', 'CREATE_EVIDENCE_JS'):
            self.assertTrue(hasattr(t4.p1, name), name)
        # The pass-1 Quality table is untouched: Omni is scoped to this runner only.
        self.assertEqual(t4.p1.PRICE_BY_QUALITY, {'Quality': 100})


class J5134Fixes(unittest.TestCase):
    """J5134 Chief FIX: two-step entitlement, attach-time Frames bridge, disabled/hidden controls."""

    def raw(self, **changes):
        # Live Settings-only snapshot: ULTRA absent, balance not shown.
        raw = dict(host=t4.p1.FLOW_HOST, models=['Omni 1.2 Flash'], outputs=['x1'], aspects=['16:9'],
                   durations=['8s'], resolution=['720p'], prices=['Generating will use 24 credits'],
                   accounts=['redacted'], balances=[], ultra=False, create_count=1)
        return raw | changes

    def live(self, *, raw=None, entitlement=None, overlay=None, opened=True, balance=5000):
        page = Mock(); page.evaluate.return_value = self.raw() if raw is None else raw
        ent = fresh_entitlement('digest') if entitlement is None else entitlement
        with patch.object(t4.p1, 'verify_account_list', return_value='digest'), \
             patch.object(t4.p1, '_read_still_entitlement', side_effect=lambda pg: ent) as account, \
             patch.object(t4.p1, '_open_settings_trigger_if_needed', return_value=opened), \
             patch.object(t4.p1, '_overlay_state',
                          return_value=overlay or {'backdrops': 0, 'settings': 1}):
            result = t4.video_evidence(page, balance=balance, open_overlay=True)
        self.assertEqual(account.call_count, 1)
        return result

    def test_settings_only_snapshot_without_ultra_passes_with_fresh_account_read(self):
        raw, ui = self.live()
        self.assertFalse(raw['ultra'])
        self.assertTrue(ui['ultra']); self.assertFalse(ui['settings_snapshot_ultra'])
        self.assertEqual(ui['balances'], [5000]); self.assertEqual(ui['account_sha256'], 'digest')
        self.assertNotIn('accounts', ui)

    def test_legacy_single_snapshot_still_needs_ultra(self):
        with patch.object(t4.p1, 'verify_account_list', return_value='digest'):
            page = Mock(); page.evaluate.return_value = self.raw(balances=[5000])
            with self.assertRaises(t4.GuardError): t4.video_evidence(page)

    def test_stale_mismatched_or_missing_entitlement_refuses(self):
        for ent in (fresh_entitlement('digest', age=31), fresh_entitlement('other-account'),
                    fresh_entitlement('digest', balance=4999), fresh_entitlement('digest') | dict(ultra=False),
                    fresh_entitlement('digest') | dict(balance='5000'), {}):
            with self.subTest(ent=ent), self.assertRaises(t4.GuardError):
                self.live(entitlement=ent)
        with self.assertRaises(t4.GuardError):
            self.live(raw=self.raw(ultra='false'))

    def test_account_read_failure_refuses_before_settings(self):
        page = Mock()
        with patch.object(t4.p1, '_read_still_entitlement', side_effect=t4.GuardError('backdrop')), \
             patch.object(t4.p1, '_open_settings_trigger_if_needed') as opened:
            with self.assertRaises(t4.GuardError):
                t4.video_evidence(page, balance=5000, open_overlay=True)
        opened.assert_not_called(); page.evaluate.assert_not_called()

    def test_leftover_backdrop_or_missing_settings_refuses(self):
        for overlay in ({'backdrops': 1, 'settings': 1}, {'backdrops': 0, 'settings': 2},
                        {'backdrops': 0, 'settings': 0}):
            with self.subTest(overlay=overlay), self.assertRaises(t4.GuardError):
                self.live(overlay=overlay)
        with self.assertRaises(t4.GuardError):
            self.live(opened=False)

    def test_obstructed_create_refuses_in_create(self):
        # If the open Omni Settings popover (or anything) covers Create, VIDEO_EVIDENCE_JS(raw)
        # reports not ready: no reservation, no intent, no click.
        self.assertIn("reason: 'Create obstructed'", t4.VIDEO_EVIDENCE_JS)
        raw = self.raw(balances=[5000])
        page = Mock(); page.evaluate.return_value = dict(ready=False, reason='Create obstructed')
        with tempfile.TemporaryDirectory() as tmp, ExitStack() as stack:
            state = Path(tmp)
            E = lambda *x, **k: stack.enter_context(patch.object(*x, **k))
            E(t4, 'cutoff'); E(t4, 'still_pass', return_value='sha'); E(t4, 'exact_prompt')
            E(t4, 'frame_settings'); E(t4, 'video_settings')
            E(t4, 'attached_identity', return_value=dict(evidence={}, src='s'))
            E(t4.p1, 'read_live_balance', return_value=5000)
            E(t4, 'video_evidence', return_value=(raw, raw))
            acct = stack.enter_context(t4.p1.SharedFlowAccounting(state / 'shared'))
            with self.assertRaisesRegex(t4.GuardError, 'live UI drift before Create'):
                t4.create(page, acct, None, 'video', state, maker='gemini', frame=Path('f.png'), approval={})
            self.assertFalse((state / 'video_t7.intent.json').exists())
            self.assertEqual(acct.snapshot()['reservations'], {})
        page.mouse.click.assert_not_called()

    def test_adapter_scope_bridges_only_the_attach_time_call_shape(self):
        calls = []
        flow = SimpleNamespace(flow_prompt=None, veo=SimpleNamespace(strip_audio=None),
                               attach_image_to_prompt=Mock(), configure_veo_settings=None)
        with tempfile.TemporaryDirectory() as tmp:
            raw = Path(tmp) / 'raw.mp4'; raw.write_bytes(b'x')
            with patch.object(t4, 'configure_exact_video',
                              side_effect=lambda f, pg, **kw: calls.append(kw)):
                with t4.exact_adapter_scope(flow, None, 'video', raw):
                    # orbit_flow_veo_ui.attach_image_to_prompt's exact reconfiguration call.
                    flow.configure_veo_settings(Mock(), model=os.environ['ORBIT_FLOW_VEO_MODEL'],
                                                frames_mode=True, ingredients_mode=False)
                    flow.configure_veo_settings(Mock(), **dict(B1, allow_omni=False))
                    flow.configure_veo_settings(Mock(), model='Veo 3.1 - Lite', frames_mode=True)
        self.assertEqual(calls[0], dict(model='Omni 1.2 Flash', frames_mode=True,
                                        ingredients_mode=False, allow_omni=True))
        self.assertIs(calls[1]['allow_omni'], False)          # explicit False is never upgraded
        self.assertNotIn('allow_omni', calls[2])              # wrong model is never upgraded
        # And the real guard refuses both of those.
        for kw in (calls[1], calls[2]):
            with self.assertRaises(t4.GuardError): t4.configure_exact_video(Mock(), Mock(), **kw)

    def test_real_adapter_attach_reconfigures_without_frames_warning(self):
        import io, contextlib
        out = io.StringIO()
        case = Guards('test_run_video_through_real_adapter_to_receipt')
        case.setUp()
        try:
            with contextlib.redirect_stdout(out):
                seen = case.video_run()
        finally:
            case.tearDown(); case.doCleanups()
        if seen['error']: raise seen['error']
        self.assertNotIn('frames settings warn', out.getvalue())

    def node_dom(self, script_js, cases):
        import shutil
        node = shutil.which('node')
        if not node:
            self.skipTest('node not installed')
        harness = r'''
const mk=(tag,p)=>Object.assign({tagName:tag,disabled:false,attrs:{},style:{visibility:'visible',display:'block'},
  getBoundingClientRect:()=>({width:10,height:10}),getAttribute(n){return this.attrs[n]===undefined?null:this.attrs[n];}},p);
global.getComputedStyle=e=>e.style;
const CASES=%s;
const out=[];
for(const c of CASES){
 const slider=mk('INPUT',{min:'0',max:'12',value:'5',disabled:!!c.sliderDisabled,
   style:{visibility:'visible',display:'block'}});
 const hiddenSlider=mk('INPUT',{min:'0',max:'12',value:'9',style:{visibility:'hidden',display:'block'}});
 const radios=['videocam Video','crop_free Frames','crop_16_9 16:9','720p','x1'].map(t=>mk('DIV',{innerText:t,
   attrs:{'aria-disabled':(c.disabledRadio===t)?'true':null}}));
 if(c.hiddenDup) radios.push(mk('DIV',{innerText:'x2',style:{visibility:'hidden',display:'block'}}));
 if(c.noneDup) radios.push(mk('DIV',{innerText:'1080p',style:{visibility:'visible',display:'none'}}));
 const model=mk('BUTTON',{innerText:'Omni 1.2 Flash arrow_drop_down',disabled:!!c.modelDisabled});
 const pill=mk('BUTTON',{innerText:'Video crop_16_9 x1 720p'});
 const labels=[mk('DIV',{innerText:'Length 8 sec'}),mk('SPAN',{innerText:'Length 12 sec',style:{visibility:'hidden',display:'block'}})];
 global.document={querySelectorAll:q=>{
   if(q.startsWith('input')) return [slider,...(c.hiddenSlider?[hiddenSlider]:[])];
   if(q.startsWith('[role="radio"]')) return radios;
   if(q.includes('Select model family')) return [model];
   if(q.includes('Settings trigger')) return [pill];
   return labels;}};
 out.push((%s)());
}
console.log(JSON.stringify(out));''' % (json.dumps(cases), script_js)
        res = subprocess.run([node, '-e', harness], capture_output=True, text=True, check=True).stdout
        return json.loads(res)

    def test_settings_probe_rejects_disabled_and_hidden_controls_in_real_javascript(self):
        cases = [{}, {'sliderDisabled': True}, {'disabledRadio': '720p'}, {'disabledRadio': 'x1'},
                 {'disabledRadio': 'crop_16_9 16:9'}, {'disabledRadio': 'crop_free Frames'},
                 {'modelDisabled': True}, {'hiddenDup': True, 'noneDup': True, 'hiddenSlider': True}]
        out = self.node_dom(t4.SETTINGS_JS, cases)
        t4.video_settings(out[0])
        for case, value in zip(cases[1:-1], out[1:-1]):
            with self.subTest(case=case), self.assertRaises(t4.GuardError):
                t4.video_settings(value)
        t4.video_settings(out[-1])  # CSS-hidden duplicates are not on screen, so they are ignored
        self.assertEqual(out[1]['durations'], ['disabled-length'])

    def test_video_evidence_probe_drops_disabled_checked_controls(self):
        self.assertIn(".filter(visible).filter(e => !e.disabled && e.getAttribute('aria-disabled') !== 'true').map(text);",
                      t4.VIDEO_EVIDENCE_JS)
        self.assertNotIn("'aria-disabled') !== 'true').map(text);", t4.p1.CREATE_EVIDENCE_JS)
        self.assertIn("s.visibility !== 'hidden' && s.display !== 'none'", t4.VIDEO_EVIDENCE_JS)
        self.assertIn("cs.visibility!=='hidden'&&cs.display!=='none'", t4.OMNI_LENGTH_JS)

    def slot_dom(self, script_js, cases, arg=None):
        """J5135: FRAMES_JS/ATTACHED_JS in real JavaScript over a minimal DOM.

        Each case lists buttons {text, label, imgs, hidden, none, disabled, ariaDisabled, inside}
        and selected radios {text, disabled}. `inside` is an ancestor selector the
        button sits in (gallery tile, overlay pane or dialog)."""
        import shutil
        node = shutil.which('node')
        if not node:
            self.skipTest('node not installed')
        harness = r"""
const SCOPE=['flow-image-tile','flow-tile-container','flow-grid-tile-container','.cdk-overlay-pane','[role="dialog"]'];
const mk=(b)=>{const imgs=[...Array(b.imgs||0)].map((_,i)=>({src:'blob:img'+i,currentSrc:'blob:img'+i}));
 return {innerText:b.text||'',disabled:!!b.disabled,
  attrs:{'aria-label':b.label===undefined?null:b.label,'aria-disabled':b.ariaDisabled?'true':null},
  style:{visibility:b.hidden?'hidden':'visible',display:b.none?'none':'block'},
  getBoundingClientRect:()=>({width:b.zero?0:40,height:b.zero?0:20}),
  getAttribute(n){return this.attrs[n]===undefined?null:this.attrs[n];},
  closest(sel){return b.inside&&sel.split(',').includes(b.inside)?{}:null;},
  querySelectorAll(q){return q==='img'?imgs:[];}};};
global.getComputedStyle=e=>e.style;
global.window={innerHeight:900};
const CASES=%s;const ARG=%s;const out=[];
for(const c of CASES){
 const buttons=(c.buttons||[]).map(mk);
 const radios=(c.selected||[{text:'crop_free Frames'}]).map(mk);
 const pill=mk({text:'Video crop_16_9 x1 720p',label:'Settings trigger'});
 global.document={querySelectorAll:q=>{
  if(q.startsWith('[aria-selected')) return radios;
  if(q.startsWith('button[aria-label="Settings trigger"]')) return [pill];
  if(q==='button,[role="button"]') return buttons;
  return [];}};
 out.push((%s)(ARG));
}
console.log(JSON.stringify(out));""" % (json.dumps(cases), json.dumps(arg), script_js)
        res = subprocess.run([node, '-e', harness], capture_output=True, text=True, check=True).stdout
        return json.loads(res)

    LIVE_END = {'text': 'End'}  # live Flow: <button class="empty-chip"> End </button>, aria-label null

    def test_frames_probe_matches_live_unlabelled_start_end_chips_in_real_javascript(self):
        end = self.LIVE_END
        swap = {'text': 'swap_horiz', 'label': 'Swap first and last frames'}
        cases = [
            # live empty composer (J5135 CDP 9222 probe): start not yet filled, End empty
            {'buttons': [{'text': ' Start '}, {'text': ' End '}, swap]},
            {'buttons': [{'text': 'Start', 'imgs': 1}, end, swap]},                 # filled, text only
            {'buttons': [{'text': '', 'label': 'Start', 'imgs': 1}, end]},          # filled, aria-label
            {'buttons': [{'text': 'Start', 'imgs': 1}, {'text': 'End', 'label': 'End'}]},
        ]
        out = self.slot_dom(t4.FRAMES_JS, cases)
        self.assertEqual(out[0], {'frames': True, 'resolution': ['720p'], 'start': False, 'end_empty': True})
        for value in out[1:]:
            t4.frame_settings(value)
        with self.assertRaises(t4.GuardError):
            t4.frame_settings(out[0])

    def test_frames_probe_refuses_bad_end_start_and_impostors_in_real_javascript(self):
        start, end = {'text': 'Start', 'imgs': 1}, self.LIVE_END
        cases = {
            'end_has_image': [start, {'text': 'End', 'imgs': 1}],
            'end_missing': [start],
            'end_duplicated': [start, end, {'text': 'End'}],
            'start_missing': [end],
            'start_duplicated': [start, {'text': 'Start', 'imgs': 1}, end],
            'start_two_images': [{'text': 'Start', 'imgs': 2}, end],
            'start_disabled': [dict(start, disabled=True), end],
            'end_aria_disabled': [start, dict(end, ariaDisabled=True)],
            'start_css_hidden': [dict(start, hidden=True), end],
            'end_display_none': [start, dict(end, none=True)],
            'start_zero_size': [dict(start, zero=True), end],
        }
        out = self.slot_dom(t4.FRAMES_JS, [{'buttons': b} for b in cases.values()])
        for name, value in zip(cases, out):
            with self.subTest(case=name), self.assertRaises(t4.GuardError):
                t4.frame_settings(value)
        # Gallery, overlay and dialog look-alikes are ignored; the composer slots still count once.
        for inside in ('flow-image-tile', 'flow-tile-container', 'flow-grid-tile-container',
                       '.cdk-overlay-pane', '[role="dialog"]'):
            with self.subTest(inside=inside):
                only = self.slot_dom(t4.FRAMES_JS, [{'buttons': [dict(start, inside=inside), end]},
                                                    {'buttons': [start, end, dict(start, inside=inside),
                                                                 dict(end, inside=inside, imgs=1)]}])
                self.assertFalse(only[0]['start'])
                t4.frame_settings(only[1])
        frames = [{'buttons': [start, end], 'selected': [{'text': 'crop_free Frames', 'disabled': True}]},
                  {'buttons': [start, end], 'selected': [{'text': 'crop_free Frames', 'ariaDisabled': True}]},
                  {'buttons': [start, end], 'selected': [{'text': 'crop_free Frames', 'hidden': True}]},
                  {'buttons': [start, end], 'selected': [{'text': 'Ingredients'}]}]
        for value in self.slot_dom(t4.FRAMES_JS, frames):
            with self.assertRaises(t4.GuardError):
                t4.frame_settings(value)

    def test_attached_probe_reads_live_start_chip_in_real_javascript(self):
        end = self.LIVE_END
        cases = [
            {'buttons': [{'text': 'Start', 'imgs': 1}, end]},                       # no aria-label
            {'buttons': [{'text': '', 'label': 'Start', 'imgs': 1}, end]},          # aria-label only
            {'buttons': [{'text': 'Start', 'imgs': 1, 'disabled': True}, end]},
            {'buttons': [{'text': 'Start', 'imgs': 1, 'hidden': True}, end]},
            {'buttons': [{'text': 'Start', 'imgs': 1}, {'text': 'Start', 'imgs': 1}, end]},
            {'buttons': [{'text': 'Start', 'imgs': 1, 'inside': '[role="dialog"]'}, end]},
            {'buttons': [{'text': 'Start', 'imgs': 1}, {'text': 'Start', 'imgs': 1, 'inside': 'flow-image-tile'},
                         {'text': 'Start', 'imgs': 1, 'inside': '.cdk-overlay-pane'}, end]},
            {'buttons': [end]},
        ]
        out = self.slot_dom(t4.ATTACHED_JS, cases, arg='video')
        self.assertEqual(out[0], ['blob:img0'])
        self.assertEqual(out[1], ['blob:img0'])
        self.assertEqual(out[2:6], [None, None, None, None])
        self.assertEqual(out[6], ['blob:img0'])
        self.assertIsNone(out[7])

    def test_retake3_imports_time_once(self):
        self.assertEqual((HERE / '_mint_flow_v01_retake6.py').read_text().count('\nimport time\n'), 1)


class J5158Take7(unittest.TestCase):
    """Take-7 refusals: every take-4, take-5 and take-6 file and reservation, any style ref, PASS location."""
    setUp = Guards.setUp
    valid_raw = Guards.valid_raw

    def test_refused_artefacts_match_board_v06(self):
        board = self.board['refused_artefacts']
        self.assertEqual(sorted(t4.REFUSED), [4, 5, 6])
        for take, art in t4.REFUSED.items():
            got = board[f'take_{take}']
            self.assertEqual((art['still'], art['receipt'], art['board'], art['reservation']),
                             (got['still_sha256'], got['still_receipt_sha256'], got['board_sha256'], got['reservation']))
        self.assertEqual(t4.REFUSED[4]['still'], '7fc5f54e453523f17c6e7fde01312c001bb1f05781f30cfdb88478c852bce1c8')
        self.assertEqual(t4.REFUSED[4]['receipt'], 'f2e9d3385be11890e5f32282e77a038ca2869d10a271d6fa2f8b8158ad841bc3')
        self.assertEqual(t4.REFUSED[4]['board'], 'aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7')
        self.assertEqual(t4.REFUSED[5]['still'], '919598203ac9e44e031b915b26ed51d3fb4b2431075efe0faf88864d2c0837d0')
        self.assertEqual(t4.REFUSED[5]['receipt'], 'e2fedc0cd0fb8538c9d729c6afbe1d37b1e33b1703bbb7509a18a6cd281cd317')
        self.assertEqual(t4.REFUSED[5]['board'], '715fc3b33e2719a9f1e11f0aeabc7810a0381416a76c2f4b1688979087ebefc0')
        self.assertEqual(t4.REFUSED[6]['still'], '06a3fe80246fee3a8f86f9920bc1169f1d8a5d12f0ceb0d39b1185e30513b334')
        self.assertEqual(t4.REFUSED[6]['receipt'], '32f7717846259c309e041ee72f7cab242e5278c98b34739c37846d2ce240bc45')
        self.assertEqual(t4.REFUSED[6]['board'], 'd1bd2a423d44aa71a6df351653b91fb00047f55b342dbbc0158c4f804e56fd72')
        self.assertEqual(t4.REFUSED_RESERVATIONS, ('HOS013_ROW63_T4', 'HOS013_ROW63_T5', 'HOS013_ROW63_T6'))
        self.assertEqual(t4.REFUSED_REVIEW_JOBS, ('J5139', 'J5141', 'J5147', 'J5148', 'J5154', 'J5155'))
        self.assertNotIn(t4.RESERVATION, t4.REFUSED_RESERVATIONS)
        self.assertNotIn(t4.BOARD_SHA, t4.REFUSED_SHA)

    def test_prior_still_refused(self):
        for take in (4, 5, 6):
            with self.subTest(take=take), patch.dict(t4.REFUSED[take], still=t4.p1.sha256_file(self.frame)):
                with self.assertRaisesRegex(t4.GuardError, f'take-{take} still'):
                    t4.still_pass(self.board, self.frame, self.approval)
            for key in ('still_sha256', 'sha256'):
                self.approval.write_text(json.dumps(self.pass_data | {key: t4.REFUSED[take]['still']}))
                with self.subTest(take=take, key=key), self.assertRaisesRegex(t4.GuardError, 'take-4/take-5/take-6'):
                    t4.still_pass(self.board, self.frame, self.approval)
            self.approval.write_text(json.dumps(self.pass_data))

    def test_prior_receipt_refused(self):
        for take in (4, 5, 6):
            with self.subTest(take=take), patch.dict(t4.REFUSED[take], receipt=t4.p1.sha256_file(self.receipt)):
                with self.assertRaisesRegex(t4.GuardError, f'take-{take} receipt'):
                    t4.still_pass(self.board, self.frame, self.approval)
            self.receipt.write_text(json.dumps(self.receipt_data | dict(take=take)))
            with self.subTest(take=take, field='take'), self.assertRaises(t4.GuardError):
                t4.still_pass(self.board, self.frame, self.approval)
            self.receipt.write_text(json.dumps(self.receipt_data | dict(
                record=dict(board_sha256=t4.REFUSED[take]['board'], maker='codex'))))
            with self.subTest(take=take, field='board'), self.assertRaisesRegex(t4.GuardError, 'take-4/take-5/take-6'):
                t4.still_pass(self.board, self.frame, self.approval)
            self.receipt.write_text(json.dumps(self.receipt_data | dict(prior=t4.REFUSED[take]['receipt'])))
            with self.subTest(take=take, field='nested receipt'), self.assertRaisesRegex(t4.GuardError, 'take-4/take-5/take-6'):
                t4.still_pass(self.board, self.frame, self.approval)
            self.receipt.write_text(json.dumps(self.receipt_data))

    def test_prior_board_refused(self):
        for take, old in ((4, 'RETAKE_BOARD_v03_row63.json'), (5, 'RETAKE_BOARD_v04_row63.json'),
                          (6, 'RETAKE_BOARD_v05_row63.json')):
            self.approval.write_text(json.dumps(self.pass_data | dict(board_sha256=t4.REFUSED[take]['board'])))
            with self.subTest(take=take), self.assertRaisesRegex(t4.GuardError, 'take-4/take-5/take-6'):
                t4.still_pass(self.board, self.frame, self.approval)
            with self.subTest(take=take, board=old), self.assertRaisesRegex(t4.GuardError, 'board hash mismatch'):
                t4.load_board(HERE / old)
            self.approval.write_text(json.dumps(self.pass_data | dict(take=take)))
            with self.subTest(take=take, field='take'), self.assertRaises(t4.GuardError):
                t4.still_pass(self.board, self.frame, self.approval)

    def test_wrong_board_or_prompt_hash_refuses(self):
        with patch.object(t4, 'BOARD_SHA', '0' * 64), self.assertRaisesRegex(t4.GuardError, 'board hash mismatch'):
            t4.load_board()
        for mode in ('still', 'video'):
            bad = copy.deepcopy(self.board); bad['row'][mode]['prompt'] += ' '
            with self.subTest(mode=mode), self.assertRaisesRegex(t4.GuardError, 'prompt differs'):
                t4.validate_scope(bad)
        bad = copy.deepcopy(self.board); bad['take'] = 6
        with self.assertRaisesRegex(t4.GuardError, 'wrong row / film / take'): t4.validate_scope(bad)

    def test_abandoned_prior_reservations_refused(self):
        for name in ('HOS013_ROW63_T4', 'HOS013_ROW63_T5', 'HOS013_ROW63_T6'):
            for record in (self.pass_data | dict(reservation=name),
                           self.pass_data | dict(extra=[name + '_VIDEO'])):
                self.approval.write_text(json.dumps(record))
                with self.subTest(record=sorted(record), name=name), self.assertRaisesRegex(t4.GuardError, 'take-4/take-5/take-6'):
                    t4.still_pass(self.board, self.frame, self.approval)
            for rid in (name, name + '_VIDEO'):
                with self.subTest(rid=rid), self.assertRaisesRegex(t4.GuardError, rid):
                    t4.prior_reservations_closed({'reservations': {rid: {'active': True}}})
                self.assertTrue(t4.prior_reservations_closed({'reservations': {rid: {'active': False}}}))
        self.assertTrue(t4.prior_reservations_closed({}))
        page = Mock(); page.evaluate.side_effect = lambda script, *a: self.board['row']['still']['prompt']
        for name in ('HOS013_ROW63_T4', 'HOS013_ROW63_T5', 'HOS013_ROW63_T6'):
            shared = self.state / f'shared_{name}'
            with t4.p1.SharedFlowAccounting(shared) as acct, patch.object(t4, 'cutoff'), \
                 patch.object(t4.p1, 'read_live_balance', return_value=5000):
                acct.reserve(name, 'HOS:013', 24, live=5000, floor=3000)
                with self.subTest(name=name), self.assertRaisesRegex(t4.GuardError, name):
                    t4.create(page, acct, self.board, 'still', self.state, maker='gemini')
                self.assertNotIn(t4.RESERVATION, acct.snapshot()['reservations'])
        page.mouse.click.assert_not_called()
        self.assertFalse((self.state/'still_t7.intent.json').exists())

    def test_cli_style_ref_refused(self):
        self.assertEqual(t4.no_style_refs([]), [])
        for bad in ([self.frame], ['04_Generated-Clips/_style_refs/10_mint_jar_v01.jpg'], None, 'x'):
            with self.subTest(bad=bad), self.assertRaises(t4.GuardError): t4.no_style_refs(bad)
        tool = Mock(); original = tool.resolve_style_refs
        with t4.no_ref_scope(tool):
            self.assertEqual(tool.resolve_style_refs(self.frame, style_refs=[]), [])
            with self.assertRaises(t4.GuardError): tool.resolve_style_refs(self.frame, style_refs=[self.frame])
            with self.assertRaises(t4.GuardError): tool.resolve_style_refs(self.frame, style_refs=None, plan_path=self.frame)
        self.assertIs(tool.resolve_style_refs, original)
        with self.assertRaises(RuntimeError), t4.no_ref_scope(tool): raise RuntimeError('boom')
        self.assertIs(tool.resolve_style_refs, original)
        self.assertFalse(hasattr(t4, 'STYLE_SHA'))
        self.assertFalse(hasattr(t4, 'style_ref'))

    def test_composer_style_ref_refused(self):
        for found, chips in (([], None), ([], 0)):
            page = Mock(); page.evaluate.return_value = found
            self.assertEqual(REAL_NOREF(page, chips=chips)['evidence'], dict(style_ref='none', attached=0))
        for found, chips in ((['data:image/png;base64,AAAA'], None), (None, None), ('', None), ([], 1), ([], True)):
            page = Mock(); page.evaluate.return_value = found
            with self.subTest(found=found, chips=chips), self.assertRaises(t4.GuardError):
                REAL_NOREF(page, chips=chips)

    def test_attached_ref_in_create_refuses_before_reserve_or_click(self):
        raw = self.valid_raw('still')
        page = Mock()
        def evaluate(script, *a):
            if script == t4.ATTACHED_JS: return ['blob:https://labs.google/ref']
            return self.board['row']['still']['prompt']
        page.evaluate.side_effect = evaluate
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, patch.object(t4, 'cutoff'), \
             patch.object(t4, 'no_ref_attached', REAL_NOREF), \
             patch.object(t4.p1, 'read_live_balance', return_value=5000), \
             patch.object(t4, 'still_ready', return_value=(raw, raw, dict(ready=True, target=dict(x=100, y=200)))):
            with self.assertRaisesRegex(t4.GuardError, 'reference image is attached'):
                t4.create(page, acct, self.board, 'still', self.state, maker='gemini')
            self.assertEqual(acct.snapshot()['reservations'], {})
        page.mouse.click.assert_not_called()
        self.assertFalse((self.state/'still_t7.intent.json').exists())

    def test_still_pass_location_and_fields(self):
        self.assertEqual(t4.still_pass(self.board, self.frame, self.approval), self.pass_data['still_sha256'])
        for name in ('pass.json', 'jobs/reviews/J5139/STILL_PASS.json', 'jobs/reviews/J5141/STILL_PASS.json',
                     'jobs/reviews/J5147/STILL_PASS.json', 'jobs/reviews/J5148/STILL_PASS.json',
                     'jobs/reviews/J5147/STILL_FAIL.json',
                     'jobs/reviews/J5154/STILL_PASS.json', 'jobs/reviews/J5155/STILL_PASS.json',
                     'jobs/reviews/J5154/STILL_FAIL.json',
                     'reviews/J9999/STILL_PASS.json', 'jobs/reviews/notajob/STILL_PASS.json'):
            other = self.state / 'alt' / name; other.parent.mkdir(parents=True, exist_ok=True)
            other.write_text(json.dumps(self.pass_data))
            with self.subTest(name), self.assertRaises(t4.GuardError):
                t4.still_pass(self.board, self.frame, other)
        missing = dict(self.pass_data); missing.pop('still_sha256')
        self.approval.write_text(json.dumps(missing | dict(sha256=self.pass_data['still_sha256'])))
        with self.assertRaises(t4.GuardError): t4.still_pass(self.board, self.frame, self.approval)
        for field, value in (('take', 6), ('board_sha256', '0' * 64), ('still_sha256', '0' * 64), ('status', 'FAIL')):
            self.approval.write_text(json.dumps(self.pass_data | {field: value}))
            with self.subTest(field=field), self.assertRaises(t4.GuardError):
                t4.still_pass(self.board, self.frame, self.approval)
        self.approval.unlink()
        with self.assertRaisesRegex(t4.GuardError, 'missing approval'):
            t4.still_pass(self.board, self.frame, self.approval)
        with self.assertRaisesRegex(t4.GuardError, 'missing approval'):
            t4.still_pass(self.board, self.frame, None)

    def test_same_family_still_pass_refused(self):
        for maker, reviewer in (('codex', 'codex'), ('macbook', 'codex'), ('claudecode', 'claude'),
                                ('gemini', 'gemini')):
            self.receipt.write_text(json.dumps(self.receipt_data | dict(maker=maker, record=dict(board_sha256=t4.BOARD_SHA, maker=maker))))
            self.approval.write_text(json.dumps(self.pass_data | dict(maker=maker, reviewer=reviewer)))
            with self.subTest(maker=maker, reviewer=reviewer), self.assertRaises(t4.GuardError):
                t4.still_pass(self.board, self.frame, self.approval)

    def test_dry_run_names_take7(self):
        with patch.object(t4.p1.SharedFlowAccounting, 'peek_readonly', return_value=dict(pending=[], liability=0)):
            result = t4.dry_run(self.board)
        self.assertEqual((result['job'], result['take'], result['board_sha256'], result['create_clicks'],
                          result['spend_credits']), ('J5158', 7, t4.BOARD_SHA, 0, 0))

    def test_prior_runners_and_tests_untouched(self):
        pins = self.board['prior_files_sha256']
        for name in ('_mint_flow_v01_retake3.py', '_mint_flow_v01_retake4.py', '_mint_flow_v01_retake5.py',
                     'test_mint_flow_v01_retake3.py', 'test_mint_flow_v01_retake4.py',
                     'test_mint_flow_v01_retake5.py', 'RETAKE_BOARD_v05_row63.json'):
            with self.subTest(name):
                self.assertEqual(t4.p1.sha256_file(HERE / name), pins[name])

if __name__=='__main__': unittest.main()
