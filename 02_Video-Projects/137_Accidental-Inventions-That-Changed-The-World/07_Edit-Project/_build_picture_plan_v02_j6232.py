#!/usr/bin/env python3
"""J6232: re-time HOS 137 PICTURE_PLAN v01 boards to the passed VO word timings (no generation).

Usage: build_v02.py <hos checkout or worktree root> <flow_live_balance> <read_at_utc>
Writes 07_Edit-Project/PICTURE_PLAN_v02.json, parts/part-0N_plates_v02.json,
10_Shorts/S0N_plates_v02.json and 07_Edit-Project/SHOT_LIST_v02.md.
"""
import hashlib, json, math, sys
from pathlib import Path

ROOT = Path(sys.argv[1])
LIVE = int(sys.argv[2])
READ_AT = sys.argv[3]
FILM = ROOT / "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World"
VO = FILM / "02_Voiceover"
EDIT = FILM / "07_Edit-Project"

OMNI, LITE, CODE, CARD = "flow_omni_1_2_flash", "flow_veo_3_1_lite", "code_graphic", "chapter_or_end_card"
STYLE = ("Premium 3D cartoon in HOS warm period palette. {d} Stable warm light, zero flicker. "
         "No readable words or numbers anywhere. Silent. Continuous motion through the final frame. {ex} No Orbit.")

