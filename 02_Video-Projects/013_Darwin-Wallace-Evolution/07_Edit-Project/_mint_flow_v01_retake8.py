#!/usr/bin/env python3
"""J5207: HOS 013 rows 10, 58, 61, 64 and 65 (parent J4861), VIDEO ONLY, one take per row.

Built for RETAKE_BOARD_v08_j4861.json after the Chief board PASS J5206 (HOS PR #998).
Stage 1 is dropped: each row reuses its verified clean t1.png start still (0 new stills,
0 still Create). There is no still mode. Default is a dry run; a Create needs `--live`,
exactly one `--row`, HOS013_J4861_R8_SUBMIT=1 and, before any Flow action:

  * board_pass():     jobs/reviews/J5206/BOARD_PASS.json (BOARD_PASS, exact board sha,
                      row 65 prompt_edit approved, reviewer not the board author's family);
  * runner_pass():    an independent Chief RUNNER_PASS.json whose reviewer is not of the
                      author's family (claude), pinning a commit on origin/main that holds
                      this runner and every dependency byte-for-byte;
  * style_uat_pass(): a Chief ruling for J5202 (or a later job) on origin/main recording
                      the HOS 013 Option B1 `Omni 1.2 Flash` first-use style UAT as
                      ACCEPTED/PASS.

The Flow DOM probes, Omni 1.2 Flash model/settings guards, the J5183 populated-Start-slot
handling and the pixel identity check are imported unchanged from _mint_flow_v01_retake7.py
(which, with _mint_flow_v01_pass1.py, retake1..6, their tests and RETAKE_BOARD_v01..v07,
stays byte-identical). Route (J5133 Chief Option B1): Omni 1.2 Flash, 720p, 8 s, x1, 16:9,
Frames (start frame only, empty End), allow_omni_1_2=True, audio stripped from the delivered
copy (raw download untouched). Retired Quality/Fast/Omni 1.1 Flash and any fallback to
`Veo 3.1 - Lite` refuse. 24 credits per row, 120 total, floor 3,000, GBP 0, no retries;
an uncertain submit is never resubmitted.
"""
from __future__ import annotations
import argparse
from contextlib import contextmanager
import importlib.util
import json
import os
import re
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location('hos013_r8_base', HERE / '_mint_flow_v01_retake7.py')
r7 = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = r7
_spec.loader.exec_module(r7)
p1 = r7.p1
GuardError = p1.GuardError
require = r7.require
cutoff = r7.cutoff
video_model = r7.video_model
family = r7.family

JOB = 'J5207'
BOARD = 'RETAKE_BOARD_v08_j4861.json'
BOARD_SHA = '9089e17f4ea794d30711e52ec1f9cebef509a8be43be320825927fc22d59b1dd'
BOARD_AUTHOR = 'claudecode'
RUNNER_AUTHOR = 'claudecode'  # J5207; RUNNER_PASS reviewer must be another family
BOARD_PASS_REL = Path('jobs/reviews/J5206/BOARD_PASS.json')
STYLE_UAT_JOB = 5202
STILLS = '/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/part{:02d}/refs/v01_flow_stills/'
ARCHIVE = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/04_Generated-Clips/archive_v01_retake8')
ROWS = {
    10: dict(row_id='P1:07_darwin_1837_desk', take=3, part=1,
             prompt_sha='cd3a3396ad5a46c18ace559aabff5a3885c235df96d7ed2171b305a9f9832fd5',
             still='P01_07_darwin_1837_desk_t1.png',
             still_sha='87e61f0eea8705a30bb520f9fe98e44f95e706555de617859151e18b309dde63',
             reservation='HOS013_R10_T3'),
    58: dict(row_id='P5:10_darwin_worried_shelf', take=2, part=5,
             prompt_sha='a3c236e1e5c13a21a643372d4d455ab0a2ce1b84d452652b28c9ed636eb498ef',
             still='P05_10_darwin_worried_shelf_t1.png',
             still_sha='5b07893a3c6475089120d1e6abc4ec238ab7a26a5ce3cbbaaf9bd46ec333ed0a',
             reservation='HOS013_R58_T2'),
    61: dict(row_id='P6:04a_mendel_pea_garden', take=2, part=6,
             prompt_sha='3fd30d54bbb5b009ce755febdeade5cbd1de98653ea6f18e6d04ad49a4dabdb5',
             still='P06_04a_mendel_pea_garden_t1.png',
             still_sha='7e7cd47c1afbdb8a811971d53f0949dd7d578c7658d189d8bd7542f839204920',
             reservation='HOS013_R61_T2'),
    64: dict(row_id='P6:06b_spencer_coined', take=2, part=6,
             prompt_sha='c7f22b26e88ed0f869a99c99a7dd8f07a4cd75be0f2187200f84bbf337bfb8b9',
             still='P06_06b_spencer_coined_t1.png',
             still_sha='e3cb96754dd2f1d55bdb233b34e99c8f6a4accfdf59c08f4d10e0ac69924833c',
             reservation='HOS013_R64_T2'),
    65: dict(row_id='P6:07_key_in_lock', take=2, part=6,
             prompt_sha='ca1b1177be862ca108d44413993040cf537673a645c6c0cad80daa8a677f691e',
             still='P06_07_key_in_lock_t1.png',
             still_sha='f43eeaf1d56cf5e39a403d95f3e8f5bec70ba34aa6ca04210f2b1c11d5f6a339',
             reservation='HOS013_R65_T2'),
}
ROW_65_PROMPT_EDIT_NEW = ('a finely cut brass key, already seated in the keyhole of an iron lock plate on a '
                          'wooden box, turns slowly and cleanly once.')
