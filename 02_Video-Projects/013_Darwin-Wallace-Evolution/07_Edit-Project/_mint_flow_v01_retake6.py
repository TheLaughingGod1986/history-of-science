#!/usr/bin/env python3
"""J5158: row 63 take 7 only. No implicit arming, prompt wrappers or retries.

Copy of _mint_flow_v01_retake5.py (J5151, which stays byte-identical, as do
_mint_flow_v01_retake3.py, _mint_flow_v01_retake4.py and the three earlier tests) moved
to RETAKE_BOARD_v06_row63.json after the Chief board PASS J5157. Take 7 attaches NO image
style reference (board v06 style_ref, kept from J5143/J5150 and confirmed in J5157):
Stage 1 refuses if any reference image is passed in or shows in the Flow composer. Every
take-4 artefact (still 7fc5f54e..., receipt f2e9d338..., board aa6bfc99..., reservation
HOS013_ROW63_T4, J5141), every take-5 artefact (still 91959820..., receipt e2fedc0c...,
board 715fc3b3..., reservation HOS013_ROW63_T5, J5147/J5148) and every take-6 artefact
(still 06a3fe80..., receipt 32f77178..., board d1bd2a42..., reservation HOS013_ROW63_T6,
J5154/J5155) from the board's refused_artefacts is refused.
See jobs/reviews/J4515/README.md for the approval and recovery protocol it inherits.

J5133 (Chief Option B1, J4517_POST_CUTOFF_CHIEF_RULING.md, 8 Dec 2026): after the
2026-12-05T00:00:00Z Flow cutoff the video take is one Flow `Omni 1.2 Flash`
720p 8 s x1 16:9 Frames take (start frame only, empty End), allow_omni_1_2=True,
audio stripped, hard cap 24 Flow credits. Retired Quality/Fast/Omni 1.1 Flash
and any automatic fallback to `Veo 3.1 - Lite` are refused. The still stays one
0-credit Nano Banana 2.1 still with a separate non-maker still PASS first.
"""
from __future__ import annotations
import argparse
import base64
import io
from contextlib import contextmanager
import importlib.util
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('hos013_t7_base', HERE / '_mint_flow_v01_pass1.py')
p1 = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = p1
spec.loader.exec_module(p1)
GuardError = p1.GuardError
BOARD = 'RETAKE_BOARD_v06_row63.json'
BOARD_SHA = '59f81132b96251b1f46914e280306cae7cdb475d5a881232f162d36234237fc7'
PINS = {'still': '956f96e1237b50940b1ef82373f82ff7e3d4a7dae43f3481eb30eff0cd855386',
        'video': 'aa852c74ec7ca88cd1b90fea11862bf98dc8ee87df8d9bbbbbff551143670bcf'}
TAKE = 7
ROW = 'P6:06a_origin_fifth_edition'
RESERVATION = 'HOS013_ROW63_T7'
ABANDONED = 'reservation_t7.abandoned.json'
# Take 4 failed (J5139; reservation abandoned J5141), take 5 failed (J5147; reservation
# abandoned J5148) and take 6 failed (J5154; reservation abandoned J5155). None of them may
# stand in for take 7 (board v06 refused_artefacts).
REFUSED = {
    4: dict(still='7fc5f54e453523f17c6e7fde01312c001bb1f05781f30cfdb88478c852bce1c8',
            receipt='f2e9d3385be11890e5f32282e77a038ca2869d10a271d6fa2f8b8158ad841bc3',
            board='aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7',
            reservation='HOS013_ROW63_T4'),
    5: dict(still='919598203ac9e44e031b915b26ed51d3fb4b2431075efe0faf88864d2c0837d0',
            receipt='e2fedc0cd0fb8538c9d729c6afbe1d37b1e33b1703bbb7509a18a6cd281cd317',
            board='715fc3b33e2719a9f1e11f0aeabc7810a0381416a76c2f4b1688979087ebefc0',
            reservation='HOS013_ROW63_T5'),
    6: dict(still='06a3fe80246fee3a8f86f9920bc1169f1d8a5d12f0ceb0d39b1185e30513b334',
            receipt='32f7717846259c309e041ee72f7cab242e5278c98b34739c37846d2ce240bc45',
            board='d1bd2a423d44aa71a6df351653b91fb00047f55b342dbbc0158c4f804e56fd72',
            reservation='HOS013_ROW63_T6'),
}
REFUSED_SHA = {v[k] for v in REFUSED.values() for k in ('still', 'receipt', 'board')}
REFUSED_RESERVATIONS = tuple(v['reservation'] for v in REFUSED.values())
# Review jobs of the failed takes: their files can never be the take-7 still PASS.
REFUSED_REVIEW_JOBS = ('J5139', 'J5141', 'J5147', 'J5148', 'J5154', 'J5155')
# Option B1 is only valid from the Flow lineup change; before it, refuse (no Quality route remains).
CUTOFF = datetime(2026, 12, 5, tzinfo=timezone.utc)
VIDEO_MODEL = 'Omni 1.2 Flash'
VIDEO_CREDITS = 24  # Chief hard cap: 24 Flow credits TOTAL for take 7 (3 cr/s x 8 s at 720p)
FLOOR = 3000
RETIRED_MODELS = ('Veo 3.1 - Quality', 'Veo 3.1 - Fast', 'Omni 1.1 Flash')
NO_FALLBACK_MODELS = ('Veo 3.1 - Lite', 'Veo 3.1 - Lite [Lower Priority]')
STATE = Path.home() / '_desk/state/flow/hos013-row63-t7'
WORKERS = ('codex', 'gemini', 'claudecode', 'cursor', 'macbook', 'macbook-2')
p1.REQUIRED_STILL_MODEL = 'Nano Banana 2.1'


def require(ok, reason):
    if not ok:
        raise GuardError(reason)


def cutoff(now=None):
    """Post-cutoff guard: Option B1 exists only at or after 2026-12-05T00:00:00Z."""
    now = now or datetime.now(timezone.utc)
    require(now.tzinfo is not None and now.utcoffset() is not None, 'cutoff requires timezone-aware datetime')
    require(now >= CUTOFF, 'Option B1 is post-cutoff only (before 2026-12-05T00:00:00Z)')


def video_model(label):
    """Only the Chief's Option B1 model. Retired models and Lite fallback refuse."""
    require(isinstance(label, str), 'unknown video model')
    clean = label.strip()
    require(clean not in RETIRED_MODELS, f'retired Flow model refused: {clean}')
    require(clean not in NO_FALLBACK_MODELS, f'no automatic fallback to {clean}')
    require(clean == VIDEO_MODEL, f'video model must be exactly {VIDEO_MODEL}')
    return clean


