"""J5678 step 2: shift every downstream (t >= 86.80) timestamp by delta; list opening items for rebuild. Writes RETIME_MAP_v01.json."""
import hashlib, json, re, sys
from pathlib import Path
F = Path('/Users/benjaminoats/YouTube/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
E = F / '07_Edit-Project'
B = 86.80
audit = json.loads(Path(sys.argv[1]).read_text()); delta = audit['delta_s']
sh = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
fmt = lambda s: f"{int(s//60)}:{s%60:05.2f}"
out = {'job': 'J5678', 'boundary_s': B, 'D_s': audit['D_s'], 'delta_s': delta, 'derivative_sha256': audit['derivative_sha256'],
       'rule': 'Every item with in >= 86.80 maps to t + delta; source windows, durations, order, overrides unchanged. Items wholly < 86.80 belong to the replaced opening and are rebuilt from take02 word timing, never shifted.',
       'inputs': {}, 'problems': []}
def src(p): out['inputs'][str(p.relative_to(F))] = sh(p); return json.loads(p.read_text())
plan = src(E / 'PICTURE_PLAN_v05.json')
rows = []; opening = []
for r in plan['rows']:
    if r['in_s'] >= B - 1e-9:
        rows.append({'row_id': r['row_id'], 'old_in_s': r['in_s'], 'old_out_s': r['out_s'], 'new_in_s': round(r['in_s'] + delta, 3), 'new_out_s': round(r['out_s'] + delta, 3), 'duration_s': r['duration_s']})
    elif r['out_s'] <= B + 1e-9: opening.append({'row_id': r['row_id'], 'old_in_s': r['in_s'], 'old_out_s': r['out_s'], 'vo_excerpt': r.get('vo_excerpt')})
    else: out['problems'].append(f"row {r['row_id']} straddles 86.80")
for a, b in zip(rows, rows[1:]):
    if abs(a['new_out_s'] - b['new_in_s']) > 1e-6: out['problems'].append(f"gap/overlap {a['row_id']}->{b['row_id']}")
    if abs((a['new_out_s'] - a['new_in_s']) - a['duration_s']) > 0.011: out['problems'].append(f"duration drift {a['row_id']}")
if rows and abs(rows[0]['old_in_s'] - B) > 1e-6: out['problems'].append('first downstream row does not start at 86.80')
last_out = max(r['out_s'] for r in plan['rows'])
out['picture'] = {'downstream_rows': rows, 'opening_rows_to_rebuild': opening, 'old_picture_extent_s': last_out, 'new_picture_extent_s': round(last_out + delta, 3),
                  'parts': [{'part': p['part'], 'title': p['title'], 'old_in_s': p['in_s'], 'new_in_s': 0.0 if p['in_s'] < B else round(p['in_s'] + delta, 3), 'old_out_s': p['out_s'], 'new_out_s': round(p['out_s'] + delta, 3)} for p in plan['parts']]}
cues = src(E / 'OVERLAY_CUE_SCHEDULE_v02.json')
def shift_items(items, label):
    keep, rebuild = [], []
    for c in items:
        if 'in_s' not in c: continue
        t0 = c['in_s']; t1 = c.get('out_s', c.get('evidence_end_s', t0))
        if t0 >= B: keep.append({**{k: c[k] for k in ('row_id', 'kind', 'text') if k in c}, 'old_in_s': t0, 'new_in_s': round(t0 + delta, 3), **({'old_out_s': c['out_s'], 'new_out_s': round(c['out_s'] + delta, 3)} if 'out_s' in c else {})})
        elif t1 <= B: rebuild.append({k: c.get(k) for k in ('row_id', 'kind', 'text', 'in_s')})
        else: out['problems'].append(f'{label} {c.get("row_id")} straddles 86.80')
    return keep, rebuild
s_keep, s_reb = shift_items(cues['scheduled'], 'cue'); c_keep, c_reb = shift_items(cues['credits'], 'credit')
out['overlay_cues'] = {'shifted': s_keep, 'opening_rebuild': s_reb, 'held_unchanged_count': len(cues['held']),
  'note': 'J5662 graphics/credit repairs (merged) and J5668 scene corrections must be folded in before one combined schedule is final; P1:07a promise graphic is provisional per J5663.'}
out['credits'] = {'shifted': c_keep, 'opening_rebuild': c_reb}
desc = F / '11_Upload-Package/Descriptions/surgery_long_description_v02.txt'; out['inputs'][str(desc.relative_to(F))] = sh(desc)
ch = []
for line in desc.read_text().splitlines():
    m = re.match(r'^(\d+):(\d{2}) (.*)$', line)
    if m:
        t = int(m[1]) * 60 + int(m[2]); n = t if t == 0 else t + delta
        ch.append({'old': line.split(' ', 1)[0], 'new': f"{int(n//60)}:{int(round(n%60)) if round(n%60)<60 else 0:02d}", 'new_s': round(n, 2), 'title': m[3]})
out['chapters'] = {'description_v02': ch, 'note': 'Chapter 1 (0:00) title kept until the new opening chapter title is confirmed; part boundary 1:27 old -> new from 86.80+delta. Rounding to whole seconds for YouTube.'}
srt = F / '02_Voiceover/stt/hos_011_vo_v01/words.srt'; out['inputs'][str(srt.relative_to(F))] = sh(srt)
ts = re.findall(r'(\d\d):(\d\d):(\d\d),(\d{3}) --> (\d\d):(\d\d):(\d\d),(\d{3})', srt.read_text())
tos = lambda g: int(g[0]) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 1000
cue_ts = [(tos(t[:4]), tos(t[4:])) for t in ts]
out['captions'] = {'original_cues': len(cue_ts), 'downstream_cues_shifted': sum(a >= B for a, _ in cue_ts), 'opening_cues_replaced_by_take02_stt': sum(b <= B for _, b in cue_ts),
  'straddling': sum(a < B < b for a, b in cue_ts), 'opening_source': '02_Voiceover/J5702/stt_take02/words.srt'}
if out['captions']['straddling']: out['problems'].append('caption cue straddles 86.80')
out['still_to_do'] = ['music bed + end-screen window: no music/end-screen timestamps found in PICTURE_PLAN_v05 or OVERLAY_CUE_SCHEDULE_v02; locate in assembly config (prepare_assembly_v01.py) and shift by delta',
  'opening rows: new <=8 s rows from take02 word timing, answer image (ether apparatus + patient/surgeon) by 5 s, using only J5668-accepted cleared plates',
  'fold J5662 corrected graphics/credits and J5668 corrected scene windows into one combined cue/credit schedule; rerun label/credit checks',
  'accepted-input hashes + composite-frame checks for J5669']
json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps({k: out[k] for k in ('delta_s', 'problems')}), len(rows), len(opening), out['captions'], ch)
