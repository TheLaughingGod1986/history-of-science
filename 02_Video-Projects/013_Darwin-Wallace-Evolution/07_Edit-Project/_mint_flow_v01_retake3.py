#!/usr/bin/env python3
"""J4515: row 63 take 4 only. No implicit arming, prompt wrappers or retries.

See jobs/reviews/J4515/README.md for independent approval and recovery protocol.
"""
from __future__ import annotations
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('hos013_t4_base', HERE / '_mint_flow_v01_pass1.py')
p1 = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = p1
spec.loader.exec_module(p1)
GuardError = p1.GuardError
BOARD = 'RETAKE_BOARD_v03_row63.json'
BOARD_SHA = 'aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7'
PINS = {'still': '1ea5fa1d66710d6b8b40b2d7969a03b912d1f43f97ea532b50b961403255a700',
        'video': 'ebf263eb5fa952125dc196cfd22eec49e075abb4f65135f6e82b583ce8fc2a1e'}
ROW = 'P6:06a_origin_fifth_edition'
RESERVATION = 'HOS013_ROW63_T4'
CUTOFF = datetime(2026, 12, 5, tzinfo=timezone.utc)
STATE = Path.home() / '_desk/state/flow/hos013-row63-t4'
WORKERS = ('codex', 'gemini', 'claudecode', 'cursor')

def worker(maker):
    require(maker in WORKERS, 'explicit actual worker identity required')
    return maker

def family(agent):
    return 'claude' if agent in ('claude', 'claudecode') else agent
p1.REQUIRED_STILL_MODEL = 'Nano Banana 2.1'


def require(ok, reason):
    if not ok:
        raise GuardError(reason)


def cutoff(now=None):
    now = now or datetime.now(timezone.utc)
    require(now.tzinfo is not None and now.utcoffset() is not None, 'UTC-aware timestamp required')
    require(now < CUTOFF, 'Quality cutoff reached; no fallback')


def load_board(path=HERE / BOARD):
    require(p1.sha256_file(path) == BOARD_SHA, 'board hash mismatch')
    board = json.loads(path.read_text())
    validate_scope(board)
    return board


def validate_scope(board):
    require(board.get('film') == 'HOS:013' and board.get('take') == 4 and
            board.get('rows_in_board') == [63] and board['row']['n'] == 63 and
            board['row']['row_id'] == ROW, 'wrong row / film / take')
    for mode in PINS:
        exact_prompt(board, mode, board['row'][mode]['prompt'])


def exact_prompt(board, mode, actual):
    require(isinstance(actual, str) and actual == board['row'][mode]['prompt'] and
            p1.sha256_bytes(actual.encode()) == PINS[mode], 'actual prompt differs from pinned bytes')
    return actual


def json_file(path):
    require(path is not None and Path(path).is_file(), 'missing approval')
    return json.loads(Path(path).read_text())


def still_pass(board, frame, approval, *, state=None):
    data = json_file(approval)
    receipt = json_file((STATE if state is None else state) / 'still_t4.receipt.json')
    require(frame.is_file() and frame.resolve() == Path(board['row']['still']['file']).resolve(),
            'missing take-4 start frame')
    digest = p1.sha256_file(frame)
    require(data.get('status') == 'PASS' and data.get('kind') == 'still' and
            data.get('row_id') == ROW and data.get('take') == 4 and
            data.get('board_sha256') == BOARD_SHA and data.get('sha256') == digest and
            data.get('reviewer') in ('claude', 'claudecode', 'codex', 'gemini', 'grok', 'ben') and
            receipt.get('mode') == 'still' and receipt.get('row_id') == ROW and
            receipt.get('take') == 4 and receipt.get('sha256') == digest and
            receipt.get('record', {}).get('board_sha256') == BOARD_SHA and
            receipt.get('record', {}).get('maker') == receipt.get('maker') and
            receipt.get('maker') in WORKERS and data.get('maker') == receipt.get('maker') and
            family(data['reviewer']) != family(data['maker']) and
            bool(data.get('ref')) and
            data.get('acceptance') == {str(i): 'PASS' for i in range(1, 9)},
            'still PASS absent, mismatched, incomplete or maker-issued')
    return digest


