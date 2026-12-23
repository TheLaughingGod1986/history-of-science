#!/usr/bin/env python3
"""J5945: copy the P3:08b v04 final descendant start still to the NAS (sha-verified) and write the record into a HOS worktree."""
import hashlib, json, shutil, sys, time
from pathlib import Path
WT = Path(sys.argv[1]); J = Path.home() / '_desk/J5945'
G = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips')
NAS = G / 'J5945_p3_08b_v04'
EV = J / 'evidence'; REC = WT / 'jobs/reviews/J5945'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
NAS.mkdir(parents=True, exist_ok=True); REC.mkdir(parents=True, exist_ok=True)
plan = json.loads((EV / 'PLAN.json').read_text())
pu = json.loads((EV / 'preupload_2.json').read_text())
anc = G / 'J5905_p3_06b_v02/P3_06b_start_v02.png'; anc8 = G / 'J5920_abbott_descendants_v02/P3_08a_start_v02.png'
rows = []
for B in json.loads((J / 'BRIEFS_v04.json').read_text())['rows']:
    t = B['row_id'].replace(':', '_')
    rec = json.loads((EV / f'{t}.receipt.json').read_text()); src = Path(rec['dest']); assert sha(src) == rec['sha256']
    dst = NAS / src.name
    if dst.exists(): assert sha(dst) == rec['sha256'], dst
    else: shutil.copy2(src, dst)
    assert sha(dst) == rec['sha256'] and dst.stat().st_size == rec['bytes'], dst
    ce = json.loads((EV / f'{t}.create_evidence.json').read_text()); att = json.loads((EV / f'{t}.attempt.json').read_text()); a = rec['attribution']
    drv = J / 'scripts/still_driver.py'; acc = J / 'scripts/still_driver.accepted_9822355d.py'
    ast_check = json.loads((J / 'AST_CHECK.json').read_text())
    row = dict(row_id=B['row_id'], status=rec['status'], file=src.name, sha256=rec['sha256'], bytes=rec['bytes'], size=rec['size'],
        nas_path=str(dst), nas_sha256_verified=True, mini_scratch_path=str(src),
        replaces=B['replaces'], rejected_v01_nas_sha256_now=sha(G / 'J5924_p3_08b_v01/P3_08b_start_v01.png'), rejected_v02_nas_sha256_now=sha(G / 'J5941_p3_08b_v02/P3_08b_start_v02.png'), rejected_v03_nas_sha256_now=sha(G / 'J5943_p3_08b_v03/P3_08b_start_v03.png'), first_version=False, version='v04',
        anchors=[dict(row='P3:06b', slot='Image 3', file='J5905_p3_06b_v02/P3_06b_start_v02.png', nas_sha256_now=sha(anc), nas_untouched=sha(anc)==rec['extra_refs_attached'][0]),
                 dict(row='P3:08a', slot='Image 4', file='J5920_abbott_descendants_v02/P3_08a_start_v02.png', nas_sha256_now=sha(anc8), nas_untouched=sha(anc8)==rec['extra_refs_attached'][1]==rec['anchor_sha256_attached'])],
        preupload_gallery_ids=pu['new_gallery_ids'], preupload_creates=0,
        attached_images=['Image 1: 04_sunny_window_v01.jpg (house look only)', 'Image 2: 10_mint_jar_v01.jpg (house look only)'] + [f"{x['slot']}: {x['role']} ({x['sha256']})" for x in B['extra_refs']],
        extra_refs_attached=rec['extra_refs_attached'], exact_ref_count=True, n_images=B['n_images'],
        replaced_clauses=B['replaced'], appended_clauses=B['appended'], wrapper_line1=B['wrapper_line1'], prompt_v03_sha256=B['prompt_v03_sha256'],
        brief=B['brief'], brief_sha256=B['brief_sha256'], prompt=att['prompt'], prompt_sha256=att['prompt_sha256'],
        v02_used_window_s=B['v02_used_window_s'], v02_source_sha256=B['v02_source_sha256'],
        generation=dict(media_id=a['media_id'], edit_url=a['edit_url'], flow_label=a.get('label'), pre_create_gallery_ids=a['pre_n'], post_create_gallery_ids=a['post_n'],
            new_media_ids=a['new_ids'], tile_reencode_equals_saved=a['tile_reencoded_sha256'] == rec['sha256'], detail_prompt_exact=a['prompt_exact']),
        create_read=dict(read_at=ce['read_at'], **{k: ce['ui'].get(k) for k in ('models', 'outputs', 'aspects', 'qualities', 'prices', 'balances', 'ultra', 'account_verified', 'account_sha256', 'unknown_controls', 'create_count', 'entitlement_read_at', 'settings_read_at')}),
        shared_accounting_before_create=rec['accounting_before_create'], balance_before=rec['balance_before'], balance_after=rec['balance_after'],
        credits=0, takes=1, retries=0, generated_at=rec['at'])
    rows.append(row)
