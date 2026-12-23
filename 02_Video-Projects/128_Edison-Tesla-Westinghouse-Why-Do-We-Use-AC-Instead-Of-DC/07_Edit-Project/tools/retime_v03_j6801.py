#!/usr/bin/env python3
"""J6801 (v03, from J6791 v02 + J6792 review F1-F11, M1-M3): re-time HOS 128 v01 picture boards to natural v02 WORD_TIMINGS (634.734 s).

Each picture row is anchored to the script line it illustrates (ANCHORS: a phrase searched in the measured
word timings; the row runs from its phrase to the next row's phrase). Inside a row the picture changes
every 4-6 s, cut at the widest gap between words (no in-word cuts). Chapter cards take one 1.5 s cut over
the 0.7 s part gap (0.7 s before + 0.8 s into the part); the end card follows the last word.
New rows (N*) are our own code diagrams for how AC and DC work, plus two closing plates the v01 board lacked.
Flow prompts never name a famous person (they describe look and dress). Pricing: Nano Banana 2.1 still
0 cr, then Veo 3.1 - Lite 5 cr per clip (137 J6232 live price read, 22 Dec 2026). Nothing generated."""
import json, re, pathlib, hashlib
F = pathlib.Path(__file__).resolve().parents[2]
VO = F/'02_Voiceover/delivery_natural_v02'
WT = json.load(open(VO/'WORD_TIMINGS.json'))
words = [w for w in WT['words'] if w['type'] == 'word']
chap = json.load(open(VO/'CHAPTER_TIMINGS.json'))
norm = lambda s: re.sub(r"[^a-z0-9]", '', s.lower())
NW = [norm(w['text']) for w in words]

EDISON = 'a stout clean-shaven American inventor in his thirties with short dark side-parted hair, dark waistcoat and loosened bow tie'
TESLA = 'a tall lean young engineer with a thin dark moustache and centre-parted dark hair, in a dark tailored three-piece suit'
WESTINGHOUSE = 'a broad-shouldered American industrialist with a full walrus moustache and side whiskers, in a dark frock coat'
STANLEY = 'a slim young engineer with a neat moustache in a shirtsleeves-and-waistcoat outfit'
BROWN = 'a sharp-faced engineer with a clipped moustache in a high collar and dark suit'
NAMES = [(r"\b(Thomas (Alva )?)?Edison's\b", EDISON + "'s"), (r'\b(Thomas (Alva )?)?Edison\b', EDISON),
         (r"\b(Nikola )?Tesla's\b", TESLA + "'s"), (r'\b(Nikola )?Tesla\b', TESLA),
         (r"\b(George )?Westinghouse's\b", WESTINGHOUSE + "'s"), (r'\b(George )?Westinghouse\b', WESTINGHOUSE),
         (r'\b(William )?Stanley( Jr\.?)?\b', STANLEY), (r'\b(Harold (P\. )?)?Brown\b', BROWN),
         (r'\bGalileo Ferraris\b|\bFerraris\b', 'an Italian physics professor with a grey beard in a dark academic coat')]
FIXES = [('the Edison Machine Works', 'a brick machine-works factory'), ('Westinghouse glassworks', "a rival company's glassworks"),
         ('a sealed Edison globe', 'a sealed patented glass bulb'), ('spinning brass-and-copper 5,000-horsepower Westinghouse generators', 'spinning brass-and-copper generators'),
         (" — GE's $554,000 bid beside Westinghouse's $399,000 bid", ', two competing bids side by side'), ("Ferraris's Turin", "the Italian professor's Turin"),
         ('George Westinghouse and Nikola Tesla', None)]
def anon(s):
    for a, b in FIXES: s = s.replace(a, b if b else WESTINGHOUSE + ' and ' + TESLA)
    for pat, desc in NAMES: s = re.sub(pat, desc, s)
    s = s.replace('"EDISON ELECTRIC"', 'an old engraved name').replace('"GENERAL ELECTRIC"', 'a new engraved name')
    return s