def runner_pass(path):
    data = json_file(path)
    require(data.get('status') == 'PASS' and data.get('kind') == 'runner' and
            data.get('reviewer') in ('claude', 'claudecode', 'gemini', 'grok') and
            data.get('board_sha256') == BOARD_SHA and bool(data.get('ref')),
            'independent Chief runner PASS required')
    repo = p1.repo_root_from(HERE)
    commit = data.get('commit', '')
    require(len(commit) == 40 and all(c in '0123456789abcdef' for c in commit), 'invalid reviewed commit')
    try:
        subprocess.run(['git', 'merge-base', '--is-ancestor', commit, 'origin/main'], cwd=repo, check=True)
    except subprocess.CalledProcessError as exc:
        raise GuardError('reviewed commit is not in origin/main') from exc
    # Pin all dependencies as well as this runner: no unreviewed helper drift.
    for rel in [HERE.relative_to(repo) / n for n in
                ('_mint_flow_v01_retake3.py', '_mint_flow_v01_pass1.py')] + [
                Path('04_Audio/tools/orbit_flow_veo_ui.py'),
                Path('04_Audio/tools/orbit_gemini_veo.py'),
                Path('02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/_mint_covers_live_v02_stills_cdp.py'),
                Path('02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py')]:
        try:
            approved = subprocess.check_output(['git', 'show', f'{commit}:{rel}'], cwd=repo)
        except subprocess.CalledProcessError as exc:
            raise GuardError(f'reviewed dependency unavailable: {rel}') from exc
        require(approved == (repo / rel).read_bytes(), f'unreviewed runner dependency: {rel}')


# Read untrimmed editor bytes from the observed ProseMirror textbox or legacy Slate.
# A missing or ambiguous visible editor refuses.
PROMPT_JS = """() => {const e=[...document.querySelectorAll('[data-slate-editor="true"],[contenteditable="true"][role="textbox"]')]
.filter(e=>e.getBoundingClientRect().width>80); return e.length===1?e[0].innerText:null;}"""
# Read selected controls, the observed Quality resolution pill, and labelled composer slots.
# Never infer resolution from a gallery thumbnail or absent resolution radio.
# Unknown DOM refuses: do not weaken this probe based on a successful attach return value.
FRAMES_JS = """() => {
 const vis=e=>e.getBoundingClientRect().width>0;
 const selected=[...document.querySelectorAll('[aria-selected="true"],[aria-pressed="true"],[aria-checked="true"]')].filter(vis).map(e=>(e.innerText||'').trim());
 const slot=name=>[...document.querySelectorAll('button,[role="button"]')].filter(vis).filter(e=>(e.getAttribute('aria-label')||'').trim()===name);
 const start=slot('Start'),end=slot('End');
 return {frames:selected.some(t=>/^(crop_free\\s+)?Frames$/.test(t)),
 resolution:[...document.querySelectorAll('button[aria-label="Settings trigger"]')].filter(vis).map(e=>(e.innerText||'').match(/Video\\s*·\\s*(\\d+p)\\s*·\\s*8s/)?.[1]).filter(Boolean),
 start:start.length===1 && start[0].querySelectorAll('img').length===1,
 end_empty:end.length===1 && end[0].querySelectorAll('img').length===0};} """


def frame_settings(value):
    require(value == dict(frames=True, resolution=['720p'], start=True, end_empty=True),
            'unknown/mismatched Frames, one start image, empty End or 720p settings')