# (anchor phrase, row id, kind, shot, overlays, explorer)  - v01 ids are kept; NEW rows get a letter suffix.
P = {
"01": [
 ("How did five", "P1:01", OMNI, None, {"label": ["FIVE LAB MISTAKES"]}, False),
 ("Not by blind", "P1:02", OMNI, None, {"label": ["WHY DID IT WORK?"]}, False),
 ("From a beating", "P1:03", OMNI, None, {"label": ["FIVE PREPARED MINDS"]}, False),
 ("In 1956", "P1:04a", LITE, "1956 Buffalo electronics bench: a young engineer in shirtsleeves solders a small brass-and-bakelite oscillator beside a stethoscope and a period microphone", {"who": ["Wilson Greatbatch (1919–2011) — electrical engineer"], "when": ["Buffalo, 1956"]}, False),
 ("Reaching into", "P1:04b", LITE, "close-up: the engineer's hand rummages in a wooden parts box of colour-banded resistors and lifts out one oversized resistor without looking", {"label": ["100× RESISTOR ERROR"], "fact": ["100× larger resistor"]}, False),
 ("What would you", "P1:04c", LITE, "the engineer's finger hovers over a bakelite toggle switch on the wired circuit, a hushed workbench, a small dark oscilloscope screen waiting", {}, False),
 ("Instead, Greatbatch's", "P1:04", OMNI, None, {"data": ["100× resistor error — 10 kΩ intended vs 1 MΩ installed → 1.8 ms pulse every 1.0 s"], "scale": ["less than two thousandths of a second — a tiny fraction of a blink"]}, False),
 ("It matched the", "P1:04d", OMNI, "a glowing golden heartbeat trace on a period oscilloscope pulses in time with a softly beating stylised 3D cartoon heart floating beside it on the bench", {}, False),
 ("Before then, external", "P1:05a", LITE, "1950s hospital corridor: a bulky mains-powered external pacemaker cabinet the size of a television set rolls past on a squeaking trolley trailing cables", {}, False),
 ("Greatbatch teamed", "P1:05", OMNI, None, {"label": ["BOW TIE TEAM"], "who": ["William Chardack (1914–2006) — VA chief of surgery", "Andrew Gage (1922–2024) — Buffalo VA surgeon"]}, False),
 ("In May 1958", "P1:05b", LITE, "Buffalo animal laboratory, 1958: a calm sleeping dog under a warm blanket on a padded table while a steady heartbeat trace glows on a small monitor and a tiny sealed prototype sits on a tray", {"when": ["Buffalo, May 1958"]}, False),
 ("Then, in October", "P1:06", LITE, "1958 Stockholm operating theatre in cool clinical light: two surgeons in caps and gowns hold up a small round rechargeable pacemaker unit above a draped table", {"who": ["Rune Elmqvist (1906–1996) — Swedish medical engineer", "Åke Senning (1915–2000) — Swedish cardiac surgeon"], "when": ["Stockholm, October 1958"]}, False),
 ("However, in June", "P1:06a", OMNI, "1960 Buffalo operating theatre: a gloved palm holds a compact epoxy-sealed transistor pacemaker with tiny mercury cells glinting inside, a steady heartbeat trace glowing behind", {"label": ["TWO PACEMAKER FIRSTS"], "when": ["Buffalo, June 1960"]}, False),
 ("But what if", "P1:06b", LITE, "slow push across a cluttered 1830s workshop shelf at dusk: a sagging rubber coat on a peg, cracked rubber boots, empty purses and pawn tickets", {}, False),
],
"02": [
 ("In the 1830s", "P2:01a", LITE, "1830s New England shop window: gleaming India-rubber coats, boots and hats on display in pale morning light", {"when": ["1830s"]}, False),
 ("In summer heat", "P2:01b", LITE, "summer heat haze: a hanging rubber coat sags and drips into a sticky syrupy puddle on the floorboards", {}, False),
 ("In winter frost", "P2:01c", LITE, "winter frost: a stiff rubber coat on an icy porch cracks like brittle toffee when a gloved hand bends it", {}, False),
 ("Self-taught", "P2:02", OMNI, None, {"label": ["WOBURN 1839"], "who": ["Charles Goodyear (1800–1860) — self-taught rubber inventor"]}, False),
 ("For five exhausting", "P2:02a", LITE, "montage-style dolly: Goodyear mixes pale powders into rubber at a cluttered bench, hands a pocket watch across a pawnbroker's counter, then sits behind the bars of a debtors' prison cell", {}, False),
 ("So when the", "P2:02b", LITE, "a small timber workshop in Woburn, Massachusetts in early-1839 winter, smoke curling from its chimney, warm stove light inside", {"when": ["Woburn, 1839"]}, False),
 ("Rubber blended", "P2:03a", OMNI, "macro: a ribbon of rubber mixed with yellow sulfur slips from a hand and lands on a glowing cast-iron stove top, smoke curling up", {}, False),
 ("Instead of melting", "P2:03b", OMNI, "the stove-scorched rubber scrap's edges char dark like leather while its centre stays springy; then the scrap is shown nailed to a frosty door outside, still flexible", {}, False),
 ("Why did nobody", "P2:04", OMNI, None, {}, True),
 ("Years of failed", "P2:04a", LITE, "Goodyear lifts the charred springy scrap to the window light, eyes widening, a thick notebook of failed experiments open beside him", {}, False),
 ("Then came five", "P2:03", LITE, "period brick oven door opens on a rack of rubber test strips baking in steady heat; a brass thermometer needle climbs", {"label": ["VULCANISATION CURE"], "data": ["raw rubber vs vulcanised — 270°F (132°C), hotter than boiling water (212°F)"]}, False),
 ("Yet endless patent", "P2:05", LITE, None, {"label": ["PATENT 3,633"], "when": ["1844, 1860 & 1898"], "fact": ["Died $200,000 in debt"]}, False),
 ("Goodyear found his", "P2:05a", LITE, "the old stove cools in the empty Woburn workshop; the camera drifts toward a dark doorway that opens onto a sunlit Paris laboratory with a tall wooden ladder", {}, False),
],
"03": [
 ("In 1903", "P3:02", OMNI, None, {"label": ["PARIS 1903"], "who": ["Édouard Bénédictus (1878–1930) — French chemist and painter"], "when": ["Paris, 1903"]}, False),
 ("Imagine hearing", "P3:03", OMNI, None, {}, False),
 ("The flask had fractured", "P3:03a", OMNI, "a hand lifts the cracked round flask into window light: a dense spiderweb of fractures, yet every shard stays in place", {"label": ["SPIDERWEB FLASK"]}, False),
 ("Checking his notes", "P3:03b", LITE, "Bénédictus leafs through an ink notebook beside a small corked bottle of clear syrupy liquid", {}, False),
 ("Its solvent had", "P3:03c", OMNI, "macro inside the cracked flask: a thin clear plastic skin clings to the glass, holding the shards together as light glints across it", {}, False),
 ("He labeled the", "P3:03d", LITE, "the labelled cracked flask on a high shelf; time-lapse dust settles and the window light changes through the seasons", {}, False),
 ("Then, in 1909", "P3:03e", LITE, "1909 Paris street: an early open motor car brakes hard and its glass windscreen bursts into flying shards (no people hurt on screen)", {"when": ["Paris, 1909"]}, False),
 ("He pressed a", "P3:04", LITE, None, {"label": ["TRIPLEX 1909"]}, False),
 ("He filed his", "P3:04a", LITE, "a 1909 patent office desk: a brass stamp thumps onto a blank document, then a small new glassworks with a freshly painted shopfront in 1911", {"when": ["1909 & 1911"]}, False),
 ("Because early glass", "P3:04b", LITE, "World War I gas mask with round glass eyepieces on a trench shelf, cross-dissolving to a modern car windscreen gleaming in sun", {"fact": ["Used in gas masks"]}, False),
 ("Three accidents", "P3:04c", LITE, "a resistor, a scorched rubber strip and the cracked flask sit side by side on a desk; the camera slides on to a forgotten glass Petri dish under dust", {}, False),
],
"04": [
 ("On the 3rd", "P4:02", LITE, None, {"label": ["ST MARY'S 1928"], "who": ["Alexander Fleming (1881–1955) — St Mary's bacteriologist"], "when": ["London, September 1928"]}, False),
 ("Sorting culture", "P4:02a", LITE, "close-up: Fleming's hands sort a stack of glass culture plates; one open dish shows a fuzzy blue-green mould spot", {}, False),
 ("Around the mold", "P4:02b", LITE, "macro: around the blue-green mould colony a clear halo spreads where the surrounding bacterial dots fade away", {}, False),
 ("Instead of binning", "P4:02c", LITE, "Fleming at his bench drips mould juice from a pipette into test tubes, a bound scientific journal open beside him", {"when": ["June 1929"]}, False),
 ("However, popular", "P4:03", LITE, "a bound 1929 journal sits on a library shelf as dust gathers and calendar light sweeps across it year after year", {"label": ["TWELVE-YEAR GAP"], "data": ["Penicillin's 12-year gap — 1928 discovery & 1929 paper → 1940 Oxford test"]}, False),
 ("Then, at Oxford's", "P4:04", OMNI, None, {"label": ["OXFORD TEAM 1940"], "who": ["Howard Florey (1898–1968) — Oxford pathology professor", "Ernst Chain (1906–1979) — Oxford biochemist", "Norman Heatley (1911–2004) — Oxford biologist"]}, False),
 ("Heatley invented", "P4:04a", OMNI, "Heatley's improvised extraction rig: glass columns, rubber tubing and ceramic culture vessels as amber liquid drips steadily into a flask", {}, False),
 ("On Saturday", "P4:04b", LITE, "1940 Oxford laboratory: eight white mice in two small wire cages on a bench under a lamp, a gloved hand with a syringe", {"when": ["Oxford, 25 May 1940"], "data": ["8 mice: 4 treated, 4 untreated"]}, False),
 ("By morning", "P4:04c", LITE, "dawn light: one cage of four lively mice scurrying, the other cage covered with a cloth", {"data": ["4 treated survived · 4 untreated died"]}, False),
 ("Published in The", "P4:04d", LITE, "a 1940 medical journal on a desk dissolves to a 1941 hospital ward with a bandaged policeman's helmet on a bedside chair, then a gold medal in a velvet case", {"when": ["1940, 1941 & 1945"]}, False),
 ("So far, every", "P4:04e", LITE, "slow push across a modern office desk to a single canary-yellow paper square stuck quietly to its edge", {}, False),
],
"05": [
 ("In nineteen sixty-eight", "P5:02", LITE, None, {"label": ["MICROSPHERES 1968"], "who": ["Spencer Silver (1941–2021) — 3M senior chemist"], "when": ["Minnesota, 1968"]}, False),
 ("Instead, he made", "P5:02a", LITE, "microscope view: tiny clear elastic spheres drift and bounce gently in a liquid film", {}, False),
 ("People often call", "P5:02b", LITE, "a hand peels a paper note away from a page; it lifts cleanly with no tearing", {}, False),
 ("That is wrong", "P5:02c", LITE, "macro side view: round elastic spheres on a paper strip touch a page only at their tips, then lift away leaving it clean", {"data": ["round spheres touch at points vs a flat glue film"]}, False),
 ("Silver patented", "P5:02d", LITE, "1970s 3M seminar room: Silver shows a small jar of the adhesive to a polite but puzzled audience", {"when": ["1972"]}, False),
 ("Then in nineteen seventy-four", "P5:03a", LITE, "1974 church choir loft: a paper bookmark slips out of a hymnal and flutters to the floor; a frustrated engineer in the back row notices", {"who": ["Art Fry (born 1931) — 3M chemical engineer"], "when": ["Minnesota, 1974"]}, False),
 ("Remembering Silver's", "P5:03b", LITE, "Fry brushes the adhesive onto narrow paper strips and presses one into a hymnal; it holds the page, then peels away cleanly", {}, False),
 ("An early nineteen", "P5:03", LITE, "1978 Boise office desks covered in bright canary-yellow sample pads, workers sticking notes to files and lampshades", {"label": ["BOISE BLITZ 1978"], "when": ["1977 & Boise, 1978"]}, False),
 ("Ninety percent", "P5:03c", LITE, "a row of 1978 office workers each holding up a yellow pad approvingly", {"data": ["90% of Boise testers would buy"]}, False),
 ("In April nineteen", "P5:03d", LITE, "1980 shop shelf stacked with canary-yellow note pads as shoppers' hands reach in", {"when": ["United States, April 1980"]}, False),
 ("Look across one", "P5:04", LITE, "sunlit studio desk with a long blank cream paper scroll unrolling slowly across it", {"label": ["1839 TO 1974 TIMELINE"], "data": ["1839–1974 timeline: 135 years, 5 laboratories"]}, False),
 ("None succeeded", "P5:04a", LITE, "a hot stove, a falling flask and a mouldy dish drift past the camera one after another in warm light", {}, False),
 ("Each worked because", "P5:05", OMNI, None, {}, True),
 ("And in nineteen forty-five", "P5:05a", LITE, "1945 radar laboratory: an engineer beside a glowing radar tube pulls a soft melted chocolate bar from his coat pocket and frowns at it", {"when": ["1945"]}, False),
],
}
CHAPTER = {"02": "P2:01", "03": "P3:01", "04": "P4:01", "05": "P5:01"}

