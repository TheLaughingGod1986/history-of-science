#!/usr/bin/env python3
"""J6868: write the picture_qa cut list + pool for PICTURE_PLAN_v02 (source checks only, no video yet).
One cut per plan row on the edit-free VO timeline; the source is the picture the row shows: its own Flow clip (video,
offset 0), its own diagram render (a new state per cut), the archive file, or the card. Run:
  python3 scripts/picture_qa.py --cuts <dir>/cuts.json --pool <dir>/pool.json --out-dir <dir>"""
import json, sys, pathlib
F = pathlib.Path(__file__).resolve().parents[1]
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
plan = json.load(open(F/'PICTURE_PLAN_v02.json'))
rows = [r for p in plan['parts'] for r in json.load(open(F/p['board']))['plates']]
cuts, pool = [], []
for r in rows:
    sk = r['source_kind']
    src = {'archive_parallax': f"archive_{r.get('archive_ref')}.jpg", 'code_graphic': f"cg_{r['id'].replace(':', '_')}.mp4",
           'chapter_or_end_card': f"card_{r['id'].replace(':', '_')}.mp4"}.get(sk, f"flow_{r['id'].replace(':', '_')}.mp4")
    c = {'source': src, 'timeline_in': r['film_in_s'], 'timeline_out': r['film_out_s'], 'plan_row': r['id']}
    if sk.startswith('flow') and not r.get('hold_still'): c.update(video=True, framing={'offset': 0.0})
    cuts.append(c)
    title = {'archive_parallax': 'archive photograph (see plan archive list)', 'code_graphic': 'house code graphic, own render',
             'chapter_or_end_card': 'house chapter / end card'}.get(sk, '3D cartoon Flow plate')
    if not any(e['file'] == src for e in pool): pool.append({'file': src, 'title': title})
json.dump(cuts, open(out/'cuts.json', 'w'), indent=1); json.dump(pool, open(out/'pool.json', 'w'), indent=1)
print(len(cuts), 'cuts', len(pool), 'sources')