MODES = ('video',)
VIDEO_MODEL = r7.VIDEO_MODEL
VIDEO_CREDITS = 24
TOTAL_CAP = 120
FLOOR = 3000
STATE = Path.home() / '_desk/state/flow/hos013-j4861-retake8'
WORKERS = r7.WORKERS
CHIEFS = ('claude', 'claudecode', 'codex', 'gemini', 'grok', 'ben')
require(VIDEO_MODEL == 'Omni 1.2 Flash' and r7.VIDEO_CREDITS == VIDEO_CREDITS, 'retake7 Option B1 pins changed')
require(len(ROWS) * VIDEO_CREDITS <= TOTAL_CAP, 'per-row credits exceed the 120-credit cap')


def row_spec(n):
    require(type(n) is int and n in ROWS, f'row must be one of {sorted(ROWS)}')
    return ROWS[n]


def stem(n):
    return row_spec(n)['still'][:-len('_t1.png')]


def reservation(n):
    return row_spec(n)['reservation']


def video_intent(n):
    return reservation(n) + '_VIDEO'


def tag(n):
    return f"r{n}_video_t{row_spec(n)['take']}"


def video_only(mode):
    require(mode in MODES, 'still mode refused: retake 8 is video-only (zero still Create)')
    return mode


def worker(maker):
    require(maker in WORKERS, 'explicit valid worker identity required')
    return maker


def json_file(path):
    require(path is not None and Path(path).is_file(), 'missing approval')
    try:
        return json.loads(Path(path).read_text())
    except ValueError as exc:
        raise GuardError('approval is not valid JSON') from exc


# ----- board ---------------------------------------------------------------------------

def load_board(path=HERE / BOARD):
    require(p1.sha256_file(path) == BOARD_SHA, 'board hash mismatch')
    board = json.loads(path.read_text())
    validate_scope(board)
    return board


def board_row(board, n):
    row_spec(n)
    rows = [r for r in board.get('rows') or [] if r.get('n') == n]
    require(len(rows) == 1, f'row {n} missing or duplicated on the board')
    return rows[0]


def validate_scope(board):
    require(board.get('film') == 'HOS:013' and board.get('parent') == 'J4861' and
            board.get('rows_in_board') == sorted(ROWS) and
            sorted(r.get('n') for r in board.get('rows') or []) == sorted(ROWS),
            'wrong rows / film / parent')
    for n, spec in ROWS.items():
        row = board_row(board, n)
        stage1 = row.get('stage1') or {}
        require(row.get('row_id') == spec['row_id'] and row.get('take') == spec['take'] and
                row.get('model') == VIDEO_MODEL and row.get('credits') == VIDEO_CREDITS and
                row.get('prompt_retake_sha256') == spec['prompt_sha'] and
                stage1.get('start_still_sha256') == spec['still_sha'] and
                stage1.get('start_still') == STILLS.format(spec['part']) + spec['still'],
                f'row {n} board pins differ from the runner')
        exact_prompt(board, n, row.get('prompt_retake'))
    edit = board_row(board, 65).get('prompt_edit') or {}
    require(edit.get('new') == ROW_65_PROMPT_EDIT_NEW and ROW_65_PROMPT_EDIT_NEW in board_row(board, 65)['prompt_retake'],
            'row 65 prompt_edit differs from the Chief-approved wording')