# row id -> spoken phrase it starts on (in film order). None = part card.
ANCHORS = [
 ('P1:01', 'Why does every wall socket'), ('P1:02', 'Because transformers lift'), ('P1:03', 'At stake were'),
 ('P1:04', 'It began on the afternoon'), ('P1:05', 'Eight months earlier'), ('P1:06', 'Pearl Street was his'),
 ('P1:07', 'about four hundred lamps'), ('P1:08', 'Picture yourself on those'), ('N1:DC_DROP', 'Push low-voltage direct'),
 ('N1:STATIONS', 'Edison would have needed'), ('N1:LAMP', 'So how could you shrink'),
 ('P2:01', None), ('P2:02', 'The physics is clear'), ('N2:SAFETY', 'The catch was safety'),
 ('N2:INDUCTION', 'In the eighteen-eighties, direct current'), ('P2:03', 'In eighteen eighty-five, building'),
 ('P2:04', 'wired in parallel'), ('P2:05', 'That year, George Westinghouse'), ('P2:06', 'and backed engineer William'),
 ('P2:07', 'On the twentieth of March'), ('P2:08', 'First, he proved'), ('P2:09', 'The transformer principle worked'),
 ('P3:01', None), ('P3:02', "Cities didn't just want"), ('P3:03', 'In June eighteen eighty-four'),
 ('P3:04', 'When Edison declined'), ('P3:05', "Tesla's mechanism was"), ('N3:ROTATING', 'As coils energi'),
 ('P3:06', 'On the eighteenth of March'), ('P3:07', 'Galileo Ferraris presented'), ('P3:08', 'yet never patented'),
 ('P3:09', 'Weeks later'), ('N3:BOTH', 'Now alternating current had both'),
 ('P4:01', None), ('P4:03', 'Wrong'), ('P4:02', 'Thomas Edison held fast'), ('P4:04', 'Overhead high-voltage lines'),
 ('P4:05', 'Electrical engineer Harold Brown'), ('P4:06', 'receiving workspace'), ('P4:07', 'When New York State'),
 ('P4:08', 'On the sixth of August'), ('P4:09', 'Meanwhile, financiers'), ('N4:FACEOFF', 'Now Westinghouse and General'),
 ('P5:01', None), ('P5:02', 'For the eighteen ninety-three'), ('P5:03', 'Then came the twist'),
 ('P5:04', 'When the fair opened'), ('P5:05', 'while Nikola Tesla demonstrated'), ('P5:06', 'Encouraged by European'),
 ('P5:07', 'Then on the fifteenth of November'), ('P5:08', 'more than twenty times'),
 ('P6:01', None), ('N6:AC_WAVE', 'Look at the wall socket'), ('P6:02', 'Beyond your town'), ('P6:03', 'Yet there is a quiet twist'), ('N6:RECTIFY', 'because electronics inside'),
 ('P6:04', 'And beneath our oceans'), ('N6:BOTH', 'Alternating current won the war'), ('N6:NEXT', 'Nearly half a century'),
 ('P6:05', 'END')]