def load_board(path=HERE / BOARD):
    require(p1.sha256_file(path) == BOARD_SHA, 'board hash mismatch')
    board = json.loads(path.read_text())
    validate_scope(board)
    return board


def validate_scope(board):
    require(board.get('film') == 'HOS:013' and board.get('take') == TAKE and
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


def worker(maker):
    require(maker in WORKERS, 'explicit valid worker identity required')
    return maker


def family(agent):
    if agent in ('claude', 'claudecode'):
        return 'claude'
    if agent in ('codex', 'macbook', 'macbook-2'):
        return 'codex'
    return agent


def refuse_prior_takes(*records):
    """Any take-4, take-5 or take-6 still, receipt, board or reservation anywhere in a record refuses."""
    banned = set(REFUSED_SHA) | set(REFUSED_RESERVATIONS) | {r + '_VIDEO' for r in REFUSED_RESERVATIONS}
    def walk(value):
        if isinstance(value, dict):
            for k, v in value.items():
                walk(k)
                walk(v)
        elif isinstance(value, (list, tuple)):
            for v in value:
                walk(v)
        elif isinstance(value, str):
            require(value not in banned, f'take-4/take-5/take-6 still/receipt/board/reservation refused: {value[:12]}')
    for record in records:
        walk(record)


def still_pass_path(approval):
    """The take-7 still PASS lives at jobs/reviews/<take-7 review job>/STILL_PASS.json."""
    require(approval is not None, 'missing approval')
    path = Path(approval)
    require(path.name == 'STILL_PASS.json' and path.parent.parent.name == 'reviews' and
            path.parent.parent.parent.name == 'jobs' and re.fullmatch(r'J\d+', path.parent.name or '') and
            path.parent.name not in REFUSED_REVIEW_JOBS,
            'still PASS must be jobs/reviews/<take-7 review job>/STILL_PASS.json')
    return path


def still_pass(board, frame, approval, *, state=None):
    data = json_file(still_pass_path(approval))
    refuse_prior_takes(data)
    require(frame.is_file() and frame.resolve() == Path(board['row']['still']['file']).resolve(),
            'missing take-7 start frame')
    digest = p1.sha256_file(frame)
    for t, art in REFUSED.items():
        require(digest != art['still'], f'take-{t} still refused')
    receipt_path = (state if state is not None else STATE) / 'still_t7.receipt.json'
    if receipt_path.is_file():
        receipt_sha = p1.sha256_file(receipt_path)
        for t, art in REFUSED.items():
            require(receipt_sha != art['receipt'], f'take-{t} receipt refused')
    receipt = json_file(receipt_path)
    refuse_prior_takes(receipt)
    worker(receipt.get('maker'))
    require(receipt.get('sha256') == digest and receipt.get('row_id') == ROW and
            receipt.get('take') == TAKE and receipt.get('mode') == 'still' and
            receipt.get('record', {}).get('board_sha256') == BOARD_SHA and
            receipt.get('record', {}).get('maker') == receipt.get('maker'),
            'still receipt identity/hash mismatch')
    require(data.get('status') == 'PASS' and data.get('kind') == 'still' and
            data.get('row_id') == ROW and data.get('take') == TAKE and
            data.get('board_sha256') == BOARD_SHA and data.get('still_sha256') == digest and
            data.get('sha256', digest) == digest and
            data.get('reviewer') in ('claude', 'claudecode', 'gemini', 'grok', 'ben') and
            data.get('maker') == receipt['maker'] and family(data['reviewer']) != family(data['maker']) and
            bool(data.get('ref')) and
            data.get('acceptance') == {str(i): 'PASS' for i in range(1, 9)},
            'still PASS absent, mismatched, incomplete or maker-issued')
    return digest


def runner_pass(path):
    data = json_file(path)
    require(data.get('status') == 'PASS' and data.get('kind') == 'runner' and
            # Codex and Claude families wrote this runner (J4515, J4518, J5144, J5151, J5158).
            data.get('reviewer') in ('gemini', 'grok') and
            data.get('board_sha256') == BOARD_SHA and bool(data.get('ref')),
            'independent Chief runner PASS required')
    repo = p1.repo_root_from(HERE)
    commit = data.get('commit', '')
    require(len(commit) == 40 and all(c in '0123456789abcdef' for c in commit), 'invalid reviewed commit')
    try:
        subprocess.run(['git', 'merge-base', '--is-ancestor', commit, 'origin/main'], cwd=repo, check=True)
    except subprocess.CalledProcessError as exc:
        raise GuardError('reviewed commit is not available on origin/main') from exc
    # Pin all dependencies as well as this runner: no unreviewed helper drift.
    for rel in [HERE.relative_to(repo) / n for n in
                ('_mint_flow_v01_retake6.py', '_mint_flow_v01_pass1.py')] + [
                Path('04_Audio/tools/orbit_flow_veo_ui.py'),
                Path('04_Audio/tools/orbit_gemini_veo.py'),
                Path('02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/_mint_covers_live_v02_stills_cdp.py'),
                Path('02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py')]:
        try:
            approved = subprocess.check_output(['git', 'show', f'{commit}:{rel}'], cwd=repo)
        except subprocess.CalledProcessError as exc:
            raise GuardError(f'reviewed dependency unavailable: {rel}') from exc
        require(approved == (repo / rel).read_bytes(), f'unreviewed runner dependency: {rel}')


# This deliberately reads untrimmed editor bytes. A missing or ambiguous Slate editor refuses.
PROMPT_JS = """() => {const e=[...document.querySelectorAll('[data-slate-editor="true"],[contenteditable="true"][role="textbox"]')]
.filter(e=>e.getBoundingClientRect().width>80); return e.length===1?e[0].innerText:null;}"""
# Read only explicit selected controls and labelled composer slots, never gallery thumbnails.
# Unknown DOM refuses: do not weaken this probe based on a successful attach return value.
# J5135: live Flow renders the empty frame slots as <button class="empty-chip"> Start </button>
# with no aria-label, so a slot is matched by its accessible label (aria-label, else its text).
# Slots must be visible, enabled and in the composer (not a gallery tile, overlay or dialog).
# The selected Frames radio sits in the open Settings overlay, so `selected` is not scoped.
FRAMES_JS = r"""() => {
 const vis=e=>{const r=e.getBoundingClientRect();const cs=getComputedStyle(e);
   return r.width>0&&r.height>0&&cs.visibility!=='hidden'&&cs.display!=='none';};
 const on=e=>!e.disabled&&e.getAttribute('aria-disabled')!=='true';
 const gone=e=>!!e.closest('flow-image-tile,flow-tile-container,flow-grid-tile-container,.cdk-overlay-pane,[role="dialog"]');
 const label=e=>(e.getAttribute('aria-label')||e.innerText||'').trim().replace(/\s+/g,' ');
 const selected=[...document.querySelectorAll('[aria-selected="true"],[aria-pressed="true"],[aria-checked="true"]')]
   .filter(vis).filter(on).map(e=>(e.innerText||'').trim().replace(/\s+/g,' '));
 const slot=name=>[...document.querySelectorAll('button,[role="button"]')].filter(vis).filter(on)
   .filter(e=>!gone(e)).filter(e=>label(e)===name);
 const start=slot('Start'),end=slot('End');
 return {frames:selected.some(t=>/^(crop_free\s+)?Frames$/.test(t)),
 resolution:[...document.querySelectorAll('button[aria-label="Settings trigger"]')].filter(vis).filter(on).flatMap(e=>(e.innerText||'').match(/\b\d+p\b/g)||[]),
 start:start.length===1 && start[0].querySelectorAll('img').length===1,
 end_empty:end.length===1 && end[0].querySelectorAll('img').length===0};}"""


# Image(s) actually wired into the composer. Not the gallery and not an open picker.
ATTACHED_JS = r"""(mode) => {
 const vis=e=>{const r=e.getBoundingClientRect();const cs=getComputedStyle(e);
   return r.width>0&&r.height>0&&cs.visibility!=='hidden'&&cs.display!=='none';};
 const on=e=>!e.disabled&&e.getAttribute('aria-disabled')!=='true';
 const gone=e=>!!e.closest('flow-image-tile,flow-tile-container,flow-grid-tile-container,.cdk-overlay-pane,[role="dialog"]');
 const label=e=>(e.getAttribute('aria-label')||e.innerText||'').trim().replace(/\s+/g,' ');
 let imgs=[];
 if(mode==='video'){
  const slots=[...document.querySelectorAll('button,[role="button"]')].filter(vis).filter(on)
    .filter(e=>!gone(e)).filter(e=>label(e)==='Start');
  if(slots.length!==1) return null;
  imgs=[...slots[0].querySelectorAll('img')];
 } else {
  imgs=[...document.querySelectorAll('img')].filter(i=>{const r=i.getBoundingClientRect();
   if(gone(i)||r.width<24||r.height<24||r.width>160||r.height>160) return false;
   return /ingredient image/i.test(i.alt||'')||r.y>(window.innerHeight||900)*0.65;});
 }
 return imgs.map(i=>i.currentSrc||i.src||'');
}"""
BLOB_JS = r"""async (src) => {const b=await (await fetch(src)).blob();
 return await new Promise((ok,no)=>{const f=new FileReader();f.onload=()=>ok(f.result);
 f.onerror=()=>no(f.error);f.readAsDataURL(b);});}"""
# 96x54 RGB mean absolute difference. Flow recompresses, so bytes differ; pixels do not.
IDENTITY_MAX = 6.0
IDENTITY_MARGIN = 2.0  # every look-alike must be at least this many times further away


# J5133: Omni 1.2 Flash shows length as a 0-12 slider (3-15 s) labelled 'Length N sec'
# and 720p as a radio (jobs/reviews/J5133/MINI_DOM_CONTROLS.json). Slider value and
# label must agree; anything else reads as ambiguous and refuses.
# J5134 defect 3: CSS-hidden controls are not visible and a disabled slider is not a setting.
OMNI_LENGTH_JS = r"""const omniLength=()=>{const vis2=e=>{const r=e.getBoundingClientRect();
    const cs=(typeof getComputedStyle==='function')?getComputedStyle(e):{};
    return r.width>0&&r.height>0&&cs.visibility!=='hidden'&&cs.display!=='none';};
  const on2=e=>!e.disabled&&(typeof e.getAttribute!=='function'||e.getAttribute('aria-disabled')!=='true');
  const sliders=[...document.querySelectorAll('input[type="range"][aria-label="Length"]')].filter(vis2);
  if(!sliders.length) return [];
  if(sliders.some(e=>!on2(e))) return ['disabled-length'];
  const labels=[...new Set([...document.querySelectorAll('div,span')].filter(vis2)
    .map(e=>(e.innerText||'').trim().replace(/\s+/g,' ')).map(t=>(t.match(/^Length (\d+) sec$/)||[])[1]).filter(Boolean))];
  const s=sliders[0];
  if(sliders.length!==1||s.min!=='0'||s.max!=='12'||labels.length!==1||Number(s.value)+3!==Number(labels[0])) return ['ambiguous-length'];
  return [labels[0]+'s'];};"""
SETTINGS_JS = r"""() => {
 const vis=e=>{const r=e.getBoundingClientRect();const cs=getComputedStyle(e);
   return r.width>0&&r.height>0&&cs.visibility!=='hidden'&&cs.display!=='none';};
 const on=e=>!e.disabled&&e.getAttribute('aria-disabled')!=='true';
 """ + OMNI_LENGTH_JS + r"""
 const radios=[...document.querySelectorAll('[role="radio"][aria-checked="true"]')]
   .filter(vis).map(e=>(on(e)?'':'DISABLED:')+(e.innerText||'').trim().replace(/\s+/g,' '));
 const models=[...document.querySelectorAll('button[aria-label="Select model family"]')]
   .filter(vis).map(e=>(on(e)?'':'DISABLED:')+(e.innerText||'').trim().replace(/\s+/g,' ').replace(/ arrow_drop_down$/,''));
 const pills=[...document.querySelectorAll('button[aria-label="Settings trigger"]')].filter(vis);
 return {radios:radios.sort(),models,durations:omniLength(),
   resolution:pills.flatMap(e=>(e.innerText||'').match(/\b\d+p\b/g)||[])};
}"""


def video_settings(value):
    if isinstance(value, dict):
        for label in value.get('models') or []:
            video_model(label)
    require(value == dict(radios=sorted(['videocam Video', 'crop_free Frames',
            'crop_16_9 16:9', '720p', 'x1']), models=[VIDEO_MODEL], durations=['8s'],
            resolution=['720p']),
            'unknown/mismatched live Omni 1.2 Flash video controls')


# The shared pass-1 probe only knows Veo labels; an unknown model there reads as
# no model at all. Extend only this runner's copy with Omni 1.2 Flash and an
# explicit resolution read (same pattern as HOS 011 hybrid_runner_v01.py).
_KNOWN = "new Set(['Veo 3.1 - Quality', 'Veo 3.1 - Fast', 'Veo 3.1 - Lite']);"
_ACCOUNTS = 'accounts, prices, balances,'
_DURATIONS = "durations: unique(selected.filter(t => /^\\d+s$/.test(t))),"
_SELECTED = "'[aria-selected=\"true\"],[aria-checked=\"true\"],[aria-pressed=\"true\"],select option:checked')]\n    .filter(visible).map(text);"
require(p1.CREATE_EVIDENCE_JS.count(_KNOWN) == 1 and p1.CREATE_EVIDENCE_JS.count(_ACCOUNTS) == 1 and
        p1.CREATE_EVIDENCE_JS.count(_DURATIONS) == 1 and p1.CREATE_EVIDENCE_JS.count(_SELECTED) == 1,
        'pass-1 evidence probe changed; re-review the Option B1 probe')
VIDEO_EVIDENCE_JS = p1.CREATE_EVIDENCE_JS.replace(
    # J5134 defect 3 (as J4806 STILL_EVIDENCE_JS): a disabled checked control is not selected.
    _SELECTED, _SELECTED.replace('.filter(visible).map(text);',
    ".filter(visible).filter(e => !e.disabled && e.getAttribute('aria-disabled') !== 'true').map(text);")).replace(
    _DURATIONS, "durations: unique([...selected.filter(t => /^\\d+s$/.test(t)), ...(() => {" +
    OMNI_LENGTH_JS + " return omniLength();})()]),").replace(
    _KNOWN, "new Set(['Veo 3.1 - Quality', 'Veo 3.1 - Fast', 'Veo 3.1 - Lite', 'Omni 1.2 Flash']);").replace(
    _ACCOUNTS, """resolution: unique([...document.querySelectorAll('button[aria-label="Settings trigger"]')].filter(visible)
      .flatMap(e => (e.innerText || '').match(/\\b\\d+p\\b/g) || [])),
    accounts, prices, balances,""")
VIDEO_EVIDENCE_KEYS = {'host', 'models', 'outputs', 'aspects', 'durations', 'resolution',
                       'accounts', 'prices', 'balances', 'ultra', 'create_count'}


def video_evidence(page, *, balance=None, open_overlay=False):
    """Live Omni 1.2 Flash model, 720p, 8s, x1, 16:9 and exactly 24-credit price.

    J5134 defect 1: live Flow shows ULTRA only inside Account details, and that
    overlay mounts a full-viewport backdrop over Create. So the live path is two
    fresh steps, as J4806 does for stills: Account only (ULTRA, account, balance)
    -> close and prove no backdrop -> Settings only (no backdrop), same account,
    entitlement at most 30 s old. open_overlay=False is the legacy single
    snapshot and then requires ULTRA in it.
    """
    entitlement = None
    if open_overlay:
        entitlement = p1._read_still_entitlement(page)
        require(p1._open_settings_trigger_if_needed(page), 'missing video settings popover')
        require(p1._overlay_state(page) == {'backdrops': 0, 'settings': 1},
                'video settings popover missing, duplicated or obstructed by a backdrop')
    raw = page.evaluate(VIDEO_EVIDENCE_JS, None)
    require(isinstance(raw, dict) and set(raw) == VIDEO_EVIDENCE_KEYS, 'unknown live Flow evidence schema')
    for label in raw.get('models') or []:
        video_model(label)
    digest = p1.verify_account_list(raw.get('accounts'))
    required = dict(host=p1.FLOW_HOST, models=[VIDEO_MODEL], outputs=['x1'], aspects=['16:9'],
                    durations=['8s'], resolution=['720p'],
                    prices=[f'Generating will use {VIDEO_CREDITS} credits'])
    if entitlement is None:
        required['ultra'] = True
    else:
        require(type(raw.get('ultra')) is bool, 'live Flow video entitlement field is ambiguous')
    require(all(raw.get(k) == v for k, v in required.items()),
            f'live Flow controls/entitlement/price do not match {VIDEO_MODEL} 720p ({VIDEO_CREDITS} credits)')
    require(raw.get('create_count') == 1, 'live Flow Create button is missing, disabled or ambiguous')
    if entitlement is not None:
        require(isinstance(entitlement, dict) and entitlement.get('ultra') is True and
                entitlement.get('account_sha256') == digest and type(entitlement.get('balance')) is int,
                'fresh account/ULTRA read does not match the video settings read')
        age = time.monotonic() - entitlement.get('monotonic', float('-inf'))
        require(0 <= age <= p1.STILL_ENTITLEMENT_MAX_AGE_S, 'account/ULTRA read is stale for this video settings read')
        require(balance is None or balance == entitlement['balance'], 'live Flow balance is missing or ambiguous')
        balance = entitlement['balance']
    balances = p1._resolve_evidence_balances(raw, balance)
    ui = p1._scrub_evidence_accounts(raw, balances, digest)
    if entitlement is not None:
        ui.update(ultra=True, entitlement_read_at=entitlement['read_at'],
                  settings_read_at=p1.now_iso(), settings_snapshot_ultra=raw['ultra'])
    return raw, ui


def configure_exact_video(flow, page, **kwargs):
    """Use the observed prompt popover; never the Agent drawer fast path.

    DOM evidence: jobs/reviews/J4518/MINI_DOM_EVIDENCE.md (Quality) and
    jobs/reviews/J5133/ (Omni 1.2 Flash). Resolution is read from the settings
    pill, not a selectable radio.
    """
    video_model(kwargs.get('model'))
    require(kwargs.get('aspect', '16:9') == '16:9' and kwargs.get('duration_s', 8) == 8 and
            kwargs.get('resolution', '720p') == '720p' and kwargs.get('frames_mode') is True and
            not kwargs.get('ingredients_mode', False) and not kwargs.get('lower_priority', False) and
            kwargs.get('allow_omni') is True, 'unexpected video adapter settings')
    flow.dismiss_banners(page)
    flow._ensure_create_prompt_mode(page)
    try:
        flow._open_prompt_settings_pill(page)
        flow._select_video_tab(page)
        selected = flow._select_veo_from_dropdown(page, VIDEO_MODEL, allow_omni_1_2=True)
        require(video_model(selected) == VIDEO_MODEL, 'wrong selected model')
        # Exact role/name selectors observed on the Mini; click only settings radios.
        # Omni has no 8s radio: length is a slider that must already read 8 sec
        # (checked by video_settings); this runner never drags it.
        for name in ('Frames', '16:9', '720p', 'x1'):
            radio = page.get_by_role('radio', name=re.compile(r'(?:^|\s)' + re.escape(name) + r'$'))
            require(radio.count() == 1, f'missing/ambiguous {name} settings radio')
            radio.click()
            page.wait_for_timeout(350)
        video_settings(page.evaluate(SETTINGS_JS))
    finally:
        page.keyboard.press('Escape')


def frame_settings(value):
    require(value == dict(frames=True, resolution=['720p'], start=True, end_empty=True),
            'unknown/mismatched Frames, one start image, empty End or 720p settings')


def no_style_refs(refs):
    """Board v06 / J5157 (kept from v05 / J5150 and v04 / J5143): Stage 1 sends NO image style reference. Anything else refuses."""
    require(isinstance(refs, (list, tuple)) and len(refs) == 0,
            'take 7 attaches no image style reference; refusing attached ref')
    return []


def no_ref_attached(page, *, chips=None):
    """Prove the Flow still composer holds zero reference images (DOM probe and chip count)."""
    found = page.evaluate(ATTACHED_JS, 'still')
    require(isinstance(found, list), 'composer reference probe unreadable')
    require(len(found) == 0, 'a style/reference image is attached in the Flow composer; take 7 refuses')
    if chips is not None:
        require(type(chips) is int and chips == 0, 'Flow composer shows reference chip(s); take 7 refuses')
    return dict(src=None, evidence=dict(style_ref='none', attached=0))


def lookalikes(mode, approved):
    """Every other image Flow could plausibly have attached instead."""
    if mode == 'still':
        return sorted(p for p in approved.parent.glob('*')
                      if p.suffix.lower() in ('.jpg', '.png') and not p.name.startswith('._') and p != approved)
    stem = re.sub(r'_t7$', '', approved.stem)
    return sorted(p for p in approved.parent.glob(stem + '*.png') if p != approved and not p.name.startswith('._')
                  and not p.name.endswith('.armed.png'))


def attached_bytes(page, src):
    try:
        if src.startswith('blob:'):
            src = page.evaluate(BLOB_JS, src)
        if src.startswith('data:image/'):
            return base64.b64decode(src.split(',', 1)[1], validate=True)
        if re.match(r'https://([a-z0-9-]+\.)*(google\.com|googleusercontent\.com|flow-content\.google)/', src):
            response = page.context.request.get(src)
            require(response.ok, 'attached image unreadable')
            return response.body()
    except GuardError:
        raise
    except Exception as exc:
        raise GuardError(f'attached image unreadable: {type(exc).__name__}') from exc
    raise GuardError('attached image has an unknown source')


def image_distance(attached, reference):
    """Compare whole frames; a thumbnail cropped by Flow is compared to the same centre crop."""
    from PIL import Image, ImageChops, ImageStat
    with Image.open(reference) as im:
        ref = im.convert('RGB')
    aw, ah = attached.size
    rw, rh = ref.size
    if abs(aw / ah - rw / rh) > .02:
        w = min(rw, round(rh * aw / ah))
        h = min(rh, round(rw * ah / aw))
        ref = ref.crop(((rw - w) // 2, (rh - h) // 2, (rw - w) // 2 + w, (rh - h) // 2 + h))
    size = (96, 54)
    diff = ImageChops.difference(attached.resize(size, Image.LANCZOS), ref.resize(size, Image.LANCZOS))
    return sum(ImageStat.Stat(diff).mean) / 3


def attached_identity(page, mode, approved, *, src=None):
    """Prove the one image in the composer is the approved file, by its pixels.

    Filename, attach return value and chip count are never evidence. With `src`,
    only confirm that the already verified image is still the one attached.
    """
    from PIL import Image
    found = page.evaluate(ATTACHED_JS, mode)
    require(isinstance(found, list) and len(found) == 1 and isinstance(found[0], str) and found[0],
            'composer must hold exactly one attached image')
    if src is not None:
        require(found[0] == src, 'attached image changed after verification')
        return None
    raw = attached_bytes(page, found[0])
    try:
        with Image.open(io.BytesIO(raw)) as im:
            attached = im.convert('RGB')
    except Exception as exc:
        raise GuardError('attached image is not decodable') from exc
    require(min(attached.size) >= 48 and .9 <= attached.width / attached.height <= 1.9,
            'attached image too small/wrong shape to identify')
    if mode == 'video':
        require(abs(attached.width / attached.height - 16 / 9) < .03, 'start image is not 16:9')
    distance = image_distance(attached, approved)
    require(distance <= IDENTITY_MAX, 'attached image is not the approved file')
    others = lookalikes(mode, approved)
    require(others, 'no look-alikes on disk to rule out')
    for other in others:
        require(image_distance(attached, other) >= max(IDENTITY_MARGIN * distance, 1.0),
                f'attached image not distinguishable from {other.name}')
    return dict(src=found[0], evidence=dict(approved_sha256=p1.sha256_file(approved),
                attached_sha256=p1.sha256_bytes(raw), distance=round(distance, 3),
                size=list(attached.size)))


def intent_once(state, mode, record):
    """O_EXCL + fsync before Create, under shared writer lock; never cleared on failure."""
    state.mkdir(parents=True, exist_ok=True)
    path = state / f'{mode}_t7.intent.json'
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


# J4546: account and settings popovers expose complementary live evidence.
# Both are checked together, then dismissed before the synchronous click-target
# check. No cached entitlement, injected DOM, gallery text or adapter success is proof.
OPEN_ACCOUNT_JS = r"""() => {
 const visible=e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);
   return r.width>0&&r.height>0&&s.visibility!=='hidden'&&s.display!=='none';};
 const buttons=[...document.querySelectorAll('[role="button"][aria-label="Account details"]')].filter(visible);
 if(buttons.length!==1) return false;
 buttons[0].click(); return true;
}"""

STILL_CLOSED_JS = """(expected) => {
 const evidence = (""" + p1.STILL_EVIDENCE_JS + """);
 const vis=e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);
   return r.width>0&&r.height>0&&s.visibility!=='hidden'&&s.display!=='none';};
 const pills=[...document.querySelectorAll('button[aria-label="Settings trigger"]')].filter(vis);
 const text=e=>(e.innerText||'').trim().replace(/\\s+/g,' ');
 const raw=evidence(null);
 if(location.hostname!==expected.host || pills.length!==1 ||
    pills[0].disabled || pills[0].getAttribute('aria-disabled')==='true' ||
    text(pills[0])!=='🍌 Nano Banana 2.1 crop_16_9 x1' ||
    [...document.querySelectorAll('.cdk-overlay-backdrop')].some(vis) ||
    [...document.querySelectorAll('button[aria-label="Select model family"]')].some(vis) ||
    JSON.stringify(raw.accounts)!==JSON.stringify(expected.accounts) || raw.create_count!==1)
   return {ready:false,reason:'closed still composer changed or obstructed'};
 return evidence(raw);
}"""


def still_ready(page, *, balance, expected=None):
    """Fresh positive entitlement/settings read followed by a closed composer check.

    Caller holds the shared writer lock. Repeated checks compare the complete
    evidence including balance; any drift refuses before submission.
    """
    try:
        p1._close_flow_overlays(page)
        require(page.evaluate(OPEN_ACCOUNT_JS) is True, 'missing/ambiguous Account details control')
        page.wait_for_timeout(600)
        require(p1._open_settings_trigger_if_needed(page), 'missing still settings popover')
        raw, ui = p1._read_and_validate_live_still_evidence(page, balance=balance)
        require(expected is None or raw == expected, 'live still evidence drift')
    finally:
        p1._close_flow_overlays(page)
    outcome = page.evaluate(STILL_CLOSED_JS, raw)
    require(isinstance(outcome, dict) and outcome.get('ready') is True,
            'closed still composer changed or Create obstructed')
    return raw, ui, outcome


def create(page, accounting, board, mode, state, *, maker, frame=None, approval=None):
    """One fresh guard, durable local intent and shared paid intent, one mouse click."""
    worker(maker)
    accounting._assert_held()
    prior_reservations_closed(accounting.snapshot())
    require(not (state / ABANDONED).exists(), 'take 7 abandoned by Chief')
    require(not (state / f'{mode}_t7.intent.json').exists(), 'duplicate/uncertain submit')
    cutoff()
    if mode == 'video':
        digest = still_pass(board, frame, approval, state=state)
    else:
        digest = None
    exact_prompt(board, mode, page.evaluate(PROMPT_JS))
    balance = p1.read_live_balance(page)
    if mode == 'video':
        raw, ui = video_evidence(page, balance=balance, open_overlay=True)
        frame_settings(page.evaluate(FRAMES_JS))
        video_settings(page.evaluate(SETTINGS_JS))
        script = VIDEO_EVIDENCE_JS
    else:
        raw, ui, _ = still_ready(page, balance=balance)
        script = p1.STILL_EVIDENCE_JS
    if mode == 'video':
        approved = frame
        identity = attached_identity(page, mode, approved)
    else:
        approved = None
        identity = no_ref_attached(page)
    # Re-read the UI after accounting disk I/O; old evidence is never a licence to click.
    outcome = (still_ready(page, balance=balance, expected=raw)[2] if mode == 'still'
               else page.evaluate(script, raw))
    require(isinstance(outcome, dict) and outcome.get('ready') is True, 'live UI drift before Create')
    exact_prompt(board, mode, page.evaluate(PROMPT_JS))
    if mode == 'video':
        require(still_pass(board, frame, approval, state=state) == digest, 'start frame changed')
        frame_settings(page.evaluate(FRAMES_JS))
        video_settings(page.evaluate(SETTINGS_JS))
    cutoff()
    coords = p1._extract_trusted_click_target(outcome.get('target'))
    require(coords is not None, 'no trusted Create target')
    require(RESERVATION not in REFUSED_RESERVATIONS, 'take-4/take-5/take-6 reservation refused')
    record = dict(mode=mode, take=TAKE, row_id=ROW, maker=maker, board_sha256=BOARD_SHA,
                  prompt_sha256=PINS[mode], start_sha256=digest, attached=identity['evidence'], ui=ui, at=p1.now_iso(), keep=False)
    had_reservation = accounting.snapshot()['reservations'].get(RESERVATION, {}).get('active', False)
    accounting.reserve(RESERVATION, 'HOS:013', VIDEO_CREDITS, live=ui['balances'][0], floor=FLOOR)
    paid_intent = False
    try:
        intent_once(state, mode, record)
        if mode == 'video':
            accounting.intent(RESERVATION + '_VIDEO', RESERVATION, VIDEO_CREDITS, live=ui['balances'][0], floor=FLOOR)
            paid_intent = True
        # Deterministic checks remain strictly outside the mouse-click uncertainty window.
        cutoff()
        exact_prompt(board, mode, page.evaluate(PROMPT_JS))
        final = (still_ready(page, balance=balance, expected=raw)[2] if mode == 'still'
                 else page.evaluate(script, raw))
        require(isinstance(final, dict) and final.get('ready') is True, 'UI drift after intent')
        exact_prompt(board, mode, page.evaluate(PROMPT_JS))
        if mode == 'video':
            frame_settings(page.evaluate(FRAMES_JS))
            video_settings(page.evaluate(SETTINGS_JS))
        if mode == 'video':
            attached_identity(page, mode, approved, src=identity['src'])
        else:
            no_ref_attached(page)
        cutoff()
        final_coords = p1._extract_trusted_click_target(final.get('target'))
        require(final_coords is not None, 'no final Create target')
    except Exception as exc:
        # Proven no mouse.click invocation on this path. Never erase the local intent.
        evidence = dict(no_click_attempted=True, error=type(exc).__name__, at=p1.now_iso())
        if paid_intent:
            accounting.resolve(RESERVATION + '_VIDEO', submitted=False, evidence=evidence)
        if not had_reservation:
            accounting.release(RESERVATION)
        p1.immutable_bytes(state / f'{mode}_t7.not_submitted.json',
                           json.dumps(evidence, sort_keys=True).encode())
        raise
    page.mouse.click(*final_coords)  # Never retry, even if this raises.
    if mode == 'video':
        accounting.resolve(RESERVATION + '_VIDEO', submitted=True, evidence={'ui': ui, 'at': p1.now_iso()})
    p1.immutable_bytes(state / f'{mode}_t7.clicked.json', json.dumps(record, sort_keys=True).encode())
    return record


def paths(board):
    still = Path(board['row']['still']['file'])
    archive = Path(board['row']['video']['archive'])
    return still, archive, archive / board['row']['video']['file']


def dry_run(board):
    shared = p1.SharedFlowAccounting.peek_readonly()
    return dict(job='J5158', board_sha256=BOARD_SHA, prompt_sha256=PINS, row_id=ROW, take=TAKE,
                create_clicks=0, submissions=0, spend_credits=0, keep=False,
                generation_armed=False, required_source_window_s=[0, 5.16],
                cutoff=CUTOFF.isoformat(), route='Option B1', video_model=VIDEO_MODEL,
                video_resolution='720p', video_cap_credits=VIDEO_CREDITS, floor=FLOOR,
                still_model=p1.REQUIRED_STILL_MODEL, still_credits=0, audio='stripped',
                shared_pending=shared['pending'],
                shared_liability=shared['liability'],
                prerequisites=['independent merged-runner Chief PASS', 'fresh live account/settings/price',
                               'separate hash-pinned non-maker still PASS before video'])


@contextmanager
def exact_adapter_scope(flow, board, mode, raw_video):
    """Scope adapter overrides to this one run; keep downloaded bytes untouched.

    The runner makes the separate silent delivery with ffmpeg -n below. The
    shared adapter's in-place audio stripping must not mutate the raw download.
    """
    original_prompt = flow.flow_prompt
    original_strip = flow.veo.strip_audio
    original_attach = flow.attach_image_to_prompt if mode == 'video' else None
    original_configure = flow.configure_veo_settings if mode == 'video' else None
    previous_model = os.environ.get('ORBIT_FLOW_VEO_MODEL')
    def preserve_raw(path):
        require(Path(path).resolve() == raw_video.resolve() and raw_video.is_file(),
                'unexpected raw download audio-strip target')
        return None
    os.environ['ORBIT_FLOW_VEO_MODEL'] = VIDEO_MODEL
    flow.flow_prompt = lambda prompt, **kw: exact_prompt(board, mode, prompt)
    flow.veo.strip_audio = preserve_raw
    if mode == 'video':
        def bridged(page, **kw):
            # J5134 defect 2: attach_image_to_prompt re-selects Frames after upload with
            # model=ORBIT_FLOW_VEO_MODEL and no allow_omni. Only that exact shape is bridged;
            # an explicit allow_omni=False or any other drift still refuses.
            if kw.get('model') == VIDEO_MODEL and 'allow_omni' not in kw:
                kw = dict(kw, allow_omni=True)
            return configure_exact_video(flow, page, **kw)
        flow.configure_veo_settings = bridged
        flow.attach_image_to_prompt = lambda page, ref: original_attach(page, ref, exact_identity=True)
    try:
        yield
    finally:
        flow.flow_prompt = original_prompt
        flow.veo.strip_audio = original_strip
        if mode == 'video':
            flow.configure_veo_settings = original_configure
            flow.attach_image_to_prompt = original_attach
        if previous_model is None:
            os.environ.pop('ORBIT_FLOW_VEO_MODEL', None)
        else:
            os.environ['ORBIT_FLOW_VEO_MODEL'] = previous_model


@contextmanager
def no_ref_scope(tool):
    """The shared still tool refuses an empty ref list. For this one call only, let it
    resolve to zero refs (its exact_ref_count check then demands zero chips) and refuse
    any non-empty list. Restored in finally; the shared file is not changed."""
    original = tool.resolve_style_refs
    def none_only(dest, *, style_refs=None, plan_path=None, media_root=None):
        require(plan_path is None, 'take 7 must not read style refs from a plan')
        return no_style_refs(style_refs)
    tool.resolve_style_refs = none_only
    try:
        yield
    finally:
        tool.resolve_style_refs = original


def confirmed_charge_audit(accounting, state, archive, *, maker, error=None):
    """Export confirmed spend even if download/balance validation raised.

    PENDING is never exported or resolved here. A balance mismatch leaves the
    charge unposted and its liability intact for Chief recovery.
    """
    charge = accounting.snapshot()['charges'].get(RESERVATION + '_VIDEO')
    if not charge or charge['status'] != 'CHARGED':
        return
    audit = dict(kind='confirmed_charge', row_id=ROW, take=TAKE, maker=worker(maker),
                 board_sha256=BOARD_SHA, charge=charge, keep=False,
                 error=error, at=p1.now_iso())
    # Persist audit before the export, so an export failure cannot erase evidence.
    local = state / 'video_t7.charge_audit.json'
    try:
        p1.immutable_bytes(local, json.dumps(audit, indent=2).encode())
        p1.archive_verified(local, archive / local.name)
    finally:
        # A NAS outage must not suppress the local confirmed-spend export.
        accounting.export_ai_spend(p1.canonical_spend_ledger(), by=maker)


def run(mode, board, runner_approval, approval, *, maker=None):
    require(os.environ.get('HOS013_ROW63_T7_SUBMIT') == '1', 'submit not armed')
    worker(maker)
    runner_pass(runner_approval)
    cutoff()
    repo = p1.repo_root_from(HERE)
    still, archive, video = paths(board)
    prepare_archive(archive)
    p1.require_active_spend_destination(p1.canonical_spend_ledger())
    with p1.SharedFlowAccounting() as accounting:
        prior_reservations_closed(accounting.snapshot())
        require(not (STATE / f'{mode}_t7.intent.json').exists(), 'duplicate/uncertain submit')
        dest = still if mode == 'still' else video
        require(not dest.exists() and not dest.with_suffix('.armed.png').exists(),
                'take-7 destination or armed screenshot already exists')
        require(not (archive / f'{mode}_t7.receipt.json').exists(), 'take-7 archive receipt exists')
        raw_video = archive / 'P06_06a_origin_fifth_edition_t7_download.mp4'
        if mode == 'video':
            still_pass(board, still, approval)
            require(not raw_video.exists(), 'take-7 download already exists; recover only')
        sys.path.insert(0, str(repo / '04_Audio/tools'))
        sys.path.insert(0, str(repo / '02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project'))
        import orbit_flow_veo_ui as flow
        import _flow_still_v01 as tool
        from playwright.sync_api import sync_playwright
        # The shared Flow adapter also wraps I2V prompts. Replace only this process's
        # wrapper with an exact-byte validator, and restore it in finally.
        adapter_error = None
        try:
            with exact_adapter_scope(flow, board, mode, raw_video):
                with sync_playwright() as pw:
                    browser = pw.chromium.connect_over_cdp(os.environ.get('ORBIT_FLOW_CDP', 'http://127.0.0.1:9222'))
                    page = p1.open_flow_page(browser, flow.FLOW_HOME,
                        lambda current, url: current.goto(url, wait_until='domcontentloaded', timeout=120000))
                    records = []
                    def guard(current):
                        require(not records, 'adapter attempted a second Create')
                        record = create(current, accounting, board, mode, STATE, frame=still, approval=approval, maker=maker)
                        records.append(record)
                    if mode == 'still':
                        refs = no_style_refs([])
                        with no_ref_scope(tool):
                            tool.make_still(page, board['row']['still']['prompt'], still, create_guard=guard,
                                            style_refs=refs, media_root=p1.DEFAULT_NAS_MEDIA, replace_prompt=True,
                                            exact_ref_count=True, diagnostic_path=STATE / 'diagnostics' /
                                            f'still_t7.{time.time_ns()}.armed.png')
                    else:
                        archive.mkdir(parents=True, exist_ok=True)
                        flow.generate_clip(page, board['row']['video']['prompt'], raw_video,
                            model=VIDEO_MODEL, start_frame=still, attempts=1, allow_omni=True,
                            duration_s=8, resolution='720p', aspect='16:9', reuse_project=False, create_guard=guard)
                    require(len(records) == 1, 'no verified Create record')
                    after = p1.read_live_balance(page)
                    before = records[0]['ui']['balances'][0]
                    require(after == before - (VIDEO_CREDITS if mode == 'video' else 0), 'unexpected post-Create balance')
                    if mode == 'video':
                        accounting.reconcile_posted(RESERVATION + '_VIDEO', evidence={'before': before, 'after': after})
        except Exception as exc:
            adapter_error = dict(type=type(exc).__name__, message=str(exc))
            raise
        finally:
            if mode == 'video':
                confirmed_charge_audit(accounting, STATE, archive, maker=maker, error=adapter_error)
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
            require(audio_streams(video) == 0, 'delivered take still carries audio')
        else:
            p1._probe_image_16x9_or_valid(still, require_16x9=True)
            technical = {'review': 'PENDING_NON_MAKER_STILL_PASS'}
        receipt = dict(job='J5158', row_id=ROW, take=TAKE, mode=mode, maker=maker,
                       sha256=p1.sha256_file(dest), technical=technical, keep=False,
                       review_window_s=[0, 5.16], full_clip_review_s=8, record=records[0])
        p1.immutable_bytes(STATE / f'{mode}_t7.receipt.json', json.dumps(receipt, indent=2).encode())
        p1.archive_verified(STATE / f'{mode}_t7.receipt.json', archive / f'{mode}_t7.receipt.json')
        if mode == 'still':
            p1.archive_verified(still, archive / still.name)
        return receipt


def audio_streams(path):
    out = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'a',
                                   '-show_entries', 'stream=index', '-of', 'json', str(path)])
    return len(json.loads(out).get('streams') or [])


def prepare_archive(archive):
    # Verify the existing parent first; never manufacture an unmounted /Volumes stub.
    p1.verify_nas_archive_mounted(archive.parent)
    archive.mkdir(exist_ok=True)
    p1.verify_nas_archive_mounted(archive)


def prior_reservations_closed(shared):
    """The abandoned take-4, take-5 and take-6 reserves must stay inactive and are never reused for take 7."""
    for name in REFUSED_RESERVATIONS:
        for rid in (name, name + '_VIDEO'):
            held = (shared.get('reservations') or {}).get(rid)
            require(not (held and held.get('active')), f'abandoned reservation {rid} is active; refusing')
    return True


def reservation_status(shared, state):
    """Say whether the reserve is meant to be held, so an abandoned attempt is not mistaken for one."""
    held = shared['reservations'].get(RESERVATION)
    if not held:
        return 'none'
    if not held['active']:
        return 'abandoned' if (state / ABANDONED).exists() else 'released'
    if (state / 'video_t7.intent.json').exists():
        return 'held_video_attempted'
    if (state / 'still_t7.receipt.json').exists():
        return 'held_for_still_review'
    return 'held_uncertain_still_attempt'


def abandon(board, decision, *, state=None):
    """Release the unspent reserve after a written Chief decision. Never touches a paid attempt."""
    state = state if state is not None else STATE
    data = json_file(decision)
    require(data.get('status') == 'ABANDON' and data.get('kind') == 'reservation' and
            data.get('row_id') == ROW and data.get('take') == TAKE and
            data.get('board_sha256') == BOARD_SHA and bool(data.get('ref')) and
            data.get('by') in ('claude', 'claudecode', 'codex', 'gemini', 'grok', 'ben'),
            'written Chief ABANDON decision required')
    with p1.SharedFlowAccounting() as accounting:
        shared = accounting.snapshot()
        require(shared['reservations'].get(RESERVATION, {}).get('active'), 'no active reservation')
        require(RESERVATION + '_VIDEO' not in shared['charges'] and
                not (state / 'video_t7.intent.json').exists(), 'video attempted: recover only')
        record = dict(decision=data, decision_sha256=p1.sha256_file(decision), at=p1.now_iso(),
                      resubmit_allowed=False)
        # Durable bar first: a crash before release leaves the reserve held, never re-usable.
        if not (state / ABANDONED).exists():
            p1.immutable_bytes(state / ABANDONED, json.dumps(record, sort_keys=True).encode())
        accounting.release(RESERVATION)
    return record


def recover(board, *, state=None):
    state = state if state is not None else STATE
    still, archive, video = paths(board)
    records = {}
    candidates = list(state.glob('*_t7.*.json')) + list(archive.glob('*_t7.*.json'))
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
    outputs = {}
    for path in (still, video, archive / 'P06_06a_origin_fifth_edition_t7_download.mp4',
                 still.with_suffix('.armed.png'), video.with_suffix('.armed.png'),
                 *sorted((state / 'diagnostics').glob('*.armed.png'))):
        if path.is_file():
            try:
                outputs[str(path)] = dict(sha256=p1.sha256_file(path), bytes=path.stat().st_size)
            except OSError as exc:
                outputs[str(path)] = {'unreadable': True, 'error': str(exc)}
    shared = p1.SharedFlowAccounting.peek_readonly()
    return dict(keep=False, resubmit_allowed=False, reservation=reservation_status(shared, state),
        instruction='Inspect Flow project and shared charge under writer lock; Chief reconciliation only. Never clear an intent or retry Create.',
        records=records, outputs=outputs, shared=shared)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['dry-run', 'still', 'video', 'recover', 'abandon'])
    parser.add_argument('--runner-pass', type=Path)
    parser.add_argument('--still-pass', type=Path)
    parser.add_argument('--abandon-decision', type=Path)
    parser.add_argument('--maker', choices=WORKERS)
    args = parser.parse_args(argv)
    board = load_board()
    if args.mode == 'dry-run':
        result = dry_run(board)
    elif args.mode == 'recover':
        result = recover(board)
    elif args.mode == 'abandon':
        result = abandon(board, args.abandon_decision)
    else:
        result = run(args.mode, board, args.runner_pass, args.still_pass, maker=args.maker)
    print(json.dumps(result, indent=2))

if __name__ == '__main__':
    try:
        main()
    except (GuardError, OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f'STOP {exc}', file=sys.stderr)
        raise SystemExit(2)