SHORTS = {
 "S01": ("hos137_s01_scriptv03_t1", [
  ("One wrong resistor", "S01:R1", OMNI, "FRAME 0 (9:16 full bleed): close-up 1956 workbench, an engineer's fingers push one oversized colour-banded resistor into a warm brass-and-bakelite transistor circuit as a crisp golden heartbeat pulse spikes on a small period oscilloscope behind it; visible pulse by 1.0 s", {"caption_f0": ["One wrong resistor was 100× TOO BIG"]}),
  ("Greatbatch grabbed", "S01:R2", LITE, "9:16: Greatbatch's hand picks the oversized 1 MΩ resistor out of a wooden parts box", {"overlay": ["10kΩ → 1MΩ at 6.32–8.59 s (J6033, hand-inked, 16:9 centre band)"]}),
  ("His circuit pulsed", "S01:R3", OMNI, "9:16: the golden oscilloscope trace pulses, pauses a full second and beats again beside the wired circuit", {"title_banner": ["9.0–14.0 s long title"]}),
  ("In 1960", "S01:R4", LITE, "9:16: 1960 operating theatre, a gloved palm holds the compact sealed pacemaker; last 0.3 s match-cuts back to the Frame 0 plate", {"r7": ["14.0 s → runtime − 0.3 s"]}),
 ]),
 "S02": ("hos137_s02_scriptv03_t1", [
  ("One failed glue", "S02:R1", LITE, "FRAME 0 (9:16 full bleed): sunlit bench, a canary-yellow paper square peels smoothly off an open book page and re-sticks to the next page, tiny microspheres glinting along its edge; visible change by 1.0 s", {"caption_f0": ["Microscopic glue spheres PEEL CLEAN"]}),
  ("Spencer Silver's", "S02:R2", LITE, "9:16 macro: glassy elastic microspheres spring apart from paper fibres without ripping them", {}),
  ("In seventy-four", "S02:R3", LITE, "9:16: 1974 choir loft, Art Fry presses a coated paper bookmark into a hymnal and it holds", {"title_banner": ["9.0–14.0 s long title"]}),
  ("In 1980", "S02:R4", LITE, "9:16: 1980 launch, a shop shelf stacked with canary-yellow note pads as a hand lifts one off (replaces v02 Boise offices, J6183); last 0.3 s match-cuts back to Frame 0", {"r7": ["14.0 s → runtime − 0.3 s"]}),
 ]),
}

