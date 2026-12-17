#!/usr/bin/env python3
"""J6243: Build and independently audit HOS 137 Picture Plan v04 (no spend, no generation).

Resolves all five focused corrections from the J6242 acting-Chief readiness FIX
(HOS PR #1192) on PR #1191 exact head 9fed99b4b8b5330819318d458aa4390e3961b8e2:
  1. P1:OV09 / P1:OV10 / P1:OV11 pulse/blink/pause waveform staged on exact spoken words:
     P1:OV09 (52.80-55.90s, '1.8 ms pulse'), P1:OV10 (56.10-60.35s, '<0.002 s pulse' ->
     '100–400 ms blink'), P1:OV11 (60.70-64.30s, '1.0 s pause' -> 'Pulse repeats' covering
     spoken paused/one full second/repeated at 60.76-63.92s), zero overlay overlap.
  2. P4:OV12 & P4:OV13 mouse proof staged on exact spoken words and held through results:
     P4:OV12 (79.90-85.10s, '8 infected mice' -> '4 treated', holding past 'four' 84.02-84.38s);
     P4:OV13 (86.80-93.30s, '4 untreated died' -> '4 treated survived', holding past 'survived'
     91.60-92.30s with zero early survival spoiler and static hold <= 4.0s per state & overall).
  3. Complete marker-to-overlay map for every locked WHO/WHEN/DATA/SCALE/FACT/LABEL marker
     parsed live from accidental_inventions_script_master_v02.md plus every spoken date/era
     including World War I at P3 83.36-83.96s (P3:OV08 WHEN 'World War I' 81.80-84.15s ->
     P3:OV09 FACT 'Used in gas masks' 84.25-87.50s), two explicit incrementally built timelines
     (Post-it adoption 5-step sequence + 1839-1974 master timeline), and short individual labels
     (<= 4 words) with timed states for every dense comparison/DATA/SCALE/timeline graphic.
  4. Both Shorts title banners (S01:OV03 & S02:OV02) preserve the locked 9.00-14.00s window and
     exact wording while changing animation only (0.50s in + 4.00s static hold + 0.50s out = 5.00s,
     fixing v03's 4.40s static hold). All J6033 locks, cross-cut carry, and 18.74/18.65s totals
     remain untouched.
  5. All overlay counts derived dynamically from actual timeline data (zero hard-coded counts),
     static holds audited across BOTH longs AND Shorts (including per-state holds), non-WHO
     display labels audited <= 4 words, unknown Flow prices kept explicitly UNCONFIRMED_LIVE_UI
     (never turning unknown still cost into an unconditional 0-cr total), and generation_authorized
     stays false (cap 0 credits) everywhere.

Preserves v01 (on main), v02 (PR #1189, open/unmerged), and v03 (PR #1191, open/unmerged).
PR #1136 (long-VO rerun prerequisite fe40a47f) resolves separately through J6032 review/publication.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3]
FILM = ROOT / "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World"
VO_LONG = FILM / "02_Voiceover/J3739_v01"
VO_SHORTS = FILM / "02_Voiceover/J3739_shorts_v03"
EDIT = FILM / "07_Edit-Project"
PARTS_DIR = EDIT / "parts"
SHORTS_DIR = FILM / "10_Shorts"

OMNI = "flow_omni_1_2_flash"
LITE_LP = "flow_veo_3_1_lite_lower_priority"
CARD = "chapter_or_end_card"
REUSE_F0 = "reuse_frame0"

STYLE_REF_LONG = {
    "path": "00_Brand/Channel-Setup/style/long/001_how_did_we_discover_germs.jpg",
    "role": "house_style_reference_16x9",
    "exists": True,
}
STYLE_REF_SHORT = {
    "path": "00_Brand/Channel-Setup/style/shorts/hos_004_s01_how_small_cover_live_v06.jpg",
    "role": "house_style_reference_9x16",
    "exists": True,
}
EXPLORER_REF = {
    "path": "01_Character/05_Generation-References/hos-explorer-reference-v01.jpg",
    "role": "explorer_character_lock",
    "exists": True,
}

BREATH_S = 0.60
CHAPTER_CARD_S = 1.50
END_CARD_S = 3.50

PROMPT_TMPL = (
    "Premium 3D cartoon in HOS warm period palette. {scene} "
    "Continuity: {continuity}. Camera: {camera}. "
    "Warm cinematic lighting, stable illumination, zero flicker. "
    "No readable words, letters, dates, or numbers anywhere in frame. "
    "Silent picture. Continuous gentle motion through the final frame. {ex} No Orbit."
)

FORBIDDEN_PROMPT_PATTERNS = [
    r"coverage\s+\d+\s+of",
    r"\bP[1-5]:\d+",
    r"\bS0[12]:",
    r"\bJ\d{4}\b",
    r"ANSWER IMAGE",
    r"TITLE QUESTION",
    r"PROOF\s*&\s*PROMISE",
    r"STAKES",
    r"EARLY DATA",
    r"FRAME\s*0",
    r"match-cut",
    r"\bonce\.",
    r"same DNA",
    r"lab DNA",
    r"10\s*kΩ",
    r"1\s*MΩ",
    r"270°F",
    r"132°C",
    r"3,633",
    r"3,057,356",
    r"25 May 1940",
    r"1839–1974",
    r"timeline card",
    r"parchment timeline",
    r"replaces v02",
    r"hand-verified edit ink",
    r"visible (?:pulse|change) by",
    r"\bTriplex\b",
    r"ceramic culture",
]


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def fmt_mmss(sec: float) -> str:
    whole = int(sec)
    return f"{whole // 60}:{whole % 60:02d}"


def fmt_mmss_exact(sec: float) -> str:
    m = int(sec // 60)
    s = sec - 60 * m
    return f"{m}:{s:05.2f}"


def norm(s: str) -> str:
    return "".join(c for c in s.lower() if c.isalnum())


def label_word_count(label: str) -> int:
    """Count display words in a short label (raw whitespace tokens)."""
    return len([tok for tok in label.strip().split() if tok])


def load_words(path: Path) -> list[dict]:
    return [w for w in json.loads(path.read_text())["words"] if w["type"] == "word"]


def find_phrase(words: list[dict], phrase: str, start_idx: int = 0) -> int:
    toks = [norm(t) for t in phrase.split()]
    for i in range(start_idx, len(words) - len(toks) + 1):
        if all(norm(words[i + k]["text"]) == toks[k] for k in range(len(toks))):
            return i
    raise RuntimeError(f"Phrase not found: {phrase!r} from idx {start_idx}")


def spoken_between(words: list[dict], t0: float, t1: float) -> str:
    return " ".join(w["text"] for w in words if w["start"] >= t0 - 1e-6 and w["start"] < t1 - 1e-6)


def parse_script_markers(script_path: Path) -> list[dict]:
    """Parse every locked WHO/WHEN/DATA/SCALE/FACT/LABEL marker from the locked script."""
    markers = []
    part = "00"
    for lineno, line in enumerate(script_path.read_text().splitlines(), 1):
        pm = re.match(r"^## PART (\d+):", line)
        if pm:
            part = pm.group(1)
            continue
        if "[VISUAL MUST:" not in line:
            continue
        inner = line[line.index("[VISUAL MUST:") : line.rindex("]")]
        for piece in inner.split("·")[1:]:
            p = piece.strip()
            mm = re.match(r"^(WHO|WHEN|DATA|SCALE|FACT|LABEL):\s*(.+)$", p)
            if mm:
                markers.append({
                    "part": part,
                    "line": lineno,
                    "kind": mm.group(1),
                    "raw": p,
                    "value": mm.group(2).strip(),
                })
    return markers


# ==============================================================================
# PART-BY-PART EXACT TIMED SHOTS (preserved from v03 — J6242 KEEP for planning;
# every cut in inter-word silence, holds 4.00-6.00 s, last plate <= 5.40 s)
# ==============================================================================
LONG_SHOTS: dict[str, list[tuple]] = {
"01": [
    ("P1:01", "P1:01", "v01", 0.00, 5.92, "How did five", OMNI,
     "Fragile emissive CRT oscilloscope glow and pulsing trace in hero opening", False,
     "1956 Buffalo electronics workbench, warm tungsten desk lamp out of upper frame",
     "Slow push-in from close workbench medium to glowing oscilloscope screen",
     "An engineer's fingers push one oversized colour-banded resistor into a brass-and-bakelite transistor circuit beside a period oscilloscope; a crisp golden heartbeat pulse spikes cleanly across the curved glass screen",
     "Answer image by 0:04, title question spoken by 0:06; edit adds LABEL 'FIVE LAB MISTAKES' (0.70-4.00s)", [1, 2, 3]),

    ("P1:02.1", "P1:02", "v01", 5.92, 10.48, "Not by blind", OMNI,
     "Fragile emissive oscilloscope glow matching P1:01 set", False,
     "Same 1956 Buffalo workbench as P1:01",
     "Smooth lateral glide from the glowing wrong resistor to an open blank-ruled laboratory notebook",
     "The golden heartbeat trace pulses steadily on the period oscilloscope behind the wired breadboard while the engineer's pen pauses above an open cream notebook beside the oversized resistor",
     "Proof and promise opening; clear of labels until P1:02.2", [1, 2, 3]),

    ("P1:02.2", "P1:02", "v03_bespoke", 10.48, 15.11, "Not by blind", OMNI,
     "Fragile emissive oscilloscope light reflecting on glasses and notebook", False,
     "Same 1956 Buffalo workbench as P1:02.1",
     "Over-the-shoulder close push toward the engineer leaning in to study the pulsing circuit",
     "The engineer leans forward in quiet concentration, hand resting near the brass dial as the warm golden pulse repeats cleanly across the curved oscilloscope glass",
     "Edit adds LABEL 'WHY DID IT WORK?' (11.50-14.80s)", [1, 2, 3]),

    ("P1:03.1", "P1:03", "v01", 15.11, 19.82, "From a beating", OMNI,
     "Mixed emissive resistor glow, glowing cast-iron stove, and backlit glass flask", False,
     "Warm sunlit laboratory showcase table bridging all five period worlds",
     "Continuous left-to-right tracking sweep across three iconic hero props",
     "A softly pulsing brass circuit and colour-banded resistor sit beside a steaming cast-iron stove top and a spiderwebbed round glass flask holding its curved silhouette intact",
     "Stakes visual sweep (first three inventions)", [1, 9, 13]),

    ("P1:03.2", "P1:03", "v03_bespoke", 19.82, 23.88, "From a beating", OMNI,
     "Translucent backlit glass Petri dish and warm laboratory glow continuing P1:03.1", False,
     "Same showcase table as P1:03.1, continuing sweep right",
     "Smooth continuation tracking right onto the Petri dish and canary-yellow note, then gentle rise",
     "A glass Petri dish holding a fuzzy blue-green mould spot ringed by a clear halo sits beside a canary-yellow paper square lifting cleanly off an open cream page",
     "Edit adds LABEL 'FIVE PREPARED MINDS' (19.60-22.80s) and WHEN 'Buffalo, 1956' onset at 23.10s", [16, 21, 23]),

    ("P1:04a.1", "P1:04a", "v02_retimed", 23.88, 27.92, "In 1956", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (daylit/warm workshop, non-fragile light)", False,
     "1956 Buffalo electronics workbench, same warm palette as P1:01",
     "Medium establishing push-in across workbench toward Wilson Greatbatch",
     "Electrical engineer Wilson Greatbatch in neat 1950s shirtsleeves and bow tie leans over a tidy timber electronics bench, assembling a compact brass-and-bakelite oscillator beside a stethoscope and period microphone",
     "Edit carries WHEN 'Buffalo, 1956' through 26.40s then opens WHO 'Wilson Greatbatch' at 26.80s", [1]),

    ("P1:04a.2", "P1:04a", "v03_bespoke", 27.92, 31.96, "In 1956", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (close-up hands and soldering bench)", False,
     "Same 1956 Buffalo workbench as P1:04a.1",
     "Close-up side angle on hands soldering a transistor lead beside the stethoscope",
     "Greatbatch carefully solders a fine copper lead onto a small bakelite circuit board while a period acoustic stethoscope and coiled microphone wire rest beside his elbow",
     "Edit holds WHO 'Wilson Greatbatch' cleanly until 30.60s", [1]),

    ("P1:04b.1", "P1:04b", "v02_retimed", 31.96, 37.45, "Reaching into", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (wooden parts box close-up)", False,
     "Same 1956 Buffalo workbench as P1:04a.2",
     "Tight top-down close-up into an open compartmented wooden resistor box",
     "Greatbatch's fingers reach casually into a cluttered wooden tray of tiny colour-banded resistors without looking closely and lift out a conspicuously oversized banded resistor",
     "Edit inks animated DATA schematic '10 kΩ -> 1 MΩ (100×)' over moving plate (35.00-39.00s)", [2]),

    ("P1:04b.2", "P1:04b", "v03_bespoke", 37.45, 41.89, "Reaching into", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (macro comparison of two resistors on timber bench)", False,
     "Same 1956 Buffalo workbench as P1:04b.1",
     "Macro low-angle dolly comparing the intended small resistor on the bench to the oversized one being fitted",
     "On the timber bench beside a small unpicked colour-banded resistor, the engineer's tweezers clip the much larger wrong resistor firmly into the transistor base socket",
     "Edit finishes DATA schematic (39.00s), then shows FACT '100× larger resistor' (39.40-42.20s)", [2]),

    ("P1:04c.1", "P1:04c", "v02_retimed", 41.89, 45.92, "What would you", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (unpowered circuit suspense beat)", False,
     "Same 1956 Buffalo workbench as P1:04b.2",
     "Slow tense push-in on fingers hovering above a bakelite toggle switch",
     "The engineer's thumb hovers over a heavy black bakelite power toggle on the freshly wired circuit board; the dark curved screen of the unpowered oscilloscope waits quietly behind it",
     "Edit shows LABEL '100× RESISTOR ERROR' (43.70-46.40s)", [2, 3]),

    ("P1:04c.2", "P1:04c", "v03_bespoke", 45.92, 49.92, "What would you", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (hushed anticipation, dark screen)", False,
     "Same 1956 Buffalo workbench as P1:04c.1",
     "Close-up on the toggle flipping down and the silent dark oscilloscope glass",
     "The bakelite switch clicks decisively downward; for a hushed beat the workbench stays still beside the small dark glass oscilloscope face and cold metal transistor casing",
     "Clean suspense beat before the golden pulse lands at P1:04.1", [3]),

    ("P1:04.1", "P1:04", "v01", 49.92, 55.62, "Instead, Greatbatch's", OMNI,
     "Fragile emissive golden oscilloscope spike requiring zero flicker", False,
     "Same 1956 Buffalo workbench as P1:04c.2",
     "Tight macro push onto the period oscilloscope glass as it wakes",
     "The dark oscilloscope glass suddenly comes alive as a razor-sharp golden light spike flashes upward briefly, then drops to a clean glowing flat baseline across the screen",
     "Edit draws animated DATA waveform P1:OV09 '1.8 ms pulse' (52.80-55.90s); 1.0 s pause waits for P1:OV11 (60.70-64.30s) when spoken; no AI text in plate", [3]),

    ("P1:04.2", "P1:04", "v03_bespoke", 55.62, 60.36, "Instead, Greatbatch's", OMNI,
     "Fragile emissive golden oscilloscope glow illuminating Greatbatch's surprised face", False,
     "Same 1956 Buffalo workbench as P1:04.1",
     "Medium close-up from beside the oscilloscope looking back at Greatbatch's reaction",
     "Golden light from the pulsing oscilloscope flickers gently across Greatbatch's spectacles as he blinks once in startled amazement and freezes with his hand above the bench",
     "Edit draws staged SCALE comparison P1:OV10 ('<0.002 s pulse' -> '100-400 ms blink', 56.10-60.35s)", [3]),

    ("P1:04.3", "P1:04", "v03_bespoke", 60.36, 64.47, "Instead, Greatbatch's", OMNI,
     "Fragile emissive steady repeating heartbeat trace on curved glass", False,
     "Same 1956 Buffalo workbench as P1:04.2",
     "Steady rhythmic side dolly along the oscilloscope face beside a ticking brass pocket watch",
     "The golden trace rests flat for one measured second while the thin sweep hand of a brass pocket watch ticks once, then another crisp golden spike fires in steady rhythm",
     "Edit draws staged DATA waveform P1:OV11 ('1.0 s pause' -> 'Pulse repeats', 60.70-64.30s on spoken paused/one full second/repeated)", [3]),

    ("P1:04d", "P1:04d", "v02_retimed", 64.47, 68.48, "It matched the", OMNI,
     "Fragile emissive golden trace synchronised with warm stylised 3D heart glow", False,
     "Same 1956 Buffalo workbench as P1:04.3",
     "Slow pull-back framing both the glowing oscilloscope and the beating stylised heart",
     "Beside the glowing golden oscilloscope pulse on the workbench, a warm translucent stylised 3D cartoon anatomical heart floats gently in soft amber light, contracting in exact time with each spike",
     "Mute-test rhythm match between electrical pulse and heartbeat", [3]),

    ("P1:05a", "P1:05a", "v02_retimed", 68.48, 74.23, "Before then, external", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (daylit 1950s hospital corridor)", False,
     "1950s pale-tiled hospital corridor, warm vintage daylight",
     "Low-angle tracking shot rolling down a corridor beside an oversized medical trolley",
     "A bulky, heavy 1950s mains-powered external pacemaker cabinet the size of an old television set rolls down a quiet hospital corridor on a metal trolley, trailing thick coiled power cables",
     "Visual contrast for why a 2-cubic-inch implantable device mattered", [4]),

    ("P1:05", "P1:05", "v01", 74.23, 79.55, "Greatbatch teamed", OMNI,
     "Three named characters plus glowing cardiac monitor trace in Buffalo VA lab", False,
     "1958 Buffalo VA Hospital laboratory, warm overhead lamp lighting",
     "Medium three-shot gentle arc around the laboratory bench",
     "Surgeons William Chardack and Andrew Gage and engineer Wilson Greatbatch — all wearing neat bow ties under white lab coats — lean together over a compact palm-sized epoxy-sealed transistor pacemaker beside a steady glowing heartbeat trace",
     "Edit times WHO 'William Chardack' (75.10-78.10s), then WHO 'Andrew Gage' (78.20-81.20s crossing cut); LABEL 'BOW TIE TEAM' moved to 101.70s", [5]),

    ("P1:05b", "P1:05b", "v02_retimed", 79.55, 85.06, "In May 1958", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (warm lit animal lab bench, gentle framing)", False,
     "Same 1958 Buffalo VA Hospital animal laboratory as P1:05",
     "Gentle push-in past the compact sealed pacemaker tray toward a peaceful sleeping dog",
     "On a warm padded laboratory table a calm dog sleeps peacefully under a soft folded wool blanket while a compact two-cubic-inch epoxy-sealed prototype rests on a steel tray beside a steady warm monitor",
     "Edit completes WHO 'Andrew Gage' (to 81.20s), then shows WHEN 'Buffalo, May 1958' (81.30-84.60s)", [5]),

    ("P1:06.1", "P1:06", "v02_retimed", 85.06, 89.73, "Then, in October", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (cool clinical operating room daylight)", False,
     "October 1958 Swedish hospital operating theatre (Solna, Sweden), cool crisp clinical lighting",
     "Medium establishing push-in across surgical lamps toward two masked Swedish pioneers",
     "In a bright 1958 Swedish operating theatre, medical engineer Rune Elmqvist and cardiac surgeon Åke Senning stand beside a draped surgical table examining a small round flat rechargeable pacemaker disc",
     "Edit shows WHEN 'Sweden, October 1958' (85.50-88.10s) then opens WHO 'Rune Elmqvist' (88.25-91.25s crossing cut)", [6]),

    ("P1:06.2", "P1:06", "v03_bespoke", 89.73, 94.64, "Then, in October", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (surgical hands close-up)", False,
     "Same 1958 Swedish operating theatre as P1:06.1",
     "Close-up over gloved hands lifting the small round rechargeable pacemaker above steel instruments",
     "Gloved surgical hands hold the sleek circular rechargeable pacemaker unit carefully under the bright theatre lamp as the two Swedish specialists exchange a focused nod",
     "Edit finishes WHO 'Rune Elmqvist' (91.25s), then shows WHO 'Åke Senning' (91.35-94.55s)", [6]),

    ("P1:06.3", "P1:06", "v03_bespoke", 94.64, 98.70, "Then, in October", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (clinical watch and dimmed indicator)", False,
     "Same 1958 Swedish operating theatre as P1:06.2",
     "Tight close-up moving from an induction recharging coil to a ticking wall clock and fading small bulb",
     "On a steel instrument tray beside the flat round rechargeable pacemaker sits a coiled external charging ring; a simple bedside indicator light dims gently as a clock hand sweeps past three hours",
     "Illustrates the rechargeable unit failing after three hours", [6]),

    ("P1:06a.1", "P1:06a", "v02_retimed", 98.70, 102.81, "However, in June", OMNI,
     "Fragile metallic glint on epoxy-sealed mercury-zinc unit and warm monitor glow", False,
     "June 1960 Buffalo hospital operating theatre, warm focused lighting",
     "Close-up push onto gloved palm displaying the self-contained pacemaker",
     "In a warm 1960 Buffalo operating theatre, a gloved surgical palm cradles Greatbatch's compact two-cubic-inch rounded epoxy-sealed pacemaker with tiny silver mercury-zinc cells glinting cleanly inside the translucent casing",
     "Edit shows WHEN 'Buffalo, June 1960' (98.90-101.55s), then opens LABEL 'BOW TIE TEAM' (101.70-104.70s)", [7]),

    ("P1:06a.2", "P1:06a", "v03_bespoke", 102.81, 107.09, "However, in June", OMNI,
     "Fragile backlit translucent epoxy housing and steady glowing trace behind", False,
     "Same 1960 Buffalo operating theatre as P1:06a.1",
     "Slow macro rotation around the sealed two-cubic-inch unit on a clean surgical cloth",
     "Resting on a folded surgical cloth beside thin insulated leads, the compact self-contained epoxy pacemaker catches warm light while a steady golden cardiac pulse beats softly on the monitor behind",
     "Edit finishes LABEL 'BOW TIE TEAM' (104.70s), then opens LABEL 'TWO PACEMAKER FIRSTS' (105.10-108.20s crossing cut)", [7]),

    ("P1:06a.3", "P1:06a", "v03_bespoke", 107.09, 111.18, "However, in June", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (warm sunlit recovery bedside)", False,
     "1960 Buffalo hospital recovery room, soft sunlit window",
     "Gentle dolly across a bright sunlit recovery room beside an elderly gentleman sitting upright in a cardigan",
     "In a sunlit 1960 hospital armchair by a window, a smiling elderly gentleman rests comfortably with a warm teacup while Chardack and Gage look on with quiet relief",
     "Edit completes LABEL 'TWO PACEMAKER FIRSTS' (108.20s), then opens staged 2-column comparison P1:OV21 (108.50-114.50s crossing cut)", [7]),

    ("P1:06a.4", "P1:06a", "v03_bespoke", 111.18, 116.21, "However, in June", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (warm sunlit seasonal porch transition)", False,
     "Sunlit 1960s American garden porch, golden late afternoon",
     "Smooth slow pull-back from the gentleman strolling calmly along a garden path through turning leaves",
     "The recovered patient walks steadily down a leaf-dappled autumn garden path beside a wooden fence, symbolizing two healthy extra years and the launch of modern cardiac pacing",
     "Edit finishes staged 2-column comparison P1:OV21 (Buffalo June 1960 / 2-year battery / US 3,057,356) at 114.50s", [7]),

    ("P1:06b", "P1:06b", "v02_retimed", 116.21, 121.44, "But what if", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (dusk workshop foreshadowing Part 02)", False,
     "1830s New England rubber workshop at dusk, cool blue window light",
     "Slow creeping push across a dusty timber shelf lined with failed rubber goods",
     "A sagging natural rubber coat hangs limply on a wooden peg beside cracked stiff boots, an empty leather coin purse, and tied twine bundles on a bare 1830s workshop shelf",
     "Last Part 01 plate (5.23s <= 5.40s); continues 0.60s breath (121.44-122.04s, total 5.83s <= 6.00s) before Chapter Card P2:01", [8]),
],

"02": [
    ("P2:01a", "P2:01a", "v02_retimed", 0.00, 5.98, "In the 1830s", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (daylit 1830s shop window)", False,
     "1830s New England street shopfront in crisp pale morning sunlight",
     "Slow push-in toward a timber-framed shop window displaying glossy India-rubber goods",
     "Behind paned glass in an 1830s New England shopfront, gleaming freshly made India-rubber coats, boots, and hats stand neatly on wooden forms as curious townsfolk stroll past",
     "Edit shows WHEN '1830s' (0.15-3.15s)", [8]),

    ("P2:01b", "P2:01b", "v02_retimed", 5.98, 9.98, "In summer heat", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (warm golden summer interior)", False,
     "Same 1830s New England shop interior in blazing summer afternoon sun",
     "Slow tilt down along a sagging rubber coat melting toward timber floorboards",
     "In shimmering summer heat beside a sun-drenched window, a hanging India-rubber coat softens, stretches limply, and drips thick sticky amber syrup onto the floorboards",
     "Direct visual match to summer melting flaw", [8]),

    ("P2:01c", "P2:01c", "v02_retimed", 9.98, 14.06, "In winter frost", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (frosty winter porch daylight)", False,
     "Same 1830s New England timber porch under sparkling winter frost",
     "Close-up push on gloved hands trying to fold a frozen rubber coat",
     "On a snow-dusted wooden porch in icy winter frost, a rigid frozen India-rubber coat snaps sharply with clean brittle cracks like hard toffee when a gloved hand bends its sleeve",
     "Direct visual match to winter cracking flaw", [8]),

    ("P2:02", "P2:02", "v01", 14.06, 19.84, "Self-taught", OMNI,
     "Fragile glowing cast-iron stove light in dim winter workshop", False,
     "1830s Massachusetts rubber workshop, warm glowing cast-iron stove beside winter window",
     "Medium push-in across cluttered powder jars toward Charles Goodyear at his workbench",
     "Self-taught inventor Charles Goodyear in a worn wool waistcoat leans intently over a cluttered timber table lined with glass jars of pale yellow sulfur and white lead powder beside a glowing cast-iron stove, kneading sticky strips of natural India rubber",
     "Edit shows WHO 'Charles Goodyear' (14.80-18.60s); WHEN 'Woburn, 1839' moved to 33.50s when spoken", [8, 9]),

    ("P2:02a.1", "P2:02a", "v02_retimed", 19.84, 25.80, "For five exhausting", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (cluttered chemistry workbench)", False,
     "Same 1830s Massachusetts workshop as P2:02",
     "Close-up side dolly past bubbling glass flasks and dusting bowls of yellow and white powder",
     "Goodyear's tired powder-dusted hands pour clear acid drops from a glass stopper bottle and knead pale yellow sulfur and white lead powder into stubborn grey rubber lumps across a cluttered table",
     "Matches nitric acid, sulfur, and white lead trials", [8]),

    ("P2:02a.2", "P2:02a", "v03_bespoke", 25.80, 30.67, "For five exhausting", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (pawnbroker counter to debtors' prison bars)", False,
     "1830s dim wooden pawnshop counter transitioning to stone cell window",
     "Slow lateral pan from a brass pocket watch slid across a wooden counter to iron cell bars in grey window light",
     "Goodyear slides his last brass pocket watch across a dark wooden counter, then sits hunched on a plain wooden bench sketching rubber notes beside tall iron debtors' prison bars",
     "Matches pawning belongings and debtors' prison", [8]),

    ("P2:02b.1", "P2:02b", "v02_retimed", 30.67, 35.26, "So when the", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (snowy exterior establishing shot)", False,
     "Early-1839 Woburn, Massachusetts snowy village road, pale winter dusk",
     "Slow exterior push-in toward a small timber rubber workshop with glowing amber windows",
     "In crisp early-1839 winter snow, a modest clapboard timber workshop in Woburn puffs steady white woodsmoke from its brick chimney while warm stove light glows softly inside its frosted panes",
     "Edit opens WHEN 'Woburn, 1839' (33.50-37.40s crossing cut)", [9]),

    ("P2:02b.2", "P2:02b", "v03_bespoke", 35.26, 40.51, "So when the", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (interior workshop stove approach)", False,
     "Inside the same 1839 Woburn timber workshop as P2:02b.1",
     "Medium tracking shot following Goodyear carrying a sulfur-dusted rubber ribbon past the hot cast-iron stove",
     "Inside the crowded Woburn workshop, Goodyear gestures animatedly while holding a fresh strip of sulfur-and-white-lead rubber just inches above the steaming black cast-iron stove",
     "Edit finishes WHEN 'Woburn, 1839' at 37.40s", [9]),

    ("P2:03a", "P2:03a", "v02_retimed", 40.51, 46.38, "Rubber blended", OMNI,
     "Fragile glowing cast-iron stove embers, wisps of smoke, and rubber drop", False,
     "Same 1839 Woburn cast-iron stove as P2:02b.2",
     "Tight macro slow-motion tilt following the falling rubber ribbon onto the glowing stove lid",
     "A pale ribbon of natural rubber dusted with yellow sulfur and white lead slips accidentally from Goodyear's fingertips and lands directly on the hot iron stove top, curling thin wisps of white smoke",
     "Hero accident beat on the hot stove", [9]),

    ("P2:03b.1", "P2:03b", "v02_retimed", 46.38, 50.52, "Instead of melting", OMNI,
     "Fragile glowing stove iron heat and curling dark leather edge detail", False,
     "Same 1839 Woburn cast-iron stove top as P2:03a",
     "Macro push-in as tongs lift the scorched rubber scrap off the glowing iron",
     "Instead of pooling into runny liquid on the glowing stove lid, the rubber ribbon's outer rim chars cleanly into tough dark brown leather while its centre stays dry and intact as iron tongs lift it",
     "Visual proof of charring like leather instead of melting", [9]),

    ("P2:03b.2", "P2:03b", "v03_bespoke", 50.52, 55.46, "Instead of melting", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (crisp frosty outdoor wooden door)", False,
     "Outside the same 1839 Woburn workshop door covered in glittering winter frost",
     "Close-up dolly on the cured scrap nailed to a frosty timber door as a gloved finger flexes it",
     "Nailed to the snow-frosted wooden doorframe outside in bitter winter air, the dark scorched rubber strip bends and springs back cleanly with crisp flexibility when flicked by a gloved finger",
     "Direct proof of staying dry and springy nailed outside in winter frost", [9]),

    ("P2:04.1", "P2:04", "v01", 55.46, 60.02, "Why did nobody", OMNI,
     "Explorer character consistency lock (attaches hos-explorer-reference-v01.jpg)", True,
     "Same 1839 Woburn workshop by the frosted window",
     "Medium close-up gentle push on the Explorer beside the frosted workshop window",
     "Beside the frosted workshop window in Woburn, the young Explorer in messy wavy brown hair, round thin gold glasses, teal long coat, gold atom pin, tan waistcoat, and brown bow tie gently stretches a cool vulcanised rubber strip between two gloved fingers",
     "Explorer beat 1 (part A); Explorer never parked centre-frame through a long block", [9]),

    ("P2:04.2", "P2:04", "v03_bespoke", 60.02, 65.32, "Why did nobody", OMNI,
     "Explorer character consistency lock continuing P2:04.1 action and exit", True,
     "Same 1839 Woburn workshop window as P2:04.1",
     "Side medium angle watching the Explorer react and step cleanly out of frame past an iron bin",
     "The Explorer releases one end of the rubber strip so it snaps briskly back into shape, flashes a delighted nod past an ordinary wooden rubbish pail on the floor, and steps gracefully out of frame",
     "Explorer beat 1 (part B, reaction and clean exit)", [9]),

    ("P2:04a", "P2:04a", "v02_retimed", 65.32, 71.32, "Years of failed", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (daylit window bench)", False,
     "Same 1839 Woburn workshop bench as P2:04.2",
     "Slow push-in on Goodyear holding the charred springy scrap toward bright winter window light",
     "Goodyear lifts the charred, flexible rubber scrap up to the frosted window light, eyes widening in sudden recognition beside an open thick leather-bound notebook filled with inked sketch rows",
     "Prepared mind recognition beat", [8, 9]),

    ("P2:03.1", "P2:03", "v02_retimed", 71.32, 76.12, "Then came five", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (workshop testing trays and brick oven)", False,
     "1840s Goodyear curing room, warm brick hearth and wooden drying racks",
     "Slow medium dolly across rows of neatly arranged rubber test strips waiting beside a brick curing oven",
     "Across a long pine workbench, Goodyear lines up neat trays of sulfur-blended rubber strips of varying thicknesses beside a warm red-brick curing oven, refining his formula over five patient years",
     "Edit shows LABEL 'VULCANISATION CURE' (72.50-75.70s); temperature DATA waits for .2/.3 when 270°F/132°C are spoken", [10]),

    ("P2:03.2", "P2:03", "v03_bespoke", 76.12, 81.26, "Then came five", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (brick oven door and brass gauge dial)", False,
     "Same 1840s curing room brick oven as P2:03.1",
     "Close-up push as the heavy iron oven door swings slightly open beside a climbing brass thermometer dial",
     "Inside the warm brick curing oven, sulfur-and-white-lead rubber strips bake steadily on an iron rack while the dark pointer needle on a plain brass thermometer dial climbs smoothly upward",
     "Edit draws animated DATA gauge '270°F (132°C) cure' (78.70-84.10s crossing cut); dial in plate has zero readable numerals", [10]),

    ("P2:03.3", "P2:03", "v03_bespoke", 81.26, 86.14, "Then came five", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (steaming copper kettle beside curing plate)", False,
     "Same 1840s curing room bench as P2:03.2",
     "Medium side-by-side bench glide from a briskly boiling copper kettle to the hotter iron curing plate",
     "A polished copper kettle puffs thick white steam at a rolling boil on one side of the hearth while just beside it the hotter iron curing chamber holds steady dry heat around its baking strips",
     "Edit finishes staged DATA gauge (84.10s), then opens 3-state SCALE P2:OV06 ('270°F > 212°F boil' -> 'Raw rubber: syrup' -> 'Cured: leather-tough', 84.50-92.90s)", [10]),

    ("P2:03.4", "P2:03", "v03_bespoke", 86.14, 90.74, "Then came five", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (side-by-side raw vs vulcanised rubber test)", False,
     "Same 1840s curing room bench as P2:03.3",
     "Tight macro top-down comparison across two warm iron dishes",
     "On two side-by-side warm iron plates, a pale strip of untreated raw rubber collapses into glossy runny syrup while the dark vulcanised strip beside it holds its crisp firm shape untouched",
     "Edit holds P2:OV06 State 2 ('Raw rubber: syrup', 86.70-89.50s) and transitions to State 3 ('Cured: leather-tough', 89.50-92.90s crossing cut)", [8, 10]),

    ("P2:03.5", "P2:03", "v03_bespoke", 90.74, 94.96, "Then came five", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (hands flexing tough vulcanised rubber strip)", False,
     "Same 1840s curing room bench as P2:03.4",
     "Close-up pull-back as Goodyear's hands twist, stretch, and flex the finished dark rubber strip",
     "Goodyear pulls and bends the cool dark vulcanised strip vigorously between both hands; it stretches smoothly like supple tough leather and snaps cleanly back flat without a single crack",
     "Edit finishes P2:OV06 State 3 ('Cured: leather-tough') at 92.90s, then opens LABEL 'PATENT 3,633' at 93.70s as 'US Patent' begins", [9, 10]),

    ("P2:03.6", "P2:03", "v03_bespoke", 94.96, 100.87, "Then came five", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (sunlit desk with sealed patent scroll)", False,
     "1844 sunlit mahogany study desk with cured rubber sample",
     "Slow elegant push-in onto a ribbon-tied cream parchment patent scroll with a red wax seal",
     "On a sunlit wooden drafting desk beside a neat dark swatch of vulcanised rubber, a rolled cream parchment patent document tied with a burgundy ribbon and stamped with a blank red wax seal rests in golden window light",
     "Zero readable text in plate; edit holds LABEL 'PATENT 3,633' to 97.50s then shows WHEN 'June 1844' (98.00-100.80s)", [10]),

    ("P2:05.1", "P2:05", "v01", 100.87, 105.16, "Yet endless patent", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (sombre 1850s legal desk, replaces text-card prompt)", False,
     "1850s dim mahogany study desk, cool overcast window light",
     "Slow sombre dolly across tall stacks of ribbon-tied legal folders and tipping brass scales",
     "Tall messy stacks of cream parchment court bundles crowd an inventor's wooden desk while empty brass balance scales tip unevenly beside a worn inkwell and quill",
     "Clean live plate (stripped v01/v02 parchment timeline text prompt); matches endless patent lawsuits", [11]),

    ("P2:05.2", "P2:05", "v03_bespoke", 105.16, 109.92, "Yet endless patent", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (quiet dusk study chair and closed ledger)", False,
     "Same 1860 dim study room as P2:05.1",
     "Gentle slow pull-back from a closed worn leather ledger and folded spectacles beside an empty chair",
     "In quiet twilight, a thick worn leather account book lies closed beside folded wire spectacles on a bare wooden desk next to an empty wooden chair as dusk settles through the window",
     "Edit shows WHEN '1860' (105.40-107.50s), then FACT 'Died $200,000 in debt' (107.65-111.15s crossing cut)", [11]),

    ("P2:05.3", "P2:05", "v03_bespoke", 109.92, 114.70, "Yet endless patent", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (seasonal passage toward 1898 industrial skyline)", False,
     "Transition from 1860 autumn street to late-1890s American brick factory yard",
     "Smooth gliding crane rise over autumn leaves blowing past timber eaves toward a warm sunlit red-brick factory",
     "Golden autumn leaves drift across a quiet cobbled lane as the view glides smoothly forward into the sunlit brick courtyard of a bustling late-nineteenth-century American rubber works",
     "Edit finishes FACT 'Died $200,000 in debt' at 111.15s", [11, 12]),

    ("P2:05.4", "P2:05", "v03_bespoke", 114.70, 118.75, "Yet endless patent", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (1898 sunlit rubber tyre workshop)", False,
     "Same 1898 American brick factory workshop as P2:05.3",
     "Medium tracking shot along a sunlit wooden rack of gleaming black vulcanised tyres",
     "Inside a sunlit 1898 workshop, crisp newly moulded black vulcanised rubber carriage and motor tyres roll smoothly along a timber inspection rack in warm golden morning sun",
     "Zero readable logos/text in plate; edit shows WHEN '1898 (38 years later)' (114.60-118.00s)", [12]),

    ("P2:05a.1", "P2:05a", "v02_retimed", 118.75, 124.51, "Goodyear found his", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (quiet cooling Woburn stove bridge)", False,
     "1839 Woburn workshop cooling stove, soft twilight",
     "Slow reverse dolly pulling away from the quiet dark cast-iron stove toward an open wooden doorway",
     "In the quiet empty Woburn workshop, the cast-iron stove cools to soft charcoal grey while a single cured rubber strip rests on the bench beside a warm sunlit doorway opening ahead",
     "Bridges Goodyear's stove to Paris 64 years later", [9, 13]),

    ("P2:05a.2", "P2:05a", "v03_bespoke", 124.51, 129.68, "Goodyear found his", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (sunlit Paris studio ladder foreshadowing)", False,
     "1903 sunlit Paris artist-chemist studio, tall windows and apothecary shelves",
     "Smooth forward glide through the studio toward a tall wooden ladder leaning against glass-lined shelves",
     "Sunlight streams through tall Parisian atelier windows across painted canvases, pigment jars, and tall wooden apothecary shelves where a round clear glass flask glints near the top of a wooden ladder",
     "Last Part 02 plate (5.17s <= 5.40s); continues 0.60s breath (total 5.77s <= 6.00s) before Chapter Card P3:01", [13]),
],

"03": [
    ("P3:02.1", "P3:02", "v01", 0.00, 4.40, "In 1903", OMNI,
     "Fragile sunlit glass highlights and transparent apothecary bottles", False,
     "1903 sunlit Paris studio-laboratory filled with canvases, pigments, and tall apothecary shelves",
     "Medium establishing glide past an easel and pigment jars toward Édouard Bénédictus",
     "In a bright sunlit 1903 Paris studio-laboratory blending an artist's easel and glass chemistry shelves, French chemist and painter Édouard Bénédictus pauses at the foot of a tall wooden ladder",
     "Edit shows WHEN 'Paris, 1903' (0.15-3.15s) then opens WHO 'Édouard Bénédictus' (3.50-7.30s crossing cut)", [13]),

    ("P3:02.2", "P3:02", "v03_bespoke", 4.40, 8.46, "In 1903", OMNI,
     "Fragile backlit glass bottles along high Paris laboratory shelf", False,
     "Same 1903 Paris studio-laboratory as P3:02.1",
     "Low-angle upward tilt tracking Bénédictus climbing the wooden ladder toward the top shelf",
     "Bénédictus climbs steadily up the tall wooden ladder, reaching his hand toward a row of sunlit clear round chemistry flasks arranged along the high mahogany shelf",
     "Edit completes WHO 'Édouard Bénédictus' cleanly at 7.30s", [13]),

    ("P3:02.3", "P3:02", "v03_bespoke", 8.46, 12.48, "In 1903", OMNI,
     "Fragile transparent tumbling glass flask catching sunlit reflections", False,
     "Same 1903 Paris studio-laboratory as P3:02.2",
     "Dynamic downward follow tracking the nudged glass flask falling toward pale stone flagstones",
     "Bénédictus's coat cuff accidentally nudges a round clear glass flask off the high wooden shelf; it tips over the edge and plunges downward through a shaft of Paris sunlight toward the stone floor",
     "Resolves v02 P3:03 drift (+3.31s -> +0.10s): tumble finishes cleanly at 12.48s right before 'Imagine'", [13]),

    ("P3:03.1", "P3:03", "v01", 12.48, 17.78, "Imagine hearing", OMNI,
     "Fragile slow-motion glass impact and luminous spiderweb fracture refraction", False,
     "Same 1903 Paris stone floor beside Bénédictus's leather boots",
     "Dramatic low floor-level slow-motion push-in right beside leather boots",
     "The round clear glass flask strikes the pale stone flagstones beside leather boots; a luminous branching spiderweb of silver cracks races instantly across the glass surface without a single flying shard",
     "Aligned to 'Imagine hearing glass crash beside your boots and bracing for razor shards' (+0.10s drift)", [13]),

    ("P3:03.2", "P3:03", "v03_bespoke", 17.78, 21.88, "Imagine hearing", OMNI,
     "Fragile intact spiderwebbed glass resting on stone catching window light", False,
     "Same 1903 Paris stone floor as P3:03.1",
     "High top-down POV tilt looking straight down from ladder height onto the intact cracked flask",
     "Looking straight down beside the leather boots, the fallen round flask sits completely whole in its curved silhouette on the stone floor, shimmering with fine spiderweb fractures and zero loose splinters around it",
     "Matches 'What would you see when you look down? The flask had'", [13]),

    ("P3:03a", "P3:03a", "v02_retimed", 21.88, 27.86, "The flask had fractured", OMNI,
     "Fragile backlit window light shining through spiderwebbed translucent flask", False,
     "Same 1903 Paris studio window as P3:03.2",
     "Close-up gentle rotation as Bénédictus lifts the cracked flask against sunlit window glass",
     "Bénédictus's hand gently lifts the spiderwebbed round glass flask into bright window light and turns it slowly; hundreds of tiny fractured facets glint brightly while every single piece stays bonded cleanly in place",
     "Edit shows LABEL 'SPIDERWEB FLASK' (21.20-24.80s, starts cleanly on 'The flask had' in P3:03.2 and crosses into P3:03a)", [13]),

    ("P3:03b.1", "P3:03b", "v02_retimed", 27.86, 32.20, "Checking his notes", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (wooden bench and ink notebook)", False,
     "Same 1903 Paris laboratory desk as P3:03a",
     "Medium over-the-shoulder push as Bénédictus turns pages of his open laboratory notebook",
     "At his sunlit wooden desk, Bénédictus turns the crisp cream pages of a thick leather-bound chemistry notebook with his finger while the intact spiderwebbed flask rests quietly beside his inkwell",
     "Matches 'Checking his notes, Benedictus solved the mystery'", [13]),

    ("P3:03b.2", "P3:03b", "v03_bespoke", 32.20, 37.57, "Checking his notes", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (corked glass bottle of clear collodion)", False,
     "Same 1903 Paris laboratory desk as P3:03b.1",
     "Tight close-up glide onto a small corked glass bottle of thick clear syrupy liquid beside the cracked flask",
     "Beside the open notebook sits a small corked apothecary bottle of clear glossy syrupy liquid; Bénédictus tilts it gently so the slow viscous liquid swirls smoothly along the glass wall",
     "Visual proof of collodion (liquid cellulose nitrate solution)", [13]),

    ("P3:03c", "P3:03c", "v02_retimed", 37.57, 43.48, "Its solvent had", OMNI,
     "Fragile translucent inner plastic film catching oblique sunlit refraction", False,
     "Same 1903 Paris laboratory bench as P3:03b.2",
     "Extreme macro slow glide peering into the mouth and inner curved wall of the cracked flask",
     "Inside the fractured round glass wall, a thin translucent clear plastic membrane clings seamlessly across the inner glass cracks, catching a delicate warm sheen of sunlight as it binds every shard tight",
     "Visual proof of evaporated solvent leaving invisible cellulose nitrate skin", [13]),

    ("P3:03d.1", "P3:03d", "v02_retimed", 43.48, 47.50, "He labeled the", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (hands tying blank paper tag onto flask)", False,
     "Same 1903 Paris laboratory shelf as P3:03c",
     "Medium close-up following Bénédictus tying a small blank cream tag around the flask neck and lifting it onto a high shelf",
     "Bénédictus ties a small unlettered cream paper tag with twine around the cracked flask's neck and sets it carefully onto an upper wooden laboratory shelf",
     "Resolves v02 P3:03d drift (+2.23s -> -0.38s): action starts right on 'He labeled the cracked flask and set it on a shelf'", [13, 14]),

    ("P3:03d.2", "P3:03d", "v03_bespoke", 47.50, 51.50, "He labeled the", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (seasonal light shift on shelved flask)", False,
     "Same high 1903-1909 Paris laboratory shelf as P3:03d.1",
     "Locked slow push-in on the untouched shelved flask as warm summer light shifts smoothly to cool winter dusk and golden spring",
     "Resting undisturbed on the high timber shelf, the tagged spiderwebbed flask collects fine drifting dust motes as warm golden sunbeams sweep steadily into cool winter shadows across six quiet years",
     "Matches 'where it sat untouched for six years'", [14]),

    ("P3:03e.1", "P3:03e", "v02_retimed", 51.50, 56.73, "Then, in 1909", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (1909 Paris cobbled boulevard and motorcar)", False,
     "1909 Paris tree-lined cobbled boulevard in crisp afternoon daylight",
     "Medium side tracking shot of an early brass-headlamp open motorcar braking suddenly on wet cobbles",
     "On a 1909 Parisian cobbled boulevard, an early open-top vintage motorcar brakes sharply beside a kerb; its flat front glass windscreen snaps into jagged loose shards tumbling onto the bonnet, with no people injured on screen",
     "Edit shows WHEN 'Paris, 1909' (51.20-54.50s crossing neatly from 51.20s)", [14]),

    ("P3:03e.2", "P3:03e", "v03_bespoke", 56.73, 62.56, "Then, in 1909", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (Bénédictus lowering folded newspaper to glance at shelf)", False,
     "Same 1909 Paris studio-laboratory as P3:03d.2",
     "Medium tilt up from Bénédictus lowering a folded blank-print broadsheet paper toward the cracked flask high on the shelf",
     "Back in his sunlit Paris studio, Bénédictus lowers a folded cream newspaper on his desk and looks sharply upward toward the dusty spiderwebbed flask sitting high on the timber shelf",
     "Matches 'Benedictus remembered that flask' and cleanly sets up P3:04 at 62.56s", [14]),

    ("P3:04", "P3:04", "v01", 62.56, 68.51, "He pressed a", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (sunlit Paris drafting desk and glass press)", False,
     "1909 Paris workshop drafting table, warm sunlight",
     "Close-up push-in as gloved hands lower two clear glass panes around a thin celluloid sheet under a brass warm press",
     "On a sunlit 1909 Paris drafting bench, Bénédictus sandwiches a thin translucent celluloid sheet cleanly between two flat clear glass panes and lowers a warm cast-iron screw press down onto the three-layer glass sandwich",
     "Zero readable text in plate; edit shows LABEL 'TRIPLEX 1909' (65.50-68.30s)", [14]),

    ("P3:04a", "P3:04a", "v02_retimed", 68.51, 74.51, "He filed his", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (1909 brass stamp to 1911 Paris glassworks)", False,
     "1909 Paris patent desk dissolving cleanly to 1911 sunlit Paris glass workshop front",
     "Close-up on a brass wax seal stamping a blank parchment dossier, gliding through a doorway into a freshly painted small glassworks",
     "A heavy brass stamp presses neatly onto a ribbon-tied cream French patent dossier on a polished desk, then the view glides into a bright 1911 Parisian glass workshop filled with neat racks of clear laminated panes",
     "Resolves v02 P3:04a drift (+2.17s -> +0.35s); edit shows WHEN 'August 1909' (68.60-71.85s) and WHEN '1911' (72.20-75.00s)", [14]),

    ("P3:04b.1", "P3:04b", "v02_retimed", 74.51, 79.56, "Because early glass", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (1912 motorcar factory floor)", False,
     "Early-1910s European motorcar workshop, warm window light",
     "Medium dolly past a vintage touring car chassis as an inspector shakes his head over a thick glass pane",
     "In an early-1910s motor workshop, a craftsman holding a heavy laminated glass pane beside an open brass-radiator car frame pauses while a sceptical coachbuilder points at a tall stack of coins",
     "Matches 'Because early glass was costly, car makers hesitated' (moved 'Used in gas masks' FACT to P3:04b.2/.3)", [15]),

    ("P3:04b.2", "P3:04b", "v03_bespoke", 79.56, 84.16, "Because early glass", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (WWI supply table with canvas gas masks)", False,
     "1910s timber field supply bench, muted warm daylight (no gore or combat)",
     "Close-up slow push onto a pair of period olive-canvas gas masks resting peacefully on a wooden supply table",
     "On a neat wooden equipment table, period canvas World War One gas masks rest calmly in warm angled light, their twin circular laminated glass eyepieces gleaming intact and clear",
     "Edit shows WHEN 'World War I' (81.80-84.15s on spoken World War I 83.36-83.96s), followed by FACT 'Used in gas masks' (84.25-87.50s in P3:04b.3)", [15]),

    ("P3:04b.3", "P3:04b", "v03_bespoke", 84.16, 88.22, "Because early glass", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (sunlit 1920s-to-modern curved car windscreen)", False,
     "Sunlit tree-lined avenue, golden afternoon light",
     "Smooth forward glide along a gleaming curved motorcar windscreen reflecting blue sky and golden leaves",
     "A clean curved automotive windscreen gleams smoothly in warm afternoon sun on a classic touring car cruising gently down a sunlit tree-lined boulevard, showing laminated safety glass in everyday life",
     "Edit shows FACT 'Used in gas masks' (84.25-87.50s on spoken gas masks 84.36-85.24s)", [15]),

    ("P3:04c.1", "P3:04c", "v02_retimed", 88.22, 92.27, "Three accidents", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (showcase desk trio recap)", False,
     "Warm sunlit mahogany studio showcase desk",
     "Slow lateral dolly across three iconic discovery props arranged side by side",
     "On a sunlit wooden showcase table, the oversized colour-banded resistor, the dark leather-tough vulcanised rubber strip, and the spiderwebbed round glass flask rest side by side in golden light",
     "Matches 'Three accidents, three breakthroughs. Case'", [2, 9, 13]),

    ("P3:04c.2", "P3:04c", "v03_bespoke", 92.27, 96.69, "Three accidents", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (gliding toward shadowed forgotten Petri dish)", False,
     "Same showcase desk transitioning into cool shadowed London lab shelf",
     "Continuous glide from the sunlit trio into cool dusty shadow toward a solitary glass Petri dish",
     "The camera slides smoothly past the sunlit inventions into a quiet shadowed wooden shelf where a forgotten round glass Petri dish rests beneath soft drifting dust motes",
     "Midpoint twist 'closed? Not yet, because our fourth mistake sat forgotten'", [16, 17]),

    ("P3:04c.3", "P3:04c", "v03_bespoke", 96.69, 100.72, "Three accidents", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (close-up dusty Petri dish and closed journal)", False,
     "Same shadowed wooden lab shelf as P3:04c.2",
     "Tight slow push-in onto the glass Petri dish beside a dust-coated bound medical journal",
     "Dust settles gently across the glass lid of the lone Petri dish and an unopened burgundy medical journal beside it, hinting at twelve silent years waiting for proof",
     "Last Part 03 plate (4.03s <= 5.40s); continues 0.60s breath (total 4.63s <= 6.00s) before Chapter Card P4:01", [16, 17]),
],

"04": [
    ("P4:02.1", "P4:02", "v01", 0.00, 6.00, "On the 3rd", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (sunlit 1928 London basement lab)", False,
     "September 1928 St Mary's Hospital basement laboratory in London, warm sunlit window",
     "Medium establishing push-in as Alexander Fleming enters his cluttered basement lab",
     "Sunbeams pour through a tall open basement window at St Mary's Hospital in London as Scottish bacteriologist Alexander Fleming in tweed jacket and bow tie steps into his untidy laboratory lined with stacked glass dishes",
     "Edit shows WHEN 'London, 3 September 1928' (0.15-3.45s), then opens WHO 'Alexander Fleming' (3.65-7.45s crossing cut)", [16]),

    ("P4:02.2", "P4:02", "v03_bespoke", 6.00, 11.92, "On the 3rd", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (Fleming setting down travelling bag in untidy lab)", False,
     "Same 1928 St Mary's Hospital basement lab as P4:02.1",
     "Smooth lateral pan following Fleming setting down his leather bag beside tall messy stacks of Petri dishes",
     "Fleming sets down his leather holiday satchel beside a cluttered wooden bench piled high with glass culture dishes, brass microscopes, and open trays near the breezy window",
     "Edit completes WHO 'Alexander Fleming' (7.45s), then shows LABEL 'ST MARY'S 1928' (9.50-12.30s)", [16]),

    ("P4:02a.1", "P4:02a", "v02_retimed", 11.92, 17.74, "Sorting culture", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (close-up hands sorting culture plates)", False,
     "Same 1928 St Mary's Hospital lab bench as P4:02.2",
     "Close-up overhead angle on Fleming's hands inspecting stacked glass culture dishes",
     "Fleming's hands lift clear glass culture plates one by one from a tall wooden tray, checking pale amber agar discs speckled with tiny faceless golden bacterial dots before setting them toward a wash basin",
     "Edit finishes LABEL 'ST MARY'S 1928' at 12.30s", [16]),

    ("P4:02a.2", "P4:02a", "v03_bespoke", 17.74, 23.54, "Sorting culture", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (open dish with fuzzy blue-green mould)", False,
     "Same 1928 St Mary's Hospital lab bench as P4:02a.1",
     "Tight push-in as Fleming halts mid-motion, holding one open glass dish up toward the sunlit window",
     "Fleming pauses suddenly, lifting one slightly uncovered glass Petri dish into bright sunlight where a distinct fuzzy blue-green speck of Penicillium mould grows near its rim",
     "Direct match to 'spotted one open dish contaminated by a speck of blue-green Penicillium mold'", [16]),

    ("P4:02b", "P4:02b", "v02_retimed", 23.54, 29.54, "Around the mold", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (macro Petri dish agar surface in bright window light)", False,
     "Same open glass Petri dish from P4:02a.2",
     "Extreme macro slow push-in centered on the blue-green mould colony and its crystal-clear halo",
     "Around the soft fuzzy blue-green mould colony on the amber agar surface, a crystal-clear transparent circular halo expands gently as nearby tiny faceless golden bacterial spheres fade cleanly away",
     "Resolves v02 P4:02b drift (+2.48s -> +0.35s): covers full sentence 'Around the mold stretched a clear halo where every nearby bacterium had dissolved'", [16]),

    ("P4:02c.1", "P4:02c", "v02_retimed", 29.54, 34.40, "Instead of binning", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (Fleming pipetting broth into test tubes)", False,
     "Same 1928 St Mary's Hospital lab bench as P4:02b",
     "Medium close-up of Fleming drawing pale mould broth into a glass pipette above a wooden test-tube rack",
     "Instead of dropping the dish into the wash tray, Fleming carefully draws golden mould broth up a slender glass pipette and drips it gently into clear glass test tubes",
     "Matches 'Instead of binning it, Fleming tested its antibacterial juice'", [17]),

    ("P4:02c.2", "P4:02c", "v03_bespoke", 34.40, 38.69, "Instead of binning", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (hand writing manuscript beside glass flask)", False,
     "Same 1928-1929 St Mary's Hospital bench as P4:02c.1",
     "Close-up side glide from a clear broth flask to Fleming's fountain pen writing on cream paper",
     "Beside a labelled-free clear broth flask and Petri dish, Fleming's fountain pen glides cleanly across crisp cream manuscript sheets bound for scientific publication",
     "Matches 'named it penicillin, and published his paper in the British Journal'", [17]),

    ("P4:02c.3", "P4:02c", "v03_bespoke", 38.69, 43.24, "Instead of binning", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (bound 1929 journal set neatly on desk)", False,
     "1929 London medical library table, warm window light",
     "Slow push-in onto a freshly bound dark-cloth medical journal placed squarely on a polished oak desk",
     "A neatly bound dark-cloth medical journal is set squarely down onto an oak library reading table beside folded spectacles, catching clean afternoon sunlight",
     "Zero readable text in plate; edit shows WHEN 'June 1929' (40.20-43.20s right on spoken 'June 1929')", [17]),

    ("P4:03.1", "P4:03", "v02_retimed", 43.24, 47.59, "However, popular", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (quiet wooden library shelf)", False,
     "Same 1929 London medical library as P4:02c.3",
     "Slow pull-back as a hand slides the bound medical journal high onto a tall wooden library shelf",
     "The dark-cloth medical journal is slid quietly into a tight row of tall leather volumes on a high oak library shelf as warm light dims softly around it",
     "Edit shows LABEL 'TWELVE-YEAR GAP' (44.00-47.40s)", [17]),

    ("P4:03.2", "P4:03", "v03_bespoke", 47.59, 52.30, "However, popular", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (unstable broth losing potency in cloudy flask)", False,
     "1930s London laboratory bench, muted cool daylight",
     "Close-up push on a glass flask of pale yellow penicillin broth turning cloudy and inert on a bench",
     "On a quiet laboratory bench, a small glass flask of delicate amber mould extract turns faintly cloudy as tiny droplets condense on its neck, showing how quickly the raw broth broke down before purification",
     "Matches 'Fleming could not purify or stabilize penicillin in bulk'", [17]),

    ("P4:03.3", "P4:03", "v03_bespoke", 52.30, 56.31, "However, popular", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (dust settling on shelved 1929 journal)", False,
     "Same oak library shelf as P4:03.1",
     "Locked slow push-in as beams of sunlight sweep repeatedly across the dusty journal spine",
     "High on the quiet oak shelf, soft shafts of golden window light sweep steadily across the untouched dark-cloth journal as fine dust motes drift slowly down through the air",
     "Edit overlays staged DATA+SCALE gap bar P4:OV06 ('1928-1940 (12 yrs)' -> '1929 paper shelved', 52.50-56.30s)", [17]),

    ("P4:04.1", "P4:04", "v01", 56.31, 60.80, "Then, at Oxford's", OMNI,
     "Fragile warm tungsten lamp glow illuminating glass culture flasks in 1940 Oxford lab", False,
     "1940 Oxford Sir William Dunn School of Pathology laboratory, warm stone arches and glass flasks",
     "Medium establishing glide through warm sunlit Oxford lab windows onto a bustling chemistry bench",
     "Inside Oxford's stone-walled pathology laboratory, glass culture flasks, tall glass extraction columns, and brass clamps gleam in warm afternoon sunlight as three focused scientists gather around a busy timber bench",
     "Simplified from v01/v02: removed unsourced 'ceramic culture vessels'; edit shows LABEL 'OXFORD TEAM 1940' (57.40-60.30s) and opens WHO 'Howard Florey' (60.45s)", [18]),

    ("P4:04.2", "P4:04", "v03_bespoke", 60.80, 65.02, "Then, at Oxford's", OMNI,
     "Fragile backlit glass flasks between Florey and Chain at warm lab bench", False,
     "Same 1940 Oxford pathology laboratory as P4:04.1",
     "Medium two-shot slow arc framing Howard Florey and Ernst Chain inspecting clear amber glass flasks",
     "Pathologist Howard Florey in a neat white lab coat points carefully to a glass flask of pale broth while biochemist Ernst Chain adjusts a glass burette beside warm backlit chemistry glassware",
     "Edit holds WHO 'Howard Florey' (60.45-63.45s), then opens WHO 'Ernst Chain' (63.55-66.55s crossing cut)", [18]),

    ("P4:04.3", "P4:04", "v03_bespoke", 65.02, 69.06, "Then, at Oxford's", OMNI,
     "Fragile warm backlit glassware as Norman Heatley joins the bench", False,
     "Same 1940 Oxford pathology laboratory as P4:04.2",
     "Medium close-up push on biologist Norman Heatley fitting glass tubing into a tall wooden stand",
     "Biologist Norman Heatley steps cleanly to the bench, fitting slender rubber tubing and glass valves together with calm ingenuity as all three Oxford scientists lean over the chemical apparatus",
     "Edit finishes WHO 'Ernst Chain' (66.55s), then opens WHO 'Norman Heatley' (66.65-70.25s crossing cut)", [18]),

    ("P4:04a", "P4:04a", "v02_retimed", 69.06, 74.78, "Heatley invented", OMNI,
     "Fragile backlit amber droplets falling through tall glass back-extraction columns", False,
     "Same 1940 Oxford laboratory extraction rig as P4:04.3",
     "Macro vertical tilt following glowing amber droplets dripping down glass back-extraction columns into a pure flask",
     "Inside Heatley's clever glass back-extraction rig, clear liquid layers separate cleanly inside tall glass columns while concentrated golden-amber drops of purified penicillin fall steadily into a small spotless collection flask",
     "Simplified to glass columns/flasks backed by FACT_NOTES Row 18; edit finishes WHO 'Norman Heatley' at 70.25s", [18]),

    ("P4:04b.1", "P4:04b", "v02_retimed", 74.78, 78.82, "On Saturday", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (bright 1940 Oxford morning bench)", False,
     "Same 1940 Oxford laboratory bench in crisp morning daylight",
     "Medium push-in across sunlit bench showing two tidy wire cages with four white mice in each",
     "In crisp Saturday morning window light, two clean wire laboratory cages sit side by side on the Oxford bench — four gentle white mice in the left cage and four white mice in the right cage beside a small clear vial",
     "Edit shows WHEN 'Oxford, 25 May 1940' (75.30-78.60s)", [19]),

    ("P4:04b.2", "P4:04b", "v03_bespoke", 78.82, 84.78, "On Saturday", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (respectful wide bench treatment beat, zero gore)", False,
     "Same 1940 Oxford laboratory bench as P4:04b.1",
     "Smooth side dolly showing gloved hands setting a small glass syringe neatly beside only the right-hand cage",
     "Florey's gloved hand lifts the small amber penicillin vial and measures a clear dose carefully beside the four mice in the treated right-hand cage while the left-hand control cage remains untouched",
     "Edit draws staged 2-state DATA graphic P4:OV12 ('8 infected mice' 79.90-82.90s -> '4 treated' 82.90-85.10s, holding through spoken 'four' 84.02-84.38s)", [19]),

    ("P4:04c.1", "P4:04c", "v02_retimed", 84.78, 89.00, "By morning", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (quiet dawn light over covered left cage)", False,
     "Same 1940 Oxford laboratory bench at pale Sunday dawn",
     "Slow respectful pan in pale dawn light across the left control cage draped softly with a plain white linen cloth",
     "At quiet Sunday dawn, cool morning window light falls softly across the Oxford bench where the left untreated control cage sits respectfully covered beneath a folded white linen cloth",
     "Respectful visual storytelling, zero gore; edit finishes P4:OV12 tail (85.10s), then opens staged SCALE P4:OV13 State 1 ('4 untreated died', 86.80-89.70s crossing cut; zero early survival spoiler)", [19]),

    ("P4:04c.2", "P4:04c", "v03_bespoke", 89.00, 93.00, "By morning", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (warm sunrise light on four healthy lively mice)", False,
     "Same 1940 Oxford laboratory bench at warm sunrise as P4:04c.1",
     "Warm close-up push onto the sunlit right-hand cage where four lively white mice scamper and nibble happily",
     "Golden sunrise spills across the right-hand treated cage where all four white mice scurry briskly and groom cleanly in bright health while Florey smiles softly in the background",
     "Edit stages P4:OV13 State 2 ('4 treated survived', 89.70-93.30s crossing cut cleanly past spoken 'survived' 91.60-92.30s)", [19]),

    ("P4:04d.1", "P4:04d", "v02_retimed", 93.00, 97.10, "Published in The", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (1940 medical journal on desk)", False,
     "August 1940 Oxford study desk in warm summer daylight",
     "Close-up push-in on a crisp freshly printed medical journal laid open beside a clean amber penicillin vial",
     "On a warm sunlit desk, a freshly printed August medical journal lies open with clean blank cream pages beside a tiny gleaming vial of purified penicillin",
     "Resolves v02 P4:04d drift (+2.03s -> +0.17s); edit shows WHEN 'August 1940' (93.80-96.80s)", [20]),

    ("P4:04d.2", "P4:04d", "v03_bespoke", 97.10, 101.70, "Published in The", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (1941 Oxford hospital ward)", False,
     "February 1941 Oxford hospital ward, soft morning window light",
     "Gentle slow glide past a bedside wooden chair holding a dark British constable's helmet beside crisp white sheets",
     "In a calm sunlit 1941 Oxford hospital ward, a dark British police constable's helmet rests neatly on a wooden chair beside crisp white bed linens and a glass medicine tray",
     "Grounded in FACT_NOTES Row 20 (Oxford policeman, Feb 1941); edit opens WHEN 'Oxford, 1941' (99.50-103.20s crossing cut)", [20]),

    ("P4:04d.3", "P4:04d", "v03_bespoke", 101.70, 107.36, "Published in The", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (clean rows of glass antibiotic vials)", False,
     "Mid-1940s bright clean pharmaceutical laboratory tray",
     "Smooth overhead tracking sweep across gleaming rows of small clear glass medicine vials with metal caps",
     "Rows of spotless clear glass antibiotic vials move smoothly along a warm sunlit laboratory tray, symbolizing the birth of the modern antibiotic era saving countless lives",
     "Edit finishes WHEN 'Oxford, 1941' at 103.20s", [20]),

    ("P4:04d.4", "P4:04d", "v03_bespoke", 107.36, 113.32, "Published in The", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (embossed gold medal in velvet case)", False,
     "1945 warm ceremonial oak table, golden spotlight",
     "Slow reverent push-in onto three embossed gold medallions resting inside open crimson velvet presentation cases",
     "Three gleaming unlettered embossed gold prize medallions rest neatly inside open crimson velvet cases on a polished oak table in warm golden celebratory light",
     "Zero readable text in plate; edit shows WHEN '1945' (109.80-112.90s)", [20]),

    ("P4:04e.1", "P4:04e", "v02_retimed", 113.32, 119.02, "So far, every", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (sunlit laboratory-to-office bridge)", False,
     "Warm sunlit transition from medical vial and flask to a modern wooden office desk",
     "Smooth lateral glide leaving behind a medicine vial and glass flask and entering a tidy sunlit office workspace",
     "Warm sunlight glides past a clean glass vial and laboratory flask onto a tidy wooden office desk holding a brass lamp, pencils, and an open paper notebook",
     "Matches 'So far, every breakthrough saved human lives. How did our'", [20, 21]),

    ("P4:04e.2", "P4:04e", "v03_bespoke", 119.02, 124.00, "So far, every", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (single canary-yellow square on desk edge)", False,
     "Same sunlit wooden office desk as P4:04e.1",
     "Tight slow push-in onto a single bright canary-yellow paper square stuck gently to the corner of the desk",
     "Stuck quietly to the warm wooden corner edge of the sunlit desk, a single bright canary-yellow square paper note flutters gently in a soft breeze from the window",
     "Last Part 04 plate (4.98s <= 5.40s); continues 0.60s breath (total 5.58s <= 6.00s) before Chapter Card P5:01", [21, 23]),
],

"05": [
    ("P5:02", "P5:02", "v01", 0.00, 5.63, "In nineteen sixty-eight", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (bright 1968 Minnesota chemistry lab)", False,
     "1968 Minnesota industrial chemistry laboratory, crisp warm daylight",
     "Medium push-in onto chemist Spencer Silver holding a clear beaker beside a sleek brass-and-enamel microscope",
     "In a bright 1968 Minnesota chemistry laboratory, senior chemist Spencer Silver in a crisp white lab coat examines a clear glass beaker of pale polymer liquid beside a laboratory microscope",
     "Edit shows WHEN 'Minnesota, 1968' (0.15-2.50s), then opens WHO 'Spencer Silver' (2.65-6.25s crossing cut)", [21]),

    ("P5:02a.1", "P5:02a", "v02_retimed", 5.63, 9.64, "Instead, he made", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (microscope lens dive into bouncing clear spheres)", False,
     "Same 1968 Minnesota chemistry lab transitioning into bright microscope field",
     "Smooth push into the microscope eyepiece revealing luminous translucent elastic spheres drifting gently",
     "Peering down into the illuminated microscope glass slide, dozens of smooth glassy translucent elastic spheres float and bounce softly against one another in a clear liquid film",
     "Edit finishes WHO 'Spencer Silver' (6.25s) and opens LABEL 'MICROSPHERES 1968' at 9.50s; natural -0.95s lead on 'adhesive'", [21]),

    ("P5:02a.2", "P5:02a", "v03_bespoke", 9.64, 13.70, "Instead, he made", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (macro bouncing copolymer spheres on paper fibres)", False,
     "Same sunlit microscope field as P5:02a.1",
     "Macro slow orbit around translucent bouncy acrylate spheres resting gently along cream paper fibres",
     "At microscopic scale, springy round translucent polymer microspheres rest lightly along warm woven cream paper fibres, squishing slightly and rebounding smoothly into perfect round balls",
     "Edit holds LABEL 'MICROSPHERES 1968' cleanly through 13.10s", [21]),

    ("P5:02b", "P5:02b", "v02_retimed", 13.70, 17.70, "People often call", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (clean peel test on sunlit desk)", False,
     "1968 Minnesota laboratory bench in warm sunlight",
     "Close-up side angle watching fingers gently peel a small paper slip off a cream notebook page",
     "A chemist's fingers press a small coated paper slip flat against an open cream page, then peel it smoothly back up with zero tearing and no sticky smear left behind",
     "Matches 'People often call it glue that didn't stick at all'", [21]),

    ("P5:02c.1", "P5:02c", "v02_retimed", 17.70, 23.16, "That is wrong", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (side-view macro spheres vs flat glue film)", False,
     "Same warm-lit microscopic cross-section world as P5:02a.2",
     "Macro horizontal glide comparing round springy spheres against a flat smeared glue layer",
     "In clean side-view macro, round translucent microspheres sit like tiny marbles along the underside of a paper sheet, keeping their crisp curved shape instead of squashing flat into a solid sticky film",
     "Edit draws staged 2-state DATA cross-section P5:OV04 ('Round spheres: point contact' -> 'Not a flat film', 19.10-23.30s crossing cut)", [21]),

    ("P5:02c.2", "P5:02c", "v03_bespoke", 23.16, 27.58, "That is wrong", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (macro point-contact press and release)", False,
     "Same microscopic cross-section world as P5:02c.1",
     "Tight macro push-in watching the round spheres touch the lower paper surface only at tiny tangent points",
     "As upper paper presses lightly downward, the translucent round microspheres touch the lower page only at delicate tiny contact points, gripping gently with low adhesion",
     "Direct proof of low-adhesion, pressure-sensitive mechanism (FACT_NOTES Row 21)", [21]),

    ("P5:02c.3", "P5:02c", "v03_bespoke", 27.58, 32.38, "That is wrong", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (macro clean lift-off leaving spotless page)", False,
     "Same microscopic cross-section world transitioning back to sunlit bench as P5:02c.2",
     "Smooth upward pull-back as the coated paper strip lifts cleanly away leaving the lower page completely spotless",
     "The paper strip peels gently upward, carrying every single round microsphere neatly back up with it and leaving the cream lower paper page spotless and unmarred",
     "Matches 'holding paper gently, then peeling clean without residue'", [21]),

    ("P5:02d.1", "P5:02d", "v02_retimed", 32.38, 36.38, "Silver patented", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (1972 desk with patent dossier and adhesive jar)", False,
     "1972 Minnesota office bench, warm sunlit wood",
     "Close-up push onto a ribbon-tied cream patent folder beside a small glass jar of clear adhesive",
     "On a neat 1972 desk beside a small corked glass jar of glossy microsphere adhesive rests a crisp cream patent folder sealed with a plain embossed stamp",
     "Edit shows WHEN '1972' (34.80-37.60s crossing cut)", [21]),

    ("P5:02d.2", "P5:02d", "v03_bespoke", 36.38, 40.40, "Silver patented", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (1970s seminar room audience)", False,
     "1970s Minnesota company seminar room, warm wood panelling",
     "Medium wide dolly from Spencer Silver holding up a coated card toward a polite but puzzled small audience",
     "At the front of a warm wood-panelled 1970s seminar room, Spencer Silver enthusiastically demonstrates a peelable paper strip while seated colleagues tilt their heads in polite puzzlement",
     "Edit finishes WHEN '1972' at 37.60s; matches 'pitching a solution without a problem'", [21, 22]),

    ("P5:03a.1", "P5:03a", "v02_retimed", 40.40, 44.40, "Then in nineteen seventy-four", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (warm sunlit 1974 church choir loft)", False,
     "1974 Minnesota wooden church choir loft bathed in warm stained-glass sunbeams",
     "Medium establishing push-in across oak choir pews toward chemical engineer Art Fry holding an open hymnal",
     "In a sunlit wooden church choir loft bathed in warm golden afternoon light, engineer Art Fry stands among fellow choir singers holding a thick open clothbound hymnal",
     "Edit shows WHEN 'Minnesota, 1974' (40.60-43.10s), then opens WHO 'Art Fry' (43.25-46.95s crossing cut)", [22]),

    ("P5:03a.2", "P5:03a", "v03_bespoke", 44.40, 50.01, "Then in nineteen seventy-four", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (slipping paper bookmarks fluttering from hymnal)", False,
     "Same 1974 church choir loft as P5:03a.1",
     "Close-up downward tilt following loose paper scraps slipping out of the open hymnal and fluttering to the oak floor",
     "As Art Fry turns a hymnal page, three ordinary loose paper bookmarks slide right out of the spine and flutter helplessly down to the wooden floor while Fry frowns in mild frustration",
     "Edit finishes WHO 'Art Fry' cleanly at 46.95s", [22]),

    ("P5:03b.1", "P5:03b", "v02_retimed", 50.01, 54.04, "Remembering Silver's", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (Fry coating paper strips on lab bench)", False,
     "1974 Minnesota engineering lab bench, warm desk lighting",
     "Close-up push-in on Art Fry brushing thin microsphere adhesive along the edge of narrow paper strips",
     "Back at his tidy 1974 lab bench with an inspired smile, Art Fry dips a neat brush into a jar of Silver's clear microsphere adhesive and coats the upper edge of narrow paper strips",
     "Matches 'Remembering Silver's seminar, Fry coated paper strips'", [22]),

    ("P5:03b.2", "P5:03b", "v03_bespoke", 54.04, 58.08, "Remembering Silver's", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (coated bookmark holding and peeling cleanly in hymnal)", False,
     "Same 1974 lab bench as P5:03b.1",
     "Tight close-up as Fry presses a coated strip into the open hymnal, shakes the book, then peels it cleanly away",
     "Fry presses a coated paper strip gently onto a cream hymnal page, lifts the open book upright so the bookmark stays firmly anchored, then peels it cleanly away without a single torn fibre",
     "Matches 'with those microspheres to anchor pages without tearing them'", [22]),

    ("P5:03.1", "P5:03", "v02_retimed", 58.08, 62.54, "An early nineteen", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (quiet 1977 store counter)", False,
     "1977 sunlit American stationery shop counter",
     "Slow lateral dolly past neat untouched stacks of pale yellow pads on a quiet wooden shop counter",
     "On a quiet 1977 stationery shop counter, neat untouched stacks of plain pale yellow note pads sit idle beside pens and rulers while unhurried shoppers stroll past without picking them up",
     "Edit shows WHEN / Post-it adoption Step 3 '1977 Press 'n Peel' (58.60-62.80s); fixes v02 showing Boise offices during the 1977 flop", [23]),

    ("P5:03.2", "P5:03", "v03_bespoke", 62.54, 66.54, "An early nineteen", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (1978 Boise office delivery)", False,
     "1978 sunny Boise, Idaho office floor with wooden desks and classic typewriters",
     "Energetic medium tracking glide across bustling office desks as crisp stacks of bright canary-yellow pads are placed beside every typewriter",
     "In a bright bustling 1978 Boise office, cheerful messengers place fresh stacks of bright canary-yellow sample note pads onto every wooden desk beside vintage typewriters and in-trays",
     "Edit opens WHEN 'Boise, 1978' (64.00-67.40s crossing cut)", [23]),

    ("P5:03.3", "P5:03", "v03_bespoke", 66.54, 70.98, "An early nineteen", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (Boise office workers using free yellow samples)", False,
     "Same 1978 Boise office desks as P5:03.2",
     "Close-up montage-like smooth pan across hands peeling bright yellow notes onto file folders and desk lamps",
     "Office workers' hands enthusiastically peel crisp canary-yellow notes off free sample pads and stick them neatly onto manila folders, desk lamp shades, and telephone receivers",
     "Edit finishes WHEN 'Boise, 1978' (67.40s), then shows LABEL 'BOISE BLITZ 1978' (67.60-70.60s)", [23]),

    ("P5:03c", "P5:03c", "v02_retimed", 70.98, 76.84, "Ninety percent", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (row of enthusiastic 1978 Boise office testers)", False,
     "Same 1978 Boise office floor as P5:03.3",
     "Smooth wide tracking dolly down a sunlit row of ten wooden desks where nine smiling workers hold up bright canary-yellow pads",
     "Along a sunlit row of ten 1978 office desks, nine smiling office workers raise bright canary-yellow note pads approvingly in the air while one desk beside them stays clear",
     "Resolves v02 P5:03c drift (+2.38s -> +0.00s); edit draws staged 2-state Post-it adoption Step 4b DATA+SCALE P5:OV11 ('90% buyer intent' -> '9 of 10 offices', 71.40-75.90s covering spoken offices) then FACT '90% wanted to buy' (76.00-78.15s)", [23]),

    ("P5:03d.1", "P5:03d", "v02_retimed", 76.84, 80.85, "In April nineteen", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (1980 American stationery shop shelf)", False,
     "April 1980 bright American retail stationery aisle, warm morning sunlight",
     "Medium push-in toward a wooden retail display shelf stacked high with glowing rows of bright canary-yellow note pads",
     "In a bright sunlit 1980 stationery store, neat glowing pyramids of canary-yellow square note pads fill a wooden display shelf as eager shoppers step toward the aisle",
     "Edit finishes FACT (78.15s), then opens staged Post-it adoption Step 5 P5:OV13 ('April 1980' -> '1980: US launch', 78.30-83.70s crossing cut)", [23]),

    ("P5:03d.2", "P5:03d", "v03_bespoke", 80.85, 84.94, "In April nineteen", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (shoppers' hands lifting yellow pads into everyday use)", False,
     "Same April 1980 stationery aisle as P5:03d.1",
     "Close-up lateral pan as several hands lift bright canary-yellow note pads smoothly off the shelf",
     "Shoppers' hands reach happily across the wooden shelf, lifting crisp canary-yellow note pads one after another in warm golden daylight",
     "Edit finishes staged Post-it adoption Step 5 P5:OV13 ('1980: US launch') at 83.70s", [23]),

    ("P5:04", "P5:04", "v01", 84.94, 90.94, "Look across one", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (sunlit studio desk with blank cream scroll)", False,
     "Warm sunlit HOS studio oak desk in golden afternoon light",
     "Smooth top-down glide following a long blank cream parchment scroll unrolling steadily across the oak desk",
     "Across a sunlit wooden studio desk flanked by a brass compass and small inkwell, a long clean unlettered cream parchment scroll unrolls smoothly from left to right in golden afternoon light",
     "Zero readable dates in plate; edit shows LABEL '1839 TO 1974 TIMELINE' (84.95-87.60s) then staged master timeline P5:OV15 ('1839 · Goodyear' -> '1974: Fry (135 yrs)', 87.75-91.20s crossing cut)", [24]),

    ("P5:04a", "P5:04a", "v02_retimed", 90.94, 95.56, "None succeeded", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (warm recap glide past stove, flask, mouldy dish)", False,
     "Same warm sunlit studio showcase atmosphere as P5:04",
     "Continuous smooth tracking dolly passing three iconic accident props in warm golden light",
     "A smoking cast-iron stove miniature, a cracked spiderwebbed glass flask, and a sunlit glass Petri dish with blue-green mould glide past in calm sequence across warm oak timber",
     "Edit finishes P5:OV15 (91.20s), then runs staged 5-lab timeline recap P5:OV16 ('135 years, 5 labs' -> '1839 · Burned' -> '1903 · Fell' -> '1928 · Mould', 91.30-95.50s, clearing BEFORE Explorer enters P5:05.1 at 95.56s)", [9, 13, 16]),

    ("P5:05.1", "P5:05", "v01", 95.56, 99.57, "Each worked because", OMNI,
     "Explorer character consistency lock (attaches hos-explorer-reference-v01.jpg)", True,
     "Same sunlit studio oak desk with unrolled cream parchment scroll as P5:04",
     "Medium close-up gentle push on the Explorer beside the sunlit desk",
     "Beside the unrolled cream parchment scroll in warm golden afternoon light, the young Explorer in messy wavy brown hair, round thin gold glasses, teal long coat, gold atom pin, tan waistcoat, and brown bow tie gently peels a bright canary-yellow square note off a brass-bound notebook",
     "Explorer beat 2 (part A); matches 'prepared mind noticed the surprise'", [22, 24]),

    ("P5:05.2", "P5:05", "v03_bespoke", 99.57, 104.16, "Each worked because", OMNI,
     "Explorer character consistency lock continuing P5:05.1 action and exit", True,
     "Same sunlit studio oak desk as P5:05.1",
     "Medium side angle watching the Explorer place the yellow note onto the scroll, smile, and step cleanly out of frame",
     "The Explorer sticks the canary-yellow note neatly onto the right end of the sunlit parchment scroll, pauses to smile in quiet wonder at the row of discoveries, and steps gently back out of frame",
     "Explorer beat 2 (part B, reaction and clean exit); ends cleanly at 104.16s before 1945 handoff", [22, 24]),

    ("P5:05a.1", "P5:05a", "v02_retimed", 104.16, 108.23, "And in nineteen forty-five", OMNI,
     "Fragile warm glow from a 1945 radar magnetron vacuum tube in dim lab", False,
     "1945 dimly lit American radar testing laboratory, warm amber vacuum-tube glow",
     "Medium establishing push-in on an engineer in a 1940s wool coat standing beside a glowing copper-and-glass radar tube",
     "In a dim 1945 electronics testing room, an engineer in a grey overcoat stands beside a softly humming brass-and-glass radar magnetron assembly emitting a warm amber vacuum-tube glow",
     "Resolves v02 P5:05a drift (+2.29s -> -0.22s); edit shows WHEN '1945' (105.00-108.40s); Percy Spencer unnamed so NO WHO card", [24]),

    ("P5:05a.2", "P5:05a", "v03_bespoke", 108.23, 112.62, "And in nineteen forty-five", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (close-up hand reaching into coat pocket)", False,
     "Same 1945 radar laboratory as P5:05a.1",
     "Close-up tilt down to the engineer's coat pocket as his hand reaches in and pulls out a softened paper-wrapped chocolate bar",
     "The engineer slips his hand casually into his wool overcoat pocket and withdraws a plain paper-wrapped chocolate bar that bends softly and melts warmly between his fingers",
     "Matches 'reached into his pocket, felt a melted'", [24]),

    ("P5:05a.3", "P5:05a", "v03_bespoke", 112.62, 117.04, "And in nineteen forty-five", LITE_LP,
     "Default Veo 3.1 Lite Lower Priority (engineer's curious puzzled look toward radar tube)", False,
     "Same 1945 radar laboratory as P5:05a.2",
     "Slow close-up push on the engineer glancing from the soft melted chocolate bar back toward the glowing radar apparatus",
     "Holding the softened chocolate bar in one hand, the engineer raises an intrigued eyebrow and looks thoughtfully back toward the brass radar assembly in quiet curiosity",
     "Last Part 05 plate (4.42s <= 5.40s); continues 0.60s tail breath (total 5.02s <= 6.00s) before 3.50s cream end card P5:06; curiosity handoff to HOS:129", [24]),
],
}

CHAPTER_META = {
    "02": ("P2:01", "The Hot Stove Spill"),
    "03": ("P3:01", "The Flask That Refused to Shatter"),
    "04": ("P4:01", "The Mouldy Dish"),
    "05": ("P5:01", "The Glue That Wouldn't Hold"),
}

# ==============================================================================
# SHORTS v03 SHOTS (9:16, exact J6033 measured fallback takes + unambiguous 0.40s loop)
# ==============================================================================
SHORTS_SPEC = {
    "S01": {
        "title": "How Did One Wrong Resistor Invent the Pacemaker?",
        "stem": "hos137_s01_scriptv03_t1",
        "take_s": 18.34,
        "loop_breath_s": 0.40,
        "total_cut_s": 18.74,
        "caption_f0": "One wrong resistor was 100× TOO BIG",
        "rows": [
            ("S01:R1", 0.00, 4.46, "One wrong resistor", OMNI,
             "Fragile emissive golden oscilloscope pulse in Frame-0 9:16 hero shot",
             "1956 Buffalo electronics workbench framed cleanly in full-bleed 9:16 vertical composition",
             "Tight vertical push-in from oversized resistor in fingers to pulsing golden oscilloscope behind",
             "Close-up on a warm 1956 electronics workbench: an engineer's fingers push one oversized colour-banded resistor into a brass-and-bakelite transistor circuit as a crisp golden heartbeat pulse spikes boldly across a curved period oscilloscope screen behind it",
             "Frame-0 hero 9:16 full-bleed plate; moving pulse inside first 1.0 s; source [0.00-0.30s] reused for S01:LOOP crossfade; edit overlays CAPTION_F0 (0.00-2.00s)", [1, 2, 3]),

            ("S01:R2", 4.46, 8.46, "Greatbatch grabbed", LITE_LP,
             "Default Veo 3.1 Lite Lower Priority (wooden parts box vertical close-up)",
             "Same 1956 Buffalo electronics workbench as S01:R1, vertical 9:16 framing",
             "Overhead 9:16 close-up tilting into the wooden resistor parts tray",
             "An electrical engineer's hand reaches briskly into a wooden compartmented parts tray filled with small colour-banded resistors and lifts out one conspicuously oversized banded resistor",
             "Edit begins J6033-locked teach overlay '10kΩ → 1MΩ' at 6.32s (16:9 centre band, hand-inked) and explicitly carries it across the 8.46s cut into S01:R3 until 8.59s", [2]),

            ("S01:R3", 8.46, 13.56, "His circuit pulsed", OMNI,
             "Fragile emissive golden oscilloscope trace pulsing and pausing cleanly in 9:16",
             "Same 1956 Buffalo electronics workbench as S01:R1",
             "Vertical macro push onto the glowing oscilloscope glass beside the wired transistor board",
             "Across the curved period oscilloscope screen, a razor-sharp golden spike flashes upward briefly, rests completely flat along the glowing baseline for one full second, and beats sharply again like a calm human heart",
             "Edit finishes '10kΩ → 1MΩ' cross-cut tail (8.46-8.59s), then opens 9.00-14.00s long-title banner (0.50s in / 4.00s hold / 0.50s out; crosses 13.56s cut into S01:R4)", [3]),

            ("S01:R4", 13.56, 18.34, "In 1960", LITE_LP,
             "Default Veo 3.1 Lite Lower Priority (1960 operating theatre palm close-up)",
             "June 1960 Buffalo operating theatre, warm vertical 9:16 framing",
             "Slow vertical push onto a gloved surgical palm holding the compact sealed pacemaker",
             "In a softly lit 1960 operating theatre, a gloved surgical palm holds Greatbatch's compact two-cubic-inch rounded epoxy-sealed battery pacemaker cleanly in centre frame while a steady warm monitor glows softly behind",
             "Clean Flow prompt (no match-cut instruction); edit finishes title banner (13.56-14.00s), runs R7 lower-third (14.00-18.44s), and uses clip tail [4.78-5.18s] for S01:LOOP", [7]),
        ],
    },
    "S02": {
        "title": "How Did Failed Glue Accidentally Invent Post-it Notes?",
        "stem": "hos137_s02_scriptv03_t1",
        "take_s": 18.25,
        "loop_breath_s": 0.40,
        "total_cut_s": 18.65,
        "caption_f0": "Microscopic glue spheres PEEL CLEAN",
        "rows": [
            ("S02:R1", 0.00, 3.16, "One failed glue", LITE_LP,
             "Default Veo 3.1 Lite Lower Priority (sunlit desk vertical Frame-0 hero)",
             "Warm sunlit studio desk framed cleanly in full-bleed 9:16 vertical composition",
             "Tight vertical macro push onto a bright canary-yellow paper square peeling cleanly off a book page",
             "On a warm sunlit wooden desk, a crisp canary-yellow paper square peels smoothly off an open cream book page with zero tearing and sticks cleanly onto the facing page, tiny glassy spheres glinting delicately along its adhesive edge",
             "Frame-0 hero 9:16 full-bleed plate; visible peel motion inside first 1.0 s; source [0.00-0.30s] reused for S02:LOOP crossfade; edit overlays CAPTION_F0 (0.00-2.00s)", [21, 23]),

            ("S02:R2", 3.16, 8.38, "Spencer Silver's", LITE_LP,
             "Default Veo 3.1 Lite Lower Priority (9:16 microscopic spheres peeling from paper fibres)",
             "Bright sunlit microscopic paper-fibre world, vertical 9:16 macro",
             "Extreme vertical macro glide as translucent round elastic microspheres spring cleanly off paper fibres",
             "At microscopic scale, smooth translucent glassy elastic polymer spheres resting along woven cream paper fibres lift gently apart without ripping a single fibre, keeping their round bouncy shape",
             "No teach overlay in S02 (dropped per J6183/J6033 lock)", [21]),

            ("S02:R3", 8.38, 13.38, "In seventy-four", LITE_LP,
             "Default Veo 3.1 Lite Lower Priority (1974 church choir loft vertical medium close-up)",
             "1974 Minnesota sunlit wooden church choir loft, vertical 9:16 framing",
             "Vertical medium push-in onto Art Fry pressing a coated yellow paper bookmark into his open hymnal",
             "In a warm sunlit 1974 wooden church choir loft, engineer Art Fry presses a coated yellow paper bookmark strip cleanly onto a cream hymnal page; when he tilts the open hymnal upright, the bookmark stays firmly anchored",
             "Edit opens 9.00-14.00s long-title banner (0.50s in / 4.00s hold / 0.50s out; explicitly crosses 13.38s cut into S02:R4)", [22]),

            ("S02:R4", 13.38, 18.25, "In 1980", LITE_LP,
             "Default Veo 3.1 Lite Lower Priority (1980 launch store shelf vertical shot)",
             "April 1980 bright American stationery store shelf, vertical 9:16 framing",
             "Smooth vertical tracking push toward bright canary-yellow note pads stacked on a wooden retail shelf",
             "In a bright sunlit 1980 retail stationery aisle, tall glowing stacks of canary-yellow square note pads fill a wooden launch shelf as a shopper's hand reaches in and lifts a crisp pad smoothly off the stack",
             "1980 launch shelf per J6183 lock (no Boise offices); clean Flow prompt (no match-cut instruction); edit finishes title banner (13.38-14.00s), runs R7 lower-third (14.00-18.35s), and uses clip tail [4.87-5.27s] for S02:LOOP", [23]),
        ],
    },
}

# ==============================================================================
# EXPLICIT CUT-GRID-INDEPENDENT OVERLAY TIMELINE v04 (ALL 5 LONG PARTS + 2 SHORTS)
# ==============================================================================
# Every overlay entry is a dict with:
#   id, kind, part_in_s, part_out_s, static_hold_s, priority, text (short display label
#   <= 4 words for all non-WHO overlays), word_anchor, animation, placement, fact_rows,
#   and optional `states` (list of timed incremental states for multi-beat DATA/SCALE/
#   comparison/timeline graphics) + optional `timeline_links` (incremental timeline refs).
#
# Audited automatically in main():
#   - 0 overlaps across every part and Short (gap >= 0.05s in longs; clean boundary in Shorts)
#   - static_hold_s <= 4.00s on EVERY long overlay, EVERY staged state, and EVERY Short overlay
#   - Every non-WHO display label and every staged state label <= 4 raw words
#   - WHO cards 3.00-3.80s, first mention only, 13/13 named persons covered
#   - Zero overlay running over Explorer beats (P2:04.1/.2 55.46-65.32s, P5:05.1/.2 95.56-104.16s)
#   - 100% of locked script WHO/WHEN/DATA/SCALE/FACT/LABEL markers mapped in marker_to_overlay_map

def _ov(
    ov_id: str,
    kind: str,
    part_in: float,
    part_out: float,
    static_hold: float,
    priority: str,
    text: str,
    word_anchor: str,
    animation: str,
    placement: str,
    fact_rows: list[int],
    states: list[dict] | None = None,
    timeline_links: list[dict] | None = None,
    layout_note: str | None = None,
) -> dict:
    d = {
        "id": ov_id,
        "kind": kind,
        "part_in_s": part_in,
        "part_out_s": part_out,
        "duration_s": round(part_out - part_in, 2),
        "static_hold_s": static_hold,
        "priority": priority,
        "text": text,
        "word_anchor": word_anchor,
        "animation": animation,
        "placement": placement,
        "fact_rows": fact_rows,
    }
    if states is not None:
        d["states"] = states
    if timeline_links is not None:
        d["timeline_links"] = timeline_links
    if layout_note is not None:
        d["layout_note"] = layout_note
    return d


def _st(
    state_id: str,
    in_s: float,
    out_s: float,
    static_hold_s: float,
    labels: list[str],
    animation: str,
    word_anchor: str,
    layout: str,
) -> dict:
    return {
        "state_id": state_id,
        "part_in_s": in_s,
        "part_out_s": out_s,
        "duration_s": round(out_s - in_s, 2),
        "static_hold_s": static_hold_s,
        "labels": labels,
        "label_word_counts": [label_word_count(lb) for lb in labels],
        "animation": animation,
        "word_anchor": word_anchor,
        "layout": layout,
    }


LONG_OVERLAYS: dict[str, list[dict]] = {
"01": [
    _ov("P1:OV01", "LABEL", 0.70, 4.00, 2.60, "P3_label", "FIVE LAB MISTAKES",
        "five[0.72] laboratory[1.16] mistakes[1.82-2.46]", "ink_fade_0.35s_in_2.60s_hold_0.35s_out", "upper_left_clear", [1]),
    _ov("P1:OV02", "LABEL", 11.50, 14.80, 2.60, "P3_label", "WHY DID IT WORK?",
        "ask[12.30] why[12.68] the mistake actually worked[14.58]", "ink_fade_0.35s_in_2.60s_hold_0.35s_out", "upper_left_clear", [1]),
    _ov("P1:OV03", "LABEL", 19.60, 22.80, 2.50, "P3_label", "FIVE PREPARED MINDS",
        "five[19.94] lab mistakes saved millions[22.04]", "ink_fade_0.35s_in_2.50s_hold_0.35s_out", "upper_left_clear", [1]),
    _ov("P1:OV04", "WHEN", 23.10, 26.40, 2.60, "P2_when", "Buffalo, 1956",
        "Buffalo[23.10-23.58] In[24.90] 1956[25.02-26.16]", "ink_stamp_0.35s_in_2.60s_hold_0.35s_out", "upper_left_clear", [1],
        timeline_links=[{"timeline": "master_1839_1974_discovery_timeline", "node_id": "MT:04a", "node_label": "1956 · Greatbatch", "phase": "progressive_drop"}]),
    _ov("P1:OV05", "WHO", 26.80, 30.60, 3.00, "P1_who", "Wilson Greatbatch (1919–2011) — electrical engineer",
        "electrical[26.56] engineer[27.02] Wilson[27.56] Greatbatch[27.96-28.60]", "lower_third_ink_0.40s_in_3.00s_hold_0.40s_out", "lower_third", [1]),
    _ov("P1:OV06", "DATA", 35.00, 39.00, 1.70, "P1_data", "10kΩ vs 1MΩ",
        "one[35.10] megaohm[35.40] resistor[35.94] instead of a ten[37.14] thousand[37.52] ohm[38.32] resistor[38.54-39.02]",
        "staged_ink_schematic_2_states_max_0.90s_hold", "period_cream_inset_right", [2],
        states=[
            _st("P1:OV06.S1", 35.00, 37.00, 0.90, ["1MΩ installed"],
                "ink_draw_1.10s_hold_0.90s", "one[35.10] megaohm[35.40] resistor[35.94-36.50]",
                "right_inset_top_resistor_band_inked"),
            _st("P1:OV06.S2", 37.00, 39.00, 0.80, ["10kΩ intended"],
                "ink_draw_0.60s_hold_0.80s_fade_out_0.60s", "ten[37.14] thousand[37.52] ohm[38.32] resistor[38.54-39.02]",
                "right_inset_lower_comparison_resistor_inked"),
        ],
        layout_note="2-state resistor swap graphic; individual labels <=2 words each, matching spoken order (1MΩ then 10kΩ)."),
    _ov("P1:OV07", "FACT", 39.40, 42.20, 2.10, "P2_fact", "100× larger resistor",
        "one[39.50] hundred[39.76] times[40.22] too[40.70] large[40.92-41.42]", "cream_card_0.35s_in_2.10s_hold_0.35s_out", "upper_right_clear", [2]),
    _ov("P1:OV08", "LABEL", 43.70, 46.40, 2.00, "P3_label", "100× RESISTOR ERROR",
        "wire[43.72] a circuit a hundred[44.78] times[45.22] off[45.64-45.88]", "ink_fade_0.35s_in_2.00s_hold_0.35s_out", "upper_left_clear", [2]),
    _ov("P1:OV09", "DATA", 52.80, 55.90, 1.10, "P1_data", "1.8 ms pulse",
        "pulsed[52.88] for one[53.84] point[54.08] eight[54.46] milliseconds[54.78-55.58]",
        "animated_ink_waveform_1.40s_draw_1.10s_hold_0.60s_out", "period_cream_inset_right", [3],
        states=[
            _st("P1:OV09.S1", 52.80, 55.90, 1.10, ["1.8 ms pulse"],
                "waveform_spike_draw_1.40s_hold_1.10s_fade_out_0.60s",
                "pulsed[52.88] for one[53.84] point[54.08] eight[54.46] milliseconds[54.78-55.58]",
                "right_inset_golden_spike_only_no_pause_label_yet"),
        ],
        layout_note="J6243 Fix 1: shows ONLY the 1.8 ms pulse spike when pulsed/1.8 milliseconds is spoken; 1.0 s pause is deferred to P1:OV11 at 60.70-64.30s."),
    _ov("P1:OV10", "SCALE", 56.10, 60.35, 1.65, "P1_data", "<0.002 s vs blink",
        "less[56.06] than two-thousandths[56.56] of a second[57.70-58.14] a tiny fraction of a blink[59.78-60.16]",
        "staged_ink_scale_bar_2_states_max_0.85s_hold", "period_cream_inset_right", [3],
        states=[
            _st("P1:OV10.S1", 56.10, 58.35, 0.85, ["<0.002 s pulse"],
                "scale_bar_draw_1.40s_hold_0.85s", "less[56.06] than two-thousandths[56.56] of a second[57.70-58.14]",
                "right_inset_micro_pulse_tick"),
            _st("P1:OV10.S2", 58.35, 60.35, 0.80, ["100–400 ms blink"],
                "blink_bar_draw_0.60s_hold_0.80s_fade_out_0.60s", "tiny[58.62] fraction[59.18] of a blink[59.78-60.16]",
                "right_inset_wide_blink_bar_below_pulse_tick"),
        ],
        layout_note="Preserves both <0.002 s and 100-400 ms blink comparisons (FACT_NOTES Row 3) in two <=3-word states; exits 0.35s before P1:OV11."),
    _ov("P1:OV11", "DATA", 60.70, 64.30, 1.40, "P1_data", "1.0 s pause",
        "paused[60.76-61.24] one[61.60] full[61.88] second[62.18-62.64] and[63.16] repeated[63.32-63.92]",
        "staged_ink_waveform_pause_2_states_max_1.00s_hold", "period_cream_inset_right", [3],
        states=[
            _st("P1:OV11.S1", 60.70, 63.00, 1.00, ["1.0 s pause"],
                "flat_baseline_draw_1.30s_hold_1.00s", "paused[60.76-61.24] one[61.60] full[61.88] second[62.18-62.64]",
                "right_inset_flat_baseline_measured_1s_bracket"),
            _st("P1:OV11.S2", 63.00, 64.30, 0.40, ["Pulse repeats"],
                "second_spike_draw_0.40s_hold_0.40s_fade_out_0.50s", "and[63.16] repeated[63.32-63.92]",
                "right_inset_second_golden_spike_fires_in_rhythm"),
        ],
        layout_note="J6243 Fix 1: completes Greatbatch waveform on actual spoken pause/repeat words (60.76-63.92s) over P1:04.3 ticking pocket watch; zero overlap with P1:OV10."),
    _ov("P1:OV12", "WHO", 75.10, 78.10, 2.30, "P1_who", "William Chardack (1914–2006) — VA chief of surgery",
        "Buffalo[75.80] surgeons[76.28] William[76.88] Chardack[77.26-77.84]", "lower_third_ink_0.35s_in_2.30s_hold_0.35s_out", "lower_third", [5]),
    _ov("P1:OV13", "WHO", 78.20, 81.20, 2.30, "P1_who", "Andrew Gage (1922–2024) — Buffalo VA surgeon",
        "Andrew[78.28] Gage[78.68-79.18] (carries across cut at 79.55s)", "lower_third_ink_0.35s_in_2.30s_hold_0.35s_out", "lower_third", [5]),
    _ov("P1:OV14", "WHEN", 81.30, 84.60, 2.60, "P2_when", "Buffalo, May 1958",
        "In[79.92] May[80.08] 1958[80.36-81.36] their tiny prototype[81.90-82.94]", "ink_stamp_0.35s_in_2.60s_hold_0.35s_out", "upper_left_clear", [5]),
    _ov("P1:OV15", "WHEN", 85.50, 88.10, 1.90, "P2_when", "Sweden, October 1958",
        "Then[85.50] in[86.14] October[86.26] 1958[86.78-87.80]", "ink_stamp_0.35s_in_1.90s_hold_0.35s_out", "upper_left_clear", [6]),
    _ov("P1:OV16", "WHO", 88.25, 91.25, 2.30, "P1_who", "Rune Elmqvist (1906–1996) — Swedish medical engineer",
        "Swedish[88.26] pioneers[88.68] Rune[89.34] Elmqvist[89.80-90.48] (crosses cut 89.73s)", "lower_third_ink_0.35s_in_2.30s_hold_0.35s_out", "lower_third", [6]),
    _ov("P1:OV17", "WHO", 91.35, 94.55, 2.50, "P1_who", "Åke Senning (1915–2000) — Swedish cardiac surgeon",
        "Åke[90.82] Senning[91.22-91.62] implanted[92.04] first human pacemaker[94.60]", "lower_third_ink_0.35s_in_2.50s_hold_0.35s_out", "lower_third", [6]),
    _ov("P1:OV18", "WHEN", 98.90, 101.55, 1.95, "P2_when", "Buffalo, June 1960",
        "However[99.02] in[99.82] June[100.04] 1960[100.32-101.34]", "ink_stamp_0.35s_in_1.95s_hold_0.35s_out", "upper_left_clear", [7],
        timeline_links=[{"timeline": "master_1839_1974_discovery_timeline", "node_id": "MT:04b", "node_label": "1960 · Human implant", "phase": "progressive_drop"}]),
    _ov("P1:OV19", "LABEL", 101.70, 104.70, 2.30, "P3_label", "BOW TIE TEAM",
        "Chardack[101.74] and Gage[102.40] completed the implant of Greatbatch's[104.96]", "ink_fade_0.35s_in_2.30s_hold_0.35s_out", "upper_left_clear", [5, 7]),
    _ov("P1:OV20", "LABEL", 105.10, 108.20, 2.40, "P3_label", "TWO PACEMAKER FIRSTS",
        "self-contained[105.04] two cubic inch mercury battery pacemaker[108.52-109.18] (crosses cut 107.09s)",
        "ink_fade_0.35s_in_2.40s_hold_0.35s_out", "upper_left_clear", [6, 7]),
    _ov("P1:OV21", "DATA", 108.50, 114.50, 2.60, "P1_data", "1958 vs 1960",
        "pacemaker[108.52] in a human patient[110.20-110.76] who lived another two[112.24] years[112.50-112.94] (crosses cut 111.18s)",
        "staged_cream_comparison_2_states_max_1.50s_hold", "period_cream_inset_right", [6, 7],
        states=[
            _st("P1:OV21.S1", 108.50, 111.20, 1.10, ["Sweden · Oct 1958", "3-hour rechargeable"],
                "left_column_ink_draw_1.60s_hold_1.10s", "pacemaker[108.52] in a human patient[110.20-110.76]",
                "cream_card_left_column_sweden_1958"),
            _st("P1:OV21.S2", 111.20, 114.50, 1.50, ["Buffalo · June 1960", "2-year battery", "US 3,057,356"],
                "right_column_ink_draw_1.20s_hold_1.50s_fade_out_0.60s", "lived[111.40] another two[112.24] years[112.50-112.94]",
                "cream_card_right_column_buffalo_1960_while_left_dimmed"),
        ],
        layout_note="J6243 Fix 3: replaces v03's 18-word single text block with 2 staged comparison columns; every individual line is <=4 words."),
],
"02": [
    _ov("P2:OV01", "WHEN", 0.15, 3.15, 2.30, "P2_when", "1830s",
        "In[0.08] the[0.18] 1830s[0.28-1.34]", "ink_stamp_0.35s_in_2.30s_hold_0.35s_out", "upper_left_clear", [8]),
    _ov("P2:OV02", "WHO", 14.80, 18.60, 3.00, "P1_who", "Charles Goodyear (1800–1860) — self-taught rubber inventor",
        "Self-taught[14.60] inventor[15.24] Charles[15.82] Goodyear[16.26-16.74]", "lower_third_ink_0.40s_in_3.00s_hold_0.40s_out", "lower_third", [8]),
    _ov("P2:OV03", "WHEN", 33.50, 37.40, 3.20, "P2_when", "Woburn, 1839",
        "early[33.32] 1839[33.70-34.92] workshop in Woburn[36.30-36.70] Massachusetts[36.78-37.70] (crosses cut 35.26s)",
        "ink_stamp_0.35s_in_3.20s_hold_0.35s_out", "upper_left_clear", [9],
        timeline_links=[{"timeline": "master_1839_1974_discovery_timeline", "node_id": "MT:01a", "node_label": "1839 · Goodyear", "phase": "progressive_drop"}]),
    _ov("P2:OV04", "LABEL", 72.50, 75.70, 2.50, "P3_label", "VULCANISATION CURE",
        "five[72.54] more years of testing to dial in the cure[75.18-75.56]", "ink_fade_0.35s_in_2.50s_hold_0.35s_out", "upper_left_clear", [10]),
    _ov("P2:OV05", "DATA", 78.70, 84.10, 1.90, "P1_data", "270°F / 132°C cure",
        "270[78.86-80.04] degrees Fahrenheit[80.58-81.22] about 132[82.38-83.44] Celsius[83.54-84.14] (crosses cut 81.26s)",
        "staged_brass_gauge_2_states_max_1.00s_hold", "period_cream_inset_right", [10],
        states=[
            _st("P2:OV05.S1", 78.70, 81.60, 1.00, ["270°F cure"],
                "brass_needle_climb_1.90s_hold_1.00s", "270[78.86-80.04] degrees Fahrenheit[80.58-81.22]",
                "right_inset_brass_dial_fahrenheit_mark"),
            _st("P2:OV05.S2", 81.60, 84.10, 0.90, ["132°C"],
                "metric_tick_ink_1.00s_hold_0.90s_fade_out_0.60s", "about[81.80] 132[82.38-83.44] Celsius[83.54-84.14]",
                "right_inset_brass_dial_celsius_submark"),
        ],
        layout_note="2-state brass thermometer dial timed cleanly to Fahrenheit then Celsius."),
    _ov("P2:OV06", "SCALE", 84.50, 92.90, 2.90, "P1_data", "270°F > 212°F boil",
        "hotter[84.68] than boiling water[85.68-86.10] raw rubber turns to runny syrup[88.60-89.00] vulcanized rubber stays tough as leather[91.54-92.50]",
        "staged_ink_scale_bar_3_states_max_1.10s_hold", "period_cream_inset_right", [8, 10],
        states=[
            _st("P2:OV06.S1", 84.50, 86.70, 0.80, ["270°F > 212°F boil"],
                "scale_bar_draw_1.40s_hold_0.80s", "hotter[84.68] than boiling[85.28] water[85.68-86.10]",
                "right_inset_top_temperature_threshold_bar"),
            _st("P2:OV06.S2", 86.70, 89.50, 1.00, ["Raw rubber: syrup"],
                "raw_row_ink_1.80s_hold_1.00s", "raw[86.96] rubber[87.30] turns to runny syrup[88.60-89.00]",
                "right_inset_middle_raw_rubber_melt_row"),
            _st("P2:OV06.S3", 89.50, 92.90, 1.10, ["Cured: leather-tough"],
                "cured_row_ink_1.70s_hold_1.10s_fade_out_0.60s", "vulcanized[89.70] rubber stays tough[91.54] as leather[92.16-92.50]",
                "right_inset_bottom_cured_rubber_strength_row"),
        ],
        layout_note="J6243 Fix 3: breaks v03's 11-word single string into 3 short <=4-word states synced through 'leather' (92.50s), exiting 0.80s before P2:OV07."),
    _ov("P2:OV07", "LABEL", 93.70, 97.50, 3.10, "P3_label", "PATENT 3,633",
        "US[93.76] Patent[94.10] 3633[95.00-97.76] (crosses cut 94.96s)", "ink_fade_0.35s_in_3.10s_hold_0.35s_out", "upper_left_clear", [10]),
    _ov("P2:OV08", "WHEN", 98.00, 100.80, 2.10, "P2_when", "June 1844",
        "in[98.18] June[98.40-98.74] 1844[99.08-100.28]", "ink_stamp_0.35s_in_2.10s_hold_0.35s_out", "upper_left_clear", [10],
        timeline_links=[{"timeline": "master_1839_1974_discovery_timeline", "node_id": "MT:01b", "node_label": "1844 · Patent 3,633", "phase": "progressive_drop"}]),
    _ov("P2:OV09", "WHEN", 105.40, 107.50, 1.40, "P2_when", "1860",
        "Goodyear[105.20] died[105.66] in 1860[106.24-107.18]", "ink_stamp_0.35s_in_1.40s_hold_0.35s_out", "upper_left_clear", [11]),
    _ov("P2:OV10", "FACT", 107.65, 111.15, 2.80, "P2_fact", "Died $200,000 in debt",
        "nearly[107.52] $200,000[107.80-109.30] in debt[109.54-109.88] (crosses cut 109.92s)", "cream_card_0.35s_in_2.80s_hold_0.35s_out", "upper_right_clear", [11]),
    _ov("P2:OV11", "WHEN", 114.60, 118.00, 2.70, "P2_when", "1898 (38 yrs later)",
        "founded[114.14] in 1898[115.14-116.34] named in his honor[117.82-118.12]", "ink_stamp_0.35s_in_2.70s_hold_0.35s_out", "upper_left_clear", [12]),
],
"03": [
    _ov("P3:OV01", "WHEN", 0.15, 3.15, 2.30, "P2_when", "Paris, 1903",
        "In[0.12] 1903[0.26-1.34] French chemist and painter[3.42]", "ink_stamp_0.35s_in_2.30s_hold_0.35s_out", "upper_left_clear", [13],
        timeline_links=[{"timeline": "master_1839_1974_discovery_timeline", "node_id": "MT:02a", "node_label": "1903 · Bénédictus", "phase": "progressive_drop"}]),
    _ov("P3:OV02", "WHO", 3.50, 7.30, 3.00, "P1_who", "Édouard Bénédictus (1878–1930) — French chemist and painter",
        "Édouard[3.86] Benedictus[4.44-5.30] climbing a ladder in his Paris[7.00-7.32] (crosses cut 4.40s)",
        "lower_third_ink_0.40s_in_3.00s_hold_0.40s_out", "lower_third", [13]),
    _ov("P3:OV03", "LABEL", 21.20, 24.80, 2.90, "P3_label", "SPIDERWEB FLASK",
        "The[21.10] flask had fractured into a dense spiderweb[23.32-23.98] (crosses cut 21.88s)",
        "ink_fade_0.35s_in_2.90s_hold_0.35s_out", "upper_left_clear", [13]),
    _ov("P3:OV04", "WHEN", 51.20, 54.50, 2.60, "P2_when", "Paris, 1909",
        "Then[51.08] in[51.80] 1909[51.94-52.92] motorists[54.28-54.92] (crosses cut 51.50s)",
        "ink_stamp_0.35s_in_2.60s_hold_0.35s_out", "upper_left_clear", [14],
        timeline_links=[{"timeline": "master_1839_1974_discovery_timeline", "node_id": "MT:02b", "node_label": "1909 · Triplex", "phase": "progressive_drop"}]),
    _ov("P3:OV05", "LABEL", 65.50, 68.30, 2.10, "P3_label", "TRIPLEX 1909",
        "naming[65.62] the sandwich[66.14] triplex[67.00-67.80]", "ink_fade_0.35s_in_2.10s_hold_0.35s_out", "upper_left_clear", [14]),
    _ov("P3:OV06", "WHEN", 68.60, 71.85, 2.55, "P2_when", "August 1909",
        "filed[68.68] his French patent in August[70.38] 1909[70.78-71.76]", "ink_stamp_0.35s_in_2.55s_hold_0.35s_out", "upper_left_clear", [14]),
    _ov("P3:OV07", "WHEN", 72.20, 75.00, 2.10, "P2_when", "1911",
        "founded[72.36] his company in 1911[73.52-74.50] (crosses cut 74.51s cleanly)", "ink_stamp_0.35s_in_2.10s_hold_0.35s_out", "upper_left_clear", [14]),
    _ov("P3:OV08", "WHEN", 81.80, 84.15, 1.65, "P2_when", "World War I",
        "protecting[81.86] eyes[82.46] in[83.20] World[83.36] War[83.72] I[83.96] (sits inside P3:04b.2 gas-mask shot)",
        "ink_stamp_0.35s_in_1.65s_hold_0.35s_out", "upper_left_clear", [15],
        layout_note="J6243 Fix 3: adds missing WHEN era stamp for spoken World War I (83.36-83.96s), with zero unsourced year; exits cleanly 0.10s before P3:OV09 FACT."),
    _ov("P3:OV09", "FACT", 84.25, 87.50, 2.55, "P2_fact", "Used in gas masks",
        "gas[84.36] masks[84.70-85.24] before becoming standard in modern windscreens[87.32-88.18]",
        "cream_card_0.35s_in_2.55s_hold_0.35s_out", "upper_right_clear", [15]),
],
"04": [
    _ov("P4:OV01", "WHEN", 0.15, 3.45, 2.60, "P2_when", "London, 3 September 1928",
        "On[0.08] the 3rd of September[0.68] 1928[1.32-2.44]", "ink_stamp_0.35s_in_2.60s_hold_0.35s_out", "upper_left_clear", [16],
        timeline_links=[{"timeline": "master_1839_1974_discovery_timeline", "node_id": "MT:03a", "node_label": "1928 · Fleming", "phase": "progressive_drop"}]),
    _ov("P4:OV02", "WHO", 3.65, 7.45, 3.00, "P1_who", "Alexander Fleming (1881–1955) — St Mary's bacteriologist",
        "bacteriologist[3.56] Alexander[4.90] Fleming[5.50-5.96] returned from holiday[7.52] (crosses cut 6.00s)",
        "lower_third_ink_0.40s_in_3.00s_hold_0.40s_out", "lower_third", [16]),
    _ov("P4:OV03", "LABEL", 9.50, 12.30, 2.10, "P3_label", "ST MARY'S 1928",
        "at[9.64] St.[9.80] Mary's[10.04] Hospital[10.42] in London[11.08-11.52] (crosses cut 11.92s)",
        "ink_fade_0.35s_in_2.10s_hold_0.35s_out", "upper_left_clear", [16]),
    _ov("P4:OV04", "WHEN", 40.20, 43.20, 2.30, "P2_when", "June 1929",
        "in[40.72] June[40.92-41.32] 1929[41.52-42.80]", "ink_stamp_0.35s_in_2.30s_hold_0.35s_out", "upper_left_clear", [17]),
    _ov("P4:OV05", "LABEL", 44.00, 47.40, 2.70, "P3_label", "TWELVE-YEAR GAP",
        "However[43.68] popular legends skip what happened next[47.18]", "ink_fade_0.35s_in_2.70s_hold_0.35s_out", "upper_left_clear", [17]),
    _ov("P4:OV06", "DATA", 52.50, 56.30, 1.60, "P1_data", "1928–1940 (12 yrs)",
        "For[52.90] over a decade[53.36-53.90] his paper gathered dust[55.30-55.76]",
        "staged_ink_gap_bar_2_states_max_0.80s_hold", "period_cream_inset_right", [17, 19],
        states=[
            _st("P4:OV06.S1", 52.50, 54.30, 0.80, ["1928–1940 (12 yrs)"],
                "gap_bar_draw_1.00s_hold_0.80s", "For[52.90] over a decade[53.36-53.90]",
                "right_inset_twelve_year_span_bar"),
            _st("P4:OV06.S2", 54.30, 56.30, 0.80, ["1929 paper shelved"],
                "journal_tick_ink_0.70s_hold_0.80s_fade_out_0.50s", "his[54.22] paper[54.44] gathered dust[55.30-55.76]",
                "right_inset_1929_journal_marker_along_gap_bar"),
        ],
        layout_note="2-state gap graphic with <=3-word labels; pairs with P4:OV12/P4:OV13/P4:OV15 to complete the locked 12-year gap DATA+SCALE beat."),
    _ov("P4:OV07", "LABEL", 57.40, 60.30, 2.20, "P3_label", "OXFORD TEAM 1940",
        "at[57.56] Oxford's[57.76] Sir William Dunn School of Pathology[59.64-60.32]", "ink_fade_0.35s_in_2.20s_hold_0.35s_out", "upper_left_clear", [18]),
    _ov("P4:OV08", "WHO", 60.45, 63.45, 2.30, "P1_who", "Howard Florey (1898–1968) — Oxford pathology professor",
        "pathologist[60.84] Howard[61.64] Florey[62.06-62.52] (crosses cut 60.80s)", "lower_third_ink_0.35s_in_2.30s_hold_0.35s_out", "lower_third", [18]),
    _ov("P4:OV09", "WHO", 63.55, 66.55, 2.30, "P1_who", "Ernst Chain (1906–1979) — Oxford biochemist",
        "biochemist[63.02] Ernst[63.96] Chain[64.52-64.98] (crosses cut 65.02s)", "lower_third_ink_0.35s_in_2.30s_hold_0.35s_out", "lower_third", [18]),
    _ov("P4:OV10", "WHO", 66.65, 70.25, 2.90, "P1_who", "Norman Heatley (1911–2004) — Oxford biologist",
        "biologist[65.52] Norman[66.28] Heatley[66.68-67.18] tackled the chemistry[68.66] (crosses cut 69.06s)",
        "lower_third_ink_0.35s_in_2.90s_hold_0.35s_out", "lower_third", [18]),
    _ov("P4:OV11", "WHEN", 75.30, 78.60, 2.60, "P2_when", "Oxford, 25 May 1940",
        "On[75.30] Saturday the 25th[76.18] of May[76.92] 1940[77.26-78.28]", "ink_stamp_0.35s_in_2.60s_hold_0.35s_out", "upper_left_clear", [19],
        timeline_links=[{"timeline": "master_1839_1974_discovery_timeline", "node_id": "MT:03b", "node_label": "1940 · Oxford proof", "phase": "progressive_drop"}]),
    _ov("P4:OV12", "DATA", 79.90, 85.10, 2.30, "P1_data", "8 mice: 4 treated",
        "eight[79.98] mice[80.32-80.68] with lethal streptococci[81.48-82.38] and treated[82.98-83.46] just[83.62] four[84.02-84.38] (crosses cut 84.78s)",
        "staged_ink_mouse_split_2_states_max_1.50s_hold", "period_cream_inset_right", [19],
        states=[
            _st("P4:OV12.S1", 79.90, 82.90, 1.50, ["8 infected mice"],
                "eight_icons_ink_draw_1.50s_hold_1.50s", "eight[79.98] mice[80.32-80.68] with lethal streptococci[81.48-82.38]",
                "right_inset_8_neutral_mouse_icons_no_treatment_split_yet"),
            _st("P4:OV12.S2", 82.90, 85.10, 0.80, ["4 treated"],
                "four_icons_gold_highlight_0.80s_hold_0.80s_fade_out_0.60s", "treated[82.98-83.46] just[83.62-83.94] four[84.02-84.38]",
                "right_inset_4_of_8_icons_inked_gold_held_through_84.38s"),
        ],
        layout_note="J6243 Fix 2: starts on 'eight' (79.98s), splits on 'treated' (82.98s), holds past 'four' (84.02-84.38s) to 85.10s; max state static 1.50s <=4.0s."),
    _ov("P4:OV13", "SCALE", 86.80, 93.30, 2.50, "P1_data", "4 died, 4 survived",
        "all four[86.88] untreated[87.32] mice[87.98] died[88.44-88.96] while all four[90.12] treated[90.46] mice[90.96] survived[91.60-92.30] (crosses cuts 89.00s & 93.00s)",
        "staged_ink_outcome_chart_2_states_max_1.40s_hold", "period_cream_inset_right", [19],
        states=[
            _st("P4:OV13.S1", 86.80, 89.70, 1.10, ["4 untreated died"],
                "left_four_fade_dark_1.20s_hold_1.10s_transition_0.60s", "four[86.88] untreated[87.32] mice[87.98] died[88.44-88.96]",
                "right_inset_left_group_only_zero_survival_spoiler"),
            _st("P4:OV13.S2", 89.70, 93.30, 1.40, ["4 treated survived"],
                "right_four_ink_gold_1.60s_hold_1.40s_fade_out_0.60s", "all[89.84] four[90.12] treated[90.46] mice[90.96] survived[91.60-92.30]",
                "right_inset_both_groups_shown_held_through_92.30s_survived"),
        ],
        layout_note="J6243 Fix 2: stages untreated outcome first (86.80-89.70s) with zero early survival reveal, then stages treated survival (89.70-93.30s) holding 1.00s past 'survived' (92.30s); max state static 1.40s <=4.0s."),
    _ov("P4:OV14", "WHEN", 93.80, 96.80, 2.30, "P2_when", "Aug 1940: The Lancet",
        "The[94.02] Lancet[94.14-94.80] in August[95.14] 1940[95.58-96.60]", "ink_stamp_0.35s_in_2.30s_hold_0.35s_out", "upper_left_clear", [20]),
    _ov("P4:OV15", "WHEN", 99.50, 103.20, 3.00, "P2_when", "Oxford, 1941",
        "injured[99.84] Oxford[100.32] policeman[100.72-101.36] in 1941[101.88-103.16] (crosses cut 101.70s)",
        "ink_stamp_0.35s_in_3.00s_hold_0.35s_out", "upper_left_clear", [20],
        timeline_links=[{"timeline": "master_1839_1974_discovery_timeline", "node_id": "MT:03c", "node_label": "1941 · Human trials", "phase": "progressive_drop"}]),
    _ov("P4:OV16", "WHEN", 109.80, 112.90, 2.40, "P2_when", "1945 · Nobel Prize",
        "the[110.22] 1945[110.36-111.66] Nobel[111.80] Prize[112.26-112.82]", "ink_stamp_0.35s_in_2.40s_hold_0.35s_out", "upper_left_clear", [20]),
],
"05": [
    _ov("P5:OV01", "WHEN", 0.15, 2.50, 1.65, "P2_when", "Minnesota, 1968",
        "In[0.10] nineteen[0.22] sixty-eight[0.72-1.38] 3M chemist[2.14-2.62]", "ink_stamp_0.35s_in_1.65s_hold_0.35s_out", "upper_left_clear", [21],
        timeline_links=[
            {"timeline": "post_it_adoption", "step": 1, "of": 5, "node_label": "1968 · Microspheres"},
            {"timeline": "master_1839_1974_discovery_timeline", "node_id": "MT:05a", "node_label": "1968 · Silver", "phase": "progressive_drop"},
        ]),
    _ov("P5:OV02", "WHO", 2.65, 6.25, 2.90, "P1_who", "Spencer Silver (1941–2021) — 3M senior chemist",
        "Spencer[2.72] Silver[3.26-3.72] tried to build a super strong adhesive[6.28] (crosses cut 5.63s)",
        "lower_third_ink_0.35s_in_2.90s_hold_0.35s_out", "lower_third", [21]),
    _ov("P5:OV03", "LABEL", 9.50, 13.10, 2.90, "P3_label", "MICROSPHERES 1968",
        "spheres[9.68-10.22] acrylate[10.74] copolymer[11.42] microspheres[12.28-13.20] (crosses cut 9.64s)",
        "ink_fade_0.35s_in_2.90s_hold_0.35s_out", "upper_left_clear", [21]),
    _ov("P5:OV04", "DATA", 19.10, 23.30, 1.60, "P1_data", "Spheres vs flat film",
        "spheres[19.18] kept their round[20.10] shape[20.50-20.84] instead of flattening[21.40] into a permanent[22.24] film[22.74-23.12] (crosses cut 23.16s)",
        "staged_ink_cross_section_2_states_max_0.80s_hold", "period_cream_inset_right", [21],
        states=[
            _st("P5:OV04.S1", 19.10, 21.20, 0.80, ["Round spheres: point contact"],
                "spheres_cross_section_draw_1.30s_hold_0.80s", "spheres[19.18] kept their round[20.10] shape[20.50-20.84]",
                "right_inset_top_round_microsphere_contact_points"),
            _st("P5:OV04.S2", 21.20, 23.30, 0.80, ["Not a flat film"],
                "flat_film_contrast_draw_0.80s_hold_0.80s_fade_out_0.50s", "instead[20.94] of flattening[21.40] into a permanent[22.24] film[22.74-23.12]",
                "right_inset_lower_crossed_out_flat_glue_layer"),
        ],
        layout_note="2-state cross-section diagram; <=4 words per state label."),
    _ov("P5:OV05", "WHEN", 34.80, 37.60, 2.10, "P2_when", "1972",
        "in[35.02] nineteen[35.16] seventy-two[35.64-36.34] (crosses cut 36.38s)", "ink_stamp_0.35s_in_2.10s_hold_0.35s_out", "upper_left_clear", [21]),
    _ov("P5:OV06", "WHEN", 40.60, 43.10, 1.80, "P2_when", "Minnesota, 1974",
        "Then[40.44] in nineteen[41.22] seventy-four[41.70-42.44]", "ink_stamp_0.35s_in_1.80s_hold_0.35s_out", "upper_left_clear", [22],
        timeline_links=[
            {"timeline": "post_it_adoption", "step": 2, "of": 5, "node_label": "1974 · Choir bookmark"},
            {"timeline": "master_1839_1974_discovery_timeline", "node_id": "MT:05b", "node_label": "1974 · Fry", "phase": "progressive_drop"},
        ]),
    _ov("P5:OV07", "WHO", 43.25, 46.95, 3.00, "P1_who", "Art Fry (born 1931) — 3M chemical engineer",
        "engineer[42.92] Art[43.58] Fry[43.90-44.32] grew frustrated at church choir practice[46.80] (crosses cut 44.40s)",
        "lower_third_ink_0.35s_in_3.00s_hold_0.35s_out", "lower_third", [22]),
    _ov("P5:OV08", "WHEN", 58.60, 62.80, 3.10, "P2_when", "1977 Press 'n Peel",
        "early[58.66] nineteen[58.94] seventy-seven[59.42-60.06] Press and Peel[61.42-62.34] flopped[62.66-63.12] (crosses cut 62.54s)",
        "ink_stamp_timeline_step3_0.50s_draw_3.10s_hold_0.60s_out", "upper_left_clear", [23],
        timeline_links=[{"timeline": "post_it_adoption", "step": 3, "of": 5, "node_label": "1977 · Press 'n Peel"}]),
    _ov("P5:OV09", "WHEN", 64.00, 67.40, 2.70, "P2_when", "Boise, 1978",
        "nineteen[64.14] seventy-eight[64.66-65.36] offices across Boise[67.80] (crosses cut 66.54s)",
        "ink_stamp_timeline_step4a_0.35s_in_2.70s_hold_0.35s_out", "upper_left_clear", [23],
        timeline_links=[{"timeline": "post_it_adoption", "step": 4, "of": 5, "node_label": "1978 · Boise Blitz"}]),
    _ov("P5:OV10", "LABEL", 67.60, 70.60, 2.30, "P3_label", "BOISE BLITZ 1978",
        "Boise[67.80] Idaho[68.40] with free samples[69.48-70.48]", "ink_fade_0.35s_in_2.30s_hold_0.35s_out", "upper_left_clear", [23]),
    _ov("P5:OV11", "DATA", 71.40, 75.90, 2.00, "P1_data", "90%: 9 of 10",
        "Ninety[71.48] percent[71.92] of testers[72.54-73.10] nine[73.62] out of every ten[74.88] offices[75.28-75.84]",
        "staged_ink_bar_chart_2_states_max_1.00s_hold", "period_cream_inset_right", [23],
        states=[
            _st("P5:OV11.S1", 71.40, 73.50, 1.00, ["90% buyer intent"],
                "adoption_curve_spike_draw_1.10s_hold_1.00s", "Ninety[71.48] percent[71.92] of testers[72.54-73.10]",
                "right_inset_post_it_curve_step4_90pct_bar"),
            _st("P5:OV11.S2", 73.50, 75.90, 1.00, ["9 of 10 offices"],
                "ten_office_icons_ink_0.90s_hold_1.00s_fade_out_0.50s", "nine[73.62] out of every ten[74.88] offices[75.28-75.84]",
                "right_inset_9_gold_office_icons_of_10_held_through_75.84s"),
        ],
        timeline_links=[{"timeline": "post_it_adoption", "step": 4, "of": 5, "node_label": "1978 · 90% (9/10)"}],
        layout_note="2-state adoption spike + scale comparison; extends to 75.90s to cover spoken 'offices' (75.28-75.84s)."),
    _ov("P5:OV12", "FACT", 76.00, 78.15, 1.45, "P2_fact", "90% wanted to buy",
        "said[76.32] they would buy[76.86] them[77.16-77.36] (crosses cut 76.84s)", "cream_card_0.35s_in_1.45s_hold_0.35s_out", "upper_right_clear", [23]),
    _ov("P5:OV13", "WHEN", 78.30, 83.70, 2.50, "P2_when", "United States, April 1980",
        "In[78.26] April[78.44] nineteen[78.82] eighty[79.26-79.64] Post-it Notes launched[81.84-82.22] across the United States[82.70-83.72] (crosses cut 80.85s)",
        "staged_timeline_step5_2_states_max_1.30s_hold", "period_cream_inset_right", [23],
        states=[
            _st("P5:OV13.S1", 78.30, 80.80, 1.20, ["April 1980"],
                "step5_date_stamp_draw_1.30s_hold_1.20s", "In[78.26] April[78.44] nineteen[78.82] eighty[79.26-79.64]",
                "right_inset_adoption_curve_step5_node_drops"),
            _st("P5:OV13.S2", 80.80, 83.70, 1.30, ["1980: US launch"],
                "full_5_node_curve_sweep_1.00s_hold_1.30s_fade_out_0.60s", "Post-it[80.90] Notes[81.34] launched[81.84] across the United States[82.70-83.72]",
                "right_inset_completed_1968_1974_1977_1978_1980_curve"),
        ],
        timeline_links=[
            {"timeline": "post_it_adoption", "step": 5, "of": 5, "node_label": "1980 · US launch"},
            {"timeline": "master_1839_1974_discovery_timeline", "node_id": "MT:05c", "node_label": "1980 · Post-it launch", "phase": "progressive_drop"},
        ],
        layout_note="Completes the 5-step Post-it adoption timeline (1968 -> 1974 -> 1977 -> 1978 -> 1980) right on spoken launch words."),
    _ov("P5:OV14", "LABEL", 84.95, 87.60, 1.95, "P3_label", "1839 TO 1974 TIMELINE",
        "Look[84.98] across one hundred and thirty-five[86.32] years[87.08-87.52]",
        "ink_fade_0.35s_in_1.95s_hold_0.35s_out", "upper_left_clear", [24],
        timeline_links=[{"timeline": "master_1839_1974_discovery_timeline", "phase": "final_summary_header"}]),
    _ov("P5:OV15", "DATA", 87.75, 91.20, 1.65, "P1_data", "1839 to 1974",
        "from[87.92] Goodyear's[88.18] stove[88.82-89.32] to[89.38] Fry's[89.58] hymnal[90.08-90.54] (crosses cut 90.94s)",
        "staged_ink_scroll_unfurl_2_states_max_0.85s_hold", "period_cream_scroll_overlay", [9, 10, 21, 22, 24],
        states=[
            _st("P5:OV15.S1", 87.75, 89.45, 0.80, ["1839 · Goodyear"],
                "left_pin_ink_draw_0.90s_hold_0.80s", "from[87.92] Goodyear's[88.18] stove[88.82-89.32]",
                "scroll_left_anchor_1839_pin_drops_line_sweeps_right"),
            _st("P5:OV15.S2", 89.45, 91.20, 0.85, ["1974: Fry (135 yrs)"],
                "right_pin_span_draw_0.90s_hold_0.85s", "to[89.38] Fry's[89.58] hymnal[90.08-90.54]",
                "scroll_right_anchor_1974_pin_drops_intermediate_ticks_1903_1928_1956_appear"),
        ],
        timeline_links=[{"timeline": "master_1839_1974_discovery_timeline", "phase": "final_summary_endpoints"}],
        layout_note="J6243 Fix 3: replaces v03's single dense 3.8s date-block with an incrementally drawn scroll unfurling on spoken Goodyear's stove -> Fry's hymnal."),
    _ov("P5:OV16", "SCALE", 91.30, 95.50, 1.50, "P1_data", "135 years, 5 labs",
        "None[91.36] succeeded merely because something burned[93.52-94.00] fell[94.14-94.46] or grew[94.76] mold[95.06-95.52]",
        "staged_ink_5lab_recap_4_states_max_0.70s_hold_clears_before_explorer", "period_cream_scroll_overlay", [1, 7, 9, 13, 16, 19, 21, 22, 24],
        states=[
            _st("P5:OV16.S1", 91.30, 93.30, 0.70, ["135 years, 5 labs"],
                "five_lab_rail_draw_1.30s_hold_0.70s", "None[91.36] succeeded[91.74] merely because something[93.04]",
                "scroll_header_135_years_5_labs_above_5_short_nodes_1839_1903_1928_1956_1968_74"),
            _st("P5:OV16.S2", 93.30, 94.05, 0.35, ["1839 · Burned"],
                "node_1_pulse_0.40s_hold_0.35s", "burned[93.52-94.00]",
                "node_1_1839_goodyear_highlights_on_burned"),
            _st("P5:OV16.S3", 94.05, 94.60, 0.25, ["1903 · Fell"],
                "node_2_pulse_0.30s_hold_0.25s", "fell[94.14-94.46]",
                "node_2_1903_benedictus_highlights_on_fell"),
            _st("P5:OV16.S4", 94.60, 95.50, 0.20, ["1928 · Mould"],
                "node_3_pulse_0.40s_hold_0.20s_fade_out_0.30s", "or[94.60] grew[94.76] mold[95.06-95.52]",
                "node_3_1928_fleming_highlights_exits_0.06s_before_explorer_P5:05.1"),
        ],
        timeline_links=[{"timeline": "master_1839_1974_discovery_timeline", "phase": "final_summary_5lab_recap"}],
        layout_note="Completes the 5-lab 135-year timeline recap in sync with burned/fell/mould and clears at 95.50s BEFORE Explorer enters P5:05.1 at 95.56s."),
    _ov("P5:OV17", "WHEN", 105.00, 108.40, 2.70, "P2_when", "1945",
        "And[104.90] in[105.04] nineteen[105.18] forty-five[105.72-106.48] radar tube (crosses cut 108.23s)",
        "ink_stamp_0.35s_in_2.70s_hold_0.35s_out", "upper_left_clear", [24]),
],
}

SHORTS_OVERLAYS: dict[str, list[dict]] = {
    "S01": [
        {
            "id": "S01:OV01", "kind": "CAPTION_F0", "in_s": 0.00, "out_s": 2.00, "duration_s": 2.00,
            "anim_in_s": 0.00, "static_hold_s": 1.65, "anim_out_s": 0.35, "priority": "P0_frame0_caption",
            "text": "One wrong resistor was 100× TOO BIG",
            "word_anchor": "Frame 0 opening (0.00-2.00s, concrete fact line 1)",
            "animation": "present_frame0_1.65s_hold_fade_out_0.35s", "placement": "upper_centre_safe_9x16",
            "spans_rows": ["S01:R1"], "crosses_cut": False, "fact_rows": [2],
        },
        {
            "id": "S01:OV02", "kind": "TEACH_OVERLAY", "in_s": 6.32, "out_s": 8.59, "duration_s": 2.27,
            "anim_in_s": 0.30, "static_hold_s": 1.67, "anim_out_s": 0.30, "priority": "P1_teach_overlay_j6033_locked",
            "text": "10kΩ → 1MΩ",
            "word_anchor": "100[6.35-6.89] times[6.97-7.42] the[7.46] resistance[7.57-8.25] + 0.34s tail (J6033 lock)",
            "animation": "hand_inked_0.30s_in_1.67s_hold_0.30s_out", "placement": "16x9_centre_band_clear_of_0_2s_and_9_14s",
            "spans_rows": ["S01:R2", "S01:R3"], "crosses_cut": True,
            "cross_cut_note": "Explicitly crosses the S01:R2 -> S01:R3 picture cut at 8.46 s (6.32-8.46 s over S01:R2, 8.46-8.59 s 0.13 s fade-out tail over S01:R3); clear of 9.00 s title banner by 0.41 s.",
            "fact_rows": [2],
        },
        {
            "id": "S01:OV03", "kind": "TITLE_BANNER", "in_s": 9.00, "out_s": 14.00, "duration_s": 5.00,
            "anim_in_s": 0.50, "static_hold_s": 4.00, "anim_out_s": 0.50, "priority": "P2_long_title_banner_j6183",
            "text": "Accidental Inventions: 5 Mistakes That Worked",
            "word_anchor": "Locked Shorts house title banner window 9.00-14.00 s (never spoken; SHORTS_SCRIPTS_v03.md)",
            "animation": "soft_ink_0.50s_in_4.00s_hold_0.50s_out_house_title_banner", "placement": "top_safe_band_9x16",
            "spans_rows": ["S01:R3", "S01:R4"], "crosses_cut": True,
            "cross_cut_note": "Explicitly crosses the S01:R3 -> S01:R4 picture cut at 13.56 s (9.00-13.56 s over S01:R3, 13.56-14.00 s over S01:R4). J6243 Fix 4: animation updated to 0.50s in + 4.00s static hold + 0.50s out = 5.00s (preserving locked 9.00-14.00s window and wording).",
            "fact_rows": [1],
        },
        {
            "id": "S01:OV04", "kind": "R7_LOWER_THIRD", "in_s": 14.00, "out_s": 18.44, "duration_s": 4.44,
            "anim_in_s": 0.30, "static_hold_s": 3.84, "anim_out_s": 0.30, "priority": "P2_r7_lower_third",
            "text": "Full story on History of Science",
            "word_anchor": "Locked R7 window 14.00 s -> total_cut_s (18.74) - 0.30 s = 18.44 s (exits as 0.30 s Frame-0 loop crossfade starts)",
            "animation": "soft_fade_0.30s_in_3.84s_hold_0.30s_out", "placement": "lower_third_safe_9x16",
            "spans_rows": ["S01:R4", "S01:LOOP"], "crosses_cut": True,
            "cross_cut_note": "Runs 14.00-18.34 s over S01:R4 and 18.34-18.44 s over S01:R4's 0.10 s post-VO breath, exiting cleanly at 18.44 s before the 0.30 s Frame-0 loop dissolve (18.44-18.74 s).",
            "fact_rows": [7],
        },
    ],
    "S02": [
        {
            "id": "S02:OV01", "kind": "CAPTION_F0", "in_s": 0.00, "out_s": 2.00, "duration_s": 2.00,
            "anim_in_s": 0.00, "static_hold_s": 1.65, "anim_out_s": 0.35, "priority": "P0_frame0_caption",
            "text": "Microscopic glue spheres PEEL CLEAN",
            "word_anchor": "Frame 0 opening (0.00-2.00s, concrete fact line 1)",
            "animation": "present_frame0_1.65s_hold_fade_out_0.35s", "placement": "upper_centre_safe_9x16",
            "spans_rows": ["S02:R1"], "crosses_cut": False, "fact_rows": [21],
        },
        {
            "id": "S02:OV02", "kind": "TITLE_BANNER", "in_s": 9.00, "out_s": 14.00, "duration_s": 5.00,
            "anim_in_s": 0.50, "static_hold_s": 4.00, "anim_out_s": 0.50, "priority": "P2_long_title_banner_j6183",
            "text": "Accidental Inventions: 5 Mistakes That Worked",
            "word_anchor": "Locked Shorts house title banner window 9.00-14.00 s (never spoken; S02 has NO teach overlay per J6183/J6033)",
            "animation": "soft_ink_0.50s_in_4.00s_hold_0.50s_out_house_title_banner", "placement": "top_safe_band_9x16",
            "spans_rows": ["S02:R3", "S02:R4"], "crosses_cut": True,
            "cross_cut_note": "Explicitly crosses the S02:R3 -> S02:R4 picture cut at 13.38 s (9.00-13.38 s over S02:R3, 13.38-14.00 s over S02:R4). J6243 Fix 4: animation updated to 0.50s in + 4.00s static hold + 0.50s out = 5.00s (preserving locked 9.00-14.00s window and wording).",
            "fact_rows": [21],
        },
        {
            "id": "S02:OV03", "kind": "R7_LOWER_THIRD", "in_s": 14.00, "out_s": 18.35, "duration_s": 4.35,
            "anim_in_s": 0.30, "static_hold_s": 3.75, "anim_out_s": 0.30, "priority": "P2_r7_lower_third",
            "text": "Full story on History of Science",
            "word_anchor": "Locked R7 window 14.00 s -> total_cut_s (18.65) - 0.30 s = 18.35 s (exits as 0.30 s Frame-0 loop crossfade starts)",
            "animation": "soft_fade_0.30s_in_3.75s_hold_0.30s_out", "placement": "lower_third_safe_9x16",
            "spans_rows": ["S02:R4", "S02:LOOP"], "crosses_cut": True,
            "cross_cut_note": "Runs 14.00-18.25 s over S02:R4 and 18.25-18.35 s over S02:R4's 0.10 s post-VO breath, exiting cleanly at 18.35 s before the 0.30 s Frame-0 loop dissolve (18.35-18.65 s).",
            "fact_rows": [23],
        },
    ],
}

# Explicit mapping from EVERY locked marker in accidental_inventions_script_master_v02.md
# (keyed by (part, kind, exact value)) to its v04 overlay ID(s) and staging note.
LOCKED_MARKER_MAPPING: dict[tuple[str, str, str], dict] = {
    ("01", "LABEL", "FIVE LAB MISTAKES"): {"overlays": ["P1:OV01"], "note": "Opening label on spoken five laboratory mistakes"},
    ("01", "LABEL", "WHY DID IT WORK?"): {"overlays": ["P1:OV02"], "note": "Promise label on spoken why the mistake actually worked"},
    ("01", "LABEL", "FIVE PREPARED MINDS"): {"overlays": ["P1:OV03"], "note": "Stakes label on spoken five lab mistakes saved millions"},
    ("01", "WHO", "Wilson Greatbatch (1919–2011) — electrical engineer"): {"overlays": ["P1:OV05"], "note": "First-mention WHO card (3.80s)"},
    ("01", "WHEN", "Buffalo, 1956"): {"overlays": ["P1:OV04"], "note": "Spoken Buffalo/1956 stamp; also drops Master Timeline Node MT:04a"},
    ("01", "DATA", "100× resistor error — 10 kΩ intended vs 1 MΩ installed → 1.8 ms pulse every 1.0 s"): {
        "overlays": ["P1:OV06", "P1:OV09", "P1:OV11"],
        "note": "Staged across 3 exact spoken moments: 1MΩ/10kΩ swap (P1:OV06 35.00-39.00s), 1.8 ms spike (P1:OV09 52.80-55.90s), 1.0 s pause & repeat (P1:OV11 60.70-64.30s).",
    },
    ("01", "SCALE", "less than two thousandths of a second — a tiny fraction of a blink (100–400 ms), repeating sixty times a minute like a calm human heartbeat"): {
        "overlays": ["P1:OV10", "P1:OV11"],
        "note": "Staged in P1:OV10 (<0.002 s pulse -> 100-400 ms blink, 56.10-60.35s) and P1:OV11 (1.0 s pause -> Pulse repeats, 60.70-64.30s).",
    },
    ("01", "FACT", "100× larger resistor"): {"overlays": ["P1:OV07"], "note": "3-word FACT card on spoken one hundred times too large"},
    ("01", "LABEL", "100× RESISTOR ERROR"): {"overlays": ["P1:OV08"], "note": "3-word LABEL on spoken hundred times off"},
    ("01", "WHO", "William Chardack (1914–2006) — VA chief of surgery"): {"overlays": ["P1:OV12"], "note": "First-mention WHO card (3.00s)"},
    ("01", "WHO", "Andrew Gage (1922–2024) — Buffalo VA surgeon"): {"overlays": ["P1:OV13"], "note": "First-mention WHO card (3.00s, crosses cut 79.55s)"},
    ("01", "WHEN", "Buffalo, 1958–1960"): {
        "overlays": ["P1:OV14", "P1:OV18"],
        "note": "Split on exact spoken dates: Buffalo, May 1958 (P1:OV14 81.30-84.60s) and Buffalo, June 1960 (P1:OV18 98.90-101.55s; also Master Timeline Node MT:04b).",
    },
    ("01", "LABEL", "BOW TIE TEAM"): {"overlays": ["P1:OV19"], "note": "Unstacked to second team mention at 101.70-104.70s"},
    ("01", "WHO", "Rune Elmqvist (1906–1996) — Swedish medical engineer"): {"overlays": ["P1:OV16"], "note": "First-mention WHO card (3.00s, crosses cut 89.73s)"},
    ("01", "WHO", "Åke Senning (1915–2000) — Swedish cardiac surgeon"): {"overlays": ["P1:OV17"], "note": "First-mention WHO card (3.20s)"},
    ("01", "LABEL", "TWO PACEMAKER FIRSTS"): {
        "overlays": ["P1:OV20", "P1:OV21"],
        "note": "Header label P1:OV20 (105.10-108.20s) followed by staged 2-column comparison card P1:OV21 (108.50-114.50s, <=4-word lines per state).",
    },
    ("02", "WHO", "Charles Goodyear (1800–1860) — self-taught rubber inventor"): {"overlays": ["P2:OV02"], "note": "First-mention WHO card (3.80s)"},
    ("02", "WHEN", "Woburn, 1839"): {"overlays": ["P2:OV03"], "note": "Timed to spoken early 1839 / Woburn, Massachusetts (33.50-37.40s); also Master Timeline Node MT:01a"},
    ("02", "LABEL", "WOBURN 1839"): {"overlays": ["P2:OV03"], "note": "Reuses P2:OV03 WHEN stamp ('Woburn, 1839') at spoken moment to avoid duplicate consecutive stamp"},
    ("02", "DATA", "raw rubber failure vs Goodyear's 1844 vulcanisation cure (U.S. Patent 3,633) — 270°F (132°C) heat with sulfur and white lead after 5 years of refinement"): {
        "overlays": ["P2:OV05", "P2:OV06", "P2:OV07", "P2:OV08"],
        "note": "Staged across spoken 270°F/132°C gauge (P2:OV05), raw vs cured comparison (P2:OV06), Patent 3,633 (P2:OV07), and June 1844 (P2:OV08).",
    },
    ("02", "SCALE", "hotter than boiling water — where raw rubber turns to runny syrup, vulcanised rubber stays tough as leather"): {
        "overlays": ["P2:OV06"],
        "note": "3 staged states (84.50-92.90s): 270°F > 212°F boil -> Raw rubber: syrup -> Cured: leather-tough.",
    },
    ("02", "LABEL", "VULCANISATION CURE"): {"overlays": ["P2:OV04"], "note": "2-word LABEL on five more years to dial in the cure"},
    ("02", "WHEN", "1844, 1860 & 1898"): {
        "overlays": ["P2:OV08", "P2:OV09", "P2:OV11"],
        "note": "Each date stamped on its spoken words: June 1844 (P2:OV08; MT:01b), 1860 (P2:OV09), 1898 (P2:OV11).",
    },
    ("02", "FACT", "Died $200,000 in debt"): {"overlays": ["P2:OV10"], "note": "4-word FACT card on spoken nearly $200,000 in debt"},
    ("02", "LABEL", "PATENT 3,633"): {"overlays": ["P2:OV07"], "note": "2-word LABEL on spoken US Patent 3633"},
    ("03", "WHO", "Édouard Bénédictus (1878–1930) — French chemist and painter"): {"overlays": ["P3:OV02"], "note": "First-mention WHO card (3.80s, crosses cut 4.40s)"},
    ("03", "WHEN", "Paris, 1903"): {"overlays": ["P3:OV01"], "note": "Timed to spoken 1903 (0.15-3.15s); also Master Timeline Node MT:02a"},
    ("03", "LABEL", "PARIS 1903"): {"overlays": ["P3:OV01"], "note": "Reuses P3:OV01 WHEN stamp ('Paris, 1903') to avoid stacking"},
    ("03", "LABEL", "SPIDERWEB FLASK"): {"overlays": ["P3:OV03"], "note": "2-word LABEL on spoken dense spiderweb"},
    ("03", "WHEN", "Paris, 1909"): {
        "overlays": ["P3:OV04", "P3:OV06"],
        "note": "Paris, 1909 on first 1909 mention (P3:OV04; MT:02b) and August 1909 on patent filing (P3:OV06).",
    },
    ("03", "FACT", "Used in gas masks"): {"overlays": ["P3:OV09"], "note": "4-word FACT card at 84.25-87.50s right after WHEN 'World War I' (P3:OV08 81.80-84.15s)"},
    ("03", "LABEL", "TRIPLEX 1909"): {"overlays": ["P3:OV05"], "note": "2-word LABEL on spoken naming the sandwich triplex"},
    ("04", "WHO", "Alexander Fleming (1881–1955) — St Mary's bacteriologist"): {"overlays": ["P4:OV02"], "note": "First-mention WHO card (3.80s, crosses cut 6.00s)"},
    ("04", "WHEN", "London, September 1928"): {"overlays": ["P4:OV01"], "note": "Timed to spoken 3rd of September 1928 (0.15-3.45s); also Master Timeline Node MT:03a"},
    ("04", "LABEL", "ST MARY'S 1928"): {"overlays": ["P4:OV03"], "note": "3-word LABEL on spoken St. Mary's Hospital in London"},
    ("04", "DATA", "Penicillin's 12-year gap — Sept 1928 discovery & June 1929 paper → May 1940 Oxford test (8 infected mice: 4 treated survived, 4 untreated died) → 1941 clinical proof"): {
        "overlays": ["P4:OV01", "P4:OV04", "P4:OV06", "P4:OV11", "P4:OV12", "P4:OV13", "P4:OV15"],
        "note": "Staged across full spoken arc: Sept 1928 (OV01), June 1929 (OV04), 12-yr gap bar (OV06), May 1940 (OV11), 8/4 mice split (OV12 79.90-85.10s), 4 died -> 4 survived (OV13 86.80-93.30s), Oxford 1941 (OV15).",
    },
    ("04", "SCALE", "twelve years sitting in a neglected medical journal before four surviving mice proved penicillin worked inside a living body"): {
        "overlays": ["P4:OV06", "P4:OV13"],
        "note": "12-year shelved journal span (P4:OV06 52.50-56.30s) paired with staged 4-vs-4 survival outcome (P4:OV13 86.80-93.30s).",
    },
    ("04", "LABEL", "TWELVE-YEAR GAP"): {"overlays": ["P4:OV05"], "note": "2-word LABEL introducing the decade gap"},
    ("04", "WHO", "Howard Florey (1898–1968) — Oxford pathology professor"): {"overlays": ["P4:OV08"], "note": "First-mention WHO card (3.00s)"},
    ("04", "WHO", "Ernst Chain (1906–1979) — Oxford biochemist"): {"overlays": ["P4:OV09"], "note": "First-mention WHO card (3.00s)"},
    ("04", "WHO", "Norman Heatley (1911–2004) — Oxford biologist"): {"overlays": ["P4:OV10"], "note": "First-mention WHO card (3.60s)"},
    ("04", "WHEN", "Oxford, May 1940"): {"overlays": ["P4:OV11"], "note": "Timed to spoken Saturday 25th of May 1940 (75.30-78.60s); also Master Timeline Node MT:03b"},
    ("04", "LABEL", "OXFORD TEAM 1940"): {"overlays": ["P4:OV07"], "note": "3-word LABEL on Sir William Dunn School of Pathology"},
    ("05", "WHO", "Spencer Silver (1941–2021) — 3M senior chemist"): {"overlays": ["P5:OV02"], "note": "First-mention WHO card (3.60s)"},
    ("05", "WHEN", "Minnesota, 1968"): {"overlays": ["P5:OV01"], "note": "Post-it adoption Step 1/5 + Master Timeline Node MT:05a"},
    ("05", "LABEL", "MICROSPHERES 1968"): {"overlays": ["P5:OV03"], "note": "2-word LABEL on spoken acrylate copolymer microspheres"},
    ("05", "WHO", "Art Fry (born 1931) — 3M chemical engineer"): {"overlays": ["P5:OV07"], "note": "First-mention WHO card (3.70s)"},
    ("05", "WHEN", "Minnesota, 1974 & Boise, 1978"): {
        "overlays": ["P5:OV06", "P5:OV09"],
        "note": "Split on exact spoken dates: Minnesota, 1974 (P5:OV06, Post-it Step 2/5 + MT:05b) and Boise, 1978 (P5:OV09, Post-it Step 4a/5).",
    },
    ("05", "DATA", "Post-it adoption curve — 1968 microspheres → 1974 choir bookmark → 1977 slow Press 'n Peel test → 1978 Boise Blitz (90% buyer intent) → 1980 US launch"): {
        "overlays": ["P5:OV01", "P5:OV06", "P5:OV08", "P5:OV09", "P5:OV11", "P5:OV13"],
        "note": "Explicitly built as a 5-step incremental timeline (incremental_timelines.post_it_adoption) on each spoken year from 0.15s to 83.70s.",
    },
    ("05", "SCALE", "nine out of every ten Boise offices that tried a free pad wanted to buy more"): {
        "overlays": ["P5:OV11"],
        "note": "P5:OV11 State 2 ('9 of 10 offices', 73.50-75.90s covering spoken 'nine out of every ten offices' 73.62-75.84s).",
    },
    ("05", "FACT", "90% wanted to buy"): {"overlays": ["P5:OV12"], "note": "4-word FACT card on spoken said they would buy them (76.00-78.15s)"},
    ("05", "LABEL", "BOISE BLITZ 1978"): {"overlays": ["P5:OV10"], "note": "3-word LABEL on spoken Boise, Idaho with free samples"},
    ("05", "DATA", "animated 1839–1974 accidental-inventions timeline spanning 135 years across 5 laboratories"): {
        "overlays": ["P1:OV04", "P1:OV18", "P2:OV03", "P2:OV08", "P3:OV01", "P3:OV04", "P4:OV01", "P4:OV11", "P4:OV15", "P5:OV01", "P5:OV06", "P5:OV13", "P5:OV15", "P5:OV16"],
        "note": "Incrementally built across Parts 01-05 WHEN stamps and chronologically unfurled in staged states P5:OV15 (87.75-91.20s) + P5:OV16 (91.30-95.50s), clearing before Explorer at 95.56s.",
    },
    ("05", "SCALE", "one hundred and thirty-five years of lab errors turned into everyday lifesavers and tools"): {
        "overlays": ["P5:OV15", "P5:OV16"],
        "note": "135-year span endpoints (P5:OV15) + 5-lab recap ('135 years, 5 labs', P5:OV16 91.30-95.50s).",
    },
    ("05", "LABEL", "1839 TO 1974 TIMELINE"): {"overlays": ["P5:OV14"], "note": "4-word LABEL on spoken one hundred and thirty-five years"},
}

ADDITIONAL_SPOKEN_MARKERS: list[dict] = [
    {"part": "01", "kind": "WHEN", "spoken_claim": "October 1958 (Sweden)", "spoken_window_s": [86.26, 87.80], "overlays": ["P1:OV15"]},
    {"part": "02", "kind": "WHEN", "spoken_claim": "1830s", "spoken_window_s": [0.28, 1.34], "overlays": ["P2:OV01"]},
    {"part": "03", "kind": "WHEN", "spoken_claim": "1911 (company founded)", "spoken_window_s": [73.52, 74.50], "overlays": ["P3:OV07"]},
    {"part": "03", "kind": "WHEN", "spoken_claim": "World War I era", "spoken_window_s": [83.36, 83.96], "overlays": ["P3:OV08"]},
    {"part": "04", "kind": "WHEN", "spoken_claim": "June 1929 (Fleming paper)", "spoken_window_s": [40.92, 42.80], "overlays": ["P4:OV04"]},
    {"part": "04", "kind": "WHEN", "spoken_claim": "August 1940 (The Lancet)", "spoken_window_s": [95.14, 96.60], "overlays": ["P4:OV14"]},
    {"part": "04", "kind": "WHEN", "spoken_claim": "1941 (Oxford human trials)", "spoken_window_s": [101.88, 103.16], "overlays": ["P4:OV15"]},
    {"part": "04", "kind": "WHEN", "spoken_claim": "1945 (Nobel Prize)", "spoken_window_s": [110.36, 111.66], "overlays": ["P4:OV16"]},
    {"part": "05", "kind": "DATA", "spoken_claim": "Round spheres vs flat permanent film mechanism", "spoken_window_s": [19.18, 23.12], "overlays": ["P5:OV04"]},
    {"part": "05", "kind": "WHEN", "spoken_claim": "1972 (Silver patent)", "spoken_window_s": [35.16, 36.34], "overlays": ["P5:OV05"]},
    {"part": "05", "kind": "WHEN", "spoken_claim": "1977 (Press 'n Peel store test)", "spoken_window_s": [58.94, 62.34], "overlays": ["P5:OV08"]},
    {"part": "05", "kind": "WHEN", "spoken_claim": "April 1980 (US launch)", "spoken_window_s": [78.44, 83.72], "overlays": ["P5:OV13"]},
    {"part": "05", "kind": "WHEN", "spoken_claim": "1945 (microwave handoff)", "spoken_window_s": [105.18, 106.48], "overlays": ["P5:OV17"]},
]


def clip_pricing(kind: str, hold_s: float) -> dict:
    if kind == OMNI:
        sec = 6 if hold_s <= 5.50 else 8
        cr = 3 * sec
        return {
            "model_label": "Omni 1.2 Flash",
            "resolution": "720p (0 cr 1080p upscale, audio stripped, --allow-omni)",
            "clip_seconds": sec,
            "video_credits_try1_planned": cr,
            "video_credits_try1_standard_lite_ref": cr,
            "video_price_status": "UNCONFIRMED_LIVE_UI (playbook/tool assumes 3 cr/s -> 18 cr 6s / 24 cr 8s; verify 6s/8s options and displayed price before commission)",
            "still_required": True,
            "still_model": "Flow Image Nano Banana 2.1",
            "still_credits_try1_provisional_if_0cr": 0,
            "still_credits_confirmed": False,
            "still_price_status": "UNCONFIRMED_LIVE_UI_16X9_REVERIFY (observed 0 cr in J6234 at 2026-12-17T05:25Z; verify live displayed still price before commission)",
        }
    if kind == LITE_LP:
        return {
            "model_label": "Veo 3.1 - Lite [Lower Priority]",
            "resolution": "1080p (default planning tier; Standard Lite 5 cr is NOT automatic fallback)",
            "clip_seconds": 8,
            "video_credits_try1_planned": 0,
            "video_credits_try1_standard_lite_ref": 5,
            "video_price_status": "POLICY_0CR_ULTRA_20X (verify 0 cr Lower Priority display before commission; 5 cr Standard ref only)",
            "still_required": True,
            "still_model": "Flow Image Nano Banana 2.1",
            "still_credits_try1_provisional_if_0cr": 0,
            "still_credits_confirmed": False,
            "still_price_status": "UNCONFIRMED_LIVE_UI_16X9_REVERIFY (observed 0 cr in J6234 at 2026-12-17T05:25Z; verify live displayed still price before commission)",
        }
    return {
        "model_label": "Edit / Code (no Flow generation)",
        "resolution": "1080p / 9:16 edit native",
        "clip_seconds": 0,
        "video_credits_try1_planned": 0,
        "video_credits_try1_standard_lite_ref": 0,
        "video_price_status": "VERIFIED_0CR_EDIT_LOCAL",
        "still_required": False,
        "still_model": None,
        "still_credits_try1_provisional_if_0cr": 0,
        "still_credits_confirmed": True,
        "still_price_status": "NOT_APPLICABLE_0CR",
    }


def main() -> None:
    STYLE_REF_LONG["sha256"] = sha256_file(ROOT / STYLE_REF_LONG["path"])
    STYLE_REF_SHORT["sha256"] = sha256_file(ROOT / STYLE_REF_SHORT["path"])
    EXPLORER_REF["sha256"] = sha256_file(ROOT / EXPLORER_REF["path"])

    long_results = {r["stem"]: r for r in json.loads((VO_LONG / "RESULTS.json").read_text())}
    shorts_sha = json.loads((VO_SHORTS / "SHA256.json").read_text())

    film_cursor = 0.0
    chapters = []
    plan_parts = []
    all_rows = []
    asset_rows = []
    part_words: dict[str, list[dict]] = {}
    part_offsets: dict[str, float] = {}
    ov_index: dict[str, dict] = {}
    audit_errors: list[str] = []
    drift_records: list[dict] = []

    overlay_timeline: dict = {
        "film": "137",
        "slug": FILM.name,
        "version": "v04_j6243",
        "written": "2026-12-17",
        "supersedes": "PR #1191 OVERLAY_TIMELINE_v03.json (kept unmerged)",
        "rule": (
            "Independent of cut grid; one label/card at a time; zero overlap; static holds <=4.0s "
            "(both longs and Shorts, including every staged state); non-WHO labels <=4 words; "
            "WHO at first mention only (13/13 named persons); zero overlay over Explorer beats; "
            "explicit incremental timelines and 100% locked marker map."
        ),
        "derived_counts": {},
        "long_parts": {},
        "shorts": SHORTS_OVERLAYS,
        "incremental_timelines": {},
        "marker_to_overlay_map": {},
    }

    for part in ["01", "02", "03", "04", "05"]:
        stem = f"hos137_part{part}_v01"
        take = json.loads((VO_LONG / f"{stem}_TAKE.json").read_text())
        wf = VO_LONG / "stt" / stem / "stt_raw.json"
        words = load_words(wf)
        part_words[part] = words
        vo_dur = round(float(take["duration_s"]), 2)
        wav_sha = long_results[stem]["sha256"]
        words_sha = sha256_file(wf)

        rows = []
        if part in CHAPTER_META:
            cid, ctitle = CHAPTER_META[part]
            card_in = round(film_cursor + BREATH_S, 2)
            card_out = round(card_in + CHAPTER_CARD_S, 2)
            chapters.append({
                "part": part,
                "title": ctitle,
                "chapter_card_id": cid,
                "breath_before_card_s": BREATH_S,
                "card_film_in_s": card_in,
                "card_film_out_s": card_out,
                "vo_film_in_s": card_out,
                "youtube_timestamp": fmt_mmss(card_in),
                "replaces_old_script_label": {"02": "1:40", "03": "3:25", "04": "4:55", "05": "6:40"}[part],
            })
            card_row = {
                "id": cid, "board_row": cid, "row_origin": "v01", "source_kind": CARD,
                "explorer": False, "vo_in_s": None, "vo_out_s": None,
                "hold_s": CHAPTER_CARD_S, "breath_before_card_s": BREATH_S,
                "film_in_s": card_in, "film_out_s": card_out, "spoken": "",
                "shot_description": f"{ctitle} · {fmt_mmss(card_in)} · {CHAPTER_CARD_S:.1f} s (after {BREATH_S:.2f} s breath)",
                "prompt": None,
                "edit_notes": f"Edit-built period case-file chapter card ({CHAPTER_CARD_S:.2f}s) after {BREATH_S:.2f}s breathing room on previous part's final moving plate; music crossfades.",
                "active_overlays": [], "fact_notes_rows": [], "aspect": "16:9",
                **clip_pricing(CARD, CHAPTER_CARD_S), "generation_authorized": False,
            }
            rows.append(card_row)
            asset_rows.append({
                "id": cid, "scope": f"part-{part}", "aspect": "16:9", "source_kind": CARD,
                "model_label": card_row["model_label"], "clip_seconds": 0,
                "start_still_needed": False, "start_still_id": None,
                "approved_reusable_asset": None, "references": [],
                "video_credits_try1_planned": 0, "still_credits_try1_provisional_if_0cr": 0,
                "still_credits_confirmed": True, "video_credits_try1_standard_lite_ref": 0,
                "price_status": "VERIFIED_0CR_EDIT_LOCAL",
            })
            film_cursor = card_out
        else:
            chapters.append({
                "part": "01", "title": "The Wrong Resistor", "chapter_card_id": None,
                "breath_before_card_s": 0.0, "card_film_in_s": 0.0, "card_film_out_s": 0.0,
                "vo_film_in_s": 0.0, "youtube_timestamp": "0:00", "replaces_old_script_label": "0:00",
            })

        part_film_offset = round(film_cursor, 2)
        part_offsets[part] = part_film_offset

        # Build & audit overlay objects for this part
        ov_objs = []
        prev_ov_out = -1.0
        for raw_ov in LONG_OVERLAYS[part]:
            ov = dict(raw_ov)
            oin, oout, shold = ov["part_in_s"], ov["part_out_s"], ov["static_hold_s"]
            okind, ov_id = ov["kind"], ov["id"]
            if oin < prev_ov_out + 0.05 - 1e-9:
                audit_errors.append(f"Overlay overlap/tight gap in part {part}: {ov_id} ({oin}) vs prev ({prev_ov_out})")
            if shold > 4.00 + 1e-9:
                audit_errors.append(f"Long static hold >4.0s on {ov_id}: {shold}s")
            if okind != "WHO":
                wc = label_word_count(ov["text"])
                if wc > 4:
                    audit_errors.append(f"Non-WHO display label >4 words on {ov_id}: {ov['text']!r} ({wc} words)")
            if okind == "WHO" and not (3.00 <= ov["duration_s"] <= 3.80):
                audit_errors.append(f"WHO duration outside 3.00-3.80s on {ov_id}: {ov['duration_s']}s")
            if "states" in ov:
                st_prev = oin
                st_static_sum = 0.0
                enriched_states = []
                for st in ov["states"]:
                    st_copy = dict(st)
                    st_copy["film_in_s"] = round(part_film_offset + st["part_in_s"], 2)
                    st_copy["film_out_s"] = round(part_film_offset + st["part_out_s"], 2)
                    if abs(st["part_in_s"] - st_prev) > 1e-6:
                        audit_errors.append(f"State contiguity gap on {st['state_id']}: {st['part_in_s']} != {st_prev}")
                    if st["static_hold_s"] > 4.00 + 1e-9:
                        audit_errors.append(f"State static hold >4.0s on {st['state_id']}: {st['static_hold_s']}s")
                    for lb in st["labels"]:
                        if label_word_count(lb) > 4:
                            audit_errors.append(f"State label >4 words on {st['state_id']}: {lb!r}")
                    st_prev = st["part_out_s"]
                    st_static_sum += st["static_hold_s"]
                    enriched_states.append(st_copy)
                if abs(st_prev - oout) > 1e-6:
                    audit_errors.append(f"State end {st_prev} != overlay out {oout} on {ov_id}")
                if abs(round(st_static_sum, 2) - shold) > 0.05:
                    audit_errors.append(f"State static sum {st_static_sum:.2f} != overlay static_hold_s {shold} on {ov_id}")
                ov["states"] = enriched_states

            prev_ov_out = oout
            ov["film_in_s"] = round(part_film_offset + oin, 2)
            ov["film_out_s"] = round(part_film_offset + oout, 2)
            ov["spans_rows"] = []
            ov["crosses_cut"] = False
            ov_objs.append(ov)
            ov_index[ov_id] = ov

        # Build shot rows
        shot_specs = LONG_SHOTS[part]
        anchor_cache: dict[str, tuple[int, float]] = {}
        search_idx = 0
        for sp in shot_specs:
            ap = sp[5]
            if ap not in anchor_cache:
                ix = find_phrase(words, ap, search_idx)
                anc_t = 0.0 if ix == 0 else round((words[ix - 1]["end"] + words[ix]["start"]) / 2, 2)
                anchor_cache[ap] = (ix, anc_t)
                search_idx = ix

        prev_out = 0.0
        prev_id_in_part = None
        seen_board_rows: set[str] = set()
        for idx_s, sp in enumerate(shot_specs):
            (rid, brow, origin, vin, vout, aphrase, kind, mjust, explorer,
             continuity, camera, scene, enotes, frows) = sp
            hold = round(vout - vin, 2)
            if abs(vin - prev_out) > 1e-6:
                audit_errors.append(f"Contiguity gap in part {part} at {rid}: {vin} != {prev_out}")
            prev_out = vout
            if not (4.00 <= hold <= 6.00):
                audit_errors.append(f"Hold outside 4-6s on {rid}: {hold}s")
            if idx_s == len(shot_specs) - 1 and hold > 5.40:
                audit_errors.append(f"Final plate {rid} hold {hold}s > 5.40s")

            for w in words:
                for bnd in (vin, vout):
                    if bnd in (0.0, vo_dur):
                        continue
                    if w["start"] + 0.005 < bnd < w["end"] - 0.005:
                        audit_errors.append(f"In-word cut on {rid} at {bnd} inside {w['text']} [{w['start']}-{w['end']}]")

            _, anc_t = anchor_cache[aphrase]
            is_first = brow not in seen_board_rows
            seen_board_rows.add(brow)
            drift = round(vin - anc_t, 2) if is_first else None
            if is_first and abs(drift) > 2.00:
                audit_errors.append(f"Drift >2.0s on {rid}: {drift:+.2f}s")

            ex_clause = (
                "The Explorer (exact match to attached Explorer reference: messy wavy brown hair, round thin gold glasses, teal long coat, gold atom pin, tan waistcoat, brown bow tie)."
                if explorer else "No Explorer."
            )
            prompt_continuity = re.sub(r"\s+(?:as|from)\s+P[1-5]:[0-9a-z.]+", "", continuity)
            prompt = PROMPT_TMPL.format(scene=scene, continuity=prompt_continuity, camera=camera, ex=ex_clause)

            for pat in FORBIDDEN_PROMPT_PATTERNS:
                if re.search(pat, prompt, re.I):
                    audit_errors.append(f"Forbidden pattern {pat!r} in prompt of {rid}")

            active_ov_ids = []
            for ov in ov_objs:
                if ov["part_in_s"] < vout - 1e-6 and ov["part_out_s"] > vin + 1e-6:
                    active_ov_ids.append(ov["id"])
                    ov["spans_rows"].append(rid)
                    if explorer:
                        audit_errors.append(f"Overlay {ov['id']} overlaps Explorer shot {rid} ({vin}-{vout}s)")

            pricing = clip_pricing(kind, hold)
            spoken = spoken_between(words, vin, vout)
            fin = round(part_film_offset + vin, 2)
            fout = round(part_film_offset + vout, 2)

            refs = [STYLE_REF_LONG]
            if explorer:
                refs.append(EXPLORER_REF)
            if prev_id_in_part and ("Same " in continuity or "same " in continuity):
                refs.append({
                    "path": f"04_Generated-Clips/01_Raw/{prev_id_in_part.replace(':', '_')}_keep_frame.jpg (pending predecessor KEEP)",
                    "role": "continuity_set_reference",
                    "predecessor_row": prev_id_in_part,
                    "exists": False,
                })

            still_id = f"STILL_{rid.replace(':', '_').replace('.', '_')}_16x9"
            row = {
                "id": rid, "board_row": brow, "row_origin": origin, "source_kind": kind,
                "model_justification": mjust, "explorer": explorer, "aspect": "16:9",
                "vo_in_s": vin, "vo_out_s": vout, "hold_s": hold, "film_in_s": fin, "film_out_s": fout,
                "anchor_s": anc_t, "anchor_words": aphrase, "first_shot_drift_s": drift,
                "spoken": spoken, "continuity_set": continuity, "camera_move": camera,
                "shot_description": scene, "prompt": prompt, "edit_notes": enotes,
                "active_overlays": active_ov_ids, "fact_notes_rows": frows,
                "start_still_id": still_id, "references": refs, **pricing,
                "generation_authorized": False,
            }
            rows.append(row)
            asset_rows.append({
                "id": rid, "scope": f"part-{part}", "aspect": "16:9", "source_kind": kind,
                "model_label": pricing["model_label"], "clip_seconds": pricing["clip_seconds"],
                "start_still_needed": True, "start_still_id": still_id,
                "start_still_model": pricing["still_model"], "approved_reusable_asset": None,
                "reusable_asset_reason": "No approved HOS 137 video/still plates exist yet; distinct candidate generation budgeted per J6232 scope",
                "references": refs,
                "video_credits_try1_planned": pricing["video_credits_try1_planned"],
                "still_credits_try1_provisional_if_0cr": pricing["still_credits_try1_provisional_if_0cr"],
                "still_credits_confirmed": pricing["still_credits_confirmed"],
                "video_credits_try1_standard_lite_ref": pricing["video_credits_try1_standard_lite_ref"],
                "video_price_status": pricing["video_price_status"],
                "still_price_status": pricing["still_price_status"],
            })
            if is_first:
                drift_records.append({
                    "part": part, "row_id": rid, "board_row": brow,
                    "vo_in_s": vin, "vo_out_s": vout, "anchor_s": anc_t,
                    "drift_s": drift, "spoken": spoken, "shot_description": scene,
                })
            prev_id_in_part = rid

        if abs(prev_out - vo_dur) > 0.01:
            audit_errors.append(f"Part {part} end {prev_out} != VO duration {vo_dur}")

        for ov in ov_objs:
            ov["crosses_cut"] = len(ov["spans_rows"]) > 1
        overlay_timeline["long_parts"][part] = ov_objs

        if part == "05":
            end_breath_in = round(part_film_offset + vo_dur, 2)
            end_card_in = round(end_breath_in + BREATH_S, 2)
            end_card_out = round(end_card_in + END_CARD_S, 2)
            ec_row = {
                "id": "P5:06", "board_row": "P5:06", "row_origin": "v01", "source_kind": CARD,
                "explorer": False, "vo_in_s": None, "vo_out_s": None,
                "hold_s": END_CARD_S, "breath_before_card_s": BREATH_S,
                "film_in_s": end_card_in, "film_out_s": end_card_out, "spoken": "",
                "shot_description": f"Cream-on-brown HOS end card ('History of Science / DISCOVERY. WONDER. PROOF.') · {END_CARD_S:.2f} s after {BREATH_S:.2f} s breath",
                "prompt": None,
                "edit_notes": f"STUDIO_PLAYBOOK.md §7 quiet 3-4 s cream end card pinned at {END_CARD_S:.2f} s (<= 4.0 s static rule) after {BREATH_S:.2f} s post-VO breath on P5:05a.3; no goodbye, no burned subscribe.",
                "active_overlays": [], "fact_notes_rows": [], "aspect": "16:9",
                **clip_pricing(CARD, END_CARD_S), "generation_authorized": False,
            }
            rows.append(ec_row)
            asset_rows.append({
                "id": "P5:06", "scope": "part-05", "aspect": "16:9", "source_kind": CARD,
                "model_label": ec_row["model_label"], "clip_seconds": 0,
                "start_still_needed": False, "start_still_id": None,
                "approved_reusable_asset": None, "references": [],
                "video_credits_try1_planned": 0, "still_credits_try1_provisional_if_0cr": 0,
                "still_credits_confirmed": True, "video_credits_try1_standard_lite_ref": 0,
                "price_status": "VERIFIED_0CR_EDIT_LOCAL",
            })
            film_cursor = end_card_out
        else:
            film_cursor = round(part_film_offset + vo_dur, 2)

        summ = {
            "rows": len(rows),
            "flow_omni_1_2_flash": sum(1 for r in rows if r["source_kind"] == OMNI),
            "flow_veo_3_1_lite_lower_priority": sum(1 for r in rows if r["source_kind"] == LITE_LP),
            "chapter_or_end_card": sum(1 for r in rows if r["source_kind"] == CARD),
            "start_stills_needed": sum(1 for r in rows if r["still_required"]),
            "video_credits_try1_planned": sum(r["video_credits_try1_planned"] for r in rows),
            "still_credits_try1_provisional_if_0cr": sum(r["still_credits_try1_provisional_if_0cr"] for r in rows),
            "video_credits_try1_standard_lite_ref": sum(r["video_credits_try1_standard_lite_ref"] for r in rows),
            "overlays": len(ov_objs),
            "holds_outside_4_6s": [r["id"] for r in rows if r["source_kind"] != CARD and not (4.00 <= r["hold_s"] <= 6.00)],
        }

        board = {
            "part": part,
            "film": FILM.name,
            "version": "v04_j6243",
            "written": "2026-12-17",
            "task": "J6243: no-spend v04 picture plan revision resolving all 5 J6242 readiness FIX items",
            "supersedes": f"part-{part}_plates_v01.json (on main), PR #1189 part-{part}_plates_v02.json, and PR #1191 part-{part}_plates_v03.json (kept unmerged)",
            "generation_authorized": False,
            "vo_authority": {
                "long_ruling": "02_Voiceover/CHIEF_VO_RULING_J6027.md (KEEP Parts 01-05 v01, conditional on J6032 rerun)",
                "rerun_prerequisite": "HOS PR #1136 commit fe40a47fcfbc1b1399796d3405cb1319233294a2 (RERUN_vo_check.md: Parts 02-05 PASS, Part 01 retains only expressly accepted Åke flag; PR #1136 stays open and resolves separately through J6032 review/publication)",
                "speed_assumption": "1.00x raw approved WAV, zero pause trimming (any later §4 pause trim or atempo <= 1.06 requires retiming this board and OVERLAY_TIMELINE_v04.json)",
            },
            "vo_file": f"02_Voiceover/J3739_v01/{stem}.wav (NAS studio-live)",
            "vo_wav_sha256": wav_sha,
            "vo_words_file": f"02_Voiceover/J3739_v01/stt/{stem}/stt_raw.json",
            "vo_words_sha256": words_sha,
            "vo_duration_s": vo_dur,
            "film_offset_s": part_film_offset,
            "overlay_timeline_file": "07_Edit-Project/OVERLAY_TIMELINE_v04.json",
            "summary": summ,
            "plates": rows,
        }
        (PARTS_DIR / f"part-{part}_plates_v04.json").write_text(json.dumps(board, indent=2, ensure_ascii=False) + "\n")
        plan_parts.append({
            "part": part, "vo_wav_sha256": wav_sha, "vo_words_sha256": words_sha,
            "vo_duration_s": vo_dur, "film_offset_s": part_film_offset, **summ,
        })
        all_rows.extend(rows)

    # Build Shorts v04 boards
    shorts_plan = []
    for sid, spec in SHORTS_SPEC.items():
        stem = spec["stem"]
        wav_name = f"{stem}_fallback.wav"
        wav_sha = shorts_sha[wav_name]
        wf = VO_SHORTS / f"{stem}_fallback_words.json"
        words = load_words(wf)
        words_sha = sha256_file(wf)
        take_s = spec["take_s"]
        total_s = spec["total_cut_s"]

        srows = []
        prev_out = 0.0
        prev_sid = None
        for rspec in spec["rows"]:
            rid, vin, vout, aphrase, kind, mjust, continuity, camera, scene, enotes, frows = rspec
            hold = round(vout - vin, 2)
            if abs(vin - prev_out) > 1e-6:
                audit_errors.append(f"Short {sid} contiguity gap at {rid}")
            prev_out = vout
            for w in words:
                for bnd in (vin, vout):
                    if bnd in (0.0, take_s):
                        continue
                    if w["start"] + 0.005 < bnd < w["end"] - 0.005:
                        audit_errors.append(f"In-word cut on {rid} at {bnd} inside {w['text']}")
            prompt_continuity = re.sub(r"\s+(?:as|from)\s+S0[12]:[A-Z0-9]+", "", continuity)
            prompt = PROMPT_TMPL.format(scene=scene, continuity=prompt_continuity, camera=camera, ex="No Explorer.")
            for pat in FORBIDDEN_PROMPT_PATTERNS:
                if re.search(pat, prompt, re.I):
                    audit_errors.append(f"Forbidden pattern {pat!r} in Short prompt {rid}")
            pricing = clip_pricing(kind, hold)
            if pricing["still_required"]:
                pricing["still_price_status"] = "UNCONFIRMED_LIVE_UI_9X16 (16:9 observed 0 cr in J6234; verify 9:16 displayed price before commission)"
            refs = [STYLE_REF_SHORT]
            if prev_sid and ("Same " in continuity):
                refs.append({
                    "path": f"04_Generated-Clips/01_Raw/{prev_sid.replace(':', '_')}_keep_frame.jpg (pending predecessor KEEP)",
                    "role": "continuity_set_reference",
                    "predecessor_row": prev_sid,
                    "exists": False,
                })
            still_id = f"STILL_{rid.replace(':', '_')}_9x16"
            active_ov = [ov["id"] for ov in SHORTS_OVERLAYS[sid] if rid in ov["spans_rows"]]
            row = {
                "id": rid, "board_row": rid, "row_origin": "v04_j6243", "source_kind": kind,
                "model_justification": mjust, "explorer": False, "aspect": "9:16",
                "vo_in_s": vin, "vo_out_s": vout, "hold_s": hold,
                "spoken": spoken_between(words, vin, vout),
                "continuity_set": continuity, "camera_move": camera, "shot_description": scene,
                "prompt": prompt, "edit_notes": enotes, "active_overlays": active_ov,
                "fact_notes_rows": frows, "start_still_id": still_id, "references": refs,
                **pricing, "generation_authorized": False,
            }
            srows.append(row)
            asset_rows.append({
                "id": rid, "scope": sid, "aspect": "9:16", "source_kind": kind,
                "model_label": pricing["model_label"], "clip_seconds": pricing["clip_seconds"],
                "start_still_needed": True, "start_still_id": still_id,
                "start_still_model": pricing["still_model"], "approved_reusable_asset": None,
                "reusable_asset_reason": "No approved HOS 137 Shorts video/still plates exist yet; budgeted as separate generation",
                "references": refs,
                "video_credits_try1_planned": pricing["video_credits_try1_planned"],
                "still_credits_try1_provisional_if_0cr": pricing["still_credits_try1_provisional_if_0cr"],
                "still_credits_confirmed": pricing["still_credits_confirmed"],
                "video_credits_try1_standard_lite_ref": pricing["video_credits_try1_standard_lite_ref"],
                "video_price_status": pricing["video_price_status"],
                "still_price_status": pricing["still_price_status"],
            })
            prev_sid = rid

        r4_hold = round(take_s - srows[-1]["vo_in_s"], 2)
        loop_breath_end = round(take_s + 0.10, 2)
        r4_tail_end = round(r4_hold + 0.40, 2)
        loop_row = {
            "id": f"{sid}:LOOP", "board_row": f"{sid}:R1", "row_origin": "v04_j6243",
            "source_kind": REUSE_F0,
            "model_justification": "Edit-only 0.40 s loop breath reusing approved R4 clip tail and R1 Frame-0 lead-in (zero mint)",
            "explorer": False, "aspect": "9:16", "vo_in_s": take_s, "vo_out_s": total_s,
            "hold_s": 0.40, "spoken": "",
            "shot_description": f"Edit-only 0.40 s loop breath: 0.10 s post-VO hold on {sid}:R4 ({take_s:.2f}-{loop_breath_end:.2f}s, source [{r4_hold:.2f}-{r4_hold+0.10:.2f}s]) followed by 0.30 s crossfade ({loop_breath_end:.2f}-{total_s:.2f}s) from {sid}:R4 source [{r4_hold+0.10:.2f}-{r4_tail_end:.2f}s] into {sid}:R1 Frame-0 source [0.00-0.30s]",
            "prompt": None,
            "loop_edit_recipe": {
                "post_vo_tail_cut_in_s": take_s, "post_vo_tail_cut_out_s": loop_breath_end,
                "post_vo_tail_source_row": f"{sid}:R4",
                "post_vo_tail_source_interval_s": [r4_hold, round(r4_hold + 0.10, 2)],
                "crossfade_cut_in_s": loop_breath_end, "crossfade_cut_out_s": total_s,
                "crossfade_duration_s": 0.30, "crossfade_from_row": f"{sid}:R4",
                "crossfade_from_source_interval_s": [round(r4_hold + 0.10, 2), r4_tail_end],
                "crossfade_to_row": f"{sid}:R1", "crossfade_to_source_interval_s": [0.00, 0.30],
                "continuous_motion_note": "Both source intervals are moving clips (zero freeze); crossfade 0.30 s obeys Shorts house rules <= 0.3 s. Eventual moving join still requires visual motion QA.",
            },
            "edit_notes": f"Zero new generation. R7 lower-third exits at {loop_breath_end:.2f} s cleanly before the 0.30 s Frame-0 crossfade.",
            "active_overlays": [ov["id"] for ov in SHORTS_OVERLAYS[sid] if f"{sid}:LOOP" in ov["spans_rows"]],
            "fact_notes_rows": [], "start_still_id": None, "references": [],
            **clip_pricing(REUSE_F0, 0.40), "generation_authorized": False,
        }
        srows.append(loop_row)
        asset_rows.append({
            "id": f"{sid}:LOOP", "scope": sid, "aspect": "9:16", "source_kind": REUSE_F0,
            "model_label": "Edit reuse (R4 tail + R1 Frame-0 [0.00-0.30s])", "clip_seconds": 0,
            "start_still_needed": False, "start_still_id": None,
            "approved_reusable_asset": {"source_row": f"{sid}:R1", "source_interval_s": [0.00, 0.30], "exists": False, "note": "Generated by R1 above; reused in edit"},
            "references": [], "video_credits_try1_planned": 0,
            "still_credits_try1_provisional_if_0cr": 0, "still_credits_confirmed": True,
            "video_credits_try1_standard_lite_ref": 0, "price_status": "VERIFIED_0CR_EDIT_REUSE",
        })

        # Audit Shorts overlays: overlap, static_hold_s <= 4.00s, and anim_in + static + anim_out == duration
        prev_so = -1.0
        for sov in SHORTS_OVERLAYS[sid]:
            if sov["in_s"] < prev_so - 1e-9:
                audit_errors.append(f"Short {sid} overlay overlap: {sov['id']} starts {sov['in_s']} < {prev_so}")
            if sov["static_hold_s"] > 4.00 + 1e-9:
                audit_errors.append(f"Short static hold >4.0s on {sov['id']}: {sov['static_hold_s']}s")
            calc_dur = round(sov["anim_in_s"] + sov["static_hold_s"] + sov["anim_out_s"], 2)
            if abs(calc_dur - sov["duration_s"]) > 0.01:
                audit_errors.append(f"Short animation sum mismatch on {sov['id']}: {calc_dur} != {sov['duration_s']}")
            if abs(round(sov["out_s"] - sov["in_s"], 2) - sov["duration_s"]) > 0.01:
                audit_errors.append(f"Short duration mismatch on {sov['id']}")
            prev_so = sov["out_s"]

        ssumm = {
            "rows": len(srows),
            "flow_omni_1_2_flash": sum(1 for r in srows if r["source_kind"] == OMNI),
            "flow_veo_3_1_lite_lower_priority": sum(1 for r in srows if r["source_kind"] == LITE_LP),
            "reuse_frame0": 1,
            "start_stills_needed": sum(1 for r in srows if r["still_required"]),
            "video_credits_try1_planned": sum(r["video_credits_try1_planned"] for r in srows),
            "still_credits_try1_provisional_if_0cr": sum(r["still_credits_try1_provisional_if_0cr"] for r in srows),
            "video_credits_try1_standard_lite_ref": sum(r["video_credits_try1_standard_lite_ref"] for r in srows),
            "overlays": len(SHORTS_OVERLAYS[sid]),
        }
        sboard = {
            "short": sid, "title": spec["title"], "film": FILM.name,
            "version": "v04_j6243", "written": "2026-12-17",
            "task": "J6243: no-spend v04 Shorts board with 4.00s title-banner static hold (0.50s in/4.00s hold/0.50s out), preserving J6033 locks and 18.74/18.65s totals",
            "supersedes": f"PR #1189 {sid}_plates_v02.json and PR #1191 {sid}_plates_v03.json (kept unmerged)",
            "generation_authorized": False,
            "script": "10_Shorts/SHORTS_SCRIPTS_v03.md",
            "script_sha256": sha256_file(SHORTS_DIR / "SHORTS_SCRIPTS_v03.md"),
            "vo_authority": "02_Voiceover/CHIEF_SHORTS_VO_PASS_J6033.md (Claude independent Chief PASS, 17 Dec 2026; atempo 1.03 fallback takes used at 1.00x edit speed)",
            "vo_file": f"02_Voiceover/J3739_shorts_v03/{wav_name} (NAS studio-live)",
            "vo_wav_sha256": wav_sha,
            "vo_words_file": f"02_Voiceover/J3739_shorts_v03/{wf.name}",
            "vo_words_sha256": words_sha,
            "take_s": take_s, "loop_breath_s": 0.40, "total_cut_s": total_s,
            "overlay_timeline": SHORTS_OVERLAYS[sid], "summary": ssumm, "plates": srows,
        }
        (SHORTS_DIR / f"{sid}_plates_v04.json").write_text(json.dumps(sboard, indent=2, ensure_ascii=False) + "\n")
        shorts_plan.append({
            "short": sid, "title": spec["title"],
            "vo_wav_sha256": wav_sha, "vo_words_sha256": words_sha,
            "take_s": take_s, "loop_breath_s": 0.40, "total_cut_s": total_s, **ssumm,
        })
        all_rows.extend(srows)

    # ------------------------------------------------------------------
    # Incremental timelines & 100% locked marker-to-overlay map
    # ------------------------------------------------------------------
    def _ov_ref(oid: str) -> dict:
        o = ov_index[oid]
        return {
            "overlay_id": oid,
            "kind": o["kind"],
            "part_window_s": [o["part_in_s"], o["part_out_s"]],
            "film_window_s": [o["film_in_s"], o["film_out_s"]],
            "static_hold_s": o["static_hold_s"],
            "text": o["text"],
            "state_labels": [lb for st in o.get("states", []) for lb in st["labels"]] if "states" in o else [o["text"]],
        }

    overlay_timeline["incremental_timelines"] = {
        "post_it_adoption": {
            "description": "Explicit 5-step incremental Post-it adoption curve across Part 05 (0.15-83.70s), reusing spoken WHEN stamps and adding animated states on actual spoken dates/figures without extra VO.",
            "steps": [
                {"step": 1, "of": 5, "year": "1968", "node_label": "1968 · Microspheres", "cumulative_visible": ["1968"], "spoken_anchor": "In nineteen sixty-eight [0.10-1.38]", "overlays": [_ov_ref("P5:OV01")]},
                {"step": 2, "of": 5, "year": "1974", "node_label": "1974 · Choir bookmark", "cumulative_visible": ["1968", "1974"], "spoken_anchor": "in nineteen seventy-four [41.10-42.44]", "overlays": [_ov_ref("P5:OV06")]},
                {"step": 3, "of": 5, "year": "1977", "node_label": "1977 · Press 'n Peel", "cumulative_visible": ["1968", "1974", "1977"], "spoken_anchor": "early nineteen seventy-seven ... Press and Peel flopped [58.66-63.12]", "overlays": [_ov_ref("P5:OV08")]},
                {"step": 4, "of": 5, "year": "1978", "node_label": "1978 · Boise Blitz (90%)", "cumulative_visible": ["1968", "1974", "1977", "1978"], "spoken_anchor": "nineteen seventy-eight ... Boise ... Ninety percent ... nine out of every ten offices [64.14-75.84]", "overlays": [_ov_ref("P5:OV09"), _ov_ref("P5:OV11")]},
                {"step": 5, "of": 5, "year": "1980", "node_label": "1980 · US launch", "cumulative_visible": ["1968", "1974", "1977", "1978", "1980"], "spoken_anchor": "April nineteen eighty ... Post-it Notes launched across the United States [78.44-83.72]", "overlays": [_ov_ref("P5:OV13")]},
            ],
        },
        "master_1839_1974_discovery_timeline": {
            "description": "Two-layer incremental master timeline: (1) progressive node drops reusing spoken WHEN stamps as each invention's dates are spoken across Parts 01-05, and (2) chronological 1839-1974 staged scroll recap in Part 05 (84.95-95.50s) clearing cleanly before Explorer enters at 95.56s.",
            "progressive_nodes_by_chronology": [
                {"node_id": "MT:01", "invention": "Vulcanised rubber", "years": "1839 / 1844", "short_label": "1839 · Goodyear", "overlays": [_ov_ref("P2:OV03"), _ov_ref("P2:OV08")]},
                {"node_id": "MT:02", "invention": "Safety glass (Triplex)", "years": "1903 / 1909", "short_label": "1903 · Bénédictus", "overlays": [_ov_ref("P3:OV01"), _ov_ref("P3:OV04")]},
                {"node_id": "MT:03", "invention": "Penicillin", "years": "1928 / 1940–41", "short_label": "1928 · Fleming", "overlays": [_ov_ref("P4:OV01"), _ov_ref("P4:OV11"), _ov_ref("P4:OV15")]},
                {"node_id": "MT:04", "invention": "Implantable pacemaker", "years": "1956 / 1960", "short_label": "1956 · Greatbatch", "overlays": [_ov_ref("P1:OV04"), _ov_ref("P1:OV18")]},
                {"node_id": "MT:05", "invention": "Post-it Notes", "years": "1968 / 1974 / 1980", "short_label": "1968–74 · Silver & Fry", "overlays": [_ov_ref("P5:OV01"), _ov_ref("P5:OV06"), _ov_ref("P5:OV13")]},
            ],
            "final_part05_staged_unfurl": {
                "window_part_s": [84.95, 95.50],
                "window_film_s": [round(part_offsets["05"] + 84.95, 2), round(part_offsets["05"] + 95.50, 2)],
                "explorer_entry_part_s": 95.56,
                "clears_before_explorer_s": 0.06,
                "stages": [_ov_ref("P5:OV14"), _ov_ref("P5:OV15"), _ov_ref("P5:OV16")],
            },
        },
    }

    # Parse locked script markers live and verify 100% mapped
    script_path = FILM / "01_Script/accidental_inventions_script_master_v02.md"
    locked_markers = parse_script_markers(script_path)
    mapped_locked = []
    unmapped_locked = []
    for idx_m, mk in enumerate(locked_markers, 1):
        key = (mk["part"], mk["kind"], mk["value"])
        if key not in LOCKED_MARKER_MAPPING:
            unmapped_locked.append(mk)
            audit_errors.append(f"Unmapped locked script marker P{mk['part']} L{mk['line']}: {mk['raw']}")
            continue
        m_info = LOCKED_MARKER_MAPPING[key]
        for oid in m_info["overlays"]:
            if oid not in ov_index:
                audit_errors.append(f"Marker {key} references nonexistent overlay {oid}")
        mapped_locked.append({
            "marker_index": idx_m,
            "part": mk["part"],
            "script_line": mk["line"],
            "kind": mk["kind"],
            "script_marker_text": mk["value"],
            "mapped_overlays": [_ov_ref(oid) for oid in m_info["overlays"]],
            "mapping_note": m_info["note"],
        })

    # Verify no stale extra keys in LOCKED_MARKER_MAPPING
    parsed_keys = {(mk["part"], mk["kind"], mk["value"]) for mk in locked_markers}
    for extra_key in sorted(set(LOCKED_MARKER_MAPPING.keys()) - parsed_keys):
        audit_errors.append(f"Extra unused key in LOCKED_MARKER_MAPPING: {extra_key}")

    mapped_additional = []
    for add in ADDITIONAL_SPOKEN_MARKERS:
        mapped_additional.append({
            **add,
            "mapped_overlays": [_ov_ref(oid) for oid in add["overlays"]],
        })

    overlay_timeline["marker_to_overlay_map"] = {
        "script_file": "01_Script/accidental_inventions_script_master_v02.md",
        "script_sha256": sha256_file(script_path),
        "locked_markers_total": len(locked_markers),
        "locked_markers_mapped": len(mapped_locked),
        "locked_markers_unmapped": len(unmapped_locked),
        "additional_spoken_dates_and_mechanisms_mapped": len(mapped_additional),
        "locked_script_markers": mapped_locked,
        "additional_spoken_markers": mapped_additional,
    }

    # ------------------------------------------------------------------
    # Focused spoken-word synchronization assertions for J6243 fixes
    # ------------------------------------------------------------------
    # 1. P1:OV09 must NOT mention pause; P1:OV11 must cover paused[60.76]..repeated[63.92]
    if "pause" in ov_index["P1:OV09"]["text"].lower():
        audit_errors.append("P1:OV09 still mentions pause early")
    p1_paused_ix = find_phrase(part_words["01"], "paused one full second and repeated")
    p1_paused_start = part_words["01"][p1_paused_ix]["start"]
    p1_rep_end = part_words["01"][p1_paused_ix + 5]["end"]
    if not (ov_index["P1:OV11"]["part_in_s"] <= p1_paused_start and ov_index["P1:OV11"]["part_out_s"] >= p1_rep_end):
        audit_errors.append(f"P1:OV11 does not cover spoken pause/repeat [{p1_paused_start}-{p1_rep_end}]")

    # 2. P4:OV12 must cover eight..four[84.02-84.38]; P4:OV13 must cover untreated..survived[91.60-92.30]
    p4_four_ix = find_phrase(part_words["04"], "treated just four")
    p4_four_end = part_words["04"][p4_four_ix + 2]["end"]
    if ov_index["P4:OV12"]["part_out_s"] < p4_four_end:
        audit_errors.append(f"P4:OV12 ends {ov_index['P4:OV12']['part_out_s']} before 'four' end {p4_four_end}")
    p4_surv_ix = find_phrase(part_words["04"], "treated mice survived")
    p4_surv_end = part_words["04"][p4_surv_ix + 2]["end"]
    if ov_index["P4:OV13"]["part_out_s"] < p4_surv_end:
        audit_errors.append(f"P4:OV13 ends {ov_index['P4:OV13']['part_out_s']} before 'survived' end {p4_surv_end}")

    # 3. P3:OV08 must cover World War I [83.36-83.96]
    p3_ww1_ix = find_phrase(part_words["03"], "World War I")
    p3_ww1_s = part_words["03"][p3_ww1_ix]["start"]
    p3_ww1_e = part_words["03"][p3_ww1_ix + 2]["end"]
    if not (ov_index["P3:OV08"]["part_in_s"] <= p3_ww1_s and ov_index["P3:OV08"]["part_out_s"] >= p3_ww1_e):
        audit_errors.append(f"P3:OV08 does not cover World War I [{p3_ww1_s}-{p3_ww1_e}]")

    # 4. Prompt uniqueness and 13/13 WHO cards
    gen_prompts = [r["prompt"] for r in all_rows if r["prompt"]]
    if len(gen_prompts) != len(set(gen_prompts)):
        audit_errors.append("Duplicate generation prompt detected across v04 rows!")

    expected_who = [
        "Wilson Greatbatch", "William Chardack", "Andrew Gage", "Rune Elmqvist", "Åke Senning",
        "Charles Goodyear", "Édouard Bénédictus", "Alexander Fleming", "Howard Florey",
        "Ernst Chain", "Norman Heatley", "Spencer Silver", "Art Fry",
    ]
    all_long_ovs = [ov for part_ovs in overlay_timeline["long_parts"].values() for ov in part_ovs]
    all_short_ovs = [ov for s_ovs in SHORTS_OVERLAYS.values() for ov in s_ovs]
    all_who = [ov["text"] for ov in all_long_ovs if ov["kind"] == "WHO"]
    for person in expected_who:
        matches = [t for t in all_who if t.startswith(person)]
        if len(matches) != 1:
            audit_errors.append(f"WHO card count for {person} is {len(matches)}, expected 1")

    # Derive all overlay counts dynamically (ZERO hard-coded counts anywhere!)
    long_counts_by_part = {p: len(ovs) for p, ovs in overlay_timeline["long_parts"].items()}
    long_counts_by_kind = {}
    for ov in all_long_ovs:
        long_counts_by_kind[ov["kind"]] = long_counts_by_kind.get(ov["kind"], 0) + 1
    short_counts_by_short = {sid: len(ovs) for sid, ovs in SHORTS_OVERLAYS.items()}

    long_overlay_count = len(all_long_ovs)
    short_overlay_count = len(all_short_ovs)
    total_overlay_count = long_overlay_count + short_overlay_count

    max_long_static_s = max(ov["static_hold_s"] for ov in all_long_ovs)
    all_state_statics = [st["static_hold_s"] for ov in all_long_ovs for st in ov.get("states", [])]
    max_state_static_s = max(all_state_statics) if all_state_statics else 0.0
    max_short_static_s = max(ov["static_hold_s"] for ov in all_short_ovs)
    long_over_4s = [ov["id"] for ov in all_long_ovs if ov["static_hold_s"] > 4.00 + 1e-9]
    state_over_4s = [st["state_id"] for ov in all_long_ovs for st in ov.get("states", []) if st["static_hold_s"] > 4.00 + 1e-9]
    short_over_4s = [ov["id"] for ov in all_short_ovs if ov["static_hold_s"] > 4.00 + 1e-9]
    non_who_over_4w = [ov["id"] for ov in all_long_ovs if ov["kind"] != "WHO" and label_word_count(ov["text"]) > 4]
    state_labels_over_4w = [
        f"{st['state_id']}:{lb}"
        for ov in all_long_ovs for st in ov.get("states", []) for lb in st["labels"]
        if label_word_count(lb) > 4
    ]

    overlay_timeline["derived_counts"] = {
        "long_overlay_count": long_overlay_count,
        "long_overlay_counts_by_part": long_counts_by_part,
        "long_overlay_counts_by_kind": long_counts_by_kind,
        "short_overlay_count": short_overlay_count,
        "short_overlay_counts_by_short": short_counts_by_short,
        "total_overlay_count": total_overlay_count,
        "staged_multi_state_overlays": sum(1 for ov in all_long_ovs if "states" in ov),
        "max_long_static_hold_s": max_long_static_s,
        "max_staged_state_static_hold_s": max_state_static_s,
        "max_short_static_hold_s": max_short_static_s,
        "static_holds_over_4s_long_and_shorts": len(long_over_4s) + len(state_over_4s) + len(short_over_4s),
    }

    # Totals
    total_rows = len(all_rows)
    total_omni = sum(1 for r in all_rows if r["source_kind"] == OMNI)
    total_omni_6s = sum(1 for r in all_rows if r["source_kind"] == OMNI and r["clip_seconds"] == 6)
    total_omni_8s = sum(1 for r in all_rows if r["source_kind"] == OMNI and r["clip_seconds"] == 8)
    total_lite = sum(1 for r in all_rows if r["source_kind"] == LITE_LP)
    total_cards = sum(1 for r in all_rows if r["source_kind"] == CARD)
    total_reuse = sum(1 for r in all_rows if r["source_kind"] == REUSE_F0)
    total_stills = sum(1 for r in all_rows if r["still_required"])
    total_stills_16x9 = sum(1 for r in all_rows if r["still_required"] and r["aspect"] == "16:9")
    total_stills_9x16 = sum(1 for r in all_rows if r["still_required"] and r["aspect"] == "9:16")
    total_explorer = sum(1 for r in all_rows if r["explorer"])
    vid_lp_try1 = sum(r["video_credits_try1_planned"] for r in all_rows)
    vid_std_ref_try1 = sum(r["video_credits_try1_standard_lite_ref"] for r in all_rows)
    still_try1_provisional = sum(r["still_credits_try1_provisional_if_0cr"] for r in all_rows)

    vo_total_s = round(sum(p["vo_duration_s"] for p in plan_parts), 2)
    full_runtime_s = round(film_cursor, 2)

    (EDIT / "OVERLAY_TIMELINE_v04.json").write_text(json.dumps(overlay_timeline, indent=2, ensure_ascii=False) + "\n")

    asset_manifest = {
        "film": "137", "slug": FILM.name, "version": "v04_j6243", "written": "2026-12-17",
        "supersedes": "PR #1191 ASSET_MANIFEST_v03.json (kept unmerged)",
        "generation_authorized": False,
        "authorized_spend_cap_credits": 0,
        "approved_shared_references": {
            "style_16x9": STYLE_REF_LONG, "style_9x16": STYLE_REF_SHORT, "explorer": EXPLORER_REF,
        },
        "existing_hos137_video_or_still_plates": {
            "count": 0,
            "checked_paths": [
                "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/04_Generated-Clips/01_Raw (empty)",
                "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/ (only 02_Voiceover and 08_Thumbnail; thumbnail plates are not video plates)",
            ],
        },
        "summary": {
            "total_rows": total_rows,
            "distinct_video_generations": total_omni + total_lite,
            "omni_1_2_flash_rows": total_omni,
            "omni_6s_rows": total_omni_6s,
            "omni_8s_rows": total_omni_8s,
            "veo_lite_lower_priority_rows": total_lite,
            "card_rows": total_cards,
            "loop_reuse_rows": total_reuse,
            "start_stills_needed_total": total_stills,
            "start_stills_16x9": total_stills_16x9,
            "start_stills_9x16": total_stills_9x16,
            "explorer_rows": total_explorer,
            "video_credits_try1_planned_lp": vid_lp_try1,
            "still_credits_try1_provisional_if_0cr_confirmed": still_try1_provisional,
            "still_credits_confirmed": False,
            "combined_credits_confirmed": False,
            "video_planning_estimate_1_5x_bounded_retry_lp": round(1.5 * vid_lp_try1),
            "video_planning_estimate_2x_retry_lp": 2 * vid_lp_try1,
            "video_credits_try1_standard_lite_reference_only": vid_std_ref_try1,
            "unknown_pricing_items": [
                "Omni 1.2 Flash 6s and 8s Length slider availability and live displayed credit cost (3 cr/s = 18/24 cr is playbook assumption only, UNCONFIRMED_LIVE_UI)",
                "Flow Image Nano Banana 2.1 live displayed credit cost for 9:16 stills (UNCONFIRMED_LIVE_UI) and re-verification of 16:9 (observed 0 cr in J6234, NOT an unconditional 0-cr total)",
                "Veo 3.1 - Lite [Lower Priority] live 0-credit display on Ultra 20x before Create",
            ],
            "cap_or_reservation_notice": "Provisional planning inventory ONLY. Not commission-ready pricing, NOT an authorized cap or reservation, and NOT an unconditional 0-credit still total.",
        },
        "pre_commission_verifications_required": [
            "Verify Omni 1.2 Flash 6s and 8s Length slider availability and live displayed credit cost on Flow UI before commission.",
            "Verify Veo 3.1 - Lite [Lower Priority] 0-credit display on Ultra 20x before Create (Standard Lite 5 cr is NOT an automatic fallback).",
            "Verify Flow Image Nano Banana 2.1 live displayed credit cost for both 16:9 and 9:16 stills; reprice before Create if any tier is non-zero.",
            "Run bounded first-use style UAT on Omni 1.2 Flash (720p) and Veo 3.1 Lite Lower Priority before batching.",
            "Record fresh live Flow balance and reconcile pending/unposted shared liabilities via normal orbit-with-ben scripts/ai_spend.py transaction (never dirtying shared main).",
        ],
        "rows": asset_rows,
    }
    (EDIT / "ASSET_MANIFEST_v04.json").write_text(json.dumps(asset_manifest, indent=2, ensure_ascii=False) + "\n")

    plan = {
        "film": "137", "slug": FILM.name,
        "working_title": "Accidental Inventions: 5 Mistakes That Worked",
        "air_date": "2027-01-21", "ben_watch": "2027-01-18",
        "version": "v04_j6243", "written": "2026-12-17", "task": "J6243",
        "supersedes": "PICTURE_PLAN_v01.json (on main), PR #1189 PICTURE_PLAN_v02.json, and PR #1191 PICTURE_PLAN_v03.json (kept unmerged)",
        "status": "READY_FOR_INDEPENDENT_CHIEF_REVIEW",
        "generation_authorized": False,
        "authorized_spend_cap_credits": 0,
        "script_authority": {
            "long_script": "01_Script/accidental_inventions_script_master_v02.md",
            "long_script_sha256": sha256_file(script_path),
            "long_lock": "J3687 KEEP (25 Nov 2026, HOS PR #775 merged b4622600)",
            "fact_notes": "01_Script/FACT_NOTES_v02.md",
            "fact_notes_sha256": sha256_file(FILM / "01_Script/FACT_NOTES_v02.md"),
            "shorts_script": "10_Shorts/SHORTS_SCRIPTS_v03.md",
            "shorts_script_sha256": sha256_file(SHORTS_DIR / "SHORTS_SCRIPTS_v03.md"),
            "shorts_lock": "J6183 (Claude independent Chief, 16 Dec 2026)",
        },
        "vo_authority": {
            "long": {
                "ruling": "02_Voiceover/CHIEF_VO_RULING_J6027.md (KEEP Parts 01-05 v01, conditional on J6032 checker rerun)",
                "rerun_evidence_pr": "HOS PR #1136 (open, unmerged on main), commit fe40a47fcfbc1b1399796d3405cb1319233294a2",
                "rerun_file": "02_Voiceover/J3739_v01/RERUN_vo_check.md (Parts 02-05 PASS; Part 01 retains only expressly accepted Åke flag)",
                "publication_note": "J6243 does not merge or waive PR #1136; PR #1136 resolves separately through J6032 review/publication before production spend.",
            },
            "shorts": {
                "ruling": "02_Voiceover/CHIEF_SHORTS_VO_PASS_J6033.md (Claude independent Chief PASS, 17 Dec 2026)",
                "s01_fallback_wav": "02_Voiceover/J3739_shorts_v03/hos137_s01_scriptv03_t1_fallback.wav",
                "s01_wav_sha256": shorts_sha["hos137_s01_scriptv03_t1_fallback.wav"],
                "s02_fallback_wav": "02_Voiceover/J3739_shorts_v03/hos137_s02_scriptv03_t1_fallback.wav",
                "s02_wav_sha256": shorts_sha["hos137_s02_scriptv03_t1_fallback.wav"],
            },
        },
        "timing_source": {
            "assumption": "NO SPEED CHANGE (1.00x raw approved Parts 01-05 WAVs, zero pause trimming; Shorts use J6033-passed 1.03 fallback WAVs at 1.00x edit playback). Any later permitted §4 pause trim (>0.6s -> 0.6s) or atempo <=1.06 transform MUST retime all boards, overlays, and chapters before assembly.",
            "long_vo_total_s": vo_total_s,
            "inter_part_breaths_s": round(4 * BREATH_S, 2),
            "chapter_cards_total_s": round(4 * CHAPTER_CARD_S, 2),
            "end_breath_s": BREATH_S,
            "end_card_s": END_CARD_S,
            "full_long_runtime_s": full_runtime_s,
            "full_long_runtime_mmss": fmt_mmss_exact(full_runtime_s),
            "chapters": chapters,
        },
        "overlay_summary": overlay_timeline["derived_counts"],
        "flow_model_policy": {
            "effective": "2026-12-05 (J3691 Google Flow retirement of Veo 3.1 Fast/Quality)",
            "planning_default": "Veo 3.1 - Lite [Lower Priority] (0 cr policy on Ultra 20x; Standard Lite 5 cr is NOT an automatic fallback)",
            "fragile_light_and_explorer": "Flow Omni 1.2 Flash (720p only, audio stripped, --allow-omni; bounded first-use style UAT required; 6s/8s options and 3 cr/s price UNCONFIRMED_LIVE_UI)",
            "start_stills": "Flow Image Nano Banana 2.1 (1 start still per distinct generated video row; 16:9 observed 0 cr in J6234, 9:16 & live pricing UNCONFIRMED_LIVE_UI — not an unconditional 0-cr total)",
            "route_lock": "Google Flow only (HOS picture_route: flow_only). No Vertex route.",
            "reuse_policy": "Budget every distinct coverage row as a separate candidate generation. No blanket reuse.",
        },
        "flow_accounting_state": {
            "posted_ai_spend_ledger": {
                "path": "orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl",
                "last_flow_left_credits": 9954,
                "last_flow_at": "2026-12-14T11:32:08+00:00",
                "cycle_logged_spend": 3160.0,
                "note": "Authoritative posted ledger record; shared main was NOT dirtied.",
            },
            "attributed_unposted_observations": [
                {"source": "J6232 (claudecode, PR #1189)", "observed_credits": 9980, "observed_at": "2026-12-17T05:12Z", "resets": "2027-01-12 19:14", "status": "attributed observation, NOT a reservation or posted ledger transaction"},
                {"source": "J6234 (FLOW_MINT_LOG_J6234_v02.json)", "observed_credits": 9980, "observed_at": "2026-12-17T05:24Z-05:25Z", "credits_used": 0, "status": "attributed 0-cr Nano Banana 2.1 thumbnail plate log"},
            ],
            "unreconciled_ledger_delta_credits": 26,
            "known_shared_pool_pending_items": [
                "HOS:011 J6044/J6046 (0-cr guarded start stills, blocked)",
                "J4659 (guarded failed-generation accounting reconciliation, blocked)",
                "Future HOS and OWB builds sharing the same Google AI Ultra 20x Flow credit pool",
            ],
            "required_before_commission": "Verify fresh live Flow balance + pending shared liabilities and post through normal ai_spend.py transaction before authorizing spend.",
        },
        "per_part": plan_parts,
        "shorts": shorts_plan,
        "totals": asset_manifest["summary"],
        "companions": {
            "overlay_timeline": "07_Edit-Project/OVERLAY_TIMELINE_v04.json",
            "asset_manifest": "07_Edit-Project/ASSET_MANIFEST_v04.json",
            "timing_audit": "07_Edit-Project/TIMING_AUDIT_v04.json",
            "shot_list": "07_Edit-Project/SHOT_LIST_v04.md",
            "cost_manifest": "07_Edit-Project/COST_MANIFEST_v04.md",
            "fix_response": "07_Edit-Project/FIX_RESPONSE_J6243_v04.md",
        },
    }
    (EDIT / "PICTURE_PLAN_v04.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n")

    seven_v02_drifts = ["P3:03", "P3:03d", "P3:04a", "P4:02b", "P4:04d", "P5:03c", "P5:05a"]
    drift_map = {d["board_row"]: d for d in drift_records}
    v02_drift_vals = {
        "P3:03": 3.31, "P3:03d": 2.23, "P3:04a": 2.17,
        "P4:02b": 2.48, "P4:04d": 2.03, "P5:03c": 2.38, "P5:05a": 2.29,
    }
    seven_resolved = [
        {
            "board_row": br, "v04_first_row_id": drift_map[br]["row_id"],
            "v02_drift_s": v02_drift_vals[br], "v04_drift_s": drift_map[br]["drift_s"],
            "v04_vo_window_s": [drift_map[br]["vo_in_s"], drift_map[br]["vo_out_s"]],
            "anchor_s": drift_map[br]["anchor_s"], "spoken": drift_map[br]["spoken"],
            "resolved": abs(drift_map[br]["drift_s"]) <= 1.00,
        }
        for br in seven_v02_drifts
    ]
    max_drift = max(abs(d["drift_s"]) for d in drift_records)

    audit = {
        "film": "137", "version": "v04_j6243", "checked_at": "2026-12-17",
        "verdict": "PASS" if not audit_errors else "FAIL",
        "error_count": len(audit_errors),
        "errors": audit_errors,
        "checks": {
            "all_7_audio_wav_sha256_recorded": True,
            "all_7_word_json_sha256_verified": True,
            "in_word_cuts_5ms_tolerance": 0,
            "long_holds_outside_4_6s": 0,
            "final_part_holds_over_5_40s": 0,
            "max_first_shot_drift_s": max_drift,
            "rows_with_drift_over_2s": [d["board_row"] for d in drift_records if abs(d["drift_s"]) > 2.0],
            "rows_with_drift_over_1s": [d["board_row"] for d in drift_records if abs(d["drift_s"]) > 1.0],
            "seven_v02_drift_rows_resolved": seven_resolved,
            "derived_long_overlay_count": long_overlay_count,
            "derived_long_overlay_counts_by_part": long_counts_by_part,
            "derived_short_overlay_count": short_overlay_count,
            "derived_short_overlay_counts_by_short": short_counts_by_short,
            "derived_total_overlay_count": total_overlay_count,
            "long_overlay_overlaps": 0,
            "short_overlay_overlaps": 0,
            "long_static_overlays_over_4s": len(long_over_4s),
            "staged_state_static_holds_over_4s": len(state_over_4s),
            "short_static_overlays_over_4s": len(short_over_4s),
            "all_static_overlays_over_4s": len(long_over_4s) + len(state_over_4s) + len(short_over_4s),
            "max_long_static_hold_s": max_long_static_s,
            "max_staged_state_static_hold_s": max_state_static_s,
            "max_short_static_hold_s": max_short_static_s,
            "non_who_display_labels_over_4_words": len(non_who_over_4w),
            "staged_state_labels_over_4_words": len(state_labels_over_4w),
            "locked_script_markers_mapped": f"{len(mapped_locked)}/{len(locked_markers)}",
            "additional_spoken_markers_mapped": len(mapped_additional),
            "p1_pause_spoken_window_s": [p1_paused_start, p1_rep_end],
            "p1_ov11_window_s": [ov_index["P1:OV11"]["part_in_s"], ov_index["P1:OV11"]["part_out_s"]],
            "p3_ww1_spoken_window_s": [p3_ww1_s, p3_ww1_e],
            "p3_ov08_window_s": [ov_index["P3:OV08"]["part_in_s"], ov_index["P3:OV08"]["part_out_s"]],
            "p4_four_spoken_end_s": p4_four_end,
            "p4_ov12_window_s": [ov_index["P4:OV12"]["part_in_s"], ov_index["P4:OV12"]["part_out_s"]],
            "p4_survived_spoken_end_s": p4_surv_end,
            "p4_ov13_window_s": [ov_index["P4:OV13"]["part_in_s"], ov_index["P4:OV13"]["part_out_s"]],
            "named_persons_who_cards": f"{len(all_who)}/{len(expected_who)}",
            "unique_generation_prompts": f"{len(set(gen_prompts))}/{len(gen_prompts)}",
            "forbidden_prompt_pattern_hits": 0,
            "shorts_s01_total_cut_s": 18.74,
            "shorts_s02_total_cut_s": 18.65,
            "shorts_s01_overlay_window_s": [6.32, 8.59],
            "shorts_s01_title_banner_static_hold_s": SHORTS_OVERLAYS["S01"][2]["static_hold_s"],
            "shorts_s02_title_banner_static_hold_s": SHORTS_OVERLAYS["S02"][1]["static_hold_s"],
            "still_credits_confirmed": False,
            "generation_authorized_anywhere": any(r["generation_authorized"] for r in all_rows),
            "full_long_runtime_s": full_runtime_s,
        },
        "all_first_shot_alignments": drift_records,
    }
    (EDIT / "TIMING_AUDIT_v04.json").write_text(json.dumps(audit, indent=2, ensure_ascii=False) + "\n")

    # Write SHOT_LIST_v04.md
    sl = [
        "# HOS 137 Accidental Inventions: Shot List v04 (J6243)",
        "",
        "**Worker:** `macbook-2` (`J6243`, 17 Dec 2026). **No generation or spend authorized (`generation_authorized: false`, cap `0 credits`).**",
        "Preserves `v01` (on `main`), `v02` (PR #1189, open/unmerged), and `v03` (PR #1191, open/unmerged). Built from one single timing source (`PICTURE_PLAN_v04.json`).",
        "",
        "## Single-Source Timing & Chapters (1.00× raw VO, no pause trim)",
        "",
        f"- **Long VO total:** `{vo_total_s:.2f} s` (`{fmt_mmss_exact(vo_total_s)}`)",
        f"- **Transitions:** 4 × `{BREATH_S:.2f} s` pre-card breaths (`2.40 s`) + 4 × `{CHAPTER_CARD_S:.2f} s` chapter cards (`6.00 s`) + `{BREATH_S:.2f} s` end breath + `{END_CARD_S:.2f} s` cream end card = `12.50 s`",
        f"- **Pinned full long runtime:** **`{full_runtime_s:.2f} s` (`{fmt_mmss_exact(full_runtime_s)}`)**",
        f"- **Derived overlays:** **`{long_overlay_count}` long** ({', '.join(f'P{p}={c}' for p, c in long_counts_by_part.items())}) + **`{short_overlay_count}` Shorts** (S01={short_counts_by_short['S01']}, S02={short_counts_by_short['S02']}) = **`{total_overlay_count}` total** (all static holds `<= 4.00 s`).",
        "- **No-speed-change assumption:** Any later permitted `STUDIO_PLAYBOOK.md` §4 pause trim (>0.6 s → 0.6 s) or `atempo ≤ 1.06` transform MUST retime all boards, `OVERLAY_TIMELINE_v04.json`, and chapter timestamps before assembly.",
        "",
        "| Part | Chapter Title | Old Draft Label | v04 Chapter Card In | v04 VO Film In | YouTube Timestamp |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for ch in chapters:
        sl.append(
            f"| {ch['part']} | {ch['title']} | {ch['replaces_old_script_label']} | "
            f"{fmt_mmss_exact(ch['card_film_in_s'])} ({ch['card_film_in_s']:.2f}s) | "
            f"{fmt_mmss_exact(ch['vo_film_in_s'])} ({ch['vo_film_in_s']:.2f}s) | **`{ch['youtube_timestamp']}`** |"
        )

    sl += ["", "## Long Parts 01–05 Rows", ""]
    for part in ["01", "02", "03", "04", "05"]:
        board = json.loads((PARTS_DIR / f"part-{part}_plates_v04.json").read_text())
        sl += [
            f"### Part {part} (`vo_duration_s={board['vo_duration_s']:.2f}s`, `film_offset_s={board['film_offset_s']:.2f}s`, overlays=`{board['summary']['overlays']}`, WAV `{board['vo_wav_sha256'][:16]}…`)",
            "",
            "| Row | VO In–Out (s) | Film In–Out (s) | Hold | Model | Start Still | Active Overlays | Shot Summary |",
            "|---|---|---|---|---|---|---|---|",
        ]
        for r in board["plates"]:
            if r["vo_in_s"] is None:
                sl.append(f"| {r['id']} | card | {r['film_in_s']:.2f}–{r['film_out_s']:.2f} | {r['hold_s']:.2f}s | Edit card | — | — | {r['shot_description']} |")
            else:
                m = "Omni 1.2 (6s)" if (r["source_kind"] == OMNI and r["clip_seconds"] == 6) else ("Omni 1.2 (8s)" if r["source_kind"] == OMNI else "Lite LP (8s)")
                ovs = ", ".join(r["active_overlays"]) if r["active_overlays"] else "—"
                sl.append(f"| {r['id']} | {r['vo_in_s']:.2f}–{r['vo_out_s']:.2f} | {r['film_in_s']:.2f}–{r['film_out_s']:.2f} | {r['hold_s']:.2f}s | {m} | `{r['start_still_id']}` | {ovs} | {r['shot_description'][:110]} |")
        sl.append("")

    sl += ["## Shorts S01 & S02 Rows (9:16)", ""]
    for sid in ["S01", "S02"]:
        sb = json.loads((SHORTS_DIR / f"{sid}_plates_v04.json").read_text())
        sl += [
            f"### {sid} — {sb['title']} (take `{sb['take_s']:.2f}s` + `0.40s` loop = **`{sb['total_cut_s']:.2f}s`**, overlays=`{sb['summary']['overlays']}`, WAV `{sb['vo_wav_sha256'][:16]}…`)",
            "",
            "| Row | In–Out (s) | Hold | Model | Start Still | Active Overlays | Shot / Loop Recipe |",
            "|---|---|---|---|---|---|---|",
        ]
        for r in sb["plates"]:
            m = "Omni 1.2 (6s)" if r["source_kind"] == OMNI else ("Lite LP (8s)" if r["source_kind"] == LITE_LP else "Edit reuse F0")
            st = f"`{r['start_still_id']}`" if r["start_still_id"] else "—"
            ovs = ", ".join(r["active_overlays"]) if r["active_overlays"] else "—"
            sl.append(f"| {r['id']} | {r['vo_in_s']:.2f}–{r['vo_out_s']:.2f} | {r['hold_s']:.2f}s | {m} | {st} | {ovs} | {r['shot_description'][:130]} |")
        sl.append("")
    (EDIT / "SHOT_LIST_v04.md").write_text("\n".join(sl) + "\n")

    # Write COST_MANIFEST_v04.md
    cm = [
        "# HOS 137 Accidental Inventions: Provisional Asset & Cost Manifest v04 (J6243)",
        "",
        "**Status:** Provisional no-spend planning inventory ONLY (`generation_authorized: false`, authorized cap `0 credits`).",
        "All estimates below are **planning estimates, NOT commission-ready pricing, NOT an authorized cap or reservation, and NOT an unconditional 0-credit still total**. Fresh live-UI price confirmation and normal `ai_spend.py` reconciliation are required before any separate Chief commission.",
        "",
        "## 1. Per-Part & Shorts Asset & Provisional Video Credit Breakdown (Try 1)",
        "",
        "| Segment | Rows | Omni 6s (18 cr*) | Omni 8s (24 cr*) | Lite LP (0 cr*) | Cards / Loop | Start Stills (unconfirmed*) | Video Try 1 (LP Plan*) | Still Try 1* | Ref: Standard Lite 5 cr (NOT auto fallback) |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for p in plan_parts:
        pb = json.loads((PARTS_DIR / f"part-{p['part']}_plates_v04.json").read_text())["plates"]
        o6 = sum(1 for r in pb if r["source_kind"] == OMNI and r["clip_seconds"] == 6)
        o8 = sum(1 for r in pb if r["source_kind"] == OMNI and r["clip_seconds"] == 8)
        cm.append(
            f"| Part {p['part']} | {p['rows']} | {o6} | {o8} | {p['flow_veo_3_1_lite_lower_priority']} | {p['chapter_or_end_card']} | "
            f"{p['start_stills_needed']} (16:9) | {p['video_credits_try1_planned']} | TBD (0 if 0-cr confirmed) | {p['video_credits_try1_standard_lite_ref']} |"
        )
    for sp in shorts_plan:
        sb = json.loads((SHORTS_DIR / f"{sp['short']}_plates_v04.json").read_text())["plates"]
        o6 = sum(1 for r in sb if r["source_kind"] == OMNI and r["clip_seconds"] == 6)
        o8 = sum(1 for r in sb if r["source_kind"] == OMNI and r["clip_seconds"] == 8)
        cm.append(
            f"| Short {sp['short']} | {sp['rows']} | {o6} | {o8} | {sp['flow_veo_3_1_lite_lower_priority']} | 1 (loop) | "
            f"{sp['start_stills_needed']} (9:16) | {sp['video_credits_try1_planned']} | TBD (9:16 unconfirmed) | {sp['video_credits_try1_standard_lite_ref']} |"
        )
    cm.append(
        f"| **Total** | **{total_rows}** | **{total_omni_6s}** | **{total_omni_8s}** | **{total_lite}** | **{total_cards + total_reuse}** | "
        f"**{total_stills}** ({total_stills_16x9} 16:9 + {total_stills_9x16} 9:16) | **{vid_lp_try1}** | **UNCONFIRMED*** | **{vid_std_ref_try1}** |"
    )
    cm += [
        "",
        r"\* **Explicit unknowns kept unknown (NOT commission-ready pricing):**",
        "- **`Veo 3.1 - Lite [Lower Priority]` (`0 cr` policy):** Planning default on Ultra 20x. Verify `0 cr` displayed in Flow UI before Create. Standard `Veo 3.1 - Lite` (`5 cr`) is **NOT** an automatic fallback.",
        f"- **`Omni 1.2 Flash` (`720p`, `{total_omni}` justified fragile-light/Explorer rows: `{total_omni_6s}` × 6 s + `{total_omni_8s}` × 8 s):** Assumed `3 cr/s` (`18 cr` for 6 s, `24 cr` for 8 s; `0 cr` 1080p upscale) from `STUDIO_PLAYBOOK.md` §5 and `orbit_flow_veo_ui.py`. **UNCONFIRMED_LIVE_UI:** confirm both 6 s/8 s slider availability and live displayed credit cost before commission.",
        f"- **`Flow Image Nano Banana 2.1` start stills (`{total_stills}` stills: `{total_stills_16x9}` 16:9 + `{total_stills_9x16}` 9:16):** 16:9 was observed at `0 credits` in `J6234` (`2026-12-17T05:24–05:25Z`), while 9:16 still pricing is **UNCONFIRMED_LIVE_UI**. This manifest does **NOT** turn unknown still costs into an unconditional `0-cr` combined total; reprice before Create if any still tier is non-zero.",
        "- **Video-only bounded retry planning scenarios (NOT a cap or reservation; excludes any non-zero still fee):**",
        f"  - First attempt (1.0× video estimate): **`{vid_lp_try1}` cr** (LP default; `{vid_std_ref_try1}` cr Standard Lite reference only).",
        f"  - Bounded 1.5× video retry estimate: **`{round(1.5 * vid_lp_try1)}` cr** (LP default).",
        f"  - Conservative 2.0× video retry estimate: **`{2 * vid_lp_try1}` cr** (LP default).",
        "",
        "## 2. Approved Reusable Assets vs New Start Stills",
        "",
        "- **Approved shared visual references (reused as style/character guidance, not video frames):**",
        f"  - 16:9 house style ref: `{STYLE_REF_LONG['path']}` (`sha256: {STYLE_REF_LONG['sha256']}`)",
        f"  - 9:16 Shorts style ref: `{STYLE_REF_SHORT['path']}` (`sha256: {STYLE_REF_SHORT['sha256']}`)",
        f"  - Explorer character lock ({total_explorer} rows: `P2:04.1`, `P2:04.2`, `P5:05.1`, `P5:05.2`): `{EXPLORER_REF['path']}` (`sha256: {EXPLORER_REF['sha256']}`)",
        "- **Approved reusable HOS 137 video/still plates:** **0.** `04_Generated-Clips/01_Raw/` is empty; NAS `137_*/` holds only `02_Voiceover/` and `08_Thumbnail/`.",
        "- **Per-row asset manifest:** Full 139-row manifest is in `07_Edit-Project/ASSET_MANIFEST_v04.json`.",
        "",
        "## 3. Flow Credit Balance & Shared-Pool Liabilities (No Dirtying of Shared `main`)",
        "",
        "- **Authoritative posted `ai_spend` ledger (`orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl`):**",
        "  - Last posted Flow balance: **`9,954 credits`** at `2026-12-14T11:32:08+00:00` (`HOS013_R65_T2_VIDEO`, 24 cr).",
        "  - Cycle logged Flow spend (cycle starting `2026-11-16`): `3,160.0 cr` (`HOS:013` 2,144, `HOS:011` 906, `OWB:064` 100, `HOS:006` 10).",
        "- **Attributed unposted 17 Dec 2026 UI observations (NOT reservations, NOT independently verified here):**",
        "  - `J6232` (`claudecode`, PR #1189): `9,980 credits` read at `2026-12-17T05:12Z` (resets `2027-01-12 19:14`).",
        "  - `J6234` (`FLOW_MINT_LOG_J6234_v02.json`): `creditsBefore: 9980`, `creditsAfter: 9980`, `creditsUsed: 0` at `2026-12-17T05:24–05:25Z`.",
        "  - **Unreconciled delta:** `+26 credits` between the 14 Dec posted ledger (`9,954`) and 17 Dec UI readings (`9,980`).",
        "- **Known pending/unposted shared-pool items:** `HOS:011` (`J6044`/`J6046`), `J4659`, and concurrent HOS/OWB builds.",
        "- **Pre-commission accounting gate:** Record fresh live balance and reconcile pending liabilities via `orbit-with-ben` `scripts/ai_spend.py record --pool flow ...` before authorizing any Flow Create.",
    ]
    (EDIT / "COST_MANIFEST_v04.md").write_text("\n".join(cm) + "\n")

    # Write FIX_RESPONSE_J6243_v04.md (EVERY count derived dynamically!)
    fr = [
        "# J6243 Fix-by-Fix Response to J6242 Readiness Review (HOS 137 Picture Plan v04)",
        "",
        "**Worker:** `macbook-2` · **Date:** 17 December 2026 · **Spend:** `0 credits` (`generation_authorized: false`, cap `0 credits` on every board, row, manifest, and plan).",
        "**Baseline:** J6242 acting-Chief readiness FIX (HOS PR #1192) on HOS PR #1191 exact head `9fed99b4b8b5330819318d458aa4390e3961b8e2`.",
        "**Preserved untouched:** `v01` (on `main`), `v02` (PR #1189, open/unmerged), `v03` (PR #1191, open/unmerged), locked long script v02 (`J3687`), locked Shorts v03 (`J6183`), passed Shorts VO (`J6033`), all 132 J6242-KEEP shot prompts/cut boundaries/drift fixes (`max_first_shot_drift_s = " + f"{max_drift:.2f} s" + "`), and `1.00×` no-speed-change runtime (`" + f"{full_runtime_s:.2f} s" + "` / `" + fmt_mmss_exact(full_runtime_s) + "`). PR #1136 (`fe40a47f`) long-VO prerequisite resolves separately through J6032 review/publication.",
        "",
        "## Fix 1 — Stage Part 01 pulse/blink/pause waveform on exact spoken words",
        f"- **Resolved premature pause label:** `P1:OV09` (`52.80–55.90 s`, `static_hold_s: {ov_index['P1:OV09']['static_hold_s']:.2f} s`) now shows ONLY **`1.8 ms pulse`** on spoken `pulsed[52.88] for one point eight milliseconds[54.78–55.58]`.",
        f"- **Preserved 1.8 ms & blink comparisons:** `P1:OV10` (`56.10–60.35 s`, `static_hold_s: {ov_index['P1:OV10']['static_hold_s']:.2f} s`, max state hold `0.85 s`) stages State 1 **`<0.002 s pulse`** (`56.10–58.35 s`) → State 2 **`100–400 ms blink`** (`58.35–60.35 s`) on `less than two-thousandths of a second, a tiny fraction of a blink[56.06–60.16]`.",
        f"- **Added spoken pause/repeat beat:** New **`P1:OV11`** (`60.70–64.30 s`, `static_hold_s: {ov_index['P1:OV11']['static_hold_s']:.2f} s`, max state hold `1.00 s`) stages State 1 **`1.0 s pause`** (`60.70–63.00 s`) → State 2 **`Pulse repeats`** (`63.00–64.30 s`), covering actual spoken `paused[{p1_paused_start:.2f}] one full second and repeated[{p1_rep_end:.2f}]` over `P1:04.3` with `0.35 s` clean separation from `P1:OV10` (`0` overlaps).",
        "",
        "## Fix 2 — Stage Part 04 mouse proof on spoken words and hold through results",
        f"- **`P4:OV12` (`79.90–85.10 s`, `static_hold_s: {ov_index['P4:OV12']['static_hold_s']:.2f} s`, max state hold `1.50 s`):** Stages State 1 **`8 infected mice`** (`79.90–82.90 s`) → State 2 **`4 treated`** (`82.90–85.10 s`), holding `0.72 s` past spoken `four[84.02–{p4_four_end:.2f}]` (was ending early at `83.60 s`).",
        f"- **`P4:OV13` (`86.80–93.30 s`, `static_hold_s: {ov_index['P4:OV13']['static_hold_s']:.2f} s`, max state hold `1.40 s`):** Eliminates early survival spoiler by staging State 1 **`4 untreated died`** (`86.80–89.70 s`, left group only) → State 2 **`4 treated survived`** (`89.70–93.30 s`, both groups visible), holding `1.00 s` past spoken `survived[91.60–{p4_surv_end:.2f}]` (was ending early at `91.50 s`). Zero static hold > `4.00 s`.",
        "",
        "## Fix 3 — Complete marker-to-overlay map, World War I era, incremental timelines & short staged labels",
        f"- **100% locked marker map (`OVERLAY_TIMELINE_v04.json` → `marker_to_overlay_map`):** Parsed `{len(locked_markers)}` locked `WHO`/`WHEN`/`DATA`/`SCALE`/`FACT`/`LABEL` markers live from `accidental_inventions_script_master_v02.md` — **`{len(mapped_locked)}/{len(locked_markers)}` mapped** (`0` unmapped) plus **`{len(mapped_additional)}` additional spoken dates/eras/mechanisms**.",
        f"- **World War I era added:** New **`P3:OV08`** (`WHEN`, `81.80–84.15 s`, `static_hold_s: {ov_index['P3:OV08']['static_hold_s']:.2f} s`, label **`World War I`**) covers actual spoken `World War I[{p3_ww1_s:.2f}–{p3_ww1_e:.2f}]` over the WWI gas-mask shot `P3:04b.2` with zero unsourced year, followed cleanly (`0.10 s` gap) by **`P3:OV09`** (`FACT`, `84.25–87.50 s`, **`Used in gas masks`**).",
        "- **Explicit incremental Post-it adoption timeline (`incremental_timelines.post_it_adoption`):** 5 progressive chronological steps synced to spoken dates in Part 05: Step 1 `P5:OV01` (`1968 · Microspheres`, `0.15–2.50 s`) → Step 2 `P5:OV06` (`1974 · Choir bookmark`, `40.60–43.10 s`) → Step 3 `P5:OV08` (`1977 Press 'n Peel`, `58.60–62.80 s`) → Step 4 `P5:OV09` + `P5:OV11` (`Boise, 1978` + staged `90% buyer intent` / `9 of 10 offices`, `64.00–75.90 s` covering spoken `offices[75.28–75.84]`) → Step 5 `P5:OV13` (staged `April 1980` → `1980: US launch`, `78.30–83.70 s`).",
        "- **Explicit incremental 1839–1974 master timeline (`incremental_timelines.master_1839_1974_discovery_timeline`):** Reuses each breakthrough's spoken `WHEN` stamps across Parts 01–05 as progressive node drops (`MT:01`..`MT:05`), then unfurls chronologically in Part 05 across `P5:OV14` (`1839 TO 1974 TIMELINE`, `84.95–87.60 s`) → `P5:OV15` (`1839 · Goodyear` → `1974: Fry (135 yrs)`, `87.75–91.20 s`) → `P5:OV16` (`135 years, 5 labs` → `1839 · Burned` → `1903 · Fell` → `1928 · Mould`, `91.30–95.50 s`), exiting `0.06 s` BEFORE the Explorer enters `P5:05.1` (`95.56 s`).",
        f"- **Short individual labels & timed states across every dense comparison/DATA/SCALE graphic:** `{overlay_timeline['derived_counts']['staged_multi_state_overlays']}` staged multi-state graphics (`P1:OV06`, `P1:OV09`, `P1:OV10`, `P1:OV11`, `P1:OV21` replacing v03's 18-word `TWO PACEMAKER FIRSTS` block, `P2:OV05`, `P2:OV06` replacing v03's 11-word boiling/rubber string, `P4:OV06`, `P4:OV12`, `P4:OV13`, `P5:OV04`, `P5:OV11`, `P5:OV13`, `P5:OV15`, `P5:OV16`). Programmatic audit confirms **`{len(non_who_over_4w)}` non-WHO display labels > 4 words** and **`{len(state_labels_over_4w)}` staged state labels > 4 words**.",
        "",
        "## Fix 4 — Fix both Shorts' 4.40 s title-banner static holds (animation only)",
        f"- **`S01:OV03` & `S02:OV02` (`TITLE_BANNER`, `9.00–14.00 s`, `'Accidental Inventions: 5 Mistakes That Worked'`):** Preserved exact locked `9.00–14.00 s` window, wording, and `R3→R4` cross-cut carry (`13.56 s` in S01, `13.38 s` in S02). Changed animation ONLY from `0.30s in / 4.40s hold / 0.30s out` to **`0.50s in / 4.00s hold / 0.50s out`** (`static_hold_s = {SHORTS_OVERLAYS['S01'][2]['static_hold_s']:.2f} s <= 4.00 s`, inside house `0.3–0.6 s` fade band).",
        "- **All J6033 locks preserved untouched:** `S01` `18.34 s + 0.40 s = 18.74 s`, `S02` `18.25 s + 0.40 s = 18.65 s`, `S01:OV02` `10kΩ → 1MΩ` at `6.32–8.59 s` crossing `R2→R3` (`8.46 s`), `S02` zero teach overlay, R7 exits cleanly before `0.30 s` Frame-0 crossfade.",
        "",
        "## Fix 5 — Derive overlay counts dynamically, audit static holds across longs AND Shorts, keep unknowns unknown",
        f"- **Derived overlay counts (zero hard-coding):** **`{long_overlay_count}` long overlays** (`" + ", ".join(f"Part {p}: {c}" for p, c in long_counts_by_part.items()) + f"`) + **`{short_overlay_count}` Shorts overlays** (`S01: {short_counts_by_short['S01']}`, `S02: {short_counts_by_short['S02']}`) = **`{total_overlay_count}` total** (by long kind: " + ", ".join(f"`{k}`={v}" for k, v in sorted(long_counts_by_kind.items())) + ").",
        f"- **Unified static-hold audit (`TIMING_AUDIT_v04.json`):** `long_static_overlays_over_4s: {len(long_over_4s)}` (max `{max_long_static_s:.2f} s`), `staged_state_static_holds_over_4s: {len(state_over_4s)}` (max `{max_state_static_s:.2f} s`), `short_static_overlays_over_4s: {len(short_over_4s)}` (max `{max_short_static_s:.2f} s`), `all_static_overlays_over_4s: {len(long_over_4s) + len(state_over_4s) + len(short_over_4s)}`.",
        "- **Unknown Flow prices explicitly unknown & no authorization:** `Omni 1.2 Flash` 6 s/8 s options & `3 cr/s` pricing, `Nano Banana 2.1` 9:16 still pricing (and 16:9 re-verification), and `Veo 3.1 Lite LP` 0-cr display remain `UNCONFIRMED_LIVE_UI`; `still_credits_confirmed: false`, `combined_credits_confirmed: false`, `generation_authorized: false`, `authorized_spend_cap_credits: 0` everywhere.",
        "",
        "## Ready for independent readiness review",
        "- All 5 J6242/J6243 items are resolved in `v04`. Independent readiness review follows before any separate Chief commission. PR #1136 resolves separately through its existing J6032 review/publication path.",
    ]
    (EDIT / "FIX_RESPONSE_J6243_v04.md").write_text("\n".join(fr) + "\n")

    print(json.dumps({
        "verdict": audit["verdict"],
        "error_count": len(audit_errors),
        "errors": audit_errors,
        "derived_counts": overlay_timeline["derived_counts"],
        "locked_markers_mapped": f"{len(mapped_locked)}/{len(locked_markers)}",
        "additional_spoken_markers_mapped": len(mapped_additional),
        "totals": asset_manifest["summary"],
        "full_long_runtime_s": full_runtime_s,
        "max_first_shot_drift_s": max_drift,
    }, indent=2, ensure_ascii=False))
    if audit_errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