def intent_once(state, mode, record):
    """O_EXCL + fsync before Create, under shared writer lock; never cleared on failure."""
    state.mkdir(parents=True, exist_ok=True)
    path = state / f'{mode}_t4.intent.json'
    try:
        with path.open('xb') as out:
            out.write((json.dumps(record, sort_keys=True) + '\n').encode())
            out.flush()
            os.fsync(out.fileno())
    except FileExistsError as exc:
        raise GuardError('duplicate/uncertain submit: recover only; never retry Create') from exc
    fd = os.open(state, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def create(page, accounting, board, mode, state, *, frame=None, approval=None, maker=None):
    """One fresh guard, durable local intent and shared paid intent, one mouse click."""
    worker(maker)
    accounting._assert_held()
    require(not (state / f'{mode}_t4.intent.json').exists(), 'duplicate/uncertain submit')
    cutoff()
    if mode == 'video':
        digest = still_pass(board, frame, approval, state=state)
    else:
        digest = None
    exact_prompt(board, mode, page.evaluate(PROMPT_JS))
    balance = p1.read_live_balance(page)
    if mode == 'video':
        raw, ui = p1._read_and_validate_live_evidence(
            page, quality='Quality', balance=balance, open_overlay=True)
        frame_settings(page.evaluate(FRAMES_JS))
        script = p1.CREATE_EVIDENCE_JS
    else:
        raw, ui = p1._read_and_validate_live_still_evidence(page, balance=balance, open_overlay=True)
        script = p1.STILL_EVIDENCE_JS
    # Re-read validated settings immediately before preparing durable accounting.
    outcome = page.evaluate(script, raw)
    require(isinstance(outcome, dict) and outcome.get('ready') is True, 'live UI drift before Create')
    exact_prompt(board, mode, page.evaluate(PROMPT_JS))
    if mode == 'video':
        require(still_pass(board, frame, approval, state=state) == digest, 'start frame changed')
        frame_settings(page.evaluate(FRAMES_JS))
    cutoff()
    coords = p1._extract_trusted_click_target(outcome.get('target'))
    require(coords is not None, 'no trusted Create target')
    record = dict(mode=mode, take=4, row_id=ROW, maker=maker, board_sha256=BOARD_SHA,
                  prompt_sha256=PINS[mode], start_sha256=digest, ui=ui, at=p1.now_iso(), keep=False)
    # Reserve across the still-review interval intentionally. A failed pre-click
    # attempt releases only a reservation created here, never an earlier hold.
    existing = accounting.snapshot()['reservations'].get(RESERVATION)
    newly_reserved = False
    paid_intent = False
    try:
        accounting.reserve(RESERVATION, 'HOS:013', 100, live=ui['balances'][0], floor=3000)
        newly_reserved = existing is None
        intent_once(state, mode, record)
        if mode == 'video':
            accounting.intent(RESERVATION + '_VIDEO', RESERVATION, 100, live=ui['balances'][0], floor=3000)
            paid_intent = True
        cutoff()
        exact_prompt(board, mode, page.evaluate(PROMPT_JS))
        final = page.evaluate(script, raw)
        require(isinstance(final, dict) and final.get('ready') is True, 'UI drift after intent')
        if mode == 'video':
            frame_settings(page.evaluate(FRAMES_JS))
        cutoff()
        final_coords = p1._extract_trusted_click_target(final.get('target'))
        require(final_coords is not None, 'no final Create target')
    except Exception as exc:
        # This catch ends BEFORE mouse.click is entered: no uncertain outcome
        # may reach this cleanup. Preserve local intents as occupied forever.
        evidence = dict(reason=str(exc), click_entered=False, at=p1.now_iso())
        if paid_intent:
            accounting.resolve(RESERVATION + '_VIDEO', submitted=False, evidence=evidence)
        if newly_reserved:
            accounting.release(RESERVATION)
        if (state / f'{mode}_t4.intent.json').exists():
            p1.immutable_bytes(state / f'{mode}_t4.not_submitted.json', json.dumps(evidence).encode())
        raise
    page.mouse.click(*final_coords)  # Never retry, even if this raises.
    if mode == 'video':
        accounting.resolve(RESERVATION + '_VIDEO', submitted=True, evidence={'ui': ui, 'at': p1.now_iso()})
    p1.immutable_bytes(state / f'{mode}_t4.clicked.json', json.dumps(record, sort_keys=True).encode())
    return record


def paths(board):
    still = Path(board['row']['still']['file'])
    archive = Path(board['row']['video']['archive'])
    return still, archive, archive / board['row']['video']['file']


def prepare_archive(archive):
    # Verify an existing mounted parent before creating anything under /Volumes.
    p1.verify_nas_archive_mounted(archive.parent)
    archive.mkdir(exist_ok=True)
    p1.verify_nas_archive_mounted(archive)


def recover(board):
    """Read-only inventory, including torn records; never repair or resubmit."""
    still, archive, video = paths(board)
    records = {}
    candidates = list(STATE.glob('*_t4.*.json')) + list(archive.glob('*_t4.*.json'))
    for path in candidates:
        try:
            raw = path.read_bytes()
        except OSError as exc:
            records[str(path)] = {'unreadable': True, 'error': str(exc)}
            continue
        try:
            records[str(path)] = json.loads(raw)
        except (ValueError, UnicodeError) as exc:
            records[str(path)] = dict(corrupt_or_torn=True, bytes=len(raw),
                sha256=p1.sha256_bytes(raw), error=str(exc))
    outputs = (still, video, archive / 'P06_06a_origin_fifth_edition_t4_download.mp4',
               still.with_suffix('.armed.png'), video.with_suffix('.armed.png'))
    return dict(keep=False, resubmit_allowed=False,
        instruction='Chief reconciliation only. Never clear an intent or retry Create.',
        records=records, outputs={str(p): p1.sha256_file(p) for p in outputs if p.is_file()},
        shared=p1.SharedFlowAccounting.peek_readonly())


def dry_run(board):
    shared = p1.SharedFlowAccounting.peek_readonly()
    return dict(job='J4515', board_sha256=BOARD_SHA, prompt_sha256=PINS, row_id=ROW, take=4,
                create_clicks=0, submissions=0, spend_credits=0, keep=False,
                generation_armed=False, required_source_window_s=[0, 5.16],
                cutoff=CUTOFF.isoformat(), shared_pending=shared['pending'],
                shared_liability=shared['liability'],
                prerequisites=['independent merged-runner Chief PASS', 'fresh live account/settings/price',
                               'separate hash-pinned non-maker still PASS before video'])


def submission_receipt(accounting, mode, maker, record, archive, raw_video):
    """Persist confirmed submission before post-Create work can fail.

    This is audit evidence only, never a delivered-media receipt or review PASS.
    Uncertain clicks never reach here and retain the shared PENDING record.
    """
    worker(maker)
    if mode == 'video':
        charge = accounting.snapshot()['charges'].get(RESERVATION + '_VIDEO')
        require(charge and charge['status'] in ('CHARGED', 'POSTED'),
                'submission audit requires confirmed charge')
        accounting.export_ai_spend(p1.canonical_spend_ledger(), by=maker)
    downloaded = mode == 'video' and raw_video.is_file()
    phase = 'downloaded' if downloaded else 'submitted'
    evidence = dict(kind='submission_audit', mode=mode, maker=maker, take=4,
        row_id=ROW, record=record, keep=False, delivery_validated=False,
        phase=phase, raw_sha256=p1.sha256_file(raw_video) if downloaded else None)
    name = f'{mode}_t4.{phase}.json'
    local = STATE / name
    if local.exists():
        require(json.loads(local.read_text()) == evidence, 'submission audit changed')
    else:
        p1.immutable_bytes(local, json.dumps(evidence, indent=2).encode())
    target = archive / name
    if target.exists():
        require(target.read_bytes() == local.read_bytes(), 'archived submission audit changed')
    else:
        p1.archive_verified(local, target)
    return evidence


def run(mode, board, runner_approval, approval, *, maker=None):
    worker(maker)
    require(os.environ.get('HOS013_ROW63_T4_SUBMIT') == '1', 'submit not armed')
    runner_pass(runner_approval)
    cutoff()
    repo = p1.repo_root_from(HERE)
    still, archive, video = paths(board)
    prepare_archive(archive)
    p1.require_active_spend_destination(p1.canonical_spend_ledger())
    with p1.SharedFlowAccounting() as accounting:
        require(not (STATE / f'{mode}_t4.intent.json').exists(), 'duplicate/uncertain submit')
        dest = still if mode == 'still' else video
        require(not dest.exists() and not dest.with_suffix('.armed.png').exists(),
                'take-4 destination or armed screenshot already exists')
        require(not (archive / f'{mode}_t4.receipt.json').exists(), 'take-4 archive receipt exists')
        raw_video = archive / 'P06_06a_origin_fifth_edition_t4_download.mp4'
        if mode == 'video':
            still_pass(board, still, approval)
            require(not raw_video.exists(), 'take-4 download already exists; recover only')
        sys.path.insert(0, str(repo / '04_Audio/tools'))
        sys.path.insert(0, str(repo / '02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project'))
        import orbit_flow_veo_ui as flow
        import _flow_still_v01 as tool
        from playwright.sync_api import sync_playwright
        # The shared Flow adapter also wraps I2V prompts. Replace only this process's
        # wrapper with an exact-byte validator, and restore it in finally.
        previous_model = os.environ.get('ORBIT_FLOW_VEO_MODEL')
        os.environ['ORBIT_FLOW_VEO_MODEL'] = 'Veo 3.1 - Quality'
        original = flow.flow_prompt
        flow.flow_prompt = lambda prompt, **kw: exact_prompt(board, mode, prompt)
        try:
            with sync_playwright() as pw:
                browser = pw.chromium.connect_over_cdp(os.environ.get('ORBIT_FLOW_CDP', 'http://127.0.0.1:9222'))
                page = p1.open_flow_page(browser, flow.FLOW_HOME,
                    lambda current, url: current.goto(url, wait_until='domcontentloaded', timeout=120000))
                records = []
                def guard(current):
                    require(not records, 'adapter attempted a second Create')
                    record = create(current, accounting, board, mode, STATE, frame=still, approval=approval, maker=maker)
                    records.append(record)
                    submission_receipt(accounting, mode, maker, record, archive, raw_video)
                if mode == 'still':
                    ref = p1.DEFAULT_NAS_MEDIA / '04_Generated-Clips/_style_refs/10_mint_jar_v01.jpg'
                    require(ref.is_file(), 'missing mint-jar style reference')
                    tool.make_still(page, board['row']['still']['prompt'], still, create_guard=guard,
                                    style_refs=[ref], media_root=p1.DEFAULT_NAS_MEDIA)
                else:
                    archive.mkdir(parents=True, exist_ok=True)
                    flow.generate_clip(page, board['row']['video']['prompt'], raw_video,
                        model='Veo 3.1 - Quality', start_frame=still, attempts=1,
                        duration_s=8, resolution='720p', aspect='16:9', reuse_project=False, create_guard=guard,
                        preserve_download=True)
                require(len(records) == 1, 'no verified Create record')
                submission_receipt(accounting, mode, maker, records[0], archive, raw_video)
                after = p1.read_live_balance(page)
                before = records[0]['ui']['balances'][0]
                require(after == before - (100 if mode == 'video' else 0), 'unexpected post-Create balance')
                if mode == 'video':
                    accounting.reconcile_posted(RESERVATION + '_VIDEO', evidence={'before': before, 'after': after})
                    accounting.export_ai_spend(p1.canonical_spend_ledger(), by=maker)
        finally:
            flow.flow_prompt = original
            if previous_model is None:
                os.environ.pop('ORBIT_FLOW_VEO_MODEL', None)
            else:
                os.environ['ORBIT_FLOW_VEO_MODEL'] = previous_model
            charge = accounting.snapshot()['charges'].get(RESERVATION + '_VIDEO')
            if mode == 'video' and charge and charge['status'] == 'CHARGED':
                accounting.export_ai_spend(p1.canonical_spend_ledger(), by=maker)
        if mode == 'video':
            subprocess.run(['ffmpeg', '-v', 'error', '-n', '-i', str(raw_video), '-map', '0:v:0',
                            '-c:v', 'copy', '-an', str(video)], check=True)
            technical = p1.technical_report(video)
            probe = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0',
                '-show_entries', 'stream=width,height,avg_frame_rate,r_frame_rate:format=duration', '-of', 'json', str(video)]))
            stream = probe['streams'][0]
            require(technical['ok'] and stream['width'] == 1280 and stream['height'] == 720 and
                    stream['avg_frame_rate'] == '24/1' and stream['r_frame_rate'] == '24/1' and
                    abs(float(probe['format']['duration']) - 8) < .05, 'technical delivery mismatch')
        else:
            p1._probe_image_16x9_or_valid(still, require_16x9=True)
            technical = {'review': 'PENDING_NON_MAKER_STILL_PASS'}
        receipt = dict(job='J4515', row_id=ROW, take=4, mode=mode, maker=maker,
                       sha256=p1.sha256_file(dest), technical=technical, keep=False,
                       review_window_s=[0, 5.16], full_clip_review_s=8, record=records[0])
        p1.immutable_bytes(STATE / f'{mode}_t4.receipt.json', json.dumps(receipt, indent=2).encode())
        p1.archive_verified(STATE / f'{mode}_t4.receipt.json', archive / f'{mode}_t4.receipt.json')
        if mode == 'still':
            p1.archive_verified(still, archive / still.name)
        return receipt


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['dry-run', 'still', 'video', 'recover'])
    parser.add_argument('--maker', choices=WORKERS)
    parser.add_argument('--runner-pass', type=Path)
    parser.add_argument('--still-pass', type=Path)
    args = parser.parse_args(argv)
    board = load_board()
    if args.mode == 'dry-run':
        result = dry_run(board)
    elif args.mode == 'recover':
        result = recover(board)
    else:
        result = run(args.mode, board, args.runner_pass, args.still_pass, maker=args.maker)
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    try:
        main()
    except (GuardError, OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f'STOP {exc}', file=sys.stderr)
        raise SystemExit(2)
