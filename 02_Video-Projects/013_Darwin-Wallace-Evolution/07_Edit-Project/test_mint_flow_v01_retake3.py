"""Safety boundary tests: mocks cannot perform browser or paid operations."""
import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import subprocess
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
        self.board['row']['still']['file'] = str(self.frame)
        state_patch = patch.object(t4, 'STATE', self.state)
        state_patch.start()
        self.addCleanup(state_patch.stop)
        self.receipt = self.state / 'still_t4.receipt.json'
        self.receipt.write_text(json.dumps(dict(mode='still', row_id=t4.ROW, take=4,
            maker='codex', sha256=t4.p1.sha256_file(self.frame),
            record={'board_sha256': t4.BOARD_SHA, 'maker':'codex'})))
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
        for when in (t4.CUTOFF, datetime(2026,12,6,tzinfo=timezone.utc), datetime(2026,12,4)):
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
            with self.assertRaises(TimeoutError): t4.create(page,acct,self.board,'still',self.state,maker='codex')
            self.assertTrue((self.state/'still_t4.intent.json').exists())
            with self.assertRaises(t4.GuardError): t4.create(page,acct,self.board,'still',self.state,maker='codex')
        self.assertEqual(page.mouse.click.call_count,1)

    def test_video_guard_cannot_click_without_still_pass(self):
        page=Mock()
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, patch.object(t4,'cutoff'):
            with self.assertRaises(t4.GuardError):
                t4.create(page,acct,self.board,'video',self.state,frame=self.frame,approval=None,maker='codex')
        page.mouse.click.assert_not_called()
        self.assertFalse((self.state/'video_t4.intent.json').exists())

    def test_wrong_price_cannot_click_or_log_submit(self):
        page=Mock(); page.evaluate.return_value=self.board['row']['still']['prompt']
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, \
             patch.object(t4,'cutoff'), \
             patch.object(t4.p1,'read_live_balance',return_value=5000), \
             patch.object(t4.p1,'_read_and_validate_live_still_evidence',side_effect=t4.GuardError('price changed')):
            with self.assertRaises(t4.GuardError): t4.create(page,acct,self.board,'still',self.state,maker='codex')
        page.mouse.click.assert_not_called()
        self.assertFalse((self.state/'still_t4.intent.json').exists())

    def test_no_arm_without_independent_runner_review(self):
        with self.assertRaises(t4.GuardError): t4.runner_pass(None)
        with patch.dict('os.environ',{},clear=True):
            with self.assertRaises(t4.GuardError): t4.run('still',self.board,None,None,maker='codex')


    def test_actual_maker_receipt_and_family(self):
        receipt = json.loads(self.receipt.read_text())
        for maker in t4.WORKERS:
            self.receipt.write_text(json.dumps(receipt | {'maker': maker, 'record': {'board_sha256':t4.BOARD_SHA,'maker':maker}}))
            reviewer = 'codex' if maker == 'gemini' else ('claude' if maker != 'claudecode' else 'gemini')
            self.approval.write_text(json.dumps(self.pass_data | {'maker': maker, 'reviewer': reviewer}))
            t4.still_pass(self.board, self.frame, self.approval)
        self.receipt.write_text(json.dumps(receipt | {'maker': 'claudecode', 'record': {'board_sha256':t4.BOARD_SHA,'maker':'claudecode'}}))
        self.approval.write_text(json.dumps(self.pass_data | {'maker': 'claudecode', 'reviewer': 'claude'}))
        with self.assertRaises(t4.GuardError):
            t4.still_pass(self.board, self.frame, self.approval)
        self.receipt.write_text(json.dumps(receipt | {'sha256': '0'*64}))
        self.approval.write_text(json.dumps(self.pass_data))
        with self.assertRaises(t4.GuardError):
            t4.still_pass(self.board, self.frame, self.approval)

    def test_copy_of_approved_frame_is_not_canonical(self):
        elsewhere = self.state / 'other' / self.frame.name
        elsewhere.parent.mkdir()
        elsewhere.write_bytes(self.frame.read_bytes())
        with self.assertRaises(t4.GuardError):
            t4.still_pass(self.board, elsewhere, self.approval)

    def test_prepare_archive_checks_parent_before_mkdir(self):
        archive = self.state / 'archive'
        calls = []
        def mounted(path):
            calls.append(path)
            self.assertTrue(path.is_dir())
        with patch.object(t4.p1, 'verify_nas_archive_mounted', side_effect=mounted):
            t4.prepare_archive(archive)
        self.assertEqual(calls, [archive.parent, archive])
        missing = self.state / 'missing' / 'archive'
        with patch.object(t4.p1, 'verify_nas_archive_mounted', side_effect=t4.GuardError('unmounted')):
            with self.assertRaises(t4.GuardError): t4.prepare_archive(missing)
        self.assertFalse(missing.parent.exists())

    def test_recovery_reports_torn_records_and_partial_artifacts(self):
        archive = self.state / 'archive'
        archive.mkdir()
        board = copy.deepcopy(self.board)
        board['row']['video']['archive'] = str(archive)
        video = archive / board['row']['video']['file']
        torn = self.state / 'video_t4.intent.json'
        torn.write_bytes(b'{')
        raw = archive / 'P06_06a_origin_fifth_edition_t4_download.mp4'
        raw.write_bytes(b'partial')
        self.frame.with_suffix('.armed.png').write_bytes(b'diagnostic')
        archived_receipt = archive / 'still_t4.receipt.json'
        archived_receipt.write_bytes(b'not-json')
        before = {p: p.read_bytes() for p in (torn, raw, archived_receipt)}
        result = t4.recover(board)
        self.assertTrue(result['records'][str(torn)]['corrupt_or_torn'])
        self.assertEqual(result['records'][str(torn)]['bytes'], 1)
        self.assertIn(str(raw), result['outputs'])
        self.assertIn(str(self.frame.with_suffix('.armed.png')), result['outputs'])
        self.assertFalse(result['resubmit_allowed'])
        for p, data in before.items(): self.assertEqual(p.read_bytes(), data)

    def video_page(self, *, final_bad=False):
        page = Mock()
        reads = []
        frames = dict(frames=True, resolution=['720p'], start=True, end_empty=True)
        def evaluate(script, *args):
            if script == t4.PROMPT_JS: return self.board['row']['video']['prompt']
            if script == t4.FRAMES_JS: return frames
            reads.append(script)
            return {'ready': not (final_bad and len(reads) == 2), 'target': {'x':100,'y':200}}
        page.evaluate.side_effect = evaluate
        return page

    def invoke_video(self, page, acct):
        raw = self.valid_raw('video')
        with patch.object(t4,'cutoff'), \
             patch.object(t4.p1,'read_live_balance',return_value=5000), \
             patch.object(t4.p1,'read_live_evidence',return_value=raw), \
             patch.object(t4.p1,'_read_and_validate_live_evidence',return_value=(raw,raw)):
            return t4.create(page,acct,self.board,'video',self.state,
                            frame=self.frame,approval=self.approval,maker='gemini')

    def test_video_confirmed_click_charged_and_actual_worker(self):
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct:
            record = self.invoke_video(self.video_page(), acct)
            self.assertEqual(record['maker'], 'gemini')
            self.assertEqual(acct.snapshot()['charges'][t4.RESERVATION+'_VIDEO']['status'], 'CHARGED')

    def test_deterministic_refusal_resolves_charge_preserves_intent(self):
        page = self.video_page(final_bad=True)
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct:
            with self.assertRaises(t4.GuardError): self.invoke_video(page, acct)
            state = acct.snapshot()
            self.assertFalse(state['pending'])
            self.assertFalse(state['reservations'][t4.RESERVATION]['active'])
            self.assertTrue((self.state/'video_t4.intent.json').exists())
            self.assertTrue((self.state/'video_t4.not_submitted.json').exists())
        page.mouse.click.assert_not_called()

    def test_existing_still_review_reservation_survives_refusal(self):
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct:
            acct.reserve(t4.RESERVATION, 'HOS:013',100,live=5000,floor=3000)
            with self.assertRaises(t4.GuardError): self.invoke_video(self.video_page(final_bad=True), acct)
            self.assertTrue(acct.snapshot()['reservations'][t4.RESERVATION]['active'])
            self.assertFalse(acct.snapshot()['pending'])

    def test_video_uncertain_click_retains_pending_and_no_retry(self):
        page = self.video_page()
        page.mouse.click.side_effect = TimeoutError('uncertain')
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct:
            with self.assertRaises(TimeoutError): self.invoke_video(page, acct)
            self.assertTrue(acct.snapshot()['pending'])
            self.assertTrue(acct.snapshot()['reservations'][t4.RESERVATION]['active'])
            with self.assertRaises(t4.GuardError): self.invoke_video(page, acct)
        self.assertEqual(page.mouse.click.call_count, 1)


    def test_video_settings_evidence_precedes_frames_probe(self):
        page = self.video_page()
        original = page.evaluate.side_effect
        opened = []
        def evaluate(script, *args):
            if script == t4.FRAMES_JS:
                self.assertTrue(opened, 'Frames read before opening settings')
            return original(script, *args)
        page.evaluate.side_effect = evaluate
        raw = self.valid_raw('video')
        def evidence(*args, **kwargs):
            self.assertTrue(kwargs.get('open_overlay'))
            opened.append(True)
            return raw, raw
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, \
             patch.object(t4,'cutoff'), \
             patch.object(t4.p1,'read_live_balance',return_value=5000), \
             patch.object(t4.p1,'_read_and_validate_live_evidence',side_effect=evidence):
            t4.create(page,acct,self.board,'video',self.state,
                      frame=self.frame,approval=self.approval,maker='codex')
        self.assertEqual(len(opened), 1)

    def test_runner_pass_real_git_and_transitive_drift(self):
        repo = self.state / 'repo'
        repo.mkdir()
        def git(*args):
            return subprocess.check_output(['git', *args], cwd=repo, stderr=subprocess.DEVNULL).decode().strip()
        git('init', '-q')
        git('config', 'user.name', 'Offline test')
        git('config', 'user.email', 'offline')
        here = repo / 'edit'
        here.mkdir()
        deps = [Path('edit/_mint_flow_v01_retake3.py'), Path('edit/_mint_flow_v01_pass1.py'),
            Path('04_Audio/tools/orbit_flow_veo_ui.py'), Path('04_Audio/tools/orbit_gemini_veo.py'),
            Path('02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/_mint_covers_live_v02_stills_cdp.py'),
            Path('02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py')]
        for dep in deps:
            (repo/dep).parent.mkdir(parents=True, exist_ok=True)
            (repo/dep).write_bytes(b'reviewed fixture')
        git('add', '.')
        git('commit', '-qm', 'fixture')
        commit = git('rev-parse', 'HEAD')
        git('update-ref', 'refs/remotes/origin/main', commit)
        approval = self.state / 'runner.json'
        data = dict(status='PASS', kind='runner', reviewer='gemini',
                    board_sha256=t4.BOARD_SHA, ref='offline fixture', commit=commit)
        approval.write_text(json.dumps(data))
        with patch.object(t4, 'HERE', here), patch.object(t4.p1, 'repo_root_from', return_value=repo):
            t4.runner_pass(approval)
            for dep in deps:
                (repo/dep).write_bytes(b'drift')
                with self.assertRaises(t4.GuardError): t4.runner_pass(approval)
                (repo/dep).write_bytes(b'reviewed fixture')
            approval.write_text(json.dumps(data | {'reviewer':'codex'}))
            with self.assertRaises(t4.GuardError): t4.runner_pass(approval)
            git('commit', '--allow-empty', '-qm', 'unmerged')
            approval.write_text(json.dumps(data | {'commit':git('rev-parse','HEAD')}))
            with self.assertRaises(t4.GuardError): t4.runner_pass(approval)
            approval.write_text(json.dumps(data | {'commit':'f'*40}))
            with self.assertRaises(t4.GuardError): t4.runner_pass(approval)


    def test_submission_audit_precedes_delivery_and_preserves_raw(self):
        archive = self.state / 'archive'
        archive.mkdir()
        raw = archive / 'raw.mp4'
        ledger = self.state / 'spend.jsonl'
        with t4.p1.SharedFlowAccounting(self.state/'shared') as acct, \
             patch.object(t4.p1, 'canonical_spend_ledger', return_value=ledger):
            acct.reserve(t4.RESERVATION,'HOS:013',100,live=5000,floor=3000)
            acct.intent(t4.RESERVATION+'_VIDEO',t4.RESERVATION,100,live=5000,floor=3000)
            with self.assertRaises(t4.GuardError):
                t4.submission_receipt(acct,'video','gemini',{},archive,raw)
            self.assertFalse((self.state/'video_t4.submitted.json').exists())
            acct.resolve(t4.RESERVATION+'_VIDEO',submitted=True,evidence={'offline':True})
            submitted=t4.submission_receipt(acct,'video','gemini',{},archive,raw)
            self.assertFalse(submitted['delivery_validated'])
            raw.write_bytes(b'original download including audio')
            downloaded=t4.submission_receipt(acct,'video','gemini',{},archive,raw)
            self.assertEqual(downloaded['raw_sha256'],t4.p1.sha256_file(raw))
            # Repeated audit is idempotent and exports the charge exactly once.
            t4.submission_receipt(acct,'video','gemini',{},archive,raw)
            self.assertEqual(len(ledger.read_text().splitlines()),1)
            self.assertEqual(raw.read_bytes(),b'original download including audio')
            self.assertTrue((archive/'video_t4.submitted.json').is_file())
            self.assertTrue((archive/'video_t4.downloaded.json').is_file())

    def test_real_video_adapter_preserves_download_and_guard_once(self):
        import sys
        from contextlib import ExitStack
        repo=t4.p1.repo_root_from(HERE)
        sys.path.insert(0,str(repo/'04_Audio/tools'))
        import orbit_flow_veo_ui as flow
        # Execute generate_clip -> _generate_clip_once -> submit_create. Stub only
        # browser-facing leaves and download transport: no network or live page.
        page=Mock()
        page.url='https://flow.google.com/project/offline-fixture'
        dest=self.state/'download.mp4'
        prompt=self.board['row']['video']['prompt']
        guard=Mock()
        def download(current, output, **kw):
            output.write_bytes(b'original audio/video bytes')
            return 'fixture-media'
        leaves=dict(_ensure_create_prompt_mode=None,settle_after_nav=None,dismiss_banners=None,
            ensure_project=page.url,looks_logged_in=True,ensure_agent_session=None,
            collect_media_ids=set(),configure_veo_settings=None,
            attach_image_to_prompt=True,_start_frame_present=True,set_prompt=None)
        with ExitStack() as stack:
            mocks={name:stack.enter_context(patch.object(flow,name,return_value=value))
                   for name,value in leaves.items()}
            stack.enter_context(patch.object(flow,'flow_prompt',side_effect=lambda text,**kw:t4.exact_prompt(self.board,'video',text)))
            stack.enter_context(patch.object(flow,'wait_and_download_passive',side_effect=download))
            stack.enter_context(patch.object(flow.veo,'already_done',return_value=True))
            strip=stack.enter_context(patch.object(flow.veo,'strip_audio'))
            result=flow.generate_clip(page,prompt,dest,model='Veo 3.1 - Quality',
                start_frame=self.frame,attempts=1,create_guard=guard,preserve_download=True)
            guard.assert_called_once_with(page)
            mocks['set_prompt'].assert_called_once_with(page,prompt)
            mocks['configure_veo_settings'].assert_called_once_with(page,
                model='Veo 3.1 - Quality',frames_mode=True,ingredients_mode=False)
            strip.assert_not_called()
            self.assertEqual(dest.read_bytes(),b'original audio/video bytes')
            self.assertEqual(result['media_id'],'fixture-media')
            # Existing output must refuse before any second guard/download.
            with self.assertRaises(FileExistsError):
                flow.generate_clip(page,prompt,dest,model='Veo 3.1 - Quality',
                    start_frame=self.frame,attempts=1,create_guard=guard,preserve_download=True)
            guard.assert_called_once()


    def test_real_frames_settings_cannot_return_from_agent_drawer(self):
        import sys
        from contextlib import ExitStack
        sys.path.insert(0,str(t4.p1.repo_root_from(HERE)/'04_Audio/tools'))
        import orbit_flow_veo_ui as flow
        page=Mock()
        with ExitStack() as stack:
            names=('dismiss_banners','_ensure_create_prompt_mode',
                   '_open_prompt_settings_pill','_select_video_tab',
                   '_set_video_aspect_and_outputs','_lock_veo_in_agent_settings')
            mocks={n:stack.enter_context(patch.object(flow,n)) for n in names}
            stack.enter_context(patch.object(flow,'_select_veo_from_dropdown',return_value='Veo 3.1 - Quality'))
            flow.configure_veo_settings(page,model='Veo 3.1 - Quality',frames_mode=True)
            mocks['_lock_veo_in_agent_settings'].assert_not_called()
            mocks['_open_prompt_settings_pill'].assert_called_once_with(page)
            mocks['_select_video_tab'].assert_called_once_with(page)
            mocks['_set_video_aspect_and_outputs'].assert_called_once_with(page,
                frames_mode=True,ingredients_mode=False,aspect='16:9',duration_s=8,
                resolution='720p',model='Veo 3.1 - Quality')

if __name__=='__main__': unittest.main()
