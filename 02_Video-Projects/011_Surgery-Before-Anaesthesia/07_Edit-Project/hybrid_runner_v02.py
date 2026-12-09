#!/usr/bin/env python3
"""J4638 v02 hybrid runner; NOT RELEASED. Unarmed without merged independent approval.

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
SCOPE = HERE / 'HYBRID_SCOPE_v02_J4959.json'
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


def prior_intents(state, accounting):
    """Budget actual/ambiguous submissions; retain all immutable no-click files."""
    intents = []
    for p in sorted(state.glob('*.intent.json')):
        value = read(p)
        require(value.get('row_id') and type(value.get('max_credits')) is int and
                value['max_credits'] > 0 and value.get('charge'), 'corrupt local intent')
        entry = accounting.snapshot()['charges'].get(value['charge'])
        proof = p.with_suffix('.no_click.json')
        if entry and entry['status'] == 'NOT_SUBMITTED':
            require(entry['amount'] == 0 and proof.is_file() and
                    read(proof).get('charge') == value['charge'] and
                    read(proof).get('mouse_invoked') is False, 'unproved no-click attempt')
            continue
        intents.append(value)
    require(len({r['row_id'] for r in intents}) == len(intents), 'duplicate submitted local attempt')
    return intents


def attempt_identity(row_id, retry_pass, accounting):
    tag = row_id.replace(':', '_')
    charge = 'HOS:011:hybrid-v01:' + row_id
    old = STATE / f'{tag}.intent.json'
    if retry_pass is None:
        require(not old.exists(), 'existing attempt needs independent no-click retry approval')
        return tag, charge
    review = approval(retry_pass, 'no_click_retry')
    require(review.get('row_id') == row_id, 'retry approval belongs to another row')
    prior_tag = review.get('prior_tag')
    require(isinstance(prior_tag, str) and re.fullmatch(re.escape(tag) + r'(?:\.retry_[0-9a-f]{12})?', prior_tag), 'invalid prior attempt identity')
    old = STATE / f'{prior_tag}.intent.json'
    proof = old.with_suffix('.no_click.json')
    require(old.is_file() and proof.is_file() and review.get('intent_sha256') == digest(old) and
            review.get('proof_sha256') == digest(proof), 'retry needs exact reviewed no-click evidence')
    require(not (MEDIA / '04_Generated-Clips/hybrid_v01' / f'{prior_tag}_t01.mp4').exists(), 'prior attempt has an output; recover instead of retry')
    intent, evidence = read(old), read(proof)
    prior_charge = intent['charge']
    entry = accounting.snapshot()['charges'].get(prior_charge)
    require(intent['row_id'] == row_id and entry and entry['status'] == 'NOT_SUBMITTED' and
            entry['amount'] == 0 and evidence.get('charge') == prior_charge and
            evidence.get('mouse_invoked') is False and
            not accounting.snapshot()['reservations'][entry['reservation']]['active'],
            'only proven unsubmitted released attempts may retry')
    suffix = digest(retry_pass)[:12]
    return tag + '.retry_' + suffix, charge + ':retry:' + suffix


def read_configured_ui(page, row):
    # Account-menu reads close their overlay; settings are reopened afterwards.
    balance = base.read_live_balance(page)
    base._open_settings_trigger_if_needed(page)
    raw = page.evaluate(EVIDENCE_JS, None)
    live, clean = validate_ui(raw, row, balance=balance)
    return raw, live, clean


def write_record(path, value):
    base.immutable_bytes(path, (json.dumps(value, sort_keys=True) + '\n').encode())


def reserve_and_click(accounting, *, current, row, charge, live, intent_path,
                      create_path, raw, clean, attached, frame_sha):
    """Caller holds shared WriterLock. A mouse call is the ambiguity boundary.

    No local attempt is written on a reservation refusal. After an intent is
    durable, all failures before invoking mouse.click are proven no-clicks.
    Never infer no-click from a click exception or a missing output.
    """
    require(not intent_path.exists() and not create_path.exists(), 'local attempt already exists')
    require(charge not in accounting.snapshot()['charges'], 'shared charge already exists')
    cost = row['max_credits']
    accounting.reserve(charge, 'HOS:011', cost, live=live, floor=0)
    pending = False
    clicking = False
    intent = dict(row, frame_sha256=frame_sha, status='SUBMITTING', charge=charge)
    try:
        write_record(intent_path, intent)
        accounting.intent(charge, charge, cost, live=live, floor=0)
        pending = True
        write_record(create_path, dict(ui=clean, attachment=attached, at=base.now_iso(), charge=charge))
        require(current.evaluate(ATTACHMENT_JS).get('src') == attached['src'], 'attachment changed before click')
        final = current.evaluate(EVIDENCE_JS, raw)
        require(isinstance(final, dict) and final.get('ready') is True, 'UI drift before Create')
        target = base._extract_trusted_click_target(final.get('target'))
        mouse = getattr(current, 'mouse', None)
        require(target is not None and callable(getattr(mouse, 'click', None)), 'ambiguous trusted Create target')
        clicking = True
        mouse.click(*target)
        accounting.resolve(charge, submitted=True, evidence=dict(ui=clean, at=base.now_iso()))
        return intent
    except BaseException:
        if not clicking:
            proof = dict(charge=charge, status='NOT_SUBMITTED', mouse_invoked=False, at=base.now_iso())
            if pending:
                accounting.resolve(charge, submitted=False, evidence=proof)
            accounting.release(charge)
            if intent_path.exists():
                write_record(intent_path.with_suffix('.no_click.json'), proof)
        # A mouse exception leaves PENDING and its reservation intact. A crash
        # between events is also conservative and requires independent recovery.
        raise


def output_receipt(row, dest, frame_sha, charge):
    """Capture an output before any balance settlement. No Create or posting."""
    require(dest.is_file(), 'output is not available for receipt')
    adapter_hash = digest(dest)
    base.strip_audio(dest)
    technical = base.technical_report(dest, required_s=8)
    return dict(row_id=row['row_id'], status='PENDING_REVIEW', path=str(dest),
                sha256=digest(dest), technical=technical,
                adapter_output_sha256=adapter_hash, raw_download_sha256=None,
                raw_hash_note='Flow adapter strips audio before returning; raw bytes unavailable',
                frame_sha256=frame_sha, charge=charge)


def recover_output(row_id, recovery_pass):
    """Create-free receipt/settlement, using an independently merged exact receipt.

    Harvest must already have downloaded the existing generation. This command
    never imports Playwright or the Flow generation adapter. A PENDING ambiguous
    click cannot be promoted here. Shared posting needs exact provider evidence,
    reviewed as a separate recovery approval; balance deltas alone are unsafe.
    """
    review = approval(recovery_pass, 'recovery')
    tag = review.get('attempt_tag', row_id.replace(':', '_'))
    require(isinstance(tag, str) and re.fullmatch(re.escape(row_id.replace(':', '_')) + r'(?:\.retry_[0-9a-f]{12})?', tag), 'invalid recovery attempt identity')
    intent = read(STATE / f'{tag}.intent.json')
    require(intent['row_id'] == row_id, 'intent identity mismatch')
    charge = intent['charge']
    require(review.get('row_id') == row_id and review.get('charge') == charge,
            'recovery approval belongs to another row or charge')
    dest = MEDIA / '04_Generated-Clips/hybrid_v01' / f'{tag}_t01.mp4'
    require(dest.is_file() and digest(dest) == review.get('output_sha256'), 'reviewed harvested output missing or changed')
    receipt_path = STATE / f'{tag}.receipt.json'
    with base.SharedFlowAccounting() as accounting:
        try:
            snapshot = accounting.snapshot()
            entry = snapshot['charges'].get(charge)
            require(entry is not None and entry['status'] == 'CHARGED', 'only confirmed submitted output can recover')
            require(entry['amount'] == intent['max_credits'], 'recovery charge amount mismatch')
            if receipt_path.exists():
                receipt = read(receipt_path)
                require(receipt['charge'] == charge and receipt['row_id'] == row_id and
                        receipt['path'] == str(dest) and receipt['sha256'] == digest(dest), 'existing receipt mismatch')
            else:
                receipt = output_receipt(intent, dest, intent['frame_sha256'], charge)
                write_record(receipt_path, receipt)
                write_record(dest.with_suffix('.receipt.json'), receipt)
            write_record(dest.with_suffix('.receipt.json'), receipt)
            write_record(STATE / (row_id.replace(':', '_') + '.receipt.json'), receipt)
            require(receipt['technical']['ok'], 'technical output failure; no retake authorized')
            if not entry['posted']:
                provider = review.get('provider_debit')
                require(isinstance(provider, dict) and provider.get('charge') == charge and
                        provider.get('credits') == entry['amount'] and provider.get('ref'),
                        'independently reviewed exact provider debit required')
                accounting.reconcile_posted(charge, evidence=dict(approval_sha256=digest(recovery_pass), provider=provider))
            if accounting.snapshot()['reservations'][entry['reservation']]['active']:
                accounting.release(entry['reservation'])
        finally:
            accounting.export_ai_spend(base.canonical_spend_ledger(), by='codex')
    return receipt


def run_batch(ids, runner_pass, refs, pilot_pass=None, references_pass=None, retry_pass=None):
    require(os.environ.get('HOS011_HYBRID_SUBMIT') == '1', 'not armed')
    require(datetime.now(timezone.utc) >= CUTOVER, 'before 5 December cutover')
    require(1 <= len(ids) <= 5 and len(ids) == len(set(ids)), 'one to five distinct rows required')
    require(retry_pass is None or len(ids) == 1, 'reviewed no-click retry runs one row only')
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
    prompts = {r['row_id']: r['prompt'] for r in read(HERE / 'PICTURE_PLAN_v05.json')['rows']}
    with base.SharedFlowAccounting() as accounting:
        require(not accounting.snapshot()['pending'], 'shared pending Create unresolved')
        intents = prior_intents(STATE, accounting)
        attempted = {r['row_id'] for r in intents}
        with sync_playwright() as playwright:
            browser = playwright.chromium.connect_over_cdp(os.environ.get('ORBIT_FLOW_CDP', 'http://127.0.0.1:9222'))
            page = base.open_flow_page(browser, flow.FLOW_HOME, lambda p, u: p.goto(u, wait_until='domcontentloaded'))
            for row in rows:
                tag, charge = attempt_identity(row['row_id'], retry_pass, accounting)
                dest = archive / f'{tag}_t01.mp4'
                require(not dest.exists(), 'output already exists; no overwrite')
                frame = frames[row['row_id']]
                frame_sha = digest(frame)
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
                    intent = reserve_and_click(accounting, current=current, row=row, charge=charge,
                        live=live, intent_path=STATE / f'{tag}.intent.json',
                        create_path=STATE / f'{tag}.create.json', raw=raw, clean=clean,
                        attached=attached, frame_sha=frame_sha)
                    evidence.update(balance=live, charge=charge)
                    intents.append(intent)
                    attempted.add(row['row_id'])
                try:
                    flow.generate_clip(page, prompts[row['row_id']], dest, model=row['model'], start_frame=frame,
                        attempts=1, resolution='720p', duration_s=8, aspect='16:9',
                        allow_omni=row['model'] == 'Omni 1.2 Flash', reuse_project=False, create_guard=guard)
                    require(evidence.get('charge') == charge, 'output returned without guarded Create')
                    receipt = output_receipt(row, dest, frame_sha, charge)
                    write_record(STATE / f'{tag}.receipt.json', receipt)
                    write_record(STATE / (row['row_id'].replace(':', '_') + '.receipt.json'), receipt)
                    write_record(archive / f'{tag}.receipt.json', receipt)
                    require(receipt['technical']['ok'], 'technical output failure; no retake authorized')
                    after = base.read_live_balance(page)
                    require(evidence['balance'] - after == row['max_credits'], 'charge not reconciled; use Create-free recovery before another row')
                    accounting.reconcile_posted(charge, evidence=dict(before=evidence['balance'], after=after, at=base.now_iso()))
                    accounting.release(charge)
                except BaseException:
                    entry = accounting.snapshot()['charges'].get(charge)
                    if entry and entry['status'] in ('CHARGED', 'PENDING'):
                        recovery_path = STATE / f'{tag}.recovery.json'
                        if not recovery_path.exists():
                            write_record(recovery_path, dict(row_id=row['row_id'], charge=charge,
                                status='HARVEST_REQUIRED' if not dest.exists() else 'RECEIPT_OR_SETTLEMENT_REQUIRED',
                                expected_path=str(dest), output_sha256=digest(dest) if dest.is_file() else None,
                                frame_sha256=frame_sha, charge_status=entry['status'], at=base.now_iso()))
                    raise
                finally:
                    accounting.export_ai_spend(base.canonical_spend_ledger(), by='codex')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['plan', 'submit', 'recover'])
    p.add_argument('--rows', nargs='+')
    p.add_argument('--runner-pass', type=Path)
    p.add_argument('--references', type=Path)
    p.add_argument('--pilot-pass', type=Path)
    p.add_argument('--references-pass', type=Path)
    p.add_argument('--recovery-pass', type=Path)
    p.add_argument('--retry-pass', type=Path)
    args = p.parse_args()
    if args.command == 'plan':
        value = build()
        print(json.dumps(dict(rows=len(value['rows']), caps=value['caps'], armed=False, create_clicks=0, credits_spent=0), indent=2))
    elif args.command == 'recover':
        require(args.rows and len(args.rows) == 1 and args.recovery_pass, 'one row and merged recovery approval required')
        recover_output(args.rows[0], args.recovery_pass)
    else:
        require(args.rows and args.runner_pass and args.references, 'rows, independent runner approval and references required')
        run_batch(args.rows, args.runner_pass, args.references, args.pilot_pass, args.references_pass, args.retry_pass)

if __name__ == '__main__':
    main()
