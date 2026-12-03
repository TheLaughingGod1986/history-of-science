#!/usr/bin/env python3
"""J4638 v02 correction checkpoint; NOT RELEASED. Unarmed without merged independent approval.

No automatic stills, retries, Lower Priority or upscales. Missing hashed start
frames stop before opening Flow. Free still preparation may be separately run
within J4636, then its exact bytes must be included in the reviewed reference
manifest. All output remains PENDING_REVIEW. One batch per invocation.
"""
from __future__ import annotations
import argparse
import base64
import io
import re
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
from prepare_hybrid_v01 import (GuardError, require, digest, read, build,
                               check_submission, PILOT, CUTOVER)
BASE = ROOT / '02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py'
spec = importlib.util.spec_from_file_location('hos011_hybrid_accounting', BASE)
base = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = base
spec.loader.exec_module(base)
SCOPE = HERE / 'HYBRID_SCOPE_v01_J4638.json'
STATE = Path.home() / '_desk/state/flow/hos011-hybrid-v01'
MEDIA = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
FLOW_HELPER = ROOT / '04_Audio/tools/orbit_flow_veo_ui.py'
DEPS = [Path(__file__).resolve(), HERE / 'prepare_hybrid_v01.py', BASE, FLOW_HELPER,
        ROOT / '04_Audio/tools/orbit_gemini_veo.py', ROOT / '04_Audio/tools/orbit_voice.py', SCOPE]

# Selected overlay controls are authoritative for both models. Lite never gets
# an inferred 720p default: if its UI exposes no selected 720p control, refuse.
# Omni's adapter uses a zero-based Length slider offset from its pinned 3s min.
EVIDENCE_JS = base.CREATE_EVIDENCE_JS.replace(
    "'Veo 3.1 - Lite']);", "'Veo 3.1 - Lite', 'Omni 1.2 Flash']);"
).replace('  const body = document.body.innerText;', r"""
  const sliders = [...document.querySelectorAll('input[type="range"][aria-label="Length"]')].filter(visible);
  const omni_lengths = sliders.map(s => {
    const region = s.parentElement && s.parentElement.parentElement;
    const label = region ? (region.innerText || '') : '';
    const displayed_s = unique([...label.matchAll(/(?:^|[^0-9])(\d+)\s*s(?:ec(?:onds?)?)?\b/gi)].map(m=>Number(m[1])));
    return {value: Number(s.value), min: Number(s.min), max: Number(s.max), displayed_s};
  });
  const resolution = unique(selected.filter(t => /^\d+p$/.test(t)));
  const body = document.body.innerText;"""
).replace('    accounts, prices, balances,', '    resolution, omni_lengths, accounts, prices, balances,')