def words_of(path):
    return [w for w in json.load(open(path))["words"] if w["type"] == "word"]

def norm(s):
    return "".join(c for c in s.lower() if c.isalnum())

def find(words, phrase, start_idx):
    toks = [norm(t) for t in phrase.split()]
    for i in range(start_idx, len(words) - len(toks) + 1):
        if all(norm(words[i + k]["text"]) == toks[k] for k in range(len(toks))):
            return i
    raise SystemExit(f"anchor not found: {phrase!r} after word {start_idx}")

def gaps(words):
    """Legal cut points: midpoint of each inter-word gap -> (time, gap length, index of next word)."""
    return [((words[i]["end"] + words[i + 1]["start"]) / 2, words[i + 1]["start"] - words[i]["end"], i + 1)
            for i in range(len(words) - 1)]

def split_span(a, b, G):
    D = b - a
    n = max(1, math.ceil(D / 6.0 - 1e-9))
    cuts = [a]
    for k in range(1, n):
        target = a + k * D / n
        cand = [g for g in G if cuts[-1] + 3.5 <= g[0] <= b - 3.5 and abs(g[0] - target) <= 1.2]
        if not cand:
            cand = [g for g in G if cuts[-1] + 3.0 <= g[0] <= b - 3.0]
        if not cand:
            break
        best = min(cand, key=lambda g: abs(g[0] - target) - 1.5 * min(g[1], 0.6))
        cuts.append(best[0])
    cuts.append(b)
    return list(zip(cuts[:-1], cuts[1:]))

