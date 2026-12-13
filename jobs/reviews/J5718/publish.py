#!/usr/bin/env python3
"""Copy J5718 stills to the NAS (sha-verified) and write the record into a HOS worktree."""
import hashlib, json, shutil, sys, time
from pathlib import Path
WT = Path(sys.argv[1])
SRC = Path('/Volumes/MiniWork/scratch/J5718/media/04_Generated-Clips/J5718_corrected_starts_v02')
NAS = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5718_corrected_starts_v02')
EV = Path.home() / '_desk/J5718/evidence'
REC = WT / 'jobs/reviews/J5718'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
assert Path('/Volumes/data/studio-live').is_dir()
NAS.mkdir(parents=True, exist_ok=True); REC.mkdir(parents=True, exist_ok=True)
plan = json.loads((EV / 'PLAN.json').read_text())
rows = []
for r in plan['rows']:
    t = r['row_id'].replace(':', '_'); rp = EV / f'{t}.receipt.json'
    if not rp.exists(): rows.append(dict(row_id=r['row_id'], status='NOT_GENERATED')); continue
    rec = json.loads(rp.read_text()); src = Path(rec['dest']); assert sha(src) == rec['sha256']
    dst = NAS / src.name
    if dst.exists(): assert sha(dst) == rec['sha256'], dst
    else: shutil.copy2(src, dst); assert sha(dst) == rec['sha256'], dst
    ce = json.loads((EV / f'{t}.create_evidence.json').read_text()); att = json.loads((EV / f'{t}.attempt.json').read_text())
    rows.append(dict(row_id=r['row_id'], status=rec['status'], file=src.name, sha256=rec['sha256'], bytes=rec['bytes'], size=rec['size'],
        nas_path=str(dst), nas_sha256_verified=True, mini_scratch_path=str(src),
        replaces=dict(file=src.name.replace('_v02','_v01'), dir='J5711_start_stills_v01', kept=True), j5713_fix=r['j5713_fix'], brief=r['brief'], brief_sha256=r['brief_sha256'], geometry_refs=r['geometry_refs'], prompt=att['prompt'], prompt_sha256=att['prompt_sha256'],
        create_read=dict(read_at=ce['read_at'], **{k: ce['ui'].get(k) for k in ('models','outputs','aspects','qualities','prices','balances','ultra','account_sha256','entitlement_read_at','settings_read_at')}),
        shared_accounting_before_create=rec['accounting_before_create'], balance_before=rec['balance_before'], balance_after=rec['balance_after'],
        credits=0, takes=1, retries=0, generated_at=rec['at']))
    for f in (rp, EV / f'{t}.create_evidence.json', EV / f'{t}.attempt.json', EV / f'{t}.armed.png'):
        shutil.copy2(f, REC / f.name) if f.suffix == '.json' else None
out = dict(job='J5718', scope='J5713 eight zero-credit corrected starts (FIX rows), one v02 each; v01 originals untouched', request_head='7e21ac2341e4c7b820cbd8dfbd154406a58a1269', review='OWB jobs/reviews/J5713 STILL_DECISIONS.json', stale_tile_guard='J5711+J5717 outputs staged under clips_root (assert_unique_still) + settled pre-Create snapshot + post-hash check', accepted=False,
    manifest_sha256=plan['manifest_sha256'], base_route=plan['base'], base_route_sha256=plan['base_sha256'],
    style_refs=plan['style_refs'], archive_reference_pixels_attached=False, producer='claudecode', reviewer='codex (independent, pending)',
    picture_pass=False, video_generated=False, credits_total=0, gbp=0, rows=rows, written_at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
(REC / 'STILLS_RECORD.json').write_text(json.dumps(out, indent=1) + '\n')
shutil.copy2(Path.home() / '_desk/J5718/scripts/still_driver.py', REC / 'still_driver.py')
shutil.copy2(Path.home() / '_desk/J5718/scripts/publish.py', REC / 'publish.py')
shutil.copy2(Path.home() / '_desk/J5718/BRIEFS_v01.json', REC / 'BRIEFS_v01.json')
shutil.copy2(Path.home() / '_desk/J5718/mkbriefs.py', REC / 'mkbriefs.py')
shutil.copy2(Path.home() / '_desk/logs/J5718-stills.log', REC / 'batch.log')
shutil.copy2(EV / 'PLAN.json', REC / 'PLAN.json')
print(sum(1 for r in rows if r['status'] != 'NOT_GENERATED'), 'of', len(rows), 'published to', NAS)
