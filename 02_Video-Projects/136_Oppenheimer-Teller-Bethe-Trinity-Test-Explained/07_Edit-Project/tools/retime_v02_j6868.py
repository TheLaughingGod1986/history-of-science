#!/usr/bin/env python3
"""J6868: build HOS 136 PICTURE_PLAN_v02.json + parts/part-0N_plates_v02.json from BEATS (beats_v02_j6868.py)
on the passed narration hos136_long_natural_v03 (603.565 s, 02_Voiceover/delivery_natural_v03/WORD_TIMINGS.json).

Every cut runs from its own first words (`starts`) to the next cut's first words; the boundary sits in the middle of
the word gap, so there are no in-word cuts and every word is under exactly one cut. Chapter cards sit on the raw
0.7 s part gap (the edit inserts 0.8 s of silence there so each card runs 1.5 s, as on 128). The end card follows
the last word for 4 s. Checks: no cut over 6.0 s, labels four words or fewer, text cards at most 3.8 s, no person's
name in a Flow prompt, a year (or "today") in every Flow prompt, two cuts from one clip only when adjacent.
Price: Nano Banana 2.1 still 0 cr; Veo 3.1 - Lite 5 cr per clip; one retry in four. Nothing is generated here."""
import json, re, pathlib, hashlib, math, sys
from collections import Counter
F = pathlib.Path(__file__).resolve().parents[2]
VO = F/'02_Voiceover/delivery_natural_v03'
WT = json.load(open(VO/'WORD_TIMINGS.json'))
words = [w for w in WT['words'] if w.get('type', 'word') == 'word']
chap = json.load(open(VO/'CHAPTER_TIMINGS.json'))
parts = {c['part']: (c['start_s'], c['end_s']) for c in chap['parts']}
LINES = {l['line']: l for l in json.load(open(F/'07_Edit-Project/LINES_v03.json'))['rows']}
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from beats_v02_j6868 import BEATS, ARCHIVE, ARCHIVE_OPENED
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
NW = [norm(w['text']) for w in words]
LITE, RETRY_EVERY = 5, 4
NAME_RE = re.compile(r'Oppenheimer|Teller|Bethe|Konopinski|Compton|Segr|Bainbridge|Fermi|Brixner|Groves|Kistiakowsky|Neddermeyer')
BAN_RE = re.compile(r'\b(card|title|caption|label|diagram|text|letters?|chart|graph|explainer|split[- ]screen)\b', re.I)
HANDLE_RE = re.compile(r'\b(picks? up|lifts?|turns? over|hands? over|hands (it|them)|tears?|tearing|peels?|pours?|pouring|drops?|dropping)\b', re.I)
HARM_RE = re.compile(r'\b(burn(ed|ing)? (man|woman|person|people)|injur|wound|blood|dead|body|bodies|casualt)', re.I)

def find_in(phrase, t0, t1):
    t = norm(phrase)
    for i, w in enumerate(words):
        if t0 - 0.1 <= w['start'] <= t1 and ''.join(NW[i:i+6]).startswith(t): return i
    raise SystemExit(f'starts not found in its line: {phrase!r} {t0}-{t1}')

cuts = []  # (id, part, kind, word index or None)
for cid, b in BEATS.items():
    k = b[0]
    if k == 'K': cuts.append((cid, int(cid[1]), k, None)); continue
    ln = int(cid.split(':')[1][:2]); L = LINES[ln]
    cuts.append((cid, L['part'], k, find_in(b[1], L['in_s'], L['out_s'])))
# order: cards at their part start, word cuts by word index
order = []
for p in range(1, 6):
    if f'P{p}:K' in BEATS: order.append(f'P{p}:K')
    order += [c[0] for c in sorted((c for c in cuts if c[1] == p and c[3] is not None), key=lambda c: c[3])]
order.append('P5:END')
idx = {c[0]: c for c in cuts}
assert [c[0] for c in cuts if c[3] is not None] == [o for o in order if idx[o][3] is not None], 'BEATS dict order differs from spoken order'

def bound(i):  # middle of the gap before word i
    return 0.0 if i == 0 else round((words[i-1]['end'] + words[i]['start']) / 2, 3)
def pstart(p):  # a part's first word can be timed a few ms before the part boundary (ASR runs early)
    i = min(c[3] for c in cuts if c[1] == p and c[3] is not None)
    return round(min(parts[p][0], words[i]['start'] - 0.01), 3)