def exact_prompt(board, n, actual):
    row = board_row(board, n)
    require(isinstance(actual, str) and actual == row.get('prompt_retake') and
            p1.sha256_bytes(actual.encode()) == row_spec(n)['prompt_sha'],
            'actual prompt differs from pinned bytes')
    return actual


# ----- the three pre-Create gates --------------------------------------------------------

def board_pass(path=None):
    repo = p1.repo_root_from(HERE)
    data = json_file(path if path is not None else repo / BOARD_PASS_REL)
    require(data.get('verdict') == 'BOARD_PASS' and data.get('board_json_sha256') == BOARD_SHA and
            data.get('row_65_prompt_edit_approved') is True and data.get('film') == 'HOS:013' and
            sorted(data.get('rows') or []) == sorted(ROWS) and
            data.get('reviewer') in CHIEFS and family(data['reviewer']) != family(BOARD_AUTHOR),
            'J5206 BOARD_PASS absent, mismatched or author-issued')
    return data


def _on_origin_main(repo, commit):
    require(isinstance(commit, str) and re.fullmatch(r'[0-9a-f]{40}', commit) is not None, 'invalid reviewed commit')
    try:
        subprocess.run(['git', 'merge-base', '--is-ancestor', commit, 'origin/main'], cwd=repo, check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError as exc:
        raise GuardError('reviewed commit is not available on origin/main') from exc


DEPENDENCIES = ('_mint_flow_v01_retake8.py', '_mint_flow_v01_retake7.py', '_mint_flow_v01_pass1.py')
SHARED_DEPENDENCIES = (Path('04_Audio/tools/orbit_flow_veo_ui.py'), Path('04_Audio/tools/orbit_gemini_veo.py'),
                       Path('02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/_mint_covers_live_v02_stills_cdp.py'),
                       Path('02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py'))


def runner_pass(path):
    data = json_file(path)
    reviewer = data.get('reviewer')
    require(data.get('status') == 'PASS' and data.get('kind') == 'runner' and
            data.get('job') != JOB and reviewer in CHIEFS and
            family(reviewer) != family(RUNNER_AUTHOR) and family(reviewer) != family(BOARD_AUTHOR) and
            data.get('board_sha256') == BOARD_SHA and bool(data.get('ref')),
            'independent non-producer Chief runner PASS required')
    repo = p1.repo_root_from(HERE)
    commit = data.get('commit', '')
    _on_origin_main(repo, commit)
    # Pin this runner and all its dependencies: no unreviewed helper drift.
    for rel in [HERE.relative_to(repo) / n for n in DEPENDENCIES] + list(SHARED_DEPENDENCIES):
        try:
            approved = subprocess.check_output(['git', 'show', f'{commit}:{rel}'], cwd=repo, stderr=subprocess.DEVNULL)
        except subprocess.CalledProcessError as exc:
            raise GuardError(f'reviewed dependency unavailable: {rel}') from exc
        require(approved == (repo / rel).read_bytes(), f'unreviewed runner dependency: {rel}')
    return data


def style_uat_path(path):
    require(path is not None, 'missing style UAT ruling')
    path = Path(path)
    m = re.fullmatch(r'J(\d+)', path.parent.name or '')
    require(path.suffix == '.json' and path.parent.parent.name == 'reviews' and
            path.parent.parent.parent.name == 'jobs' and m is not None and int(m.group(1)) >= STYLE_UAT_JOB,
            'style UAT ruling must be jobs/reviews/J5202 (or a later Chief job)/<ruling>.json')
    return path


def style_uat_pass(path):
    """Refuse unless a Chief ruling on origin/main accepts HOS 013 Option B1 Omni 1.2 Flash style UAT."""
    path = style_uat_path(path)
    data = json_file(path)
    status = str(data.get('style_uat') or data.get('verdict') or '').upper()
    require(data.get('film') == 'HOS:013' and data.get('option') == 'B1' and
            data.get('model') == VIDEO_MODEL and status in ('ACCEPTED', 'PASS') and
            data.get('kind') == 'style_uat' and data.get('reviewer') in CHIEFS and
            family(data['reviewer']) != family(data.get('maker', '')) and bool(data.get('ref')),
            'J5202 (or later) Chief Option B1 Omni 1.2 Flash style-UAT acceptance required')
    repo = p1.repo_root_from(HERE)
    try:
        rel = path.resolve().relative_to(repo.resolve())
    except ValueError as exc:
        raise GuardError('style UAT ruling must be in this repo') from exc
    try:
        merged = subprocess.check_output(['git', 'show', f'origin/main:{rel}'], cwd=repo, stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError as exc:
        raise GuardError('style UAT ruling is not on origin/main') from exc
    require(merged == path.read_bytes(), 'style UAT ruling differs from origin/main')
    return data


# ----- start still and identity ---------------------------------------------------------

def start_frame(board, n, frame):
    spec = row_spec(n)
    want = board_row(board, n)['stage1']['start_still']
    require(frame is not None and Path(frame).is_file() and Path(frame).resolve() == Path(want).resolve() and
            Path(frame).name == spec['still'], f'missing row {n} start frame')
    require(p1.sha256_file(frame) == spec['still_sha'], f'row {n} start frame hash mismatch')
    return spec['still_sha']


def lookalikes(mode, approved):
    """Every other still Flow could plausibly have attached instead: the same folder's other stills."""
    video_only(mode)
    return sorted(p for p in Path(approved).parent.glob('*.png') if p != Path(approved) and
                  not p.name.startswith('._') and not p.name.endswith('.armed.png'))


def attached_identity(page, mode, approved, *, src=None):
    """retake7's pixel identity check with this runner's look-alike set."""
    with _patched(r7, lookalikes=lookalikes):
        return r7.attached_identity(page, mode, approved, src=src)


@contextmanager
def _patched(module, **values):
    old = {k: getattr(module, k) for k in values}
    for k, v in values.items():
        setattr(module, k, v)
    try:
        yield
    finally:
        for k, v in old.items():
            setattr(module, k, v)


# ----- budget ---------------------------------------------------------------------------

def ledger_clear(shared, n):
    """No pending charge, row n never reserved or submitted, and room left under the 120-credit cap."""
    require(not shared.get('pending'), 'pending charge on the shared ledger')
    reservations = shared.get('reservations') or {}
    charges = shared.get('charges') or {}
    require(video_intent(n) not in charges, f'row {n} already submitted: one take per row, never retry')
    held = reservations.get(reservation(n))
    require(not held, f'row {n} reservation already exists: recover only')
    ours = [reservation(k) for k in ROWS]
    committed = sum((reservations.get(r) or {}).get('cap', 0) for r in ours)
    require(committed + VIDEO_CREDITS <= TOTAL_CAP, 'retake-8 total cap of 120 credits reached')
    return True


def budget(shared, n, live):
    """Exact 24 cr, balance - open reservations - 24 >= 3000, <= 120 cr across the five rows, 1 take."""
    require(type(live) is int and live >= 0, 'live Flow balance is missing or ambiguous')
    ledger_clear(shared, n)
    require(live - int(shared.get('liability') or 0) - VIDEO_CREDITS >= FLOOR,
            'balance minus open reservations minus 24 is under the 3,000 floor')
    return True


def intent_once(state, n, record):
    """O_EXCL + fsync before Create, under the shared writer lock; never cleared on failure."""
    state.mkdir(parents=True, exist_ok=True)
    path = state / f'{tag(n)}.intent.json'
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


def create(page, accounting, board, n, state, *, maker, frame):
    """One fresh guard, durable local intent and shared paid intent, one mouse click."""
    mode = 'video'
    spec = row_spec(n)
    worker(maker)
    accounting._assert_held()
    require(not (state / f'{tag(n)}.intent.json').exists(), 'duplicate/uncertain submit')
    require(not (state / f'{tag(n)}.abandoned.json').exists(), f'row {n} abandoned by Chief')
    cutoff()
    digest = start_frame(board, n, frame)
    exact_prompt(board, n, page.evaluate(r7.PROMPT_JS))
    balance = p1.read_live_balance(page)
    raw, ui = r7.video_evidence(page, balance=balance, open_overlay=True)
    budget(accounting.snapshot(), n, ui['balances'][0])
    r7.frame_settings(page.evaluate(r7.FRAMES_JS))
    r7.video_settings(page.evaluate(r7.SETTINGS_JS))
    identity = attached_identity(page, mode, frame)
    outcome = page.evaluate(r7.VIDEO_EVIDENCE_JS, raw)
    require(isinstance(outcome, dict) and outcome.get('ready') is True, 'live UI drift before Create')
    exact_prompt(board, n, page.evaluate(r7.PROMPT_JS))
    require(start_frame(board, n, frame) == digest, 'start frame changed')
    r7.frame_settings(page.evaluate(r7.FRAMES_JS))
    r7.video_settings(page.evaluate(r7.SETTINGS_JS))
    cutoff()
    require(p1._extract_trusted_click_target(outcome.get('target')) is not None, 'no trusted Create target')
    record = dict(job=JOB, mode=mode, row=n, take=spec['take'], row_id=spec['row_id'], maker=maker,
                  board_sha256=BOARD_SHA, prompt_sha256=spec['prompt_sha'], start_sha256=digest,
                  attached=identity['evidence'], ui=ui, at=p1.now_iso(), keep=False)
    accounting.reserve(reservation(n), 'HOS:013', VIDEO_CREDITS, live=ui['balances'][0], floor=FLOOR)
    paid_intent = False
    try:
        intent_once(state, n, record)
        accounting.intent(video_intent(n), reservation(n), VIDEO_CREDITS, live=ui['balances'][0], floor=FLOOR)
        paid_intent = True
        cutoff()
        exact_prompt(board, n, page.evaluate(r7.PROMPT_JS))
        final = page.evaluate(r7.VIDEO_EVIDENCE_JS, raw)
        require(isinstance(final, dict) and final.get('ready') is True, 'UI drift after intent')
        r7.frame_settings(page.evaluate(r7.FRAMES_JS))
        r7.video_settings(page.evaluate(r7.SETTINGS_JS))
        attached_identity(page, mode, frame, src=identity['src'])
        cutoff()
        final_coords = p1._extract_trusted_click_target(final.get('target'))
        require(final_coords is not None, 'no final Create target')
    except Exception as exc:
        # Proven no mouse.click on this path. Never erase the local intent.
        evidence = dict(no_click_attempted=True, error=type(exc).__name__, at=p1.now_iso())
        if paid_intent:
            accounting.resolve(video_intent(n), submitted=False, evidence=evidence)
        accounting.release(reservation(n))
        p1.immutable_bytes(state / f'{tag(n)}.not_submitted.json', json.dumps(evidence, sort_keys=True).encode())
        raise
    page.mouse.click(*final_coords)  # Never retry, even if this raises.
    accounting.resolve(video_intent(n), submitted=True, evidence={'ui': ui, 'at': p1.now_iso()})
    p1.immutable_bytes(state / f'{tag(n)}.clicked.json', json.dumps(record, sort_keys=True).encode())
    return record


# ----- paths, run, recover ---------------------------------------------------------------

def paths(board, n):
    spec = row_spec(n)
    still = Path(board_row(board, n)['stage1']['start_still'])
    video = ARCHIVE / f"{stem(n)}_t{spec['take']}.mp4"
    raw = ARCHIVE / f"{stem(n)}_t{spec['take']}_download.mp4"
    return still, ARCHIVE, video, raw


def dry_run(board, rows=None):
    shared = p1.SharedFlowAccounting.peek_readonly()
    rows = rows or sorted(ROWS)
    return dict(job=JOB, board=BOARD, board_sha256=BOARD_SHA, create_clicks=0, submissions=0, spend_credits=0,
                generation_armed=False, keep=False, route='Option B1', video_model=VIDEO_MODEL,
                video_resolution='720p', clip_s=8, outputs='x1', aspect='16:9',
                mode='Frames (start frame only, empty End)', audio='stripped', stills=0, still_mode='absent',
                per_row_credits=VIDEO_CREDITS, total_cap_credits=TOTAL_CAP, floor=FLOOR, gbp=0,
                rows={str(n): dict(row_id=ROWS[n]['row_id'], take=ROWS[n]['take'],
                                   prompt_sha256=ROWS[n]['prompt_sha'], start_still=str(paths(board, n)[0]),
                                   start_sha256=ROWS[n]['still_sha'], reservation=reservation(n),
                                   delivered=str(paths(board, n)[2])) for n in rows},
                shared_pending=shared['pending'], shared_liability=shared['liability'],
                prerequisites=['J5206 BOARD_PASS', 'independent non-claude Chief RUNNER_PASS on origin/main',
                               'J5202 (or later) Chief style-UAT ACCEPTED on origin/main',
                               'fresh live account/settings/24-credit price under the writer lock',
                               '--live --row N and HOS013_J4861_R8_SUBMIT=1'])


@contextmanager
def exact_adapter_scope(flow, board, n, raw_video):
    """retake7's adapter scope (exact prompt, raw download untouched, Omni bridge) for row n."""
    original_prompt = flow.flow_prompt
    original_strip = flow.veo.strip_audio
    original_attach = flow.attach_image_to_prompt
    original_configure = flow.configure_veo_settings
    previous_model = os.environ.get('ORBIT_FLOW_VEO_MODEL')

    def preserve_raw(path):
        require(Path(path).resolve() == raw_video.resolve() and raw_video.is_file(),
                'unexpected raw download audio-strip target')
        return None

    def bridged(page, **kw):
        if kw.get('model') == VIDEO_MODEL and 'allow_omni' not in kw:
            kw = dict(kw, allow_omni=True)
        return r7.configure_exact_video(flow, page, **kw)

    os.environ['ORBIT_FLOW_VEO_MODEL'] = VIDEO_MODEL
    flow.flow_prompt = lambda prompt, **kw: exact_prompt(board, n, prompt)
    flow.veo.strip_audio = preserve_raw
    flow.configure_veo_settings = bridged
    flow.attach_image_to_prompt = lambda page, ref: original_attach(page, ref, exact_identity=True)
    try:
        yield
    finally:
        flow.flow_prompt = original_prompt
        flow.veo.strip_audio = original_strip
        flow.configure_veo_settings = original_configure
        flow.attach_image_to_prompt = original_attach
        if previous_model is None:
            os.environ.pop('ORBIT_FLOW_VEO_MODEL', None)
        else:
            os.environ['ORBIT_FLOW_VEO_MODEL'] = previous_model


def confirmed_charge_audit(accounting, n, state, archive, *, maker, error=None):
    charge = accounting.snapshot()['charges'].get(video_intent(n))
    if not charge or charge['status'] != 'CHARGED':
        return
    audit = dict(kind='confirmed_charge', job=JOB, row=n, row_id=ROWS[n]['row_id'], take=ROWS[n]['take'],
                 maker=worker(maker), board_sha256=BOARD_SHA, charge=charge, keep=False, error=error, at=p1.now_iso())
    local = state / f'{tag(n)}.charge_audit.json'
    try:
        p1.immutable_bytes(local, json.dumps(audit, indent=2).encode())
        p1.archive_verified(local, archive / local.name)
    finally:
        accounting.export_ai_spend(p1.canonical_spend_ledger(), by=maker)


def audio_streams(path):
    out = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'a',
                                   '-show_entries', 'stream=index', '-of', 'json', str(path)])
    return len(json.loads(out).get('streams') or [])