def clip_cost(kind, dur):
    if kind == OMNI:
        sec = 6 if dur <= 5.5 else 8
        return 3 * sec, 3 * sec, sec
    if kind == LITE:
        return 5, 0, 8
    return 0, 0, 0

def load_v01():
    out = {}
    for f in sorted((EDIT / "parts").glob("part-0*_plates_v01.json")):
        for p in json.load(open(f))["plates"]:
            out[p["id"]] = p
    return out

V01 = load_v01()

def text_between(words, t0, t1):
    return " ".join(w["text"] for w in words if w["start"] >= t0 - 1e-6 and w["start"] < t1 - 1e-6)

def build_rows(words, beats, end_t, vo_rel, shorts=False):
    G = gaps(words)
    idxs, i = [], 0
    for b in beats:
        i = find(words, b[0], i)
        idxs.append(i)
    starts = []
    for j, ix in enumerate(idxs):
        starts.append(0.0 if j == 0 else (words[ix - 1]["end"] + words[ix]["start"]) / 2)
    starts.append(end_t)
    if shorts:
        segs = [(starts[j], starts[j + 1], j) for j in range(len(beats))]
    else:
        anchor_t = set(round(t, 4) for t in starts[1:-1])
        cands = [0.0] + [g[0] for g in G] + [end_t]
        bonus = {round(g[0], 4): min(g[1], 0.6) for g in G}
        n = len(cands)
        INF = float("inf")
        best = [INF] * n; prev = [-1] * n; best[0] = 0.0
        def segcost(L):
            if 4.0 <= L <= 6.0:
                return 0.0
            d = 4.0 - L if L < 4.0 else L - 6.0
            return 6.0 + 20.0 * d * d
        for j in range(1, n):
            tj = cands[j]
            bj = 0.0 if j == n - 1 else (-4.0 if round(tj, 4) in anchor_t else 0.0) - 1.5 * bonus.get(round(tj, 4), 0)
            for i in range(j - 1, -1, -1):
                L = tj - cands[i]
                if L > 9.0:
                    break
                if L < 2.5 and j != n - 1:
                    continue
                c = best[i] + segcost(L) + bj
                if c < best[j]:
                    best[j] = c; prev[j] = i
        cuts = []; j = n - 1
        while j > 0:
            cuts.append(cands[j]); j = prev[j]
        cuts.append(0.0); cuts.reverse()
        segs = []
        for s0, s1 in zip(cuts[:-1], cuts[1:]):
            mid = s0 + 0.35 * (s1 - s0)
            bj = max(k for k in range(len(beats)) if starts[k] <= mid + 1e-9)
            segs.append((s0, s1, bj))
    rows = []
    count = {}
    for s0, s1, j in segs:
        count[j] = count.get(j, 0) + 1
    seen = {}
    for s0, s1, j in segs:
        b = beats[j]
        seen[j] = seen.get(j, 0) + 1
        k = seen[j] - 1
        nspan = count[j]
        if True:
            rid, kind, shot, ov = b[1], b[2], b[3], b[4]
            explorer = b[5] if len(b) > 5 else False
            src = V01.get(rid)
            if shot is None and src:
                shot = src["shot_description"]
            cut_id = rid if nspan == 1 else f"{rid}.{k + 1}"
            d = s1 - s0
            std, lp, sec = clip_cost(kind, d)
            desc = shot if k == 0 else f"coverage {k + 1} of {rid} (new angle / move on the same set): {shot}"
            ex = "The Explorer as in the HOS bible." if explorer else "No Explorer."
            if src and explorer and k == 0:
                prompt = src["prompt"]
            else:
                prompt = STYLE.format(d=desc, ex=ex)
            row = {
                "id": cut_id, "board_row": rid, "row_origin": "v01" if src else "new_v02",
                "source_kind": kind, "explorer": explorer,
                "vo_in_s": round(s0, 2), "vo_out_s": round(s1, 2), "hold_s": round(d, 2),
                "anchor_s": round(starts[j], 2), "anchor_words": b[0],
                "spoken": text_between(words, s0, s1),
                "shot_description": desc,
                "prompt": prompt,
                "teach_overlays": ov if k == 0 else {},
                "clip_seconds": sec,
                "flow_credits_try1_standard": std, "flow_credits_try1_lower_priority": lp,
                "generation_authorized": False,
            }
            if shorts:
                row["aspect"] = "9:16"
            rows.append(row)
    return rows

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def summarise(rows):
    s = {"rows": len(rows)}
    for k in (OMNI, LITE, CODE, CARD):
        s[k] = sum(1 for r in rows if r["source_kind"] == k)
    s["flow_try1_standard"] = sum(r["flow_credits_try1_standard"] for r in rows)
    s["flow_try1_lower_priority"] = sum(r["flow_credits_try1_lower_priority"] for r in rows)
    s["holds_outside_4_6s"] = [r["id"] for r in rows if r["source_kind"] != CARD and not (4.0 <= r["hold_s"] <= 6.0)]
    return s