rows, flags, OVER = [], [], []
for n, cid in enumerate(order):
    c = idx[cid]; b = BEATS[cid]; k, starts, desc, ov = b[:4]; ex = b[4] if len(b) > 4 else {}
    p = c[1]
    if cid == 'P5:END': a0, a1 = parts[5][1], round(parts[5][1] + 4.0, 3)
    elif k == 'K': a0, a1 = parts[p-1][1], pstart(p)
    else:
        a0 = pstart(p) if (n and idx[order[n-1]][2] == 'K') else bound(c[3])
        nxt = idx[order[n+1]]
        if nxt[2] == 'K': a1 = parts[p][1]
        else: a1 = bound(nxt[3])
    spoken = ' '.join(w['text'] for w in words if w['start'] >= a0 - 1e-6 and w['end'] <= a1 + 1e-6)
    if k != 'K': assert norm(spoken).startswith(norm(starts)), (cid, starts, spoken[:40])
    else: assert not spoken, (cid, spoken)
    row = {'id': cid, 'line': int(cid.split(':')[1][:2]) if k != 'K' else None, 'film_in_s': round(a0, 3), 'film_out_s': round(a1, 3),
           'dur_s': round(a1 - a0, 3), 'spoken_under_cut': spoken,
           'source_kind': {'F': 'flow_still_then_veo_3_1_lite', 'C': 'code_graphic', 'A': 'archive_parallax', 'K': 'chapter_or_end_card'}[k],
           'shot_description': desc if k != 'A' else ARCHIVE[desc], 'teach_overlays': ov, 'generation_authorized': False}
    for key, labs in ov.items():
        for lab in labs:
            if key == 'label': assert len(lab.split()) <= 4, (cid, lab)
    if ov: row['overlay_timing'] = {kk: {'in_s': round(a0, 3), 'out_s': round(min(a1, a0 + 3.8), 3), 'max_s': 3.8} for kk in ov}
    if k == 'F':
        assert not NAME_RE.search(desc), (cid, NAME_RE.search(desc).group())
        assert not BAN_RE.search(desc), (cid, BAN_RE.search(desc).group())
        assert not HANDLE_RE.search(desc), (cid, HANDLE_RE.search(desc).group())
        assert not HARM_RE.search(desc), (cid, HARM_RE.search(desc).group())
        assert re.search(r'\b(19\d\ds?|today)\b', desc), ('no year in prompt', cid)
        hold = bool(ex.get('hold_still'))
        pr = ('Premium 3D cartoon in the HOS warm period palette. ' + desc + ' One continuous shot, one slow camera move, at most one small motion; '
              'hands stay still and nothing is handled. Stable warm light. No readable words or numbers anywhere. Silent. No Explorer. No Orbit.')
        row.update({'still_model': 'Nano Banana 2.1 (0 cr)', 'prompt': pr, 'hold_still': hold,
                    'clip_model': None if hold else 'Veo 3.1 - Lite 8 s (5 cr)', 'credits_try1': 0 if hold else LITE})
        if hold: row['edit_motion'] = 'still frame with a slow push in the edit; the still already shows the action (J6620 rule)'
    else:
        row['credits_try1'] = 0
        if k in ('A', 'C'): row['backdrop'] = ex['backdrop']
        if k == 'A': row['archive_ref'] = desc; row['archive_status'] = 'OPENED_LOOKED_AT'; row['archive_source'] = ARCHIVE_OPENED[desc]
        if ex.get('crop'): row['crop'] = ex['crop']
    if k != 'K' and row['dur_s'] > 6.0 + 1e-6: OVER.append((cid, row['dur_s']))
    if k != 'K' and row['dur_s'] < 2.0: flags.append(f'{cid} {row["dur_s"]} s (under 2 s: a short line or clause; holds on its own words)')
    rows.append(row)
import os
if os.environ.get('J6868_DUMP'): json.dump(rows, open(os.environ['J6868_DUMP'], 'w')); raise SystemExit(0)
assert not OVER, ('cuts over 6.0 s', OVER)
# coverage and adjacency
for x, y in zip(rows, rows[1:]): assert abs(x['film_out_s'] - y['film_in_s']) < 1e-3, (x['id'], y['id'])
cov = Counter()
for r in rows:
    for i, w in enumerate(words):
        if w['start'] >= r['film_in_s'] - 1e-6 and w['end'] <= r['film_out_s'] + 1e-6: cov[i] += 1
assert len(cov) == len(words) and set(cov.values()) == {1}, ('word coverage', len(cov), len(words))
# two cuts from one clip only when adjacent: clip ids named in backdrops
pos = {r['id']: n for n, r in enumerate(rows)}
for r in rows:
    m = re.match(r'(P\d:\d\d[a-z])', r.get('backdrop', '') or '')
    if m: assert abs(pos[m.group(1)] - pos[r['id']]) <= 2, ('backdrop clip not next to its own cut', r['id'], m.group(1))
uses = Counter(r['archive_ref'] for r in rows if r.get('archive_ref'))
for ref, cnt in uses.items():
    if cnt > 1:
        ps = sorted(pos[r['id']] for r in rows if r.get('archive_ref') == ref); assert all(b - a <= 2 for a, b in zip(ps, ps[1:])), ('archive reuse not within one cut', ref)
flow = [r for r in rows if r['source_kind'].startswith('flow')]
clips = [r for r in flow if not r['hold_still']]
retries = math.ceil(len(clips) / RETRY_EVERY)
tot = Counter(r['source_kind'] for r in rows); tot = dict(tot); tot.update({'cuts_on_words': sum(1 for r in rows if r['source_kind'] != 'chapter_or_end_card'),
       'flow_stills_0cr': len(flow), 'lite_clips': len(clips), 'held_stills_no_clip': len(flow) - len(clips)})
