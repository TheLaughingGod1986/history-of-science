#!/usr/bin/env python3
"""J5752: copy the four guide-assisted v03 stills to the NAS (sha-verified) and write records into a HOS worktree."""
import hashlib, json, shutil, sys, time
from pathlib import Path
WT = Path(sys.argv[1]); J = Path.home() / '_desk/J5752'
NAS = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5752_guided_stills_v03')
EV = J / 'evidence'; REC = WT / 'jobs/reviews/J5752'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
NAS.mkdir(parents=True, exist_ok=True); REC.mkdir(parents=True, exist_ok=True)
plan = json.loads((EV / 'PLAN.json').read_text()); rows = []
for r in plan['rows']:
    t = r['row_id'].replace(':', '_'); rp = EV / f'{t}.receipt.json'
    rec = json.loads(rp.read_text()); src = Path(rec['dest']); assert sha(src) == rec['sha256']
    dst = NAS / src.name
    if dst.exists(): assert sha(dst) == rec['sha256'], dst
    else: shutil.copy2(src, dst); assert sha(dst) == rec['sha256'], dst
    ce = json.loads((EV / f'{t}.create_evidence.json').read_text()); att = json.loads((EV / f'{t}.attempt.json').read_text()); a = rec['attribution']
    rows.append(dict(row_id=r['row_id'], status=rec['status'], file=src.name, sha256=rec['sha256'], bytes=rec['bytes'], size=rec['size'],
        nas_path=str(dst), nas_sha256_verified=True, mini_scratch_path=str(src),
        clean_guide_v02=dict(sha256=r['anchor_sha256'], attached_file=Path(r['anchor_file']).name, attached_as='third prompt image input (after two house style refs); geometry/composition reference only'),
        brief=r['brief'], brief_sha256=r['brief_sha256'], prompt=att['prompt'], prompt_sha256=att['prompt_sha256'],
        generation=dict(media_id=a['media_id'], edit_url=a['edit_url'], flow_label=a['label'], pre_create_gallery_ids=a['pre_n'], post_create_gallery_ids=a['post_n'],
                        tile_reencode_equals_saved=a['tile_reencoded_sha256'] == rec['sha256'], detail_prompt_exact=a['prompt_exact']),
        create_read=dict(read_at=ce['read_at'], **{k: ce['ui'].get(k) for k in ('models', 'outputs', 'aspects', 'qualities', 'prices', 'balances', 'ultra', 'account_sha256', 'entitlement_read_at', 'settings_read_at')}),
        shared_accounting_before_create=rec.get('accounting_before_create'), balance_before=rec['balance_before'], balance_after=rec['balance_after'],
        credits=0, takes=1, retries=0, generated_at=rec['at']))
    for f in (rp, EV / f'{t}.create_evidence.json', EV / f'{t}.attempt.json', EV / f'{t}.attribution.json', EV / f'{t}.pre_ids.json', EV / f'{t}.pre_create_accounting.json'):
        shutil.copy2(f, REC / f.name)
bm = {x['row_id']: x for x in json.loads((J / 'BRIEFS_v01.json').read_text())['rows']}
for x in rows: x['v02_prompt_sha256'] = bm[x['row_id']]['v02_prompt_sha256']; x['suffix'] = bm[x['row_id']]['suffix']
out = dict(job='J5752', ruling='OWB jobs/reviews/J5737 CHIEF_REVIEW.md + NEXT_STILLS_BRIEF.md (Codex acting Chief; PR1976 merged fb3d8f9b)', producer='claudecode', reviewer='independent non-producer Chief (pending)', accepted=False,
    prompts_source='OWB PR1959 head 848565a1 jobs/reviews/J5737/PROMPTS_v02.json sha256 8e21836adff1a820daa56950aea827d1c1c710002e31b2373ff89cb485be01fd',
    guides_bound={x['row_id']: x['anchor_sha256'] for x in bm.values()}, labelled_guides_attached=False,
    guide_preupload='preupload_1.json: four CLEAN v02 guides uploaded to the HOS Flow library with NO Create before the first pre-Create snapshot (gallery 36 -> 40, chips cleared to 0, balance 9930 -> 9930), so they sit in every pre_ids snapshot and cannot be attributed as outputs.',
    prompt_note='House still_prompt prefix (base route, unchanged) says the attached stills are for look only; each brief is the literal v02 prompt plus the Chief literal schematic instruction, which names the supplied schematic as placement/contact only. Reviewer: check whether the model honoured the guide and whether any schematic mark leaked.',
    receipt_code='Pre-Create accounting receipt = J5754 persist_pre_create (HOS PR1060 head e5afdfee, driver df213a8e), copied byte-identical; NOT yet independently accepted (J5748 open). J5752 brief did not gate on it; flagged for the reviewer.',
    attribution_method='J5729 method unchanged: full virtual-scrolled gallery media-ID snapshot before arming; guard refuses Create on an unknown visible id; exactly one new media id after Create; its =s0 re-encode equals the saved PNG byte for byte; Flow detail prompt equals the submitted prompt; output hashed against all prior J5711/J5717/J5718/J5729/J5730 stills.',
    manifest_sha256=plan['manifest_sha256'], base_route=plan['base'], base_route_sha256=plan['base_sha256'], style_refs=plan['style_refs'], archive_reference_pixels_attached=False,
    picture_pass=False, video_generated=False, creates_total=len(rows), credits_total=0, gbp=0, rows=rows, written_at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
(REC / 'STILLS_RECORD.json').write_text(json.dumps(out, indent=1) + '\n')
for f in ('scripts/still_driver.py', 'scripts/attrib.py', 'scripts/preupload.py', 'scripts/publish.py', 'BRIEFS_v01.json', 'mkbriefs.py', 'evidence/run1.log', 'evidence/PLAN.json', 'evidence/preupload_1.json', 'PROMPTS_v02.json', 'evidence/sheet.png'):
    if (J / f).exists(): shutil.copy2(J / f, REC / Path(f).name)
print(len(rows), 'stills published to', NAS)
