#!/usr/bin/env python3
"""J6801 (v03, from J6791 v02 + J6792 review F1-F11, M1-M3): re-time HOS 128 v01 picture boards to natural v02 WORD_TIMINGS (634.734 s).

Each picture row is anchored to the script line it illustrates (ANCHORS: a phrase searched in the measured
word timings; the row runs from its phrase to the next row's phrase). Inside a row the picture changes
every 4-6 s, cut at the widest gap between words (no in-word cuts). Chapter cards take one 1.5 s cut over
the 0.7 s part gap (0.7 s before + 0.8 s into the part); the end card follows the last word.
New rows (N*) are our own code diagrams for how AC and DC work, plus two closing plates the v01 board lacked.
Flow prompts never name a famous person (they describe look and dress). Pricing: Nano Banana 2.1 still
0 cr, then Veo 3.1 - Lite 5 cr per clip (137 J6232 live price read, 22 Dec 2026). Nothing generated."""
import json, re, pathlib, hashlib, math
F = pathlib.Path(__file__).resolve().parents[2]
VO = F/'02_Voiceover/delivery_natural_v02'
WT = json.load(open(VO/'WORD_TIMINGS.json'))
words = [w for w in WT['words'] if w['type'] == 'word']
chap = json.load(open(VO/'CHAPTER_TIMINGS.json'))
import os
WAV_RULING_SHA = 'b9e7988f1265783e558c0d30b79cb64802f07098d134f6d006f792a35161eda0'  # CHIEF_RULING_VO_natural_v02.md
WAV = pathlib.Path(os.environ.get('HOS128_WAV', F/'02_Voiceover/hos128_long_natural_v02.wav'))  # media is not in git: point at the shared checkout copy
WAV_SHA = hashlib.sha256(WAV.read_bytes()).hexdigest()
assert WAV_SHA == WAV_RULING_SHA, ('passed WAV hash mismatch', WAV_SHA)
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
 'P2:02': ['What heats a wire', 'Raise voltage ten'],
 'N2:INDUCTION': ['Because it reverses', 'induces a new voltage'],
 'P2:08': ['stepping five hundred', 'across thirty series', 'Then along Main', 'five hundred volts to six'],
 'P2:09': ['Yet Edison still'],
 'P3:03': ['reached New York'],
 'P3:05': ['send two or more'],
 'N3:ROTATING': ['field that dragged', 'no sparks'],
 'P3:09': ['foundational American', 'In July eighteen', 'licensed Teslas'],
 'P4:04': ['and the great blizzard', 'Edisons camp'],
 'P5:03': ['Imagine standing', 'Barred from', 'out a two-piece'],
 'P5:06': ['Soon even General', 'On the twenty-sixth'],
 'P5:08': ['One grid had linked'],
 'N6:AC_WAVE': ['alternating current completing', 'Fifty or sixty complete', 'reversing direction twice'],
 'P6:04': ['With solid-state', 'Today ultra-long'],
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
    pun = {round((x['end'] + y['start']) / 2, 3) for x, y in zip(ws, ws[1:]) if x['text'].rstrip()[-1:] in '.,?!;:'}  # clause ends
    best = {0: (0.0, None)}
    for j in range(1, len(pts)):
        for i in range(j):
            if i not in best: continue
            L = pts[j] - pts[i]
            if L > MAX_CUT + 1e-9 or L < MIN_CUT: continue
            c = best[i][0] + 0.5 * (L - TARGET) ** 2 - 2.0 * wid.get(pts[j], 0.5) - (3.0 if pts[j] in pun or j == len(pts) - 1 else 0.0) + 1.0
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
import sys; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from beats_v03_j6801 import BEATS
from archive_v03_j6801 import ARCHIVE
KIND = {'F': 'flow_still_then_veo_3_1_lite', 'C': 'code_graphic', 'A': 'archive_parallax', 'K': 'chapter_or_end_card'}
NAME_RE = re.compile(r'Edison|Tesla|Westinghouse|Stanley|Ferraris|Harold|Kemmler|Thomson|Thompson|Houston|General Electric|Sprague|Gaulard|Gibbs|Zipernowsky|Bl[aá]thy|D[eé]ri|\bBrown\b')
BAN_RE = re.compile(r'\b(card|title|caption|label|diagram|text|letters?|chart|graph|explainer|cutting to|snapping back|cuts? to|then cut|split[- ]screen)\b', re.I)
tot = {'cuts': 0, 'flow_stills_0cr': 0, 'lite_clips': 0, 'code_graphic': 0, 'archive_parallax': 0, 'card': 0, 'explorer_clips': 0}
flags, rows_by_part, seen = [], {p: [] for p in range(1, 7)}, set()
for rid, p, a0, a1 in spans:
    card = rid in ('P2:01', 'P3:01', 'P4:01', 'P5:01', 'P6:01', 'P6:05')
    cs = [(a0, a1)] if card else cuts_for(a0, a1, rid)
    for j, (a, b) in enumerate(cs):
        cid = f"{rid}{chr(97+j) if len(cs) > 1 else ''}"; seen.add(cid)
        assert cid in BEATS, ('no v03 beat for cut', cid)
        k, starts, desc, ov, *ex = BEATS[cid]; ex = ex[0] if ex else {}
        spoken = ' '.join(w['text'] for w in words if w['start'] >= a - 1e-6 and w['end'] <= b + 1e-6)
        assert norm(spoken).startswith(norm(starts)), ('beat sits on the wrong words', cid, starts, spoken[:40])
        assert (k == 'K') == card, cid
        sk = KIND[k]
        row = {'id': cid, 'v01_row': rid if rid in v01 else None, 'film_in_s': round(a, 3), 'film_out_s': round(b, 3), 'dur_s': round(b - a, 3),
               'spoken_under_cut': spoken, 'source_kind': sk, 'explorer': bool(ex.get('explorer')),
               'shot_description': desc if k != 'A' else ARCHIVE[desc]['shows'], 'teach_overlays': ov, 'generation_authorized': False}
        if ov: row['overlay_timing'] = {kk: {'in_s': round(a, 3), 'out_s': round(b, 3)} for kk in ov}
        if k == 'F':
            pr = ('Premium 3D cartoon in the HOS warm period palette. ' + desc +
                  ' One continuous shot. Stable warm light, zero flicker, zero lava drip or molten bead. No readable words or numbers anywhere. Silent. Continuous motion through the final frame. ' +
                  ('The Explorer exactly as the attached character sheet. ' if row['explorer'] else 'No Explorer. ') + 'No Orbit.')
            assert not NAME_RE.search(pr), ('name in prompt', cid, NAME_RE.search(pr).group())
            assert not BAN_RE.search(desc), ('edit-only word in Flow prompt', cid, BAN_RE.search(desc).group())
            assert pr.count('3D cartoon') == 1, cid
            row.update({'still_model': 'Nano Banana 2.1 (0 cr)', 'clip_model': 'Veo 3.1 - Lite 8 s (5 cr)', 'prompt': pr, 'credits_try1': 5})
            tot['flow_stills_0cr'] += 1; tot['lite_clips'] += 1; tot['explorer_clips'] += row['explorer']
        else:
            row['credits_try1'] = 0; tot['card' if card else sk] += 1
            if k in ('A', 'C'): row['backdrop'] = ex['backdrop']
            if k == 'A': row['archive_ref'] = desc; row['archive'] = ARCHIVE[desc]
        if not card and row['dur_s'] < 4.0: flags.append(f"{cid} {row['dur_s']} s (under 4 s: one clause; it holds on its own words)")
        rows_by_part[p].append(row); tot['cuts'] += 1