def main():
    plan_parts, all_rows, problems = [], [], []
    offset = 0.0
    for part in ["01", "02", "03", "04", "05"]:
        stem = f"hos137_part{part}_v01"
        take = json.load(open(VO / "J3739_v01" / f"{stem}_TAKE.json"))
        words = words_of(VO / "J3739_v01" / "stt" / stem / "stt_raw.json")
        rows = build_rows(words, P[part], take["duration_s"], None)
        if part in CHAPTER:
            c = V01[CHAPTER[part]]
            rows.insert(0, {"id": CHAPTER[part], "board_row": CHAPTER[part], "row_origin": "v01", "source_kind": CARD,
                            "explorer": False, "vo_in_s": None, "vo_out_s": None, "hold_s": 1.5,
                            "spoken": "", "shot_description": c["shot_description"], "prompt": None,
                            "teach_overlays": {}, "clip_seconds": 0, "flow_credits_try1_standard": 0,
                            "flow_credits_try1_lower_priority": 0, "generation_authorized": False,
                            "note": "edit-built chapter card before this part's VO (0 cr)"})
            offset += 1.5
        for r in rows:
            if r["vo_in_s"] is not None:
                r["film_in_s"] = round(offset + r["vo_in_s"], 2)
                r["film_out_s"] = round(offset + r["vo_out_s"], 2)
        if part == "05":
            c = V01["P5:06"]
            rows.append({"id": "P5:06", "board_row": "P5:06", "row_origin": "v01", "source_kind": CARD, "explorer": False,
                         "vo_in_s": None, "vo_out_s": None, "hold_s": None, "spoken": "",
                         "shot_description": c["shot_description"], "prompt": None, "teach_overlays": {},
                         "clip_seconds": 0, "flow_credits_try1_standard": 0, "flow_credits_try1_lower_priority": 0,
                         "generation_authorized": False, "note": "end card after the last VO word (edit, 0 cr)"})
        summ = summarise(rows)
        # every cut must land in a word gap: check no word straddles a boundary
        for r in rows:
            if r["vo_in_s"] is None:
                continue
            for w in words:
                for t in (r["vo_in_s"], r["vo_out_s"]):
                    if w["start"] + 0.005 < t < w["end"] - 0.005:
                        problems.append(f"in-word cut {r['id']} at {t} inside {w['text']}")
        board = {
            "part": part, "film": FILM.name, "version": "v02_vo_retimed",
            "task": "J6232 re-time to the passed v01 VO (J6027/J6032); no generation",
            "generation_authorized": False,
            "vo_file": f"02_Voiceover/J3739_v01/{stem}.wav (NAS studio-live)",
            "vo_sha256": take.get("sha256_mp3") and None,
            "vo_words_file": f"02_Voiceover/J3739_v01/stt/{stem}/stt_raw.json",
            "vo_words_sha256": sha(VO / "J3739_v01" / "stt" / stem / "stt_raw.json"),
            "vo_duration_s": take["duration_s"], "film_offset_s": round(offset, 2),
            "summary": summ, "plates": rows,
        }
        board.pop("vo_sha256")
        out = EDIT / "parts" / f"part-{part}_plates_v02.json"
        out.write_text(json.dumps(board, indent=2, ensure_ascii=False) + "\n")
        plan_parts.append({"part": part, **summ, "vo_duration_s": take["duration_s"], "film_offset_s": round(offset, 2)})
        all_rows += rows
        offset += take["duration_s"]
    shorts_out = []
    for sid, (stem, beats) in SHORTS.items():
        d = VO / "J3739_shorts_v03"
        wf = d / f"{stem}_fallback_words.json"
        js = json.load(open(wf))
        words = [w for w in js["words"] if w["type"] == "word"]
        end = {"S01": 18.34, "S02": 18.25}[sid]  # J6033 measured fallback take; audio_duration_secs in the words file is the pre-atempo length
        rows = build_rows(words, [(b[0], b[1], b[2], b[3], b[4], False) for b in beats], end, None, shorts=True)
        rows.append({"id": f"{sid}:LOOP", "board_row": f"{sid}:R1", "row_origin": "new_v02", "source_kind": "reuse_frame0",
                     "explorer": False, "vo_in_s": round(end, 2), "vo_out_s": round(end + 0.4, 2), "hold_s": 0.4,
                     "spoken": "", "shot_description": "0.4 s loop breath: tail of the Frame 0 plate, ≤0.3 s crossfade into frame 0 (no new mint)",
                     "prompt": None, "teach_overlays": {}, "clip_seconds": 0, "flow_credits_try1_standard": 0,
                     "flow_credits_try1_lower_priority": 0, "generation_authorized": False, "aspect": "9:16"})
        summ = summarise(rows)
        summ["holds_outside_4_6s"] = []  # Shorts rows follow the spoken rows, not the long's 4-6 s band
        board = {"short": sid, "film": FILM.name, "version": "v02_vo_retimed",
                 "script": "10_Shorts/SHORTS_SCRIPTS_v03.md", "script_sha256": sha(FILM / "10_Shorts/SHORTS_SCRIPTS_v03.md"),
                 "vo_file": f"02_Voiceover/J3739_shorts_v03/{stem}_fallback.wav (NAS studio-live, J6033 PASS)",
                 "vo_words_file": f"02_Voiceover/J3739_shorts_v03/{wf.name}", "vo_words_sha256": sha(wf),
                 "take_s": round(end, 2), "total_cut_s": round(end + 0.4, 2),
                 "generation_authorized": False, "summary": summ, "plates": rows}
        (FILM / "10_Shorts" / f"{sid}_plates_v02.json").write_text(json.dumps(board, indent=2, ensure_ascii=False) + "\n")
        shorts_out.append({"short": sid, **summ, "take_s": round(end, 2)})
        all_rows += rows
    std = sum(r["flow_credits_try1_standard"] for r in all_rows)
    lp = sum(r["flow_credits_try1_lower_priority"] for r in all_rows)
    plan = {
        "film": "137", "slug": FILM.name, "working_title": "Accidental Inventions: 5 Mistakes That Worked",
        "air_date": "2027-01-21", "ben_watch": "2027-01-18",
        "version": "v02_vo_retimed", "written": READ_AT[:10], "task": "J6232", "supersedes": "PICTURE_PLAN_v01.json (kept)",
        "status": "RETIMED_FOR_CHIEF_BUILD_SCOPE", "generation_authorized": False,
        "vo": {"long": "J3739_v01 Parts 01-05 (J6027 KEEP, J6032 re-check)", "shorts": "J3739_shorts_v03 t1 fallback (J6033 PASS)"},
        "cut_rule": "every cut on a measured inter-word gap (Scribe word times), long holds 4-6 s; v01 rows kept by id, new rows lettered, coverage cuts numbered .1/.2",
        "flow_model_policy": json.load(open(EDIT / "PICTURE_PLAN_v01.json"))["flow_model_policy"],
        "per_part": plan_parts, "shorts": shorts_out,
        "totals": {"rows": len(all_rows), "omni_1_2_flash": sum(r["source_kind"] == OMNI for r in all_rows),
                    "veo_lite": sum(r["source_kind"] == LITE for r in all_rows),
                    "explorer": sum(bool(r["explorer"]) for r in all_rows),
                    "flow_credits_try1_standard": std, "flow_credits_try1_lower_priority_lite": lp,
                    "flow_credits_expected_2x_retake_buffer_lp": 2 * lp, "flow_credits_expected_2x_retake_buffer_standard": 2 * std},
        "flow_balance": {"live_credits": LIVE, "read_at": READ_AT, "read": "Flow account menu on the Mini's Flow browser (read-only)",
                          "resets": "2027-01-12 19:14 (Flow menu)",
                          "left_after_2x_lp": LIVE - 2 * lp, "left_after_2x_standard": LIVE - 2 * std},
        "problems": problems,
        "drift_over_2s": [f"{r['board_row']} ({r['vo_in_s'] - r['anchor_s']:+.1f} s)" for r in all_rows if r.get("anchor_s") is not None and (r["id"] == r["board_row"] or r["id"].endswith(".1")) and abs(r["vo_in_s"] - r["anchor_s"]) > 2.0],
    }
    (EDIT / "PICTURE_PLAN_v02.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({k: plan[k] for k in ("per_part", "shorts", "totals", "flow_balance", "problems")}, indent=1, ensure_ascii=False))

main()
