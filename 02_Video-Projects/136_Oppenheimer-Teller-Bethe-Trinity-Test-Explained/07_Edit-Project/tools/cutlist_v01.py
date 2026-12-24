#!/usr/bin/env python3
"""J6884 step 2: HOS 136 cut list builder (read-only on inputs). Writes CUT_LIST json to --out.
Edit time = plate film time + 0.8 s per part join already passed; each chapter card grows by 0.8 s (card_edit_s 1.5)."""
import json, glob, sys, pathlib, argparse
ap = argparse.ArgumentParser(); ap.add_argument('--repo-edit', required=True); ap.add_argument('--live-proj', required=True)
ap.add_argument('--clip-decisions', required=True); ap.add_argument('--out', required=True); a = ap.parse_args()
E = pathlib.Path(a.repo_edit); L = pathlib.Path(a.live_proj)
rows = []
for f in sorted(glob.glob(str(E / 'parts/part-0*_plates_v02.json'))): rows += json.load(open(f))['plates']
ch = json.load(open(E / 'CHIEF_ROW_CHANGES_v02.json'))['rows']
cd = json.load(open(a.clip_decisions))['rows']
dm = {r['row']: r for r in json.load(open(E / 'DIAGRAMS_MANIFEST_v01_J6878.json'))['rows']}
ov = {}
for r in json.load(open(E / 'DIAGRAMS_MANIFEST_v01_J6878.json'))['list_b_overlays']: ov.setdefault(r['row'], []).append(r)
am = {p['row']: p for p in json.load(open(E / 'ARCHIVE_MANIFEST_J6879_v01.json'))['pictures']}
cm = json.load(open(E / 'CLIPS_MANIFEST_v01.json'))['rows']
clips = L / '04_Generated-Clips/clips_v01'; diag = L / '07_Edit-Project/J6878_diagrams_v01'
INS = 0.8; shift = 0.0; segs = []; probs = []
for r in rows:
    r = {**r, **{k: v for k, v in ch.get(r['id'], {}).items() if k in ('hold_still', 'backdrop', 'teach_overlays', 'overlay_timing', 'source_kind', 'covers', 'use_s', 'edit_motion')}}
    if isinstance(r.get('hold_still'), str): r['hold_still'] = r['hold_still'] == 'True'
    rid, kind = r['id'], r['source_kind']
    t0 = round(r['film_in_s'] + shift, 3); dur = r['dur_s']
    if kind == 'chapter_or_end_card' and rid != 'P5:END': dur = round(dur + INS, 3); shift += INS
    s = {'row': rid, 'kind': kind, 'edit_in_s': t0, 'edit_dur_s': round(dur, 3), 'edit_out_s': round(t0 + dur, 3),
         'spoken': r.get('spoken_under_cut', ''), 'overlays': r.get('teach_overlays') or {}, 'hold_still': bool(r.get('hold_still')), 'covers': r.get('covers'), 'chief_use_s': r.get('use_s'), 'edit_motion': r.get('edit_motion')}
    if kind == 'flow_still_then_veo_3_1_lite':
        d = cd.get(rid)
        if d:
            take = d.get('take') if d['verdict'] == 'KEEP' else d['cleanest']['take']
            s['clip'] = str(clips / f"{rid.replace(':', '_')}_lite8s_{take}_silent.mp4"); s['clip_sha256'] = d['silent_sha256'] if take == d.get('take') else d['cleanest']['silent_sha256']
            s['verdict'] = d['verdict']; s['use_s'] = d.get('use_seconds') or (d['cleanest']['clean_s'] if d['verdict'] != 'KEEP' else None)
            if d['verdict'] != 'KEEP': s['freeze_after_s'] = d['cleanest']['clean_s'][1]
            if not pathlib.Path(s['clip']).exists(): probs.append(f'{rid}: clip missing {s["clip"]}')
        else:
            s['verdict'] = 'NO_CLIP'; s['note'] = 'covered by neighbour clip or held still'
    elif kind in ('code_graphic', 'chapter_or_end_card'):
        m = dm.get(rid)
        if not m: probs.append(f'{rid}: no diagram manifest row')
        elif m['edit_dur_s'] < s['edit_dur_s'] - 0.02: probs.append(f'{rid}: diagram shorter than cut')
        else:
            s['asset'] = str(diag / m['files'][0]['name']); s['asset_sha256'] = m['files'][0]['sha256']; s['diag_backdrop'] = m.get('backdrop'); s['diag_final'] = m.get('final')
            if abs(m['edit_dur_s'] - s['edit_dur_s']) > 0.02 and kind != 'chapter_or_end_card': probs.append(f'{rid}: diagram dur {m["edit_dur_s"]} vs cut {s["edit_dur_s"]}')
            if not pathlib.Path(s['asset']).exists(): probs.append(f'{rid}: diagram file missing')
    elif kind == 'archive_parallax':
        p = am.get(rid)
        if not p: probs.append(f'{rid}: no archive row')
        else:
            s['archive'] = p['prepared_file']; s['archive_sha256'] = p['prepared_sha256']; s['backdrop'] = r.get('backdrop')
            if not pathlib.Path(p['prepared_file']).exists(): probs.append(f'{rid}: archive file missing')
    if rid in ov: s['list_b_overlays'] = [{k: o[k] for k in ('kind', 'text', 'windows_s', 'file', 'sha256') if k in o} for o in ov[rid]]
    segs.append(s)
for i in range(1, len(segs)):
    if abs(segs[i]['edit_in_s'] - segs[i-1]['edit_out_s']) > 0.002: probs.append(f'gap before {segs[i]["row"]}')
total = segs[-1]['edit_out_s']
if abs(total - 610.765) > 0.002: probs.append(f'total {total} != 610.765')
extra = sorted(set(cd) - {s['row'] for s in segs})
out = {'job': 'J6884', 'film': '136', 'step': 'cut list v01 (no render)', 'total_s': total, 'segments': segs,
       'clip_rows_not_on_timeline': extra, 'problems': probs}
json.dump(out, open(a.out, 'w'), indent=1)
print('segments', len(segs), 'total', total, 'problems', len(probs)); print('\n'.join(probs[:40])); print('clip rows not on timeline:', extra)
