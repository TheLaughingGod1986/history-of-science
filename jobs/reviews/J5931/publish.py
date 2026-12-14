#!/usr/bin/env python3
"""J5931: copy the three guide-assisted v05 stills to the NAS (sha-verified) and write records into a HOS worktree."""
import hashlib, json, shutil, sys, time
from pathlib import Path
WT = Path(sys.argv[1]); J = Path.home() / '_desk/J5931'
NAS = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5931_guided_stills_v05')
EV = J / 'evidence'; REC = WT / 'jobs/reviews/J5931'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
NAS.mkdir(parents=True, exist_ok=True); REC.mkdir(parents=True, exist_ok=True)
CHK = {'P4:08a': 'FIX (#2 column reads as two shafts with a dark central seam; #4 right knee unclear)', 'P4:09a': 'FIX (#2 column reads as two lobes with a dark central seam)', 'P5:15a': 'FIX (#5 spray fades mid-air over the back bench; does not land in the tray)'}
plan = json.loads((EV / 'PLAN.json').read_text()); rows = []
for r in plan['rows']:
    t = r['row_id'].replace(':', '_'); rp = EV / f'{t}.receipt.json'
    rec = json.loads(rp.read_text()); src = Path(rec['dest']); assert sha(src) == rec['sha256']
    dst = NAS / src.name
    if dst.exists(): assert sha(dst) == rec['sha256'], dst
    else: shutil.copy2(src, dst); assert sha(dst) == rec['sha256'], dst
    ce = json.loads((EV / f'{t}.create_evidence.json').read_text()); att = json.loads((EV / f'{t}.attempt.json').read_text()); a = rec['attribution']
    rows.append(dict(row_id=r['row_id'], status=rec['status'], producer_check=CHK[r['row_id']], file=src.name, sha256=rec['sha256'], bytes=rec['bytes'], size=rec['size'],
        nas_path=str(dst), nas_sha256_verified=True, mini_scratch_path=str(src),
        clean_guide_v04=dict(sha256=r['anchor_sha256'], attached_file=Path(r['anchor_file']).name, attached_as='third prompt image input (after two house style refs); geometry/composition reference only'),
        brief=r['brief'], brief_sha256=r['brief_sha256'], prompt=att['prompt'], prompt_sha256=att['prompt_sha256'],
        generation=dict(media_id=a['media_id'], edit_url=a['edit_url'], flow_label=a['label'], pre_create_gallery_ids=a['pre_n'], post_create_gallery_ids=a['post_n'],
                        tile_reencode_equals_saved=a['tile_reencoded_sha256'] == rec['sha256'], detail_prompt_exact=a['prompt_exact']),
        create_read=dict(read_at=ce['read_at'], **{k: ce['ui'].get(k) for k in ('models', 'outputs', 'aspects', 'qualities', 'prices', 'balances', 'ultra', 'account_sha256', 'entitlement_read_at', 'settings_read_at')}),
        shared_accounting_before_create=rec.get('accounting_before_create'), balance_before=rec['balance_before'], balance_after=rec['balance_after'],
        credits=0, takes=1, retries=0, generated_at=rec['at']))
    for f in (rp, EV / f'{t}.create_evidence.json', EV / f'{t}.attempt.json', EV / f'{t}.attribution.json', EV / f'{t}.pre_ids.json', EV / f'{t}.pre_create_accounting.json'):
        shutil.copy2(f, REC / f.name)