out = dict(job='J5945', ruling='HOS jobs/reviews/J5943/CHIEF_REVIEW.md + STILL_DECISION.json (PR #1108, origin/main 1112715a): P3:08b v03 d3057360 FIX; ONLY P3:08b v04 commissioned (1 Create, 0 retries, 0 credits) with mirrored wide shot (seated Abbott LEFT looking away, Warren CENTRE-RIGHT three-quarter front-right), compact linen compress, all-adult-male gallery (no "taped")',
    code_acceptance='HOS jobs/reviews/J5748/CHIEF_ACCEPTANCE_BINDING.json (PR #1078): still_driver.py 9822355d...',
    producer='claudecode', reviewer='independent Codex/non-producer (pending)', accepted=False,
    driver=dict(accepted_file='still_driver.accepted_9822355d.py', accepted_sha256=sha(acc), run_file='still_driver.py', run_sha256=sha(drv),
        diff='DRIVER_CONFIG_DIFF.patch: J5943 kit re-pointed to J5945 paths/env/label/BRIEFS_v04, new prompt pin b615761d, output J5945_p3_08b_v04/P3_08b_start_v04.png (accepted default _start_v02 renamed to _start_v04 in 2 places, so dry_run differs by that filename only), prior duplicate-byte dirs = J5924 list + every other HOS 011 04_Generated-Clips folder with PNGs (incl. J5924_p3_08b_v01, J5941_p3_08b_v02 and J5943_p3_08b_v03, all asserted); NON-CONFIG for reviewer (J5912/J5920/J5924/J5941 kit, unchanged logic): per-row extra-ref slot (4 images, exact_ref_count=True), no-Explorer assert on brief AND full_prompt, prompt_for returns BRIEFS_v04 full_prompt verbatim (hash-pinned), style_refs order asserted, detail-prompt slice at FOUR ATTACHED IMAGES; 13 shared guard functions AST-identical',
        ast_check=ast_check),
    manifest_sha256=plan['manifest_sha256'], base_route=plan['base'], base_route_sha256=plan['base_sha256'], style_refs=plan['style_refs'], prior_stills_staged_for_duplicate_check=plan['prior_staged'],
    archive_reference_pixels_attached=False, paint_patch=False, video_generated=False,
    creates_total=1, credits_total=0, gbp=0, rows=rows, written_at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
(REC / 'STILLS_RECORD.json').write_text(json.dumps(out, indent=1) + '\n')
for f in ('scripts/still_driver.py', 'scripts/still_driver.accepted_9822355d.py', 'scripts/attrib.py', 'scripts/preupload.py', 'scripts/publish.py', 'BRIEFS_v04.json', 'mkbrief.py', 'patch_driver.py', 'ast_check.py', 'AST_CHECK.json', 'DRIVER_CONFIG_DIFF.patch',
          'evidence/PLAN.json', 'evidence/run_submit.log', 'PRODUCER_CHECK.md', 'evidence/preupload_2.json') + tuple(
          f'evidence/{t}.{k}' for t in ('P3_08b',) for k in ('receipt.json', 'create_evidence.json', 'attempt.json', 'attribution.json', 'pre_ids.json', 'pre_create_accounting.json')):
    shutil.copy2(J / f, REC / Path(f).name)
print('published', NAS, [(r['file'], r['sha256']) for r in rows])