pricing = {'source': 'Last live Flow price read 22 Dec 2026 (137 FLOW_PRICING_LIVE_2026-12-22_J6232.json): Nano Banana 2.1 still 0 cr; Veo 3.1 - Lite 5 cr per 8 s clip. Re-read live before the first mint.',
           'gbp': 0, 'stills_0cr': len(flow), 'lite_clips_try1': len(clips), 'credits_try1': LITE * len(clips),
           'retry_rule': 'one retry in four clips (one retry per row at most, for a fault you can name)', 'retries': retries, 'retry_credits': LITE * retries,
           'credits_total_with_retries': LITE * (len(clips) + retries), 'omni': 'none planned'}
TITLES = {int(m.group(1)): m.group(2).strip() for m in re.finditer(r'^## PART 0(\d): ([^(]+?)\s*\(', (F/'01_Script/trinity_test_explained_script_master_v03.md').read_text(), re.M)}
bypart = {p: [r for r in rows if (int(r['id'][1]) == p)] for p in range(1, 6)}
for p, rs in bypart.items():
    src = json.load(open(F/f'07_Edit-Project/parts/part-0{p}_plates_v01.json'))
    doc = {k: v for k, v in src.items() if k not in ('summary', 'plates', 'post_5_dec_flow_policy', 'mint', 'task', 'version', 'title', 'vo_file', 'vo_duration_s', 'script_file', 'script_sha256')}
    doc.update({'title': f'Part 0{p}: {TITLES.get(p, "")}', 'version': 'v02_j6868_vo_natural_v03', 'task': 'J6868',
                'script_file': '01_Script/trinity_test_explained_script_master_v03.md', 'vo_file': '02_Voiceover/hos136_long_natural_v03.wav',
                'vo_timings': '02_Voiceover/delivery_natural_v03/WORD_TIMINGS.json', 'vo_duration_s': chap['duration_s'], 'part_window_s': list(parts[p]),
                'generation_authorized': False, 'plates': rs})
    json.dump(doc, open(F/f'07_Edit-Project/parts/part-0{p}_plates_v02.json', 'w'), indent=2, ensure_ascii=False)
plan = {'film': '136', 'slug': F.name, 'version': 'v02_j6868', 'task': 'J6868', 'supersedes': 'PICTURE_PLAN_v01.json (pre-VO, 42 rows)',
        'status': 'V02_ARCHIVE_OPENED_AWAITS_INDEPENDENT_REVIEW_AND_CHIEF_PRICE_PASS', 'generation_authorized': False,
        'script_file': '01_Script/trinity_test_explained_script_master_v03.md',
        'script_sha256': hashlib.sha256((F/'01_Script/trinity_test_explained_script_master_v03.md').read_bytes()).hexdigest(),
        'vo': {'wav': chap['wav'], 'wav_sha256': chap['wav_sha256'], 'duration_s': chap['duration_s'], 'timings': '02_Voiceover/delivery_natural_v03/WORD_TIMINGS.json',
               'timings_sha256': hashlib.sha256((VO/'WORD_TIMINGS.json').read_bytes()).hexdigest()},
        'edit_timeline': {'insert_s_per_part_join': 0.8, 'card_edit_s': 1.5, 'edit_duration_s': round(chap['duration_s'] + 4 * 0.8 + 4.0, 3)},
        'rules': ['a picture for every line (every one of the 73 lines starts its own cut)', 'labels four words or fewer', 'text cards at most 3.8 s',
                  'no blur or slow motion behind diagrams (paper texture or a darkened clip at normal speed)', 'two cuts from one clip only when adjacent',
                  'every Flow prompt names its year and place and no real person', 'one slow camera move and at most one small motion; nothing handled; held stills where the still shows the action',
                  'no people shown harmed; the fireball only as archive, never over people; weapon diagrams conceptual, no dimensions'],
        'archive': {k: {'wanted': v, 'rows': sorted(r['id'] for r in rows if r.get('archive_ref') == k), 'status': 'OPENED_LOOKED_AT', **ARCHIVE_OPENED[k]} for k, v in ARCHIVE.items() if uses.get(k)},
        'pricing': pricing, 'totals': tot, 'flags': flags,
        'parts': [{'part': f'0{p}', 'title': TITLES.get(p), 'film_in_s': parts[p][0], 'film_out_s': parts[p][1], 'cuts': len(rs), 'board': f'parts/part-0{p}_plates_v02.json'} for p, rs in bypart.items()]}
json.dump(plan, open(F/'07_Edit-Project/PICTURE_PLAN_v02.json', 'w'), indent=2, ensure_ascii=False)
print(json.dumps(tot)); print(json.dumps(pricing)); print('\n'.join(flags))
for p, rs in bypart.items():
    d = [r['dur_s'] for r in rs if r['source_kind'] != 'chapter_or_end_card']; print(p, len(rs), min(d), max(d))