PJ = json.loads((J / 'PROMPTS_v04.json').read_text()); bm = {x['row_id']: x for x in PJ['rows']}
for x in rows: x['resolved_full_prompt_sha256'] = bm[x['row_id']]['resolved_full_prompt_sha256']; x['prompt_sent_equals_resolved_full_prompt'] = x['prompt'] == bm[x['row_id']]['resolved_full_prompt']
out = dict(job='J5931', ruling='HOS jobs/reviews/J5921 CHIEF_REVIEW.md + GUIDE_DECISION.json (gemini elected acting Chief, independent non-producer; HOS PR1099 merged): ACCEPT_ALL_THREE_V04_GUIDES_AND_PROMPTS, KEEP_CANONICAL_3_CHIP_ORDER', excluded_rows={'P5:07b': 'ACCEPTED KEEP_START_ONLY 5f9d1ba7 (J5895 / HOS PR1095); not touched'}, picture_authority='HOS 011 picture work commissioned by the J5921 Chief ruling (20:27Z 14 Dec); no record revokes it; VO, assembly, J4643/J4644/J5668/J5669/J5678/J5717/J5729/J5924 and Ben holds untouched', producer='claudecode', reviewer='independent non-producer Chief (pending)', accepted=False,
    prompts_source='HOS PR1096 head 1b6b6f9ecc970baef785fd338cf209e803a8702f jobs/reviews/J5921/PROMPTS_v04.json sha256 083569177854d4f45b6b05d4a20ee8189920f6df2ce7b84b8b45654cb8b0265f; GUIDES_v04.json 709c590d4aa70a74c1074091f4529aa6fa3ddebd4e432675c80f25ac0f66e24f; clean guides copied from NAS J5921_geometry_guides_v04', guided_style_lock_sha256=PJ['guided_style_lock_sha256'], chief_suffix_sha256=PJ['chief_suffix_sha256'],
    guides_bound={x['row_id']: x['clean_guide_sha256'] for x in bm.values()}, labelled_guides_attached=False,
    guide_preupload='preupload_1.json: three CLEAN v04 guides uploaded to the HOS Flow library with NO Create before the first pre-Create snapshot, so they sit in every pre_ids snapshot and cannot be attributed as outputs.',
    prompt_note='Each Create sent the literal PROMPTS_v04.json resolved_full_prompt verbatim (guided_style_lock f64f0247 + row prompt + verbatim J5737 suffix 15a9bea3); the base still_prompt house wrapper was NOT applied. Attachment order: 04_sunny_window_v01.jpg, 10_mint_jar_v01.jpg, <row>_guide_clean_v04.png.',
    receipt_code='Pre-Create accounting receipt code = J5754 persist_pre_create copied byte-identical from the J5752/J5895 driver; J5748/J5754/HOS PR1060 remain open; this commission does not accept, modify or depend on them.',
    attribution_method='J5729 method unchanged (detail-prompt slice starts at THREE ATTACHED IMAGES): full virtual-scrolled gallery media-ID snapshot before arming; guard refuses Create on an unknown visible id; exactly one new media id after Create; its =s0 re-encode equals the saved PNG byte for byte; Flow detail prompt equals the submitted prompt; output hashed against every PNG in every prior HOS 011 NAS 04_Generated-Clips folder (164 files, incl. J5752_guided_stills_v03 and J5895_guided_stills_v04), staged under _prior_J5711_to_J5924.',
    manifest_sha256=plan['manifest_sha256'], base_route=plan['base'], base_route_sha256=plan['base_sha256'], style_refs=plan['style_refs'], archive_reference_pixels_attached=False,
    picture_pass=False, video_generated=False, creates_total=len(rows), credits_total=0, gbp=0, rows=rows, written_at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
(REC / 'STILLS_RECORD.json').write_text(json.dumps(out, indent=1) + '\n')
for f in ('scripts/still_driver.py', 'scripts/attrib.py', 'scripts/preupload.py', 'scripts/publish.py', 'evidence/PLAN.json', 'evidence/preupload_1.json', 'PROMPTS_v04.json', 'CHECKS_v04.md', 'evidence/sheet.png', 'CHECK_v05.md', 'scripts/reload.py'):
    if (J / f).exists(): shutil.copy2(J / f, REC / Path(f).name)
print(len(rows), 'stills published to', NAS)
