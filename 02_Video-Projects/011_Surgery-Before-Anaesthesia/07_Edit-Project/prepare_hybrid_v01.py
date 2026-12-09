#!/usr/bin/env python3
"""J4638 data preparation only (repointed to J4959 v05 by J5251). No browser, submission or generation entry point.

Builds a hash-pinned post-cutover scope without changing historical v04 data.
The browser runner requires independent exact-commit review before Create.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PILOT = ['P1:01a', 'P1:01b', 'P1:02b', 'P2:03a']
CLOSING = 'P5:16b_closing_watch_and_globe'
CUTOVER = datetime(2026, 12, 5, tzinfo=timezone.utc)

class GuardError(ValueError):
    pass

def require(value, message):
    if not value:
        raise GuardError(message)

def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def prompt_hash(prompt):
    return hashlib.sha256(prompt.encode()).hexdigest()

def read(path):
    return json.loads(Path(path).read_text())

def validate_plans(old, new, ruling):
    a, b = old['rows'], new['rows']
    require(len(a) == len(b) == 93, 'exactly 93 timeline rows required')
    require(old['vo_lock'] == new['vo_lock'], 'VO lock changed')
    require(new['vo_lock']['duration_s'] == 532.72, 'VO duration changed')
    require(new['vo_lock']['film_end_s'] == 535.3, 'film duration changed')
    require(new['generation_authorized'] is False, 'preparation must remain unarmed')
    allowed = {r['row_id']: r for r in ruling['rows']}
    require(len(allowed) == len(ruling['rows']) == 67, '67 unique allowance rows required')
    free, moving = [], []
    previous = 0.0
    for before, after in zip(a, b):
        expected_id = CLOSING if before['row_id'] == 'P5:16b_reuse_pocket_watch_to_globe' else before['row_id']
        require(after['row_id'] == expected_id, 'row identity/order drift')
        for key in ['in_s', 'out_s', 'duration_s', 'vo_excerpt', 'part', 'index']:
            require(before[key] == after[key], f'{expected_id}: {key} changed')
        require(after['in_s'] == previous, f'{expected_id}: timeline gap/overlap')
        require(0 < after['duration_s'] <= 8, f'{expected_id}: invalid window')
        previous = after['out_s']
        require(after['generation_authorized'] is False, f'{expected_id}: armed row')
        if after['row_id'] in allowed:
            p = after['prompt']
            require('no text' in p.lower() and 'no letters' in p.lower() and 'no numbers' in p.lower(), f'{expected_id}: missing no-text guard')
            require(not re.search(r'same DNA|lab DNA|VISUAL MUST|Answer image by|DATA:|WHO:|WHEN:|FACT:', p, re.I), f'{expected_id}: prompt contamination')
            for name in ['Liston', 'Davy', 'Morton', 'Wells', 'Simpson', 'John Snow', 'Crawford Long']:
                require(not re.search(r'\b' + re.escape(name) + r'\b', p, re.I), f'{expected_id}: real-person name in prompt')
            row = allowed[expected_id]
            require(after['post_cutover_model'] == row['model'], f'{expected_id}: model drift')
            require(after['post_cutover_credits_try1'] == row['max_credits'], f'{expected_id}: price drift')
            require(row['model'] in ['Veo 3.1 - Lite', 'Omni 1.2 Flash'], 'unapproved model')
            moving.append(after)
        else:
            require(before == {k: v for k, v in after.items() if not k.startswith('post_cutover_')}, f'{expected_id}: free-row provenance changed')
            require(after['source_kind'] in ['code_graphic', 'free_archive'], f'{expected_id}: unexpected free source')
            free.append(after)
    require(previous == 535.3 and len(free) == 26 and len(moving) == 67, 'timeline/count drift')
    require(sum(r['post_cutover_model'] == 'Veo 3.1 - Lite' for r in moving) == 38, '38 Lite required')
    require(sum(r['post_cutover_model'] == 'Omni 1.2 Flash' for r in moving) == 29, '29 Omni required')
    require(sum(r['max_credits'] for r in allowed.values()) == 886, '886 total cap required')
    require(ruling['pilot_rows'] == PILOT and sum(allowed[k]['max_credits'] for k in PILOT) == 58, '58-credit pilot drift')
    closing = next(r for r in moving if r['row_id'] == CLOSING)
    require(closing['duration_s'] == 4.52 and closing['reuses_row'] is None, 'dedicated closing plate required')
    return moving, free

def verify_free_delivery(free, manifest, delivery_root):
    """Hash delivered source rows; preserve fitted paths and review limitations."""
    indexed = {r['row_id']: r for r in manifest['rows']}
    require(len(indexed) == len(manifest['rows']) == 93, 'delivery index must have 93 unique rows')
    verified = []
    for row in free:
        r = indexed.get(row['row_id'])
        require(r and r['kind'] != 'dependency_slate', f"{row['row_id']}: missing delivered free row")
        require((r['in_s'], r['out_s']) == (row['in_s'], row['out_s']), 'delivered timing drift')
        p = Path(r['source_path'])
        original = r['path']
        require(p.is_file() and digest(p) == r['sha256'], f"{row['row_id']}: delivered file hash mismatch")
        verified.append(dict({k: r[k] for k in ['row_id', 'kind', 'source_path', 'sha256', 'in_s', 'out_s']}, path=str(p), recorded_path=original))
    return verified

def check_submission(row, *, now, model, credits, balance, shared_liability,
                     pending, attempted, total_reserved, phase_reserved, pilot_kept):
    """Pure preflight for the future adapter; does not reserve or click anything.

    Counters include all previous intents, even failures; attempt slots never
    reset following an ambiguous/policy-refused submission. The adapter must
    call this under SharedFlowAccounting's WriterLock and persist the intent.
    """
    require(now.tzinfo is not None and now >= CUTOVER, 'before cutover or naive time')
    require(model == row['model'], 'selected live model differs')
    require(type(credits) is int and credits == row['max_credits'], 'live price differs')
    for n in [balance, shared_liability, total_reserved, phase_reserved]:
        require(type(n) is int and n >= 0, 'unknown/invalid accounting')
    require(not pending, 'unresolved shared/pending Create')
    require(row['row_id'] not in attempted, 'row already attempted; no duplicate or retake')
    require(balance - shared_liability - credits >= 0, 'insufficient zero-floor balance')
    require(total_reserved + credits <= 886, 'total cap exhausted')
    pilot = row['row_id'] in PILOT
    require(pilot or set(pilot_kept) == set(PILOT), 'four independent pilot KEEP decisions required')
    require(phase_reserved + credits <= (58 if pilot else 828), 'phase cap exhausted')
    return credits

CORRECTED_ROW = 'P1:01a'
CORRECTION = 'PROMPT_CORRECTION_v05_J4959.json'

def validate_correction(v04, v05, correction):
    """J4959: v05 differs from v04 only by the prescribed P1:01a action phrase."""
    require(correction['row_id'] == CORRECTED_ROW, 'correction row drift')
    require(v04['plan_version'] == 'v04' and v05['plan_version'] == 'v05', 'plan version drift')
    require({k: v for k, v in v04.items() if k not in ('rows', 'plan_version')} ==
            {k: v for k, v in v05.items() if k not in ('rows', 'plan_version')}, 'plan header drift')
    require(len(v04['rows']) == len(v05['rows']) == 93, 'exactly 93 timeline rows required')
    for before, after in zip(v04['rows'], v05['rows']):
        if before['row_id'] != CORRECTED_ROW:
            require(before == after, f"{before['row_id']}: v05 row differs from v04")
            continue
        require(after['row_id'] == CORRECTED_ROW, 'corrected row identity drift')
        require({k: v for k, v in before.items() if k not in ('prompt', 'visual')} ==
                {k: v for k, v in after.items() if k not in ('prompt', 'visual')}, 'P1:01a non-prompt drift')
        require(before['prompt'] == correction['prompt_before'], 'P1:01a v04 prompt differs from correction record')
        require(prompt_hash(before['prompt']) == correction['prompt_sha256_before'], 'P1:01a before hash drift')
        require(correction['action_before'] in before['prompt'] and before['prompt'].count(correction['action_before']) == 1, 'v04 action phrase missing')
        require(before['prompt'].replace(correction['action_before'], correction['action_after']) == after['prompt'], 'P1:01a changed beyond the J4959 action phrase')
        require(after['prompt'] == correction['prompt_after'], 'P1:01a v05 prompt differs from correction record')
        require(prompt_hash(after['prompt']) == correction['prompt_sha256_after'], 'P1:01a after hash drift')
        require('snaps open' not in after['prompt'], 'stale v04 "snaps open" action')

def board_name(part):
    return f'parts/part-0{part}_plates_v05.json' if part == 1 else f'parts/part-0{part}_plates_v04.json'

def build(*, delivery=None):
    old = read(HERE / 'PICTURE_PLAN_v03.json')
    v04 = read(HERE / 'PICTURE_PLAN_v04.json')
    plan = read(HERE / 'PICTURE_PLAN_v05.json')
    correction = read(HERE / CORRECTION)
    ruling = read(HERE / 'J4636_PICTURE_SCOPE.json')
    validate_correction(v04, plan, correction)
    validate_plans(old, v04, ruling)
    moving, free = validate_plans(old, plan, ruling)
    pins = {}
    for name in ['PICTURE_PLAN_v03.json', 'PICTURE_PLAN_v04.json', 'PICTURE_PLAN_v05.json', 'PROMPT_AUDIT_v04.json', 'J4636_PICTURE_SCOPE.json', 'J4636_CHIEF_DECISION.md', 'J2659_CHIEF_DECISION.md']:
        pins[name] = digest(HERE / name)
    for part in range(1, 6):
        name = board_name(part)
        pins[name] = digest(HERE / name)
    pins[CORRECTION] = digest(HERE / CORRECTION)
    require(correction['source_files']['PICTURE_PLAN_v04.json'] == pins['PICTURE_PLAN_v04.json'], 'correction source plan hash differs')
    require(correction['source_files']['parts/part-01_plates_v04.json'] == digest(HERE / 'parts/part-01_plates_v04.json'), 'correction source board hash differs')
    require(correction['new_files'] == {k: pins[k] for k in correction['new_files']}, 'correction output hash differs')
    historical = read(HERE / 'PASS1_SCOPE_J3736.json')
    require(digest(HERE / 'PICTURE_PLAN_v04.json') == historical['plan_sha256'], 'source plan hash differs')
    scoped = {r['row_id']: r for r in historical['rows']}
    rows = []
    for r in moving:
        s = scoped[r['row_id']]
        if r['row_id'] == CORRECTED_ROW:
            require(s['prompt_sha256'] == correction['prompt_sha256_before'], 'historical P1:01a hash drift')
            require(prompt_hash(r['prompt']) == correction['prompt_sha256_after'], 'corrected prompt hash drift')
        else:
            require(prompt_hash(r['prompt']) == s['prompt_sha256'], 'source prompt hash drift')
        board = read(HERE / board_name(r['part']))
        plate = next(p for p in board['plates'] if f"P{r['part']}:{p['id']}" == r['row_id'])
        require(plate['prompt'] == r['prompt'], 'board prompt mismatch')
        require((plate['t_s'], plate['t_end_s'], plate['use_s']) == (r['in_s'], r['out_s'], r['duration_s']), 'board timing mismatch')
        rows.append(dict(row_id=r['row_id'], model=r['post_cutover_model'], max_credits=r['post_cutover_credits_try1'], prompt_sha256=prompt_hash(r['prompt']), in_s=r['in_s'], out_s=r['out_s'], duration_s=8, resolution='720p', aspect='16:9', outputs=1, max_takes=1, phase='pilot' if r['row_id'] in PILOT else 'remaining', start_reference=None, output_state='PENDING_REVIEW'))
    result = dict(job='J4638', film='HOS:011', generation_authorized=False, runner_status='IMPLEMENTED_UNARMED_PENDING_INDEPENDENT_REVIEW', not_before='2026-12-05T00:00:00Z', caps=ruling['caps'], pins=pins, style_refs=historical['style_refs'], rows=rows, free_row_ids=[r['row_id'] for r in free], free_delivery_verified=False)
    if delivery:
        result['free_delivery'] = verify_free_delivery(free, read(delivery), Path(delivery).parent)
        result['free_delivery_manifest_sha256'] = digest(delivery)
        result['free_delivery_verified'] = True
    return result

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--delivery', type=Path)
    p.add_argument('--out', type=Path, required=True)
    args = p.parse_args()
    result = build(delivery=args.delivery)
    args.out.write_text(json.dumps(result, indent=2) + '\n')
    print('Verified 93 boundaries, 67 prompts, 26 free rows, 38 Lite + 29 Omni, 58/828/886 caps. No generation.')