def delivery_ok(video):
    technical = p1.technical_report(video)
    probe = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0',
        '-show_entries', 'stream=width,height,avg_frame_rate,r_frame_rate:format=duration', '-of', 'json', str(video)]))
    stream = probe['streams'][0]
    require(technical['ok'] and stream['width'] == 1280 and stream['height'] == 720 and
            stream['avg_frame_rate'] == '24/1' and stream['r_frame_rate'] == '24/1' and
            abs(float(probe['format']['duration']) - 8) < .05, 'technical delivery mismatch')
    require(audio_streams(video) == 0, 'delivered take still carries audio')
    return technical


def prepare_archive(archive):
    p1.verify_nas_archive_mounted(archive.parent)
    archive.mkdir(exist_ok=True)
    p1.verify_nas_archive_mounted(archive)


def gates(runner_approval, style_approval):
    board_pass()
    runner_pass(runner_approval)
    style_uat_pass(style_approval)


def run(board, n, runner_approval, style_approval, *, maker=None, live=False):
    row_spec(n)
    require(live is True, 'not armed: pass --live')
    require(os.environ.get('HOS013_J4861_R8_SUBMIT') == '1', 'submit not armed')
    worker(maker)
    gates(runner_approval, style_approval)
    cutoff()
    repo = p1.repo_root_from(HERE)
    still, archive, video, raw_video = paths(board, n)
    prepare_archive(archive)
    p1.require_active_spend_destination(p1.canonical_spend_ledger())
    with p1.SharedFlowAccounting() as accounting:
        ledger_clear(accounting.snapshot(), n)
        require(not (STATE / f'{tag(n)}.intent.json').exists(), 'duplicate/uncertain submit')
        require(not video.exists() and not raw_video.exists() and not video.with_suffix('.armed.png').exists(),
                f'row {n} destination already exists; recover only')
        require(not (archive / f'{tag(n)}.receipt.json').exists(), f'row {n} archive receipt exists')
        start_frame(board, n, still)
        sys.path.insert(0, str(repo / '04_Audio/tools'))
        import orbit_flow_veo_ui as flow
        from playwright.sync_api import sync_playwright
        adapter_error = None
        records = []
        try:
            with exact_adapter_scope(flow, board, n, raw_video):
                with sync_playwright() as pw:
                    browser = pw.chromium.connect_over_cdp(os.environ.get('ORBIT_FLOW_CDP', 'http://127.0.0.1:9222'))
                    page = p1.open_flow_page(browser, flow.FLOW_HOME,
                        lambda current, url: current.goto(url, wait_until='domcontentloaded', timeout=120000))

                    def guard(current):
                        require(not records, 'adapter attempted a second Create')
                        records.append(create(current, accounting, board, n, STATE, frame=still, maker=maker))
                    archive.mkdir(parents=True, exist_ok=True)
                    flow.generate_clip(page, board_row(board, n)['prompt_retake'], raw_video,
                        model=VIDEO_MODEL, start_frame=still, attempts=1, allow_omni=True,
                        duration_s=8, resolution='720p', aspect='16:9', reuse_project=False, create_guard=guard)
                    require(len(records) == 1, 'no verified Create record')
                    after = p1.read_live_balance(page)
                    before = records[0]['ui']['balances'][0]
                    require(after == before - VIDEO_CREDITS, 'unexpected post-Create balance')
                    accounting.reconcile_posted(video_intent(n), evidence={'before': before, 'after': after})
        except Exception as exc:
            adapter_error = dict(type=type(exc).__name__, message=str(exc))
            raise
        finally:
            confirmed_charge_audit(accounting, n, STATE, archive, maker=maker, error=adapter_error)
        subprocess.run(['ffmpeg', '-v', 'error', '-n', '-i', str(raw_video), '-map', '0:v:0',
                        '-c:v', 'copy', '-an', str(video)], check=True)
        technical = delivery_ok(video)
        receipt = dict(job=JOB, row=n, row_id=ROWS[n]['row_id'], take=ROWS[n]['take'], mode='video', maker=maker,
                       board_sha256=BOARD_SHA, prompt_sha256=ROWS[n]['prompt_sha'],
                       start_sha256=ROWS[n]['still_sha'], sha256=p1.sha256_file(video),
                       raw_sha256=p1.sha256_file(raw_video), technical=technical, keep=False,
                       full_clip_review_s=8, record=records[0])
        p1.immutable_bytes(STATE / f'{tag(n)}.receipt.json', json.dumps(receipt, indent=2).encode())
        p1.archive_verified(STATE / f'{tag(n)}.receipt.json', archive / f'{tag(n)}.receipt.json')
        return receipt