NEW = {
 'N1:DC_DROP': ('code_graphic', 'Own house diagram, cream-on-brown ink on period paper: a 110 V DC line runs from a powerhouse; a voltage gauge at each quarter-mile falls while the wire thickens to compensate; past one mile the lamp at the end dims (how DC loses voltage over distance).', {'data': ['110 V DC: voltage sags with distance']}),
 'N1:STATIONS': ('flow', '3D cartoon bird\'s-eye 1880s Manhattan street grid at dusk: small brick powerhouses with chimneys sit on almost every block, each lighting only its own few streets in warm pools of light.', {'label': ['A STATION PER DISTRICT']}),
 'N1:LAMP': ('flow', '3D cartoon close-up of a small Victorian bedside lamp with a carbon-filament bulb glowing softly on a wooden nightstand, a thin wire leading off into the dark, warm candle-like light.', {}),
 'N2:SAFETY': ('flow', '3D cartoon 1880s street at dusk: a thin humming overhead wire arrives at a brick house; at the front door a small brass step-down box glows softly and a plain short wire carries gentle light to a parlour lamp inside.', {'label': ['UP TO TRAVEL, DOWN TO USE']}),
 'N2:INDUCTION': ('code_graphic', 'Own house diagram of how AC works: DC drawn as a flat steady line beside AC drawn as a wave that reverses; the AC coil\'s magnetic field lines swell and collapse through an iron core and induce a wave in a second coil with no moving parts; a DC coil beside it induces nothing after the first instant.', {'label': ['CHANGING FIELD, NEW VOLTAGE']}),
 'N3:ROTATING': ('code_graphic', 'Own house diagram of a rotating magnetic field: two coil pairs on a ring fed by two waves a quarter-cycle out of step; the combined field arrow sweeps smoothly round and a copper rotor follows it, no brushes.', {'label': ['TWO WAVES, ONE SPIN']}),
 'N3:BOTH': ('flow', '3D cartoon period workbench: a brass transformer on an iron ring and a compact brushless induction motor side by side, the motor rotor turning smoothly while a lamp glows above, warm workshop light.', {}),
 'N4:FACEOFF': ('flow', '3D cartoon 1892 split scene: two rival company headquarters face each other across a lamplit street, one with a brass generator in its window, the other with rows of glowing bulbs, a large unlit fairground in the distance under twilight.', {}),
 'N6:AC_WAVE': ('code_graphic', 'Own house diagram: opens on a modern wall socket, then an alternating current wave draws itself in real time, one full cycle marked; a counter beside it ticks 50 cycles per second (Britain and Europe) and 60 (North America); an arrow flips direction twice per cycle.', {'data': ['50 or 60 cycles a second']}),
 'N6:RECTIFY': ('code_graphic', 'Own house diagram of AC to DC: a reversing wave enters a charger; a bridge of four diodes flips the negative halves up; a capacitor smooths the bumps into a flat steady DC line feeding a battery symbol.', {'label': ['AC IN, DC OUT']}),
 'N6:BOTH': ('flow', '3D cartoon sweeping warm golden-dusk aerial over a modern coastline: steel AC pylons march inland to a lit city while a glowing subsea cable runs out to sea from a converter station, both carrying light.', {'label': ['ROOM FOR BOTH']}),
 'N6:NEXT': ('flow', '3D cartoon 1945 New Mexico desert before dawn: a lone steel test tower stands on flat scrubland under deep blue sky, distant mountains, a faint warm glow on the horizon, no people.', {}),
}

def find(phrase, after):
    target = norm(phrase)  # letters/digits only, so hyphen or spacing differences in the timings don't matter
    for i in range(after, len(NW)):
        j, buf = i, ''
        while j < len(NW) and len(buf) < len(target) and target.startswith(buf):
            buf += NW[j]; j += 1
        if buf.startswith(target): return i, j  # prefix match: a phrase may end mid-word (ASR spells 'energized')
    raise SystemExit(f'anchor not found after word {after}: {phrase!r}')

MAX_CUT, MIN_CUT, TARGET = 6.0, 2.0, 5.0
SPLITS = {  # forced beat splits inside a row: the cut lands in the word gap just before each phrase (review F1/F4/F6/F7)
 'P1:03': ['and the surprise twist', 'inside your phone'],
}
def gap_before(phrase, t0, t1):
    i, _ = find(phrase, 0)
    while not (t0 - 1e-6 <= words[i]['start'] <= t1 + 1e-6): i, _ = find(phrase, i + 1)
    return round((words[i-1]['end'] + words[i]['start']) / 2, 3)

