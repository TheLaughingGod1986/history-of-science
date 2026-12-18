#!/usr/bin/env python3
"""J5953: copy the single guide-assisted P4:09a v06 still to the NAS (sha-verified) and write records into a HOS worktree."""
import hashlib, json, shutil, sys, time
from pathlib import Path
WT = Path(sys.argv[1]); J = Path.home() / '_desk/J5953'
NAS = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5953_guided_stills_v06')
EV = J / 'evidence'; REC = WT / 'jobs/reviews/J5953'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
NAS.mkdir(parents=True, exist_ok=True); REC.mkdir(parents=True, exist_ok=True)
CHK = {'P4:09a': 'FIX (producer look, not acceptance: #4 the viewer-LEFT knee rises to a crest at y~266 px (sky-mask top at x 545-560), above the viewer-RIGHT lap behind the youth\'s hanging arm (~y 290 px); knees read level or left-high. #1 capital, #2 fused figure-8 column with shaded crease and no gap/slit/base, #3 slab, #5 youth, #6 hands, #7 framing, #8 no leakage look right; left elbow is tucked)'}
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
        clean_guide_v05=dict(sha256=r['anchor_sha256'], attached_file=Path(r['anchor_file']).name, attached_as='third prompt image input (after two house style refs); geometry/composition reference only'),
        brief=r['brief'], brief_sha256=r['brief_sha256'], prompt=att['prompt'], prompt_sha256=att['prompt_sha256'],
        generation=dict(media_id=a['media_id'], edit_url=a['edit_url'], flow_label=a['label'], pre_create_gallery_ids=a['pre_n'], post_create_gallery_ids=a['post_n'],
                        tile_reencode_equals_saved=a['tile_reencoded_sha256'] == rec['sha256'], detail_prompt_exact=a['prompt_exact']),
        create_read=dict(read_at=ce['read_at'], **{k: ce['ui'].get(k) for k in ('models', 'outputs', 'aspects', 'qualities', 'prices', 'balances', 'ultra', 'account_sha256', 'entitlement_read_at', 'settings_read_at')}),
        shared_accounting_before_create=rec.get('accounting_before_create'), balance_before=rec['balance_before'], balance_after=rec['balance_after'],
        credits=0, takes=1, retries=0, generated_at=rec['at']))
    for f in (rp, EV / f'{t}.create_evidence.json', EV / f'{t}.attempt.json', EV / f'{t}.attribution.json', EV / f'{t}.pre_ids.json', EV / f'{t}.pre_create_accounting.json'):
        shutil.copy2(f, REC / f.name)
PJ = json.loads((J / 'PROMPTS_v05.json').read_text()); bm = {x['row_id']: x for x in PJ['rows']}
for x in rows: x['resolved_full_prompt_sha256'] = bm[x['row_id']]['resolved_full_prompt_sha256']; x['prompt_sent_equals_resolved_full_prompt'] = x['prompt'] == bm[x['row_id']]['resolved_full_prompt']
out = dict(job='J5953', authority='Chief-authorised (codex, added J5953 00:35Z 15 Dec) follow-up to J5932, HOS PR #1112 and the desk ruling replying to 7717974140: SINGLE ROW P4:09a, 1 Create max, 0 retries, 0 credits, GBP 0, no video',
    excluded_rows={'P5:07b': 'ACCEPTED KEEP_START_ONLY 5f9d1ba7; not touched', 'P4:08a': 'ACCEPTED KEEP_START_ONLY f622d648; not touched', 'P5:15a': 'ACCEPTED KEEP_START_ONLY a7c33f14; not touched'},
    never_attached=['P4_09a_still_v04.png fd8b27fd', 'P4_09a_still_v05.png 5d43fec6', 'labelled guide a26cf759', 'archive photographs'],
    producer='claudecode', reviewer='independent non-producer (pending)', accepted=False,
    prompts_source='NAS 04_Generated-Clips/J5932_geometry_guides_v05/PROMPTS_v05.json sha256 1048a7f4651836ca8e75a5afeff3c87351bbf893af4320da87aba248d880ba55; clean guide P4_09a_guide_clean_v05.png e20b07f6 copied from the same NAS folder',
    guided_style_lock_sha256=PJ['guided_style_lock_sha256'], chief_suffix_sha256=PJ['chief_suffix_sha256'],
    guides_bound={x['row_id']: x['clean_guide_sha256'] for x in bm.values()}, labelled_guides_attached=False,
    chips_canonical_order=[['04_sunny_window_v01.jpg', 'cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45'], ['10_mint_jar_v01.jpg', '311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720'], ['P4_09a_guide_clean_v05.png', 'e20b07f645fa07e139554e3b63e9469921f99a83aea8e0206538831343bd4578']],
    guide_preupload='preupload_1.json: the CLEAN v05 guide uploaded to the HOS Flow library with NO Create (1 new gallery id bf96b647, balance 9980 -> 9980) before the pre-Create snapshot, so it cannot be attributed as an output.',
    prompt_note='The Create sent the literal PROMPTS_v05.json resolved_full_prompt verbatim (sha256 ae18a64c; guided_style_lock f64f0247 + row prompt + verbatim J5737 suffix 15a9bea3); no house wrapper.',
    driver='J5931 still_driver.py copied, config-only edits (DRIVER_CONFIG_DIFF.patch; AST_CHECK.json: 16/19 top-level functions byte-identical incl. _sync_fd/_sync_dir/ensure_durable_dir/durable_new_file/persist_pre_create/gated_create/recovery_check/prompt_for/style_refs/stage_prior; load_rows/dry_run/submit differ only in v05 guide name, v06 output name and reservation label). SharedFlowAccounting lock + durable J5754 pre-Create receipt used unchanged.',
    attribution_method='J5729 method unchanged: full gallery media-ID snapshot before arming; guard refuses Create on an unknown visible id; exactly one new media id; its =s0 re-encode equals the saved PNG byte for byte; Flow detail prompt equals the submitted prompt; output hashed against every PNG in every prior HOS 011 NAS 04_Generated-Clips folder (174 files, incl. J5895_guided_stills_v04 fd8b27fd and J5931_guided_stills_v05 5d43fec6).',
    manifest_sha256=plan['manifest_sha256'], base_route=plan['base'], base_route_sha256=plan['base_sha256'], style_refs=plan['style_refs'], archive_reference_pixels_attached=False,
    picture_pass=False, keep=False, video_generated=False, status_json_touched=False, creates_total=len(rows), retries=0, credits_total=0, gbp=0, rows=rows, written_at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
(REC / 'STILLS_RECORD.json').write_text(json.dumps(out, indent=1) + '\n')
for f in ('scripts/still_driver.py', 'scripts/attrib.py', 'scripts/preupload.py', 'scripts/publish.py', 'evidence/PLAN.json', 'evidence/preupload_1.json', 'PROMPTS_v05.json', 'CHECKS_v05.md', 'evidence/sheet.png', 'CHECK_v06.md', 'scripts/reload.py', 'AST_CHECK.json', 'DRIVER_CONFIG_DIFF.patch', 'crops/grid.png', 'crops/column.png'):
    if (J / f).exists(): shutil.copy2(J / f, REC / Path(f).name)
print(len(rows), 'stills published to', NAS)