def abandon(board, n, decision, *, state=None):
    """Release row n's unspent reserve after a written Chief decision. Never touches a paid attempt."""
    state = state if state is not None else STATE
    data = json_file(decision)
    require(data.get('status') == 'ABANDON' and data.get('kind') == 'reservation' and
            data.get('row') == n and data.get('row_id') == ROWS[n]['row_id'] and
            data.get('take') == ROWS[n]['take'] and data.get('board_sha256') == BOARD_SHA and
            bool(data.get('ref')) and data.get('by') in CHIEFS, 'written Chief ABANDON decision required')
    with p1.SharedFlowAccounting() as accounting:
        shared = accounting.snapshot()
        require((shared['reservations'].get(reservation(n)) or {}).get('active'), 'no active reservation')
        require(video_intent(n) not in shared['charges'] and not (state / f'{tag(n)}.intent.json').exists(),
                'video attempted: recover only')
        record = dict(decision=data, decision_sha256=p1.sha256_file(decision), at=p1.now_iso(), resubmit_allowed=False)
        if not (state / f'{tag(n)}.abandoned.json').exists():
            p1.immutable_bytes(state / f'{tag(n)}.abandoned.json', json.dumps(record, sort_keys=True).encode())
        accounting.release(reservation(n))
    return record


def recover(board, rows=None, *, state=None):
    state = state if state is not None else STATE
    rows = rows or sorted(ROWS)
    shared = p1.SharedFlowAccounting.peek_readonly()
    result = dict(keep=False, resubmit_allowed=False,
                  instruction='Inspect the Flow project and shared charge under the writer lock; Chief '
                              'reconciliation only. Never clear an intent or retry Create.', rows={})
    for n in rows:
        still, archive, video, raw = paths(board, n)
        records = {}
        for path in list(state.glob(f'{tag(n)}.*.json')) + (list(archive.glob(f'{tag(n)}.*.json')) if archive.is_dir() else []):
            try:
                data = path.read_bytes()
                records[str(path)] = json.loads(data)
            except OSError as exc:
                records[str(path)] = {'unreadable': True, 'error': str(exc)}
            except (ValueError, UnicodeError) as exc:
                records[str(path)] = dict(corrupt_or_torn=True, bytes=len(data), sha256=p1.sha256_bytes(data), error=str(exc))
        outputs = {str(p): dict(sha256=p1.sha256_file(p), bytes=p.stat().st_size)
                   for p in (video, raw, video.with_suffix('.armed.png')) if p.is_file()}
        held = (shared['reservations'] or {}).get(reservation(n))
        result['rows'][str(n)] = dict(records=records, outputs=outputs, reservation=held,
                                      charge=(shared['charges'] or {}).get(video_intent(n)))
    result['shared'] = shared
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    action = parser.add_mutually_exclusive_group()
    action.add_argument('--dry-run', action='store_true', help='default: report the plan, touch nothing')
    action.add_argument('--live', action='store_true', help='arm ONE Create for --row (needs all gates)')
    action.add_argument('--recover', action='store_true')
    action.add_argument('--abandon', type=Path, metavar='DECISION_JSON')
    parser.add_argument('--mode', default='video', help='video only; any other value refuses')
    parser.add_argument('--row', type=int, choices=sorted(ROWS))
    parser.add_argument('--runner-pass', type=Path)
    parser.add_argument('--style-uat', type=Path)
    parser.add_argument('--maker', choices=WORKERS)
    args = parser.parse_args(argv)
    video_only(args.mode)
    board = load_board()
    rows = [args.row] if args.row is not None else None
    if args.live:
        require(args.row is not None, '--live needs exactly one --row')
        result = run(board, args.row, args.runner_pass, args.style_uat, maker=args.maker, live=True)
    elif args.recover:
        result = recover(board, rows)
    elif args.abandon is not None:
        require(args.row is not None, '--abandon needs --row')
        result = abandon(board, args.row, args.abandon)
    else:
        result = dry_run(board, rows)
    print(json.dumps(result, indent=2))
    return result


if __name__ == '__main__':
    try:
        main()
    except (GuardError, OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f'STOP {exc}', file=sys.stderr)
        raise SystemExit(2)