def dp_cuts(t0, t1):
    """Split [t0, t1] at clean word gaps so every cut is MIN_CUT..MAX_CUT s, nearest 5 s, preferring wide gaps."""
    if t1 - t0 <= MAX_CUT + 1e-9: return [(t0, t1)]
    ws = [w for w in words if w['start'] >= t0 - 1e-6 and w['end'] <= t1 + 1e-6]
    pts = [t0] + [round((x['end'] + y['start']) / 2, 3) for x, y in zip(ws, ws[1:]) if y['start'] - x['end'] >= 0.03] + [t1]
    wid = {round((x['end'] + y['start']) / 2, 3): y['start'] - x['end'] for x, y in zip(ws, ws[1:])}
    best = {0: (0.0, None)}
    for j in range(1, len(pts)):
        for i in range(j):
            if i not in best: continue
            L = pts[j] - pts[i]
            if L > MAX_CUT + 1e-9 or L < MIN_CUT: continue
            c = best[i][0] + (L - TARGET) ** 2 - 2.0 * wid.get(pts[j], 0.5) + 1.0
            if j not in best or c < best[j][0]: best[j] = (c, i)
    assert len(pts) - 1 in best, ('no clean split within 6.0 s', t0, t1)
    out, j = [], len(pts) - 1
    while j: i = best[j][1]; out.append((pts[i], pts[j])); j = i
    return out[::-1]

def cuts_for(t0, t1, rid=None):
    bounds = [t0] + [gap_before(ph, t0, t1) for ph in SPLITS.get(rid, [])] + [t1]
    return [c for a, b in zip(bounds, bounds[1:]) for c in dp_cuts(a, b)]

# chapter windows
parts = {c['part']: (c['start_s'], round(c['start_s'] + c['duration_s'], 3)) for c in chap['chapters']}
v01 = {}
for p in range(1, 7):
    for r in json.load(open(F/f'07_Edit-Project/parts/part-0{p}_plates_v01.json'))['plates']: v01[r['id']] = r

# resolve anchor times
spans, wi = [], 0
for rid, ph in ANCHORS:
    p = int(rid[1])
    if ph is None:
        spans.append([rid, p, round(parts[p-1][1], 3), round(parts[p][0], 3)]); continue  # raw silent part gap only (F2)
    if ph == 'END': spans.append([rid, p, parts[6][1], None]); continue
    i, j = find(ph, wi); wi = j
    spans.append([rid, p, words[i]['start'] if rid != 'P1:01' else 0.0, None])
# out-points: next span's in-point (cards start 0.7 s before part, so previous row ends at part end)
for k, s in enumerate(spans):
    if s[3] is not None: continue
    if s[0] == 'P6:05': s[3] = round(parts[6][1] + 4.0, 3); continue
    nxt = spans[k+1]
    s[3] = round(parts[s[1]][1], 3) if nxt[1] != s[1] else nxt[2]
for k, s_ in enumerate(spans):  # the first row of each part starts where the part's VO starts
    if k and spans[k-1][0] in ('P2:01', 'P3:01', 'P4:01', 'P5:01', 'P6:01'): s_[2] = round(parts[s_[1]][0], 3)
