#!/usr/bin/env python3
"""J5747: copy the corrected Morton P3:06a v02 still to the NAS (sha-verified) and write the record into a HOS worktree."""
import hashlib, json, shutil, sys, time
from pathlib import Path
WT = Path(sys.argv[1]); J = Path.home() / '_desk/J5747'
G = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips')
NAS = G / 'J5747_morton_entry_v02'
EV = J / 'evidence'; REC = WT / 'jobs/reviews/J5747'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
NAS.mkdir(parents=True, exist_ok=True); REC.mkdir(parents=True, exist_ok=True)
plan = json.loads((EV / 'PLAN.json').read_text()); r = plan['rows'][0]; t = 'P3_06a'
B = json.loads((J / 'BRIEFS_v02.json').read_text())['rows'][0]
rec = json.loads((EV / f'{t}.receipt.json').read_text()); src = Path(rec['dest']); assert sha(src) == rec['sha256']
dst = NAS / src.name
if dst.exists(): assert sha(dst) == rec['sha256'], dst
else: shutil.copy2(src, dst)
assert sha(dst) == rec['sha256'] and dst.stat().st_size == rec['bytes'], dst
ce = json.loads((EV / f'{t}.create_evidence.json').read_text()); att = json.loads((EV / f'{t}.attempt.json').read_text()); a = rec['attribution']
pu = json.loads((EV / 'preupload_1.json').read_text())
prev = G / 'J5730_sibling_starts_v01/P3_06a_start_v01.png'
drv = J / 'scripts/still_driver.py'; acc = J / 'scripts/still_driver.accepted_9822355d.py'
ast_check = json.loads((J / 'AST_CHECK.json').read_text())
row = dict(row_id='P3:06a', status=rec['status'], file=src.name, sha256=rec['sha256'], bytes=rec['bytes'], size=rec['size'],
    nas_path=str(dst), nas_sha256_verified=True, mini_scratch_path=str(src),
    replaces=dict(file=prev.name, dir='J5730_sibling_starts_v01', sha256=sha(prev), kept=True, j5746_verdict='FIX (opaque flared terminal; reads as exiting)', used_as_input=False),
    anchor=dict(row='P3:05a', sha256=rec['anchor_sha256_attached'], attached_as='Image 3 (character continuity)', preupload_gallery_id=pu['new_gallery_ids'], preupload_creates=0),
    replaced_clauses=B['replaced'], continuity_clause=B['continuity_clause'], wrapper_line1=B['wrapper_line1'], wrapper_line1_replaced=B['wrapper_line1_replaced'],
    brief=B['brief'], brief_sha256=B['brief_sha256'], prompt=att['prompt'], prompt_sha256=att['prompt_sha256'],
    v02_used_window_s=B['v02_used_window_s'], v02_source_sha256=B['v02_source_sha256'],
    generation=dict(media_id=a['media_id'], edit_url=a['edit_url'], flow_label=a.get('label'), pre_create_gallery_ids=a['pre_n'], post_create_gallery_ids=a['post_n'],
        new_media_ids=a['new_ids'], tile_reencode_equals_saved=a['tile_reencoded_sha256'] == rec['sha256'], detail_prompt_exact=a['prompt_exact']),
    create_read=dict(read_at=ce['read_at'], **{k: ce['ui'].get(k) for k in ('models', 'outputs', 'aspects', 'qualities', 'prices', 'balances', 'ultra', 'account_verified', 'account_sha256', 'unknown_controls', 'create_count', 'entitlement_read_at', 'settings_read_at')}),
    shared_accounting_before_create=rec['accounting_before_create'], balance_before=rec['balance_before'], balance_after=rec['balance_after'],
    credits=0, takes=1, retries=0, generated_at=rec['at'])
out = dict(job='J5747', ruling='OWB jobs/reviews/J5730 REVIEW.md + STILL_DECISIONS.json + CORRECTION_BRIEF.md (J5746, OWB PR1963)',
    code_acceptance='HOS jobs/reviews/J5748/CHIEF_ACCEPTANCE_BINDING.json (PR #1078): still_driver.py 9822355d...',
    producer='claudecode', reviewer='independent Codex/non-producer (pending)', accepted=False,
    driver=dict(accepted_file='still_driver.accepted_9822355d.py', accepted_sha256=sha(acc), run_file='still_driver.py', run_sha256=sha(drv),
        diff='DRIVER_CONFIG_DIFF.patch: paths, ROWS=P3:06a, submit env, reservation label, extra prior dirs; NON-CONFIG for reviewer: anchor slot (load_rows carries anchor, make_still gets house refs + anchor with exact_ref_count=True, attempt/receipt record anchor sha), prompt_for returns the BRIEFS_v02 full_prompt verbatim (hash-pinned), style_refs order asserted, detail-prompt slice starts at THREE ATTACHED IMAGES',
        ast_check=ast_check),
    manifest_sha256=plan['manifest_sha256'], base_route=plan['base'], base_route_sha256=plan['base_sha256'], style_refs=plan['style_refs'], prior_stills_staged_for_duplicate_check=plan['prior_staged'],
    l0018234='cached, visual comparison only, not attached', archive_reference_pixels_attached=False, paint_patch=False, video_generated=False,
    creates_total=1, credits_total=0, gbp=0, rows=[row], written_at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
(REC / 'STILLS_RECORD.json').write_text(json.dumps(out, indent=1) + '\n')
for f in ('scripts/still_driver.py', 'scripts/still_driver.accepted_9822355d.py', 'scripts/attrib.py', 'scripts/preupload.py', 'scripts/publish.py', 'BRIEFS_v02.json', 'mkbrief.py', 'patch_driver.py', 'ast_check.py', 'AST_CHECK.json', 'DRIVER_CONFIG_DIFF.patch',
          'evidence/PLAN.json', 'evidence/run_P3_06a.log', 'evidence/preupload_1.json', f'evidence/{t}.receipt.json', f'evidence/{t}.create_evidence.json', f'evidence/{t}.attempt.json',
          f'evidence/{t}.attribution.json', f'evidence/{t}.pre_ids.json', f'evidence/{t}.pre_create_accounting.json'):
    shutil.copy2(J / f, REC / Path(f).name)
print('published', dst, rec['sha256'])
