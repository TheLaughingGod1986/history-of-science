#!/usr/bin/env python3
"""HOS 011 J4959: no-spend versioned correction of the P1:01a motion prompt.

J4952 elected-Chief ruling: the approved P1:01a start frame (START_REFERENCES_J4950_v02.json) shows an
already-open watch, but the locked prompt says the hand "snaps open" it. This builder writes a NEW versioned
set and never touches the originals:

  PICTURE_PLAN_v05.json            = PICTURE_PLAN_v04.json with only the P1:01a action phrase (visual + prompt)
                                     and the plan_version label changed
  parts/part-01_plates_v05.json    = part-01_plates_v04.json with only the P1:01a prompt phrase, the
                                     plan_version label and the derived plan_file/plan_sha256 pin changed
  HYBRID_SCOPE_v02_J4959.json      = HYBRID_SCOPE_v01_J4638.json with only the P1:01a prompt_sha256 and the
                                     derived file pins changed, plus provenance/start-reference pins
  PROMPT_CORRECTION_v05_J4959.json = before/after record with every hash

Edits are byte-level text replacements so formatting of the untouched content is preserved exactly.
validate() proves the old->new structural diff is exactly the allowed set. No generation, spend or live call.
Runner/guard code (hybrid_runner_v02.py, prepare_hybrid_v01.py) is not changed and still reads the v01 scope
and v04 plan; repointing it is a code change for the elected Chief (J4679 code-pin gate).
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROW = 'P1:01a'
OLD = 'snaps open a polished brass pocket watch'
NEW = 'holds an already-open polished brass pocket watch, its lid remaining open and steady'
REFS = 'START_REFERENCES_J4950_v02.json'
REFS_SHA = '4bdf2882d4bf4db4a9183384b9ab3d140e65cf94b18daac0cfbdec2f406460da'
REF_IMAGES = {
    'P1:01a': ('04_Generated-Clips/_start_frames_J4950_v02/P1_01a_t1.png', 'c37034fd912d8991e8bd7f3c74082fd24aaa87d7d3657fb1151c26ebdf174439'),
    'P1:01b': ('04_Generated-Clips/_start_frames_J4654_v01/P1_01b_t1.png', '963d63ff729e8048398cbf33676996aee4ced76780d8d09885314562c4b85df4'),
    'P1:02b': ('04_Generated-Clips/_start_frames_J4654_v01/P1_02b_t1.png', '132d16539d6f3dadd935b669594cf3c9e3b4b0724fc9abcc06f842b590563ab9'),
    'P2:03a': ('04_Generated-Clips/_start_frames_J4654_v01/P2_03a_t1.png', '5deb1148ca051f0bded0a5e58908c9122c89874760549f7924db0bdcebf1d821'),
}
PLAN4, PLAN5 = 'PICTURE_PLAN_v04.json', 'PICTURE_PLAN_v05.json'
PART4, PART5 = 'parts/part-01_plates_v04.json', 'parts/part-01_plates_v05.json'
SCOPE1, SCOPE2 = 'HYBRID_SCOPE_v01_J4638.json', 'HYBRID_SCOPE_v02_J4959.json'
CORR = 'PROMPT_CORRECTION_v05_J4959.json'
PLAN_PATH = '02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fsha(rel):
    return sha((HERE / rel).read_bytes())


def text(rel):
    return (HERE / rel).read_text(encoding='utf-8')


def replace_once(src, old, new, count=1):
    if src.count(old) != count:
        raise SystemExit(f'expected {count} occurrence(s) of {old!r}, found {src.count(old)}')
    return src.replace(old, new)


def row(plan, rid):
    return next(r for r in plan['rows'] if r['row_id'] == rid)


def build():
    plan4 = json.loads(text(PLAN4))
    old_prompt = row(plan4, ROW)['prompt']
    new_prompt = replace_once(old_prompt, OLD, NEW)
    old_psha, new_psha = sha(old_prompt.encode()), sha(new_prompt.encode())

    # Plan v05: phrase occurs exactly twice (P1:01a visual + prompt), version label once.
    p5 = replace_once(text(PLAN4), OLD, NEW, count=2)
    p5 = replace_once(p5, '"plan_version": "v04"', '"plan_version": "v05"')
    (HERE / PLAN5).write_text(p5, encoding='utf-8')
    plan5_sha = fsha(PLAN5)

    # Part 01 v05: the prompt phrase, version label, and the derived plan pin.
    b5 = replace_once(text(PART4), OLD, NEW)
    b5 = replace_once(b5, '"plan_version": "v04"', '"plan_version": "v05"')
    b5 = replace_once(b5, f'"plan_file": "{PLAN_PATH}{PLAN4}"', f'"plan_file": "{PLAN_PATH}{PLAN5}"')
    b5 = replace_once(b5, f'"plan_sha256": "{fsha(PLAN4)}"', f'"plan_sha256": "{plan5_sha}"')
    (HERE / PART5).write_text(b5, encoding='utf-8')

    corr = dict(
        job='J4959', film='HOS:011', ref='J4952 elected-Chief ruling (jobs/reviews/J4952/CHIEF_DECISION.md)',
        row_id=ROW, action_before=OLD, action_after=NEW,
        prompt_before=old_prompt, prompt_after=new_prompt,
        prompt_sha256_before=old_psha, prompt_sha256_after=new_psha,
        source_files={PLAN4: fsha(PLAN4), PART4: fsha(PART4), SCOPE1: fsha(SCOPE1)},
        new_files={PLAN5: plan5_sha, PART5: fsha(PART5)},
        start_references=dict(path=REFS, sha256=REFS_SHA, rows={k: dict(path=p, sha256=s) for k, (p, s) in REF_IMAGES.items()}),
        unchanged='locked VO, timing, row boundaries, caps, models, credits, house/Explorer refs, all other 66 prompts, '
                  'parts 02-05, PROMPT_AUDIT_v04.json and every v04/v01 original',
        not_changed_note='sfx field "tick_ink (watch click + soft room tone)" is not part of the motion prompt and is left as locked',
        runner_note='hybrid_runner_v02.py / prepare_hybrid_v01.py are unchanged and still read HYBRID_SCOPE_v01_J4638.json and '
                    'PICTURE_PLAN_v04.json; pointing them at this v02 scope is a code change for the elected Chief (J4679 gate)',
        generation_authorized=False, output_state='PENDING_REVIEW', spend=0,
    )
    (HERE / CORR).write_text(json.dumps(corr, indent=2) + '\n', encoding='utf-8')

    # Scope v02: rows identical except P1:01a prompt_sha256; pins swap plan/part-01 to v05 and add the record.
    s1 = json.loads(text(SCOPE1))
    s2 = json.loads(text(SCOPE1))
    pins = {}
    for k, v in s1['pins'].items():
        if k == PLAN4:
            pins[k] = v
            pins[PLAN5] = plan5_sha
        elif k == PART4:
            pins[PART5] = fsha(PART5)
        else:
            pins[k] = v
    pins[CORR] = fsha(CORR)
    s2['pins'] = pins
    r = next(x for x in s2['rows'] if x['row_id'] == ROW)
    if r['prompt_sha256'] != old_psha:
        raise SystemExit('v01 scope prompt pin does not match the v04 prompt')
    r['prompt_sha256'] = new_psha
    s2['supersedes'] = dict(path=SCOPE1, sha256=fsha(SCOPE1), job='J4638')
    s2['correction'] = dict(job='J4959', record=CORR, row_id=ROW, prompt_sha256_before=old_psha, prompt_sha256_after=new_psha)
    s2['start_references'] = dict(path=REFS, sha256=REFS_SHA)
    (HERE / SCOPE2).write_text(json.dumps(s2, indent=2) + '\n', encoding='utf-8')


def diff(a, b, path=''):
    out = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a:
                out.append(f'{path}/{k} ADDED')
            elif k not in b:
                out.append(f'{path}/{k} REMOVED')
            else:
                out += diff(a[k], b[k], f'{path}/{k}')
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            tag = x.get('row_id', x.get('id', i)) if isinstance(x, dict) else i
            out += diff(x, y, f'{path}[{tag}]')
    elif a != b:
        out.append(f'{path} CHANGED')
    return out


def validate():
    ok = True

    def check(cond, msg):
        nonlocal ok
        print(('PASS ' if cond else 'FAIL ') + msg)
        ok &= bool(cond)

    corr = json.loads(text(CORR))
    plan4, plan5 = json.loads(text(PLAN4)), json.loads(text(PLAN5))
    d = diff(plan4, plan5)
    check(d == [f'/plan_version CHANGED', f'/rows[{ROW}]/prompt CHANGED', f'/rows[{ROW}]/visual CHANGED'], f'plan v04->v05 diff {d}')
    for f in ('prompt', 'visual'):
        check(row(plan4, ROW)[f].replace(OLD, NEW) == row(plan5, ROW)[f] and OLD not in row(plan5, ROW)[f], f'plan {f}: only the action phrase')
    b4, b5 = json.loads(text(PART4)), json.loads(text(PART5))
    d = diff(b4, b5)
    check(d == ['/plan_file CHANGED', '/plan_sha256 CHANGED', '/plan_version CHANGED', f'/plates[{ROW}]/prompt CHANGED'], f'part-01 v04->v05 diff {d}')
    check(b5['plan_sha256'] == fsha(PLAN5) and b5['plan_file'].endswith(PLAN5), 'part-01 v05 pins plan v05')
    plate = next(p for p in b5['plates'] if p['row_id'] == ROW)
    check(plate['prompt'] == row(plan5, ROW)['prompt'], 'board prompt == plan prompt')
    check(sha(plate['prompt'].encode()) == corr['prompt_sha256_after'], 'prompt hash matches record')
    s1, s2 = json.loads(text(SCOPE1)), json.loads(text(SCOPE2))
    d = diff(s1, s2)
    want = sorted(['/correction ADDED', '/start_references ADDED', '/supersedes ADDED', f'/pins/{CORR} ADDED',
                   f'/pins/{PLAN5} ADDED', f'/pins/{PART5} ADDED', f'/pins/{PART4} REMOVED', f'/rows[{ROW}]/prompt_sha256 CHANGED'])
    check(sorted(d) == want, f'scope v01->v02 diff {d}')
    check(s2['rows'][[r['row_id'] for r in s2['rows']].index(ROW)]['prompt_sha256'] == corr['prompt_sha256_after'], 'scope row pin == new prompt hash')
    for rel, h in s2['pins'].items():
        check(fsha(rel) == h, f'scope pin {rel}')
    check(s2['supersedes']['sha256'] == fsha(SCOPE1), 'scope v02 pins v01 original')
    # Every other moving row prompt hash still matches plan v05 prompts.
    p5 = {r['row_id']: r['prompt'] for r in plan5['rows']}
    check(all(sha(p5[r['row_id']].encode()) == r['prompt_sha256'] for r in s2['rows']), 'all scope prompt hashes match plan v05')
    check(fsha(REFS) == REFS_SHA, f'{REFS} sha256 {REFS_SHA}')
    refs = json.loads(text(REFS))
    check(refs == {k: dict(path=p, sha256=s) for k, (p, s) in REF_IMAGES.items()}, 'four start-reference paths/hashes unchanged')
    check(s2['generation_authorized'] is False and all(r['output_state'] == 'PENDING_REVIEW' for r in s2['rows']), 'no generation; outputs PENDING_REVIEW')
    for rel, h in corr['source_files'].items():
        check(fsha(rel) == h, f'original preserved {rel}')
    return ok


if __name__ == '__main__':
    if sys.argv[1:] == ['build']:
        build()
    sys.exit(0 if validate() else 1)