# rows that sit on a part's last line run to the part end (not into the gap); first row of each part starts at the card
tot = {'cuts': 0, 'flow_stills_0cr': 0, 'lite_clips': 0, 'code_graphic': 0, 'archive_parallax': 0, 'card': 0, 'explorer_clips': 0}
flags, rows_by_part = [], {p: [] for p in range(1, 7)}
for rid, p, a0, a1 in spans:
    r = v01.get(rid)
    if r is None:
        kind, desc, ov = NEW[rid]
        r = {'id': rid, 'source_kind': 'code_graphic' if kind == 'code_graphic' else 'flow_new_v02', 'explorer': False,
             'shot_description': desc, 'teach_overlays': ov, 'prompt': None if kind == 'code_graphic' else
             f'Premium 3D cartoon in HOS warm period palette. {desc} Stable warm light, zero flicker. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.'}
    sk = r['source_kind']; card = sk == 'chapter_or_end_card'
    cs = [(a0, a1)] if card else cuts_for(a0, a1, rid)
    for j, (a, b) in enumerate(cs):
        spoken = ' '.join(w['text'] for w in words if w['start'] >= a - 1e-6 and w['end'] <= b + 1e-6)
        flow = sk.startswith('flow_')
        row = {'id': f"{rid}{chr(97+j) if len(cs) > 1 else ''}", 'v01_row': rid if rid in v01 and not rid.startswith('N') else None,
               'film_in_s': round(a, 3), 'film_out_s': round(b, 3), 'dur_s': round(b - a, 3), 'spoken_under_cut': spoken,
               'source_kind': 'flow_still_then_veo_3_1_lite' if flow else sk, 'explorer': bool(r.get('explorer')),
               'shot_description': anon(r['shot_description']) if flow else r['shot_description'],
               'teach_overlays': r.get('teach_overlays', {}) if j == 0 else {}, 'generation_authorized': False}
        if flow:
            # prompts are rebuilt from the v01 shot description (the v01 prompt fields had bare "the inventor" swaps that Flow can't picture)
            pr = ('Premium 3D cartoon in HOS warm period palette. ' + anon(r['shot_description']).removeprefix('once. ') +
                  ' Stable warm light, zero flicker, zero lava drip or molten bead. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. No Explorer. No Orbit.')
            pr = re.sub(r'\s*\((ANSWER|CORE|STAKES|FIRST REAL|sequential|credited|moving plate|aligned|HOTU|dignified)[^)]*\)', '', pr)
            if len(cs) > 1: pr = pr.replace('Premium 3D cartoon', f'Premium 3D cartoon (angle {j+1} of {len(cs)} on this beat: new camera position, same set)', 1)
            if r.get('explorer'): pr = pr.replace('No Explorer. ', 'The Explorer exactly as the attached character sheet. ')
            row.update({'still_model': 'Nano Banana 2.1 (0 cr)', 'clip_model': 'Veo 3.1 - Lite 8 s (5 cr)', 'prompt': pr, 'credits_try1': 5})
            tot['flow_stills_0cr'] += 1; tot['lite_clips'] += 1; tot['explorer_clips'] += bool(r.get('explorer'))
        else:
            row['credits_try1'] = 0; tot['card' if card else sk] += 1
            if sk == 'archive_parallax':
                row['archive_need'] = 'credited public-domain portrait or engraving (Commons/LoC), parallax over a moving 0-cr house plate; no Flow face'
        if sk == 'code_graphic' and len(cs) > 1: row['build_stage'] = f'{j+1} of {len(cs)}: the diagram adds its next step on this cut'
        if not card and row['dur_s'] < 4.0: flags.append(f"{row['id']} {row['dur_s']} s (under 4 s: a 6.5-8 s line split in two, or a short sequential card)")
        if row['dur_s'] > 6.5 and not card: flags.append(f"{row['id']} {row['dur_s']} s (over 6.5 s)")
        assert not re.search(r'Edison|Tesla|Westinghouse|Stanley|Ferraris|Harold', row.get('prompt') or ''), row['id']
        rows_by_part[p].append(row); tot['cuts'] += 1

# coverage: every second of the VO is under exactly one cut
allr = sorted((r for p in rows_by_part.values() for r in p), key=lambda r: r['film_in_s'])
for x, y in zip(allr, allr[1:]):
    assert abs(x['film_out_s'] - y['film_in_s']) < 1e-3, (x['id'], x['film_out_s'], y['id'], y['film_in_s'])
nc = [r for r in allr if r['source_kind'] != 'chapter_or_end_card']
bb = [(x['id'], y['id']) for x, y in zip(nc, nc[1:]) if x['source_kind'] == y['source_kind'] == 'code_graphic' and (x['v01_row'] or x['id'].rstrip('abcdefgh')) != (y['v01_row'] or y['id'].rstrip('abcdefgh'))]
assert not bb, ('two full-frame graphics back to back', bb)
in_word = [r['id'] for r in allr for w in words if w['start'] + 0.02 < r['film_out_s'] < w['end'] - 0.02]
assert not in_word, in_word
# edit timeline: +0.8 s silence inserted at each part join so the 0.7 s gap becomes a 1.5 s card with no words under it
EDIT_INSERT_S = 0.8
for r in allr:
    ins = EDIT_INSERT_S * sum(1 for q in range(2, 7) if r['film_in_s'] >= parts[q][0] - 1e-6)
    card_ins = EDIT_INSERT_S if r['source_kind'] == 'chapter_or_end_card' and r['id'] != 'P6:05' else 0
    if card_ins: ins -= 0  # card starts before its part, so it is not yet shifted by its own insert
    r['vo_in_s'], r['vo_out_s'] = r['film_in_s'], r['film_out_s']
    r['edit_in_s'] = round(r['film_in_s'] + ins, 3); r['edit_out_s'] = round(r['film_out_s'] + ins + card_ins, 3)
    r['edit_dur_s'] = round(r['edit_out_s'] - r['edit_in_s'], 3)
