#!/usr/bin/env python3
"""J6791 mechanical re-time of HOS 128 v01 boards to natural v02 WORD_TIMINGS (draft step 1 of 2).
Cuts: 4-6 s, snapped to the widest inter-word gap; 0 in-word cuts. v01 rows keep their order and are
spread over each part's cuts in proportion; each cut records the words spoken under it for the
non-maker script check. Flow prompts drop named people; Omni rows re-priced to Veo 3.1 - Lite.
Nothing generated; 0 credits."""
import json, re, hashlib, pathlib
F = pathlib.Path(__file__).resolve().parents[2]
VO = F/'02_Voiceover/delivery_natural_v02'
words = [w for w in json.load(open(VO/'WORD_TIMINGS.json'))['words'] if w['type'] == 'word']
chap = json.load(open(VO/'CHAPTER_TIMINGS.json'))
NAMES = [(r'\b(Thomas (Alva )?)?Edison\b', 'a stout clean-shaven 1880s American inventor in a dark waistcoat and loosened tie'),
         (r'\b(Nikola )?Tesla\b', 'a tall lean moustachioed 1880s electrical engineer with centre-parted dark hair in a dark tailored suit'),
         (r'\b(George )?Westinghouse\b', 'a broad moustachioed 1880s American industrialist with mutton-chop whiskers in a frock coat')]
def anon(s):
    for pat, desc in NAMES: s = re.sub(pat + r"('s)?", desc, s)
    return s
def cuts_for(t0, t1):
    ws = [w for w in words if w['start'] >= t0 - 1e-6 and w['end'] <= t1 + 1e-6]
    gaps = [(ws[i]['end'], ws[i+1]['start']) for i in range(len(ws)-1)]
    out, a = [], t0
    while t1 - a > 6.0:
        cand = [g for g in gaps if 4.0 <= (g[0]+g[1])/2 - a <= 6.0 and t1 - (g[0]+g[1])/2 >= 4.0]
        if not cand: cand = [g for g in gaps if 3.5 <= (g[0]+g[1])/2 - a <= 6.5] or [min(gaps, key=lambda g: abs((g[0]+g[1])/2 - a - 5))]
        g = max(cand, key=lambda g: (g[1]-g[0], -abs((g[0]+g[1])/2 - a - 5)))
        b = round((g[0]+g[1])/2, 3); out.append((a, b)); a = b
    out.append((a, t1)); return out
plan_parts, tot = [], {'cuts': 0, 'flow_stills_0cr': 0, 'lite_clips': 0, 'code_graphic': 0, 'archive_parallax': 0, 'card': 0}
for c in chap['chapters']:
    p = c['part']; t0 = c['start_s']; t1 = round(t0 + c['duration_s'], 3)
    src = json.load(open(F/f'07_Edit-Project/parts/part-0{p}_plates_v01.json'))
    rows = src['plates']; cs = cuts_for(t0, t1); n = len(cs)
    # proportional allocation, every row gets >=1 cut, order kept
    alloc = [max(1, round(n*(i+1)/len(rows)) - round(n*i/len(rows))) for i in range(len(rows))]
    while sum(alloc) > n: alloc[alloc.index(max(alloc))] -= 1
    while sum(alloc) < n: alloc[alloc.index(min(alloc))] += 1
    out, k = [], 0
    for r, m in zip(rows, alloc):
        for j in range(m):
            a, b = cs[k]; k += 1
            spoken = ' '.join(w['text'] for w in words if w['start'] >= a - 1e-6 and w['end'] <= b + 1e-6)
            sk = r['source_kind']; flow = sk.startswith('flow_')
            row = {'id': f"{r['id']}{chr(97+j) if m > 1 else ''}", 'v01_row': r['id'], 'film_in_s': round(a, 3), 'film_out_s': round(b, 3),
                   'dur_s': round(b-a, 3), 'spoken_under_cut': spoken, 'source_kind': 'flow_still_then_veo_3_1_lite' if flow else sk,
                   'shot_description': anon(r['shot_description']) if flow else r['shot_description'],
                   'teach_overlays': r.get('teach_overlays', {}) if j == 0 else {}, 'generation_authorized': False,
                   'library_reuse': 'NOT_YET_MATCHED (J6791 step 2)'}
            if flow:
                pr = anon(r['prompt']).replace('Stable warm light, zero flicker', 'Stable warm light, zero flicker')
                if m > 1: pr = pr.replace('Premium 3D cartoon', f'Premium 3D cartoon (angle {j+1} of {m} on this beat, new camera position)', 1)
                row.update({'still_model': 'Nano Banana 2.1 (0 cr)', 'clip_model': 'Veo 3.1 - Lite 8 s (5 cr)', 'prompt': pr,
                            'credits_try1': 5}); tot['flow_stills_0cr'] += 1; tot['lite_clips'] += 1
            else:
                row['credits_try1'] = 0; tot['card' if sk == 'chapter_or_end_card' else sk] += 1
            out.append(row)
    tot['cuts'] += n
    for r in out:
        assert not re.search(r'Edison|Tesla|Westinghouse', r.get('prompt', '')), r['id']
    plan_parts.append({'part': f'0{p}', 'film_in_s': t0, 'film_out_s': t1, 'cuts': n, 'rows': out})
    doc = dict(src); doc.update({'version': 'v02_j6791_vo_natural_v02', 'task': 'J6791', 'vo_file': '02_Voiceover/hos128_long_natural_v02.wav',
               'vo_duration_s': chap['duration_s'], 'part_window_s': [t0, t1], 'plates': out}); doc.pop('summary', None)
    json.dump(doc, open(F/f'07_Edit-Project/parts/part-0{p}_plates_v02.json', 'w'), indent=2, ensure_ascii=False)
lite = tot['lite_clips']
plan = {'film': '128', 'version': 'v02_j6791_draft', 'task': 'J6791', 'status': 'DRAFT_MECHANICAL_RETIME_STEP1_LIBRARY_AND_SCRIPT_MATCH_PENDING',
        'generation_authorized': False, 'vo': {'ruling': '02_Voiceover/CHIEF_RULING_VO_natural_v02.md', 'duration_s': chap['duration_s'],
        'sha256': 'b9e7988f1265783e558c0d30b79cb64802f07098d134f6d006f792a35161eda0', 'timings': '02_Voiceover/delivery_natural_v02/WORD_TIMINGS.json'},
        'cut_rule': '4-6 s picture change snapped to widest word gap; no in-word cuts', 'pricing': {
        'source': '137 FLOW_PRICING_LIVE_2026-12-22_J6232.json (Nano Banana 2.1 still 0 cr; Veo 3.1 - Lite 5 cr flat 4-8 s; Lower Priority absent)',
        'lite_clips_try1': lite, 'credits_try1': 5*lite, 'retakes_one_in_four': -(-lite//4), 'credits_with_retakes': 5*(lite + -(-lite//4)), 'gbp': 0},
        'totals': tot, 'parts': plan_parts}
json.dump(plan, open(F/'07_Edit-Project/PICTURE_PLAN_v02.json', 'w'), indent=2, ensure_ascii=False)
print(json.dumps(tot), json.dumps(plan['pricing']))
for pp in plan_parts:
    d = [r['dur_s'] for r in pp['rows']]; print(pp['part'], pp['cuts'], min(d), max(d))
