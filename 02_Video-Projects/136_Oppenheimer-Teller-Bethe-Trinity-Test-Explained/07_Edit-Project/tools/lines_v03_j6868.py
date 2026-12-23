"""J6868: split the v03 WORD_TIMINGS into spoken lines (sentences) with in/out times, and how many cuts of 6.0 s or less each needs.
Run from the film folder: python3 07_Edit-Project/tools/lines_v03_j6868.py  -> 07_Edit-Project/LINES_v03.json"""
import json, math, pathlib
F = pathlib.Path(__file__).resolve().parents[2]
wt = json.load(open(F/'02_Voiceover/delivery_natural_v03/WORD_TIMINGS.json')); W = wt['words']
lines, cur = [], []
for i, w in enumerate(W):
    cur.append(w)
    nxt = W[i+1] if i+1 < len(W) else None
    initial = len(w['text']) == 2 and w['text'][0].isupper() and w['text'][1] == '.'  # 'J.' in J. Robert
    if not initial and w['text'].rstrip('"”’)').endswith(('.', '?', '!')) or nxt is None or nxt['part'] != w['part']:
        lines.append(cur); cur = []
out = []
for n, L in enumerate(lines, 1):
    a, b = L[0]['start'], L[-1]['end']
    gap_after = round(lines[n][0]['start'] - b, 3) if n < len(lines) else None
    out.append({'line': n, 'part': L[0]['part'], 'in_s': a, 'out_s': b, 'dur_s': round(b - a, 3), 'words': len(L),
                'gap_after_s': gap_after, 'min_cuts_6s': max(1, math.ceil((b - a) / 6.0)), 'text': ' '.join(w['text'] for w in L)})
assert sum(o['words'] for o in out) == len(W)
json.dump({'from': '02_Voiceover/delivery_natural_v03/WORD_TIMINGS.json', 'lines': len(out), 'min_cuts_total': sum(o['min_cuts_6s'] for o in out),
           'per_part': {p: {'lines': sum(1 for o in out if o['part'] == p), 'min_cuts': sum(o['min_cuts_6s'] for o in out if o['part'] == p)} for p in range(1, 6)},
           'rows': out}, open(F/'07_Edit-Project/LINES_v03.json', 'w'), indent=1)
print(len(out), 'lines;', sum(o['min_cuts_6s'] for o in out), 'cuts at least; longest', max(out, key=lambda o: o['dur_s'])['dur_s'])