cards_speech = [r['id'] for r in allr if r['source_kind'] == 'chapter_or_end_card' and r['spoken_under_cut']]
assert not cards_speech, cards_speech
over = [(r['id'], r['dur_s']) for r in allr if r['source_kind'] != 'chapter_or_end_card' and r['dur_s'] > 6.0 + 1e-9]
assert not over, over
wc = {}
for r in allr:
    for w in words:
        if w['start'] >= r['film_in_s'] - 1e-6 and w['end'] <= r['film_out_s'] + 1e-6: wc[id(w)] = wc.get(id(w), 0) + 1
assert len(wc) == len(words) and set(wc.values()) == {1}, ('word coverage', len(wc), len(words))

def t_of(ph): i, j = find(ph, 0); return words[i]['start'], words[j-1]['end']
ms = {'answer image on screen (P1:01)': ((0.0, 0.0), 5.0), 'title question': (t_of('Why does every wall socket use alternating current instead of Edisons direct current'), 8.0),
      'promise (Because transformers ... home)': (t_of('Because transformers lift alternating current to cross whole cities and that physics sparked the battle that wired your home'), 15.0),
      'stakes (At stake ... today)': (t_of('At stake were vast fortunes in copper deadly high voltage risks and the surprise twist that still puts direct current inside your phone today'), 25.0),
      'first real fact (4 September 1882 ... Pearl Street)': (t_of('It began on the afternoon of the 4th of September 1882 in Lower Manhattan when Thomas Edison switched on Pearl Street Station'), 45.0)}
milestones = {k: {'line_starts_s': round(v[0][0], 3), 'line_ends_s': round(v[0][1], 3), 'limit_s': v[1], 'starts_by_limit': v[0][0] <= v[1], 'ends_by_limit': v[0][1] <= v[1]} for k, v in ms.items()}
explorer_first = min(r['film_in_s'] for r in allr if r['explorer'])