def merged_bytes(path, commit='origin/main'):
    require(path.is_relative_to(ROOT), 'approval must live in this repository')
    try:
        data = subprocess.check_output(['git', 'show', f'{commit}:{path.relative_to(ROOT)}'], cwd=ROOT, stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError as exc:
        raise GuardError('approval/dependency is not on the reviewed branch') from exc
    require(data == path.read_bytes(), 'local file differs from merged/reviewed bytes')


def approval(path, kind):
    path = path.resolve()
    merged_bytes(path)
    value = read(path)
    require(value.get('status') == 'PASS' and value.get('kind') == kind and
            value.get('reviewer') in ['claude', 'claudecode', 'gemini', 'grok'] and value.get('ref'),
            'independent merged approval required')
    if kind == 'runner':
        commit = value.get('commit', '')
        require(len(commit) == 40 and all(c in '0123456789abcdef' for c in commit), 'invalid reviewed commit')
        subprocess.run(['git', 'merge-base', '--is-ancestor', commit, 'origin/main'], cwd=ROOT, check=True)
        for dep in DEPS:
            merged_bytes(dep, commit)
        for rel, sha in read(SCOPE)['pins'].items():
            require(digest(HERE / rel) == sha, f'changed plan dependency: {rel}')
            merged_bytes(HERE / rel, commit)
        external = Path.home() / 'YouTube/orbit-with-ben/scripts/cdp_tabs.py'
        require(value.get('cdp_tabs_sha256') == digest(external), 'unreviewed shared tab helper')
        require(value.get('generation_authorized') is True, 'runner review does not authorize generation')
        require(value.get('phases') in [['pilot'], ['pilot', 'remaining']], 'explicit pilot or pilot-and-remaining release required')
    return value


def phase_allowed(value, phase):
    require(phase in value.get('phases', []), 'phase not released by independent runner approval')


def reference_approval(path, manifest, ids):
    value = approval(path, 'references')
    require(value.get('references_sha256') == digest(manifest), 'reference manifest not reviewed')
    require(set(ids) <= set(value.get('rows', [])), 'requested row references not independently reviewed')
    return value


def references_for(rows, manifest):
    scope = read(SCOPE)
    refs = read(manifest)
    result = {}
    for row in rows:
        meta = refs.get(row['row_id'])
        require(isinstance(meta, dict) and set(meta) == {'path', 'sha256'}, 'missing/unknown start reference')
        rel = Path(meta['path'])
        require(not rel.is_absolute() and '..' not in rel.parts, 'invalid reference path')
        p = MEDIA / rel
        require(p.is_file() and digest(p) == meta['sha256'], 'start reference missing or changed')
        base._probe_image_16x9_or_valid(p, require_16x9=True)
        result[row['row_id']] = p
    for meta in scope['style_refs']['house']:
        p = MEDIA / meta['path']
        require(p.is_file() and digest(p) == meta['sha256'], 'house reference missing or changed')
        base._probe_image_16x9_or_valid(p, require_16x9=True)
    meta = scope['style_refs']['explorer']
    p = ROOT / meta['path']
    require(p.is_file() and digest(p) == meta['sha256'], 'Explorer identity reference missing or changed')
    base._probe_image_16x9_or_valid(p)
    return result


def validate_ui(raw, row, *, balance=None):
    require(isinstance(raw, dict), 'missing live evidence')
    account = base.verify_account_list(raw.get('accounts'))
    expected = dict(host='flow.google.com', models=[row['model']], outputs=['x1'],
                    aspects=['16:9'], resolution=['720p'], ultra=True,
                    prices=[f"Generating will use {row['max_credits']} credits"], create_count=1)
    require(all(raw.get(k) == v for k, v in expected.items()), 'live model/price/settings differ or are ambiguous')
    if row['model'] == 'Omni 1.2 Flash':
        lengths = raw.get('omni_lengths')
        require(isinstance(lengths, list) and len(lengths) == 1, 'one Omni Length slider required')
        length = lengths[0]
        require(isinstance(length, dict) and length.get('value') == 5 and
                length.get('min') == 0 and type(length.get('max')) in (int, float) and
                length['max'] >= 5 and length.get('displayed_s') == [8],
                'Omni slider and displayed duration must both prove 8 seconds')
        require(raw.get('durations') in ([], ['8s']), 'conflicting duration chip')
    else:
        require(raw.get('durations') == ['8s'] and raw.get('omni_lengths') == [],
                'one Veo 8s chip and no Omni slider required')
    balances = base._resolve_evidence_balances(raw, balance)
    sanitized = dict(raw, accounts=[account], balances=balances)
    return balances[0], sanitized



ATTACHMENT_JS = r"""() => {
 const visible=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0;};
 const slot=n=>[...document.querySelectorAll('button,[role="button"]')].filter(visible).filter(e=>e.getAttribute('aria-label')===n);
 const start=slot('Start'),end=slot('End');
 const selected=[...document.querySelectorAll('[aria-selected="true"],[aria-checked="true"]')].filter(visible).map(e=>(e.innerText||'').trim());
 const images=start.length===1?[...start[0].querySelectorAll('img')]:[];
 return {frames:selected.some(t=>/^(crop_free\s+)?Frames$/.test(t)),
 end_empty:end.length===1&&end[0].querySelectorAll('img').length===0,
 src:images.length===1?(images[0].currentSrc||images[0].src):null}; }"""

def attached_reference(page, reference, alternatives):
    from PIL import Image, ImageChops, ImageStat
    slots = page.evaluate(ATTACHMENT_JS)
    require(isinstance(slots, dict) and slots.get('frames') is True and slots.get('end_empty') is True and slots.get('src'), 'ambiguous start/end frame slots')
    src = slots['src']
    if src.startswith('blob:'):
        src = page.evaluate("""async src=>{const blob=await(await fetch(src)).blob();return await new Promise((ok,no)=>{const r=new FileReader();r.onload=()=>ok(r.result);r.onerror=no;r.readAsDataURL(blob);});}""", src)
    if src.startswith('data:image/'):
        raw = base64.b64decode(src.split(',', 1)[1], validate=True)
    else:
        require(re.match(r'https://([a-z0-9-]+\.)*(google\.com|googleusercontent\.com|flow-content\.google)/', src), 'unknown attachment host')
        response = page.context.request.get(src)
        require(response.ok, 'unreadable start attachment')
        raw = response.body()
    with Image.open(io.BytesIO(raw)) as im:
        attached = im.convert('RGB')
    require(min(attached.size) >= 48 and abs(attached.width / attached.height - 16/9) < .03, 'unidentifiable start frame')
    def distance(path):
        with Image.open(path) as im:
            diff = ImageChops.difference(attached.resize((96,54), Image.Resampling.LANCZOS), im.convert('RGB').resize((96,54), Image.Resampling.LANCZOS))
        return sum(ImageStat.Stat(diff).mean) / 3
    score = distance(reference)
    require(score <= 6, 'attached start frame does not match approved bytes')
    for other in alternatives:
        if other != reference:
            require(distance(other) >= max(2 * score, 1), 'start frame indistinguishable from another approved row')
    return dict(src=slots['src'], approved_sha256=digest(reference), pixel_distance=round(score, 4))


def prior_intents(state):
    intents = []
    for p in sorted(state.glob('*.intent.json')):
        value = read(p)
        require(value.get('row_id') and type(value.get('max_credits')) is int and value['max_credits'] > 0, 'corrupt local intent')
        intents.append(value)
    require(len({r['row_id'] for r in intents}) == len(intents), 'duplicate local attempt')
    return intents


def read_configured_ui(page, row):
    # Account-menu reads close their overlay; settings are reopened afterwards.
    balance = base.read_live_balance(page)
    base._open_settings_trigger_if_needed(page)
    raw = page.evaluate(EVIDENCE_JS, None)
    live, clean = validate_ui(raw, row, balance=balance)
    return raw, live, clean


def run_batch(ids, runner_pass, refs, pilot_pass=None, references_pass=None):
    require(False, 'v02 correction checkpoint incomplete: J4639 items 5-6 and integration tests remain; no Create')
    require(os.environ.get('HOS011_HYBRID_SUBMIT') == '1', 'not armed')
    require(datetime.now(timezone.utc) >= CUTOVER, 'before 5 December cutover')
    require(1 <= len(ids) <= 5 and len(ids) == len(set(ids)), 'one to five distinct rows required')
    release = approval(runner_pass, 'runner')
    scope = read(SCOPE)
    # Rebuild without NAS delivery reads to detect any plan/ruling drift.
    rebuilt = build()
    require(scope['rows'] == rebuilt['rows'] and scope['pins'] == rebuilt['pins'], 'scope drift')
    require(scope.get('free_delivery_verified') is True, 'free provenance has not been verified')
    allrows = {r['row_id']: r for r in scope['rows']}
    require(all(k in allrows for k in ids), 'row outside allowance')
    rows = [allrows[k] for k in ids]
    require(all(r['phase'] == rows[0]['phase'] for r in rows), 'pilot/remainder cannot share a batch')
    phase_allowed(release, rows[0]['phase'])
    require(references_pass is not None, 'separate merged reference approval required')
    reference_approval(references_pass, refs, ids)
    frames = references_for(rows, refs)
    kept = []
    if rows[0]['phase'] == 'remaining':
        require(pilot_pass is not None, 'pilot review required')
        review = approval(pilot_pass, 'pilot')
        require(set(review.get('rows', {})) == set(PILOT), 'all four pilot reviews required')
        for k, r in review['rows'].items():
            receipt = read(STATE / (k.replace(':', '_') + '.receipt.json'))
            require(r.get('status') == 'KEEP' and r.get('sha256') == receipt['sha256'] and
                    r.get('motion_input') is True and r.get('used_window_reviewed') is True,
                    'pilot not independently KEEP for its actual used window')
            require(digest(Path(receipt['path'])) == r['sha256'], 'pilot file changed')
        kept = PILOT
    sys.path.insert(0, str(ROOT / '04_Audio/tools'))
    os.environ['OWB_REPO'] = str(Path.home() / 'YouTube/orbit-with-ben')
    import orbit_flow_veo_ui as flow
    from playwright.sync_api import sync_playwright
    STATE.mkdir(parents=True, exist_ok=True)
    archive = MEDIA / '04_Generated-Clips/hybrid_v01'
    archive.mkdir(parents=True, exist_ok=True)
    prompts = {r['row_id']: r['prompt'] for r in read(HERE / 'PICTURE_PLAN_v04.json')['rows']}
    with base.SharedFlowAccounting() as accounting:
        require(not accounting.snapshot()['pending'], 'shared pending Create unresolved')
        intents = prior_intents(STATE)
        attempted = {r['row_id'] for r in intents}
        with sync_playwright() as playwright:
            browser = playwright.chromium.connect_over_cdp(os.environ.get('ORBIT_FLOW_CDP', 'http://127.0.0.1:9222'))
            page = base.open_flow_page(browser, flow.FLOW_HOME, lambda p, u: p.goto(u, wait_until='domcontentloaded'))
            for row in rows:
                tag = row['row_id'].replace(':', '_')
                dest = archive / f'{tag}_t01.mp4'
                require(not dest.exists(), 'output already exists; no overwrite')
                frame = frames[row['row_id']]
                frame_sha = digest(frame)
                charge = 'HOS:011:hybrid-v01:' + row['row_id']
                evidence = {}
                def guard(current):
                    # Refresh balance immediately before reading the configured UI.
                    raw, live, clean = read_configured_ui(current, row)
                    require(digest(frame) == frame_sha, 'start reference changed before Create')
                    require(flow._editor_prompt_text(current) == flow.flow_prompt(prompts[row['row_id']], start_frame_i2v=True), 'configured prompt differs from pinned prompt')
                    attached = attached_reference(current, frame, list(frames.values()))
                    snapshot = accounting.snapshot()
                    require(charge not in snapshot['charges'], 'shared duplicate submission')
                    require(not any(not c['posted'] and c['status'] == 'CHARGED' for c in snapshot['charges'].values()), 'unposted shared charge requires reconciliation')
                    cost = check_submission(row, now=datetime.now(timezone.utc), model=raw['models'][0], credits=row['max_credits'], balance=live,
                        shared_liability=snapshot['liability'], pending=snapshot['pending'], attempted=attempted,
                        total_reserved=sum(r['max_credits'] for r in intents), phase_reserved=sum(r['max_credits'] for r in intents if r['phase'] == row['phase']), pilot_kept=kept)
                    # Durable local attempt before a shared reservation or click.
                    intent = dict(row, frame_sha256=frame_sha, status='SUBMITTING', charge=charge)
                    base.immutable_bytes(STATE / f'{tag}.intent.json', (json.dumps(intent, sort_keys=True) + '\n').encode())
                    accounting.reserve(charge, 'HOS:011', cost, live=live, floor=0)
                    accounting.intent(charge, charge, cost, live=live, floor=0)
                    base.immutable_bytes(STATE / f'{tag}.create.json', (json.dumps(dict(ui=clean, attachment=attached, at=base.now_iso(), charge=charge), sort_keys=True) + '\n').encode())
                    require(current.evaluate(ATTACHMENT_JS).get('src') == attached['src'], 'attachment changed before click')
                    final = current.evaluate(EVIDENCE_JS, raw)
                    require(isinstance(final, dict) and final.get('ready') is True, 'UI drift before Create; reconcile pending intent')
                    target = base._extract_trusted_click_target(final.get('target'))
                    require(target is not None, 'ambiguous trusted Create target')
                    current.mouse.click(*target)
                    accounting.resolve(charge, submitted=True, evidence=dict(ui=clean, at=base.now_iso()))
                    evidence.update(balance=live, charge=charge)
                    intents.append(intent)
                    attempted.add(row['row_id'])
                try:
                    flow.generate_clip(page, prompts[row['row_id']], dest, model=row['model'], start_frame=frame,
                        attempts=1, resolution='720p', duration_s=8, aspect='16:9',
                        allow_omni=row['model'] == 'Omni 1.2 Flash', reuse_project=False, create_guard=guard)
                    require(evidence.get('charge') == charge, 'output returned without guarded Create')
                    after = base.read_live_balance(page)
                    require(evidence['balance'] - after == row['max_credits'], 'charge not reconciled; stop before another row')
                    accounting.reconcile_posted(charge, evidence=dict(before=evidence['balance'], after=after, at=base.now_iso()))
                    accounting.release(charge)
                    adapter_output_sha256 = digest(dest)
                    base.strip_audio(dest)
                    technical = base.technical_report(dest, required_s=8)
                    receipt = dict(row_id=row['row_id'], status='PENDING_REVIEW', path=str(dest), sha256=digest(dest),
                                   technical=technical, adapter_output_sha256=adapter_output_sha256, raw_download_sha256=None,
                                   raw_hash_note='Flow adapter strips audio before returning; raw bytes unavailable', frame_sha256=frame_sha, charge=charge)
                    payload = (json.dumps(receipt, sort_keys=True) + '\n').encode()
                    base.immutable_bytes(STATE / f'{tag}.receipt.json', payload)
                    base.immutable_bytes(archive / f'{tag}.receipt.json', payload)
                    require(technical['ok'], 'technical output failure; no retake authorized')
                finally:
                    accounting.export_ai_spend(base.canonical_spend_ledger(), by='codex')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['plan', 'submit'])
    p.add_argument('--rows', nargs='+')
    p.add_argument('--runner-pass', type=Path)
    p.add_argument('--references', type=Path)
    p.add_argument('--pilot-pass', type=Path)
    p.add_argument('--references-pass', type=Path)
    args = p.parse_args()
    if args.command == 'plan':
        value = build()
        print(json.dumps(dict(rows=len(value['rows']), caps=value['caps'], armed=False, create_clicks=0, credits_spent=0), indent=2))
    else:
        require(args.rows and args.runner_pass and args.references, 'rows, independent runner approval and references required')
        run_batch(args.rows, args.runner_pass, args.references, args.pilot_pass, args.references_pass)

if __name__ == '__main__':
    main()