assert seen == set(BEATS), ('beats with no cut', set(BEATS) - seen)
# coverage: every second of the VO is under exactly one cut
allr = sorted((r for p in rows_by_part.values() for r in p), key=lambda r: r['film_in_s'])
for x, y in zip(allr, allr[1:]):
    assert abs(x['film_out_s'] - y['film_in_s']) < 1e-3, (x['id'], x['film_out_s'], y['id'], y['film_in_s'])
nc = [r for r in allr if r['source_kind'] != 'chapter_or_end_card']
bb = [(x['id'], y['id']) for x, y in zip(nc, nc[1:]) if x['source_kind'] == y['source_kind'] == 'code_graphic' and (x['v01_row'] or x['id'].rstrip('abcdefgh')) != (y['v01_row'] or y['id'].rstrip('abcdefgh'))]
import os
if not os.environ.get('V03_DUMP'): assert not bb, ('two full-frame graphics back to back', bb)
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

# ---- price (F10): whole-film cap 600 Flow credits and GBP 0; pilot and retries inside it; one retry per row at most ----
CAP = 600; LITE = 5; OMNI_PER_S = 3  # 22 Dec 2026 read (137 J6232): Lite 5 cr per 4-8 s clip; Omni 1.2 Flash 720p 3 cr per second
omni = lambda r: OMNI_PER_S * max(4, math.ceil(r['dur_s'] + 1.0))  # hold plus 1 s of handles, whole seconds, 4 s minimum
flow_rows = [r for r in allr if r['source_kind'].startswith('flow')]
FRAGILE = re.compile(r'spark|glow|pulse|pulsing|ripple|bloom|shimmer|flicker|light up|lights up|swells', re.I)
fragile = [r['id'] for r in flow_rows if FRAGILE.search(r['shot_description'])]
explorer_rows = [r['id'] for r in flow_rows if r['explorer']]
PILOT = ['P1:01a', 'P1:03a', 'P2:09b']  # fragile-light hero, sparks-and-copper, Explorer: minted first on Lite and UAT-checked before any other row
assert all(x in [r['id'] for r in flow_rows] for x in PILOT)
by = {r['id']: r for r in flow_rows}
try1 = LITE * len(flow_rows)
sA = try1; retriesA = (CAP - sA) // LITE
ex_omni = sum(omni(by[x]) for x in explorer_rows)
sB = try1 - LITE * (len(explorer_rows) - 1) + ex_omni  # pilot Explorer row's Lite try is sunk; the other Explorer row goes straight to Omni
HERO = ['P1:01a', 'P1:03a', 'P1:03c']  # first-30-second fragile-light rows that would move to Omni if the pilot fails on light
hero_omni = sum(omni(by[x]) for x in HERO)
sC = try1 - LITE * (len(HERO) - 2) + hero_omni  # P1:01a and P1:03a Lite tries are sunk (pilot); P1:03c goes straight to Omni
sBC = sC - LITE * (len(explorer_rows) - 1) + ex_omni
scen = {
 'A_pilot_passes_on_Lite': {'credits_before_retries': sA, 'lite_retries_that_fit': retriesA, 'worst_case_total': sA + LITE * retriesA},
 'B_explorer_fails_Lite': {'explorer_rows_to_omni_720p': explorer_rows, 'omni_credits': ex_omni, 'credits_before_retries': sB, 'lite_retries_that_fit': (CAP - sB) // LITE, 'worst_case_total': sB + LITE * ((CAP - sB) // LITE)},
 'C_fragile_light_fails_Lite': {'hero_rows_to_omni_720p': HERO, 'omni_credits': hero_omni, 'other_fragile_rows': 'stay on Lite; their one retry uses the steady-light rewrite (no pulsing, no flicker words) instead of Omni',
                                'credits_before_retries': sC, 'lite_retries_that_fit': (CAP - sC) // LITE, 'worst_case_total': sC + LITE * ((CAP - sC) // LITE)},
 'B_and_C': {'credits_before_retries': sBC, 'lite_retries_that_fit': (CAP - sBC) // LITE, 'worst_case_total': sBC + LITE * ((CAP - sBC) // LITE)},
}
for k, v in scen.items(): assert v['worst_case_total'] <= CAP, (k, v)
pricing = {'source': 'Last live Flow price read 22 Dec 2026 (137 FLOW_PRICING_LIVE_2026-12-22_J6232.json): Nano Banana 2.1 still 0 cr; Veo 3.1 - Lite 5 cr for a 4, 6 or 8 s clip; Omni 1.2 Flash 720p 3 cr per second; Lower Priority not offered. Prices are re-read live before the pilot; if they changed, this table is re-run before any mint.',
           'cap_credits': CAP, 'gbp': 0, 'stills_0cr': len(flow_rows), 'lite_clips_try1': len(flow_rows), 'credits_try1': try1,
           'reserve_credits': CAP - try1, 'retry_rule': 'one retry per row at most; retries only from the reserve; stop at the cap (no overage, no top-up)',
           'pilot': {'rows': PILOT, 'credits': LITE * len(PILOT), 'counts_inside_try1': True, 'rule': 'mint these three first on Lite; a first-use UAT check of light stability and the Explorer before any other row is minted'},
           'omni_escalation': 'NOT authorised by this plan. Only a Chief ruling after a failed pilot moves a row to Omni 1.2 Flash 720p, priced as in the scenarios.',
           'fragile_light_rows': fragile, 'explorer_rows': explorer_rows, 'scenarios': scen,
           'zero_credit_rows': tot['code_graphic'] + tot['archive_parallax'] + tot['card'],
           'superseded': 'v02 counted 84 clips + 21 one-in-four retakes = 525 cr; that was a planning scenario only.'}
TITLES = {int(m.group(1)): m.group(2).strip() for m in re.finditer(r'^## PART 0(\d): ([^(]+?)\s*\(', (F/'01_Script/edison_tesla_ac_dc_script_master_v03.md').read_text(), re.M)}
assert len(TITLES) == 6 and all(len(t) > 8 for t in TITLES.values()), TITLES
# archive: every picture verified, none used 5 or more times (RULES banned list)
from collections import Counter
uses = Counter(r['archive_ref'] for r in allr if r['source_kind'] == 'archive_parallax')
assert max(uses.values()) < 5, uses
unverified = sorted(k for k in uses if not (ARCHIVE[k]['file'] and ARCHIVE[k]['license'] and ARCHIVE[k]['verified_utc']))
for p, rows in rows_by_part.items():
    src = json.load(open(F/f'07_Edit-Project/parts/part-0{p}_plates_v01.json'))
    doc = {k: v for k, v in src.items() if k not in ('summary', 'plates', 'post_5_dec_flow_policy', 'mint')}
    doc.update({'title': f'Part 0{p} — {TITLES[p]}', 'version': 'v03_j6801_vo_natural_v02', 'task': 'J6801', 'vo_file': '02_Voiceover/hos128_long_natural_v02.wav',
                'vo_timings': '02_Voiceover/delivery_natural_v02/WORD_TIMINGS.json', 'vo_duration_s': chap['duration_s'],
                'part_window_s': list(parts[p]), 'flow_policy': 'Nano Banana 2.1 still (0 cr) as start frame, then Veo 3.1 - Lite 8 s (5 cr) after the three-row pilot passes. Omni 1.2 Flash only by a Chief ruling after a failed pilot. One continuous shot per prompt, no text, no named people.',
                'plates': rows})
    json.dump(doc, open(F/f'07_Edit-Project/parts/part-0{p}_plates_v03.json', 'w'), indent=2, ensure_ascii=False)
LOOKS = {'inventor (Edison by look)': ['P1:04b', 'P3:04a', 'N3:BOTHb'], 'industrialist (Westinghouse by look)': ['P1:03b', 'P3:09d', 'P5:02c'],
         'young engineer (Tesla by look)': ['P1:03b', 'P3:03b', 'P3:04b', 'P3:09d', 'P5:05'], 'engineer (Stanley by look)': ['P2:07b'], 'engineer (Brown by look)': ['P4:05b', 'P4:07b']}
for k, ids in LOOKS.items():  # every listed row really shows that person, and every row that shows them is listed
    assert all(i in by for i in ids), (k, ids)
look_const = {'inventor (Edison by look)': ('stout clean-shaven American inventor',), 'industrialist (Westinghouse by look)': ('broad-shouldered American industrialist',),
              'young engineer (Tesla by look)': ('tall lean young engineer',), 'engineer (Stanley by look)': ('slim young engineer',), 'engineer (Brown by look)': ('sharp-faced engineer',)}
for k, needles in look_const.items():
    found = sorted(r['id'] for r in flow_rows if any(n in r['prompt'] for n in needles))
    assert found == sorted(LOOKS[k]), (k, found)
gaps = [{'part_join': f'{q-1}->{q}', 'vo_gap_s': [parts[q-1][1], parts[q][0]], 'edit_insert_s': EDIT_INSERT_S,
         'card_edit_s': round(parts[q][0] - parts[q-1][1] + EDIT_INSERT_S, 3)} for q in range(2, 7)]
plan = {'film': '128', 'version': 'v03_j6801', 'task': 'J6801', 'supersedes_for_review': 'v02_j6791 (HOS PR #1253 head 407d1193, kept unmerged)',
        'review_answered': 'J6792 (HOS PR #1254 head 80c60f92): F1-F11, M1-M3; closure table in PICTURE_PLAN_v03_NOTES.md',
        'status': 'V03_AWAITS_INDEPENDENT_RECHECK_AND_CHIEF_PRICE_PASS' if not unverified else 'V03_NOT_READY_ARCHIVE_REFERENCES_UNVERIFIED',
        'archive_unverified': unverified,
        'generation_authorized': False, 'script_file': '01_Script/edison_tesla_ac_dc_script_master_v03.md',
        'script_sha256': hashlib.sha256((F/'01_Script/edison_tesla_ac_dc_script_master_v03.md').read_bytes()).hexdigest(),
        'vo': {'ruling': '02_Voiceover/CHIEF_RULING_VO_natural_v02.md', 'duration_s': chap['duration_s'],
               'timings': '02_Voiceover/delivery_natural_v02/WORD_TIMINGS.json', 'timings_sha256': hashlib.sha256((VO/'WORD_TIMINGS.json').read_bytes()).hexdigest(),
               'wav': '02_Voiceover/hos128_long_natural_v02.wav', 'wav_sha256': WAV_SHA, 'wav_sha256_matches_ruling': WAV_SHA == WAV_RULING_SHA},
        'timelines': {'vo_timeline': 'film_in_s / film_out_s (= vo_in_s / vo_out_s): the passed narration exactly as recorded; every word sits under exactly one cut.',
                      'edit_timeline': 'edit_in_s / edit_out_s: the same cuts after the edit inserts 0.8 s of silence at each of the five part joins, so each chapter card runs 1.5 s over silence. The narration itself is not changed or retimed; the edit only adds silence between parts.',
                      'part_joins': gaps, 'edit_duration_s': round(chap['duration_s'] + 5 * EDIT_INSERT_S, 3)},
        'cut_rule': 'Each row starts on its script line (ANCHORS); forced beat splits (SPLITS) put each picture on its own clause; inside a beat the picture changes at the clean word gap that keeps every cut at 6.0 s or less (prefers clause ends and 5 s). No in-word cuts. Chapter cards sit only on the silent part gap.',
        'first_minute': milestones, 'first_minute_note': 'The promise ends 1.2 s after its 0:15 limit and the stakes line 2.7 s after its 0:25 limit. That comes from the passed narration and stays flagged: the picture plan cannot fix it and does not hide it.',
        'explorer_first_on_screen_s': explorer_first,
        'library_reuse': 'No accepted HOS library plate shows this film\'s places, people or apparatus (v02 search of 02_Video-Projects for Edison/Tesla/Westinghouse/Pearl Street/Niagara: none). Reused: the Explorer character sheet and the house code-graphic kit.',
        'reference_pictures_needed': {
          'explorer_sheet': {'what': 'Explorer character sheet (01_Character)', 'rows': explorer_rows},
          'look_references': {k: {'rows': v, 'what': 'public-domain photo used only as a still reference image, never named in the prompt'} for k, v in LOOKS.items()},
          'archive_pictures': {k: {'rows': sorted(r['id'] for r in allr if r.get('archive_ref') == k), **ARCHIVE[k]} for k in sorted(uses)},
          'seed_rule': 'Each new start frame seeds from the last KEEP still in its set (STUDIO_PLAYBOOK plate library rule 2).'},
        'pricing': pricing, 'totals': tot, 'archive_uses': dict(uses), 'flags': flags,
        'parts': [{'part': f'0{p}', 'title': TITLES[p], 'film_in_s': parts[p][0], 'film_out_s': parts[p][1], 'cuts': len(rows), 'board': f'parts/part-0{p}_plates_v03.json'} for p, rows in rows_by_part.items()]}
json.dump(plan, open(F/'07_Edit-Project/PICTURE_PLAN_v03.json', 'w'), indent=2, ensure_ascii=False)
print(json.dumps(tot)); print(json.dumps(pricing)); print(json.dumps(milestones)); print('explorer first', explorer_first)
for p, rows in rows_by_part.items():
    d = [r['dur_s'] for r in rows if r['source_kind'] != 'chapter_or_end_card']; print(p, len(rows), min(d), max(d))
print('\n'.join(flags))