lite = tot['lite_clips']; retry = -(-lite // 4)
pricing = {'source': 'Live Flow price read 22 Dec 2026 (137 FLOW_PRICING_LIVE_2026-12-22_J6232.json): Nano Banana 2.1 still 0 cr; Veo 3.1 - Lite 5 cr for a 4-8 s clip; Lower Priority not offered.',
           'stills_0cr': tot['flow_stills_0cr'], 'lite_clips_try1': lite, 'credits_try1': 5*lite,
           'retakes_one_in_four': retry, 'credits_with_retakes': 5*(lite + retry), 'gbp': 0,
           'zero_credit_rows': tot['code_graphic'] + tot['archive_parallax'] + tot['card']}
for p, rows in rows_by_part.items():
    src = json.load(open(F/f'07_Edit-Project/parts/part-0{p}_plates_v01.json'))
    doc = {k: v for k, v in src.items() if k not in ('summary', 'plates', 'post_5_dec_flow_policy', 'mint')}
    doc.update({'version': 'v02_j6791_vo_natural_v02', 'task': 'J6791', 'vo_file': '02_Voiceover/hos128_long_natural_v02.wav',
                'vo_timings': '02_Voiceover/delivery_natural_v02/WORD_TIMINGS.json', 'vo_duration_s': chap['duration_s'],
                'part_window_s': list(parts[p]), 'flow_policy': 'Nano Banana 2.1 still (0 cr) as start frame, then Veo 3.1 - Lite 8 s (5 cr). Omni 1.2 Flash rows from v01 moved to Lite. No named people in any prompt.',
                'plates': rows})
    json.dump(doc, open(F/f'07_Edit-Project/parts/part-0{p}_plates_v03.json', 'w'), indent=2, ensure_ascii=False)
plan = {'film': '128', 'version': 'v02_j6791', 'task': 'J6791', 'status': 'RETIMED_TO_VO_NATURAL_V02_AWAITS_NON_MAKER_SCRIPT_CHECK_AND_CHIEF_PRICE_PASS',
        'generation_authorized': False, 'script_file': '01_Script/edison_tesla_ac_dc_script_master_v03.md',
        'vo': {'ruling': '02_Voiceover/CHIEF_RULING_VO_natural_v02.md', 'duration_s': chap['duration_s'],
               'timings': '02_Voiceover/delivery_natural_v02/WORD_TIMINGS.json', 'timings_sha256': hashlib.sha256((VO/'WORD_TIMINGS.json').read_bytes()).hexdigest(), 'wav': '02_Voiceover/hos128_long_natural_v02.wav', 'wav_sha256': hashlib.sha256((F/'02_Voiceover/hos128_long_natural_v02.wav').read_bytes()).hexdigest()},
        'cut_rule': 'Each row starts on its script line (ANCHORS in tools/retime_v02_j6791.py); picture changes every 4-6 s at the widest word gap; no in-word cuts; chapter cards 1.5 s over the part gap; end card 4 s after the last word (extend per STUDIO_PLAYBOOK.md section 7 at edit).',
        'first_minute': milestones, 'explorer_first_on_screen_s': explorer_first,
        'library_reuse': 'No accepted HOS library plate shows this film\'s places, people or apparatus (searched 02_Video-Projects for Edison/Tesla/Westinghouse/Pearl Street/Niagara: none). Reused: the Explorer character sheet (01_Character) and the house code-graphic kit. Archive portraits are credited public-domain images at 0 cr.',
        'reference_pictures_needed': [
          'Explorer character sheet (01_Character/CHARACTER_BIBLE.md sheet) for P2:09 and P5:05',
          'Public-domain portraits for archive parallax: Edison (P1:05), Westinghouse (P2:05), William Stanley Jr. (P2:06), Tesla (P3:03, P3:09), Galileo Ferraris (P3:06), Harold P. Brown (P4:05), Edison + Westinghouse (P4:02)',
          'Look references (PD photos used only as still references, never named in the prompt) for the inventor, engineer and industrialist described in P1:03, P3:04, P5:03, P5:04',
          'Period references: Pearl Street Station dynamo room engraving (P1:04, P1:06); Ganz ZBD closed-core transformer (P2:03, P2:04); Great Barrington 1886 transformer (P2:07, P2:09); Tesla 1888 induction motor patent drawing (P3:05, N3:BOTH); 1888 blizzard wire photos (P4:04); 1893 Court of Honor at night (P5:04, P5:05); Adams Power Plant generator hall (P5:06)',
          'Each new start frame seeds from the last KEEP still in the same set (STUDIO_PLAYBOOK plate library rule 2)'],
        'pricing': pricing, 'totals': tot, 'flags': flags,
        'parts': [{'part': f'0{p}', 'film_in_s': parts[p][0], 'film_out_s': parts[p][1], 'cuts': len(rows), 'board': f'parts/part-0{p}_plates_v03.json'} for p, rows in rows_by_part.items()]}
json.dump(plan, open(F/'07_Edit-Project/PICTURE_PLAN_v03.json', 'w'), indent=2, ensure_ascii=False)
print(json.dumps(tot)); print(json.dumps(pricing)); print(json.dumps(milestones)); print('explorer first', explorer_first)
for p, rows in rows_by_part.items():
    d = [r['dur_s'] for r in rows if r['source_kind'] != 'chapter_or_end_card']; print(p, len(rows), min(d), max(d))
print('\n'.join(flags))
