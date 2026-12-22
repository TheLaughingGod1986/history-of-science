#!/usr/bin/env python3
"""J5729: copy the two corrected stills to the NAS (sha-verified) and write all records (incl. P2:08a recovery) into a HOS worktree."""
import hashlib, json, shutil, sys, time
from pathlib import Path
WT = Path(sys.argv[1]); J = Path.home() / '_desk/J5729'
SRC = Path('/Volumes/MiniWork/scratch/J5729/media/04_Generated-Clips/J5729_corrected_starts_v02')
NAS = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5729_corrected_starts_v02')
EV = J / 'evidence'; REC = WT / 'jobs/reviews/J5729'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
NAS.mkdir(parents=True, exist_ok=True); REC.mkdir(parents=True, exist_ok=True)
plan = json.loads((EV / 'PLAN.json').read_text()); rows = []
for r in plan['rows']:
    t = r['row_id'].replace(':', '_'); rp = EV / f'{t}.receipt.json'
    rec = json.loads(rp.read_text()); src = Path(rec['dest']); assert sha(src) == rec['sha256']
    dst = NAS / src.name
    if dst.exists(): assert sha(dst) == rec['sha256'], dst
    else: shutil.copy2(src, dst); assert sha(dst) == rec['sha256'], dst
    ce = json.loads((EV / f'{t}.create_evidence.json').read_text()); att = json.loads((EV / f'{t}.attempt.json').read_text())
    rows.append(dict(row_id=r['row_id'], status=rec['status'], file=src.name, sha256=rec['sha256'], bytes=rec['bytes'], size=rec['size'],
        nas_path=str(dst), nas_sha256_verified=True, mini_scratch_path=str(src),
        replaces=dict(file=src.name.replace('_v02', '_v01'), dir='J5717_anchor_starts_v01', kept=True), j5717_fix=r['j5717_fix'], brief=r['brief'], brief_sha256=r['brief_sha256'],
        geometry_refs=r['geometry_refs'], prompt=att['prompt'], prompt_sha256=att['prompt_sha256'],
        generation=dict(media_id=rec['attribution']['media_id'], edit_url=rec['attribution']['edit_url'], flow_label=rec['attribution']['label'],
                        pre_create_gallery_ids=rec['attribution']['pre_n'], post_create_gallery_ids=rec['attribution']['post_n'],
                        tile_reencode_equals_saved=rec['attribution']['tile_reencoded_sha256'] == rec['sha256'], detail_prompt_exact=rec['attribution']['prompt_exact'],
                        completed_by=rec['attribution'].get('completed_by', 'still_driver.py post-Create check')),
        create_read=dict(read_at=ce['read_at'], **{k: ce['ui'].get(k) for k in ('models', 'outputs', 'aspects', 'qualities', 'prices', 'balances', 'ultra', 'account_sha256', 'entitlement_read_at', 'settings_read_at')}),
        shared_accounting_before_create=rec.get('accounting_before_create'), balance_before=rec['balance_before'], balance_after=rec['balance_after'],
        credits=0, takes=1, retries=0, generated_at=rec['at']))
    for f in (rp, EV / f'{t}.create_evidence.json', EV / f'{t}.attempt.json', EV / f'{t}.attribution.json', EV / f'{t}.pre_ids.json'):
        shutil.copy2(f, REC / f.name)
p2 = json.loads((EV / 'P2_08a_recovery.json').read_text())
nasp2 = Path(p2['nas_copy']); assert sha(nasp2) == p2['nas_sha256']
out = dict(job='J5729', ruling='OWB jobs/reviews/J5717 REVIEW.md + STILL_DECISIONS.json (Codex acting Chief)', producer='claudecode', reviewer='codex (independent, pending)', accepted=False,
    p2_08a_recovery=dict(status='RECOVERED_PENDING_INDEPENDENT_REVIEW', creates=0, file=str(nasp2), sha256=p2['nas_sha256'], nas_sha256_verified=True,
        flow_project=p2['project'], flow_project_title=p2['project_title'], media_id='7b021cd6-49c5-461e-a6fb-082dfd655787', generation_edit_id=p2['generation_id'],
        detail_prompt_exact_match_J5717_attempt=True, prompt_sha256=p2['prompt_sha256'], flow_info=p2['flow_info'], time_binding=p2['time_binding'],
        download='=s0 JPEG form (house make_still path is =s0-rw; house-path re-encode of the same media id = 9cc525af...; both 1376x768, same generation)',
        original_invalid_output_kept='J5717_anchor_starts_v01/P2_08a_start_v01.png c668db69 (= J5711 P5:15a tile f67b3b83) untouched'),
    stale_tile_fix=dict(method='full virtual-scrolled gallery media-ID snapshot before arming (immutable *.pre_ids.json); guard refuses Create if a visible tile id is unknown; make_still treats every pre-existing src as old; after Create exactly one new media id must exist, its =s0 re-encode must equal the saved PNG byte-for-byte, and its Flow detail prompt must equal the submitted prompt; else output renamed .REJECTED_ATTRIBUTION and batch stops',
        selftest='ATTRIBUTION_SELFTEST.json: all 26 prior saved J5711/J5717/J5718 stills re-encode byte-exactly from their own media ids; the J5717 P2:08a stale file maps to old tile f67b3b83, which the pre-snapshot contains',
        incident='Run 1 (P4:09b): Create + save succeeded, then the driver post-check crashed clicking the new tile (gallery left scrolled to the bottom). Attribution completed by finish_attrib.py with no Create; driver fixed (attrib.click_tile) before run 2. P4:09b receipt therefore written by finish_attrib.py.'),
    manifest_sha256=plan['manifest_sha256'], base_route=plan['base'], base_route_sha256=plan['base_sha256'], style_refs=plan['style_refs'], archive_reference_pixels_attached=False,
    picture_pass=False, video_generated=False, creates_total=2, credits_total=0, gbp=0, rows=rows, written_at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
(REC / 'STILLS_RECORD.json').write_text(json.dumps(out, indent=1) + '\n')
for f in ('scripts/still_driver.py', 'scripts/attrib.py', 'scripts/finish_attrib.py', 'scripts/selftest.py', 'scripts/recover.py', 'scripts/publish.py', 'BRIEFS_v01.json', 'mkbriefs.py',
          'evidence/run1_P4_09b.log', 'evidence/run2_P5_04b.log', 'evidence/PLAN.json', 'evidence/ATTRIBUTION_SELFTEST.json', 'evidence/P2_08a_recovery.json', 'evidence/P2_08a_info.png'):
    shutil.copy2(J / f, REC / Path(f).name)
print(len(rows), 'stills published to', NAS)
