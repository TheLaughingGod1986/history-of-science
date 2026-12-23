# HOS 137 — Non-Maker Check of Rewritten Clip Prompts (`J6867` / `J6875`)

- **Job:** `J6875` (non-maker check of `J6867` worker draft on HOS PR #1263, branch `claudecode/j6867-hos137-row-changes`, head reviewed `7ed5505532daebe968a3b7d7f44efdda56eb86da`)
- **Reviewer:** `gemini` (independent non-maker; `claudecode` wrote `J6867`)
- **Date (UTC):** 2026-12-23
- **Checked against:**
  - `07_Edit-Project/CHIEF_ROW_CHANGES_v01.json` (all 132 rows)
  - `01_Script/accidental_inventions_script_master_v02.md`
  - `01_Script/FACT_NOTES_v02.md`
  - `07_Edit-Project/parts/part-01..05_plates_v04.json` and `10_Shorts/S01..S02_plates_v04.json` (every row's spoken line, timing, Explorer flag, and overlays)
  - `07_Edit-Project/OVERLAY_TIMELINE_v04.json`
  - `07_Edit-Project/PILOT_REVIEW_J6620.md`, `07_Edit-Project/PILOT_DECISION_J6616.md`, and `07_Edit-Project/PICTURE_PLAN_v04.json` / `FLOW_PRICING_LIVE_2026-12-22_J6232.json`
- **Spend & generation:** GBP 0, 0 Flow credits, nothing generated, no Flow browser opened.

---

## Overall Verdict: **FIX BEFORE CHIEF PASS** (6 blocking faults; 126/132 rows clean or edit-notes only)

The rewrite is thorough and catches almost all J6620 failure modes across all 132 v04 Flow rows. Six concrete faults would waste clips, break continuity/rules, or create a model/budget mismatch if generated as written. Everything else in Section 4 is listed as non-blocking edit notes.

---

## 1. Summary of Verified Checks (all 132 rows)

| Check | Result | Detail |
|---|---|---|
| Row coverage | **PASS** | 132/132 v04 Flow rows covered (`part-01`..`part-05`, `S01`, `S02`); 0 missing, 0 extra. The other 7 v04 rows are 5 `chapter_or_end_card` + 2 `reuse_frame0`. Every `hold_s` matches v04 exactly. |
| Handled actions removed | **PASS** | 0 clip prompts ask anyone to pick up, turn over, hand over, tear, peel, pour, stretch, drop, knead, dip, or open/close props. |
| Resistor bands & dial/clock faces | **PASS** | 0 clip prompts ask for resistors, colour bands, dials, clocks, gauges, thermometers, or watch faces (`P2:02a.2` shows only an empty watch chain). |
| Year & place self-contained | **PASS** | 127/127 clip prompts name a year (or `"present-day"`) and place with 0 cross-row `"Same ... as"` references. All inventor ages match `FACT_NOTES_v02.md` (`Greatbatch` late 30s in 1956, `Goodyear` late 30s in 1830s/1839, `Bénédictus` mid-20s in 1903 & early 30s in 1909, `Fleming` late 40s in 1928, `Florey` early 40s in 1940, `Silver` late 20s in 1968, `Fry` early 40s in 1974). |
| One place, one shot | **PASS** | Former multi-scene transitions (`P2:05.3`, `P3:04a`, `P4:04e.1`) cleanly hold one place and year. |
| Orbit / Explorer flags | **PASS** | `No Orbit.` is on all 127 clips; `No Explorer.` is on all 123 non-Explorer clips and omitted only on the 4 Explorer rows (`P2:04.1`, `P2:04.2`, `P5:05.1`, `P5:05.2`). |
| Real names | **FAIL (1 row)** | `P4:04.1` still contains `"Sir William Dunn"` (Fault 1). |
| Motion consistency | **FAIL (2 rows)** | `P3:04b.3` contradicts itself (`drives gently along` + `Nothing in the scene moves`) (Fault 2); `S02:R1` has zero subject motion + `"very slow push-in"` on a 3.16 s Shorts frame-0 hero (Fault 4). |
| Explorer lock & continuity | **FAIL (4 rows)** | `P2:04.1`, `P2:04.2`, `P5:05.1`, `P5:05.2` omit `"The Explorer exactly as the attached character sheet."`, and `P2:04.2` / `P5:05.2` drop `"knitted gloves"` mid-scene (Fault 3). |
| 5 rows moved to `code_graphic` | **FAIL (adjacency / overlap)** | All 5 moves (`P1:04b.1`, `P1:04b.2`, `P5:02c.3`, `S01:R2`, `S02:R2`) target real J6620 failure modes, **but** `P1:04b.1` + `P1:04b.2` create two consecutive full-frame graphics (`9.93 s`) and collide with existing `P1:OV06`/`P1:OV07` (Fault 5); `S01:R2` also overlaps `S01:OV02`. |
| Count & credit math | **ARITHMETIC PASS / MODEL CONFLICT** | At 5 cr/clip across 127 clips: `127 × 5 = 635` first try + `ceil(127/4) = 32 × 5 = 160` retries = **`795` credits** (exact). **However**, per-row `"model"` fields still carry 94 unavailable `flow_veo_3_1_lite_lower_priority` and 33 `flow_omni_1_2_flash` (`+471` cr try-1 delta = `1,106` cr before retries) (Fault 6). |

---

## 2. Blocking Faults (would waste a clip, mislead a viewer, or break a locked gate)

### Fault 1 — `P4:04.1`: Real person's name remains in prompt (`Sir William Dunn`)
- **Spoken:** `"Then, at Oxford's Sir William Dunn School of Pathology,"`
- **Current prompt:** `"1940, the Sir William Dunn School of Pathology, Oxford: ..."`
- **Why it counts:** Breaks the J6620/J6867 rule (*"no real names in any prompt"*) and contradicts `J6867_WIP.md` (*"0 prompts carry a real name"*). `Sir William Dunn` is a real person's full name and risks a Flow prominent-person refusal like `P1:04a.1:t02` (`PILOT_REVIEW_J6620.md` §3).
- **Required fix:** Replace `"the Sir William Dunn School of Pathology, Oxford"` with `"a stone-walled pathology laboratory in Oxford"` (matching `P4:04.2`–`P4:04c.2`).

### Fault 2 — `P3:04b.3`: Direct motion contradiction inside prompt
- **Spoken:** `"gas masks before becoming standard in modern windscreens."`
- **Current prompt:** `"Late 1920s, a tree-lined European avenue: a touring car with a curved laminated windscreen drives gently along in warm afternoon sun. Nothing in the scene moves; only the camera moves. Camera: smooth tracking shot alongside."`
- **Why it counts:** Asking for a car that `"drives gently along"` and immediately saying `"Nothing in the scene moves; only the camera moves"` directly contradicts itself and risks wasting the clip (frozen wheels sliding, or ignoring the lock).
- **Required fix:** Either move the car's motion into the single motion slot (`"The only motion in the scene: the touring car glides gently forward along the avenue."`) OR place the car `"parked beside the kerb on a tree-lined European avenue"` if camera-only motion is desired. *(Bonus historical edit note: `"flat laminated windscreen"` fits late-1920s touring cars better than `"curved"`.)*

### Fault 3 — `P2:04.1`, `P2:04.2`, `P5:05.1`, `P5:05.2`: Missing Explorer character-sheet lock and mid-scene glove continuity drop
- **Current prompts:** All four rows omit the explicit character-sheet lock present in both v04 (`exact match to attached Explorer reference`) and film 128 (`The Explorer exactly as the attached character sheet.`). In addition, `P2:04.1` and `P5:05.1` include `"knitted gloves"`, while the immediately following shots in the exact same scenes (`P2:04.2` in the 1839 Woburn workshop and `P5:05.2` at the studio oak desk) drop `"knitted gloves"`.
- **Why it counts:** `PILOT_REVIEW_J6620.md` §3 specifically credited the pinned Explorer reference (and knitted gloves) for Lite's Explorer identity PASS on `P2:04.1`. Omitting the character-sheet lock risks wasting all four Explorer clips on off-model faces/coats, and dropping gloves mid-scene breaks back-to-back continuity.
- **Required fix:** Restore `"The Explorer exactly as the attached character sheet."` in the tail of all four rows, and include `"knitted gloves"` on `P2:04.2` and `P5:05.2`.

### Fault 4 — `S02:R1`: Zero subject motion + `"very slow push-in"` on Short S02 Frame-0 hero (`3.16 s`)
- **Spoken:** `"One failed glue invented Post-it Notes."` (`3.16 s`, Frame-0 hero of Short `S02`)
- **Current prompt:** `"A warm present-day studio desk: a canary-yellow paper square stuck on the right page of an open cream book, one corner lifted clean. Nothing in the scene moves; only the camera moves. Camera: very slow push-in."`
- **Why it counts:** HOS `Shorts house rules` #1 requires Frame 0 to be `"already moving"`, and `PILOT_DECISION_J6616.md` requires `"visible subject motion in the first second"` (plus `0.3 s` native preroll). In `PILOT_REVIEW_J6620.md` §1/§3, the motionless tail of `S02:R1` under `"very slow push-in"` measured `mean_diff ~0.85` (dead subject stall). Generating a `"Nothing in the scene moves"` + `"very slow push-in"` hero risks failing Shorts Frame-0 motion QA and wasting the clip.
- **Required fix:** Add one safe, non-peeling micro-motion visible in second 0–1 (mirroring `P4:04e.2`): `"The only motion in the scene: the lifted corner of the canary-yellow note flutters gently in a warm breeze."` with `"Camera: slow push-in."` Keep the note stuck firmly on the page with no peeling, floating, or droplets.

### Fault 5 — `P1:04b.1` + `P1:04b.2`: Back-to-back full-frame `code_graphic` rows (`9.93 s`) and duplicate overlay collision
- **Moved rows:** `P1:04b.1` (`5.49 s`, film `31.96–37.45 s`) and `P1:04b.2` (`4.44 s`, film `37.45–41.89 s`) are consecutive rows in `part-01_plates_v04.json`, both moved to `code_graphic`.
- **Why it counts:**
  1. HOS `studio/RULES.md` (*Teach on screen* Gate 6 `MOTION` and *Polish pass* Gate 5 `EXPLAINER`) makes two back-to-back full-frame teach graphics a **hard review-gate FAIL** (*"Never two full-frame teach graphics back to back: a moving plate comes between them"*). Even treated as one continuous graphic (`"Same graphic continues"`), `9.93 s` exceeds the standing `4–6 s` picture-change band.
  2. `OVERLAY_TIMELINE_v04.json` already places `P1:OV06` (`DATA`: `10kΩ vs 1MΩ`, `35.0–39.0 s`, spanning `P1:04b.1`–`P1:04b.2`) and `P1:OV07` (`FACT`: `100× larger resistor`, `39.4–42.2 s`, spanning `P1:04b.2`–`P1:04c.1`) directly over these rows. Rendering the new `code_graphic` (`'10 kΩ'`, `'1 MΩ'`, `'x100'`) underneath `P1:OV06`/`P1:OV07` stacks duplicate text on screen (violating *"one label at a time"*).
- **Required fix (Chief choice):**
  - **Recommended:** Keep `P1:04b.1` (`5.49 s`) as a clean Flow plate (e.g., 1956 Buffalo workbench, an engineer's still hand resting beside an open wooden parts tray with small unbanded brass/bakelite parts — zero colour-banded resistors shown; slow push-in) and make **only `P1:04b.2` (`4.44 s`)** the single animated `code_graphic` (absorbing `P1:OV06` and coordinating `P1:OV07` so no duplicate text stacks). That updates the count to **`128` clips** (`640` first try + `32` retries = **`800` credits** at 5 cr/clip).
  - **Alternative (only by explicit Chief waiver):** If Chief approves one continuous `9.93 s` multi-stage animated graphic spanning `P1:04b.1`–`P1:04b.2`, record the waiver explicitly, require internal animation beats with no static hold `>4.0 s`, and formally supersede `P1:OV06` (plus coordinate `P1:OV07` and `S01:OV02` on `S01:R2`).

### Fault 6 — Per-row `"model"` field conflicts with live Flow availability and the `795`-credit pricing table
- **Current file:** `CHIEF_ROW_CHANGES_v01.json` states `"Where a row is listed here, this wins over the plates."` Yet inside `"rows"`:
  - **94 clip rows** still record `"model": "flow_veo_3_1_lite_lower_priority"` — verified **absent** in live Flow UI on 22 Dec 2026 (`FLOW_PRICING_LIVE_2026-12-22_J6232.json`; `PILOT_DECISION_J6616.md` bars inheriting unavailable Lower Priority labels).
  - **33 clip rows** still record `"model": "flow_omni_1_2_flash"` (v04 try-1 cost: **`636` credits**, i.e., **`+471` credits** over Lite's `165` credits on first try alone -> **`1,106` credits try-1** across 127 clips before retries), while `"count"` prices all 127 clips at `5` cr Lite (`795` cr including retries).
- **Additional `PILOT_REVIEW_J6620.md` caution:** Fragile emissive CRT oscilloscope glow (`P1:01`, `P1:02.1`, `P1:02.2`, `P1:04.1`–`P1:04d`, `P1:05`, `P1:06a.2`, `S01:R1`, `S01:R3`) has **still never been tested on Veo 3.1 - Lite** (`P1:01` and `S01:R1` were dropped before video generation in `J6619`).
- **Required fix:** Align every remaining clip row's `"model"` field to the Chief's chosen execution route before generation:
  - If all-Lite (`5` cr/clip, `795` cr for 127 clips or `800` cr for 128 clips): set every clip row's `"model"` to `"flow_veo_3_1_lite"` (and recommend testing one oscilloscope row such as `P1:01` first before bulk commissioning the oscilloscope cluster).
  - If keeping `flow_omni_1_2_flash` on some or all of the 33 rows: update `"count"` to the true Omni credit total (`3 cr/s` at 720p) and still replace the 94 unavailable `flow_veo_3_1_lite_lower_priority` strings with `"flow_veo_3_1_lite"`.

---

## 3. Check of the 5 Moved Rows & Credit Math

| Row | Board | Hold | Spoken line | Move verdict |
|---|---|---:|---|---|
| `P1:04b.1` | `part-01` | `5.49 s` | *"Reaching into his parts box, he accidentally grabbed a one megaohm resistor instead of a ten"* | **Conflict (Fault 5):** back-to-back `code_graphic` with `P1:04b.2` (`9.93 s` total) + overlaps `P1:OV06`. Prefer returning `P1:04b.1` to a band-free Flow plate and keeping the resistor graphic on `P1:04b.2`. |
| `P1:04b.2` | `part-01` | `4.44 s` | *"thousand ohm resistor, one hundred times too large."* | **Sound move** (exact `10 kΩ` brown-black-orange vs `1 MΩ` brown-black-green + `100×` belong in our graphic), **subject to** Fault 5 (`P1:OV06`/`P1:OV07` dedupe). |
| `P5:02c.3` | `part-05` | `4.80 s` | *"holding paper gently, then peeling clean without residue."* | **PASS:** Isolated between two Flow plates (`P5:02c.2` and `P5:02d.1`), zero overlay conflict, solves the exact `S02:R1` peel/droplet failure cleanly. |
| `S01:R2` | `S01` | `4.00 s` | *"Greatbatch grabbed 100 times the resistance."* | **Sound move** (isolated between `S01:R1` and `S01:R3`; exact resistor bands belong in our graphic), **edit note:** supersede/merge `S01:OV02` (`10kΩ → 1MΩ`, `6.32–8.59 s`) and render full-bleed 9:16 with text inside the 16:9 centre band. |
| `S02:R2` | `S02` | `5.22 s` | *"Spencer Silver's microscopic spheres peeled cleanly away."* | **PASS** (isolated between `S02:R1` and `S02:R3`, no teach overlay on `S02`, solves the `S02:R1` peel failure), **edit note:** full-bleed 9:16 with animated motion so no static hold exceeds `4.0 s`. |

- **Math verification (at 5 cr/clip all-Lite):**
  - As drafted (`132 - 5 = 127` clips): `127 × 5 = 635` first try; `ceil(127 / 4) = 32` retries × `5 = 160`; total = **`795` credits** (`£0`, `0` generated). Arithmetic is **exact**.
  - If `P1:04b.1` returns to Flow per Fault 5 (`132 - 4 = 128` clips): `128 × 5 = 640` first try; `ceil(128 / 4) = 32` retries × `5 = 160`; total = **`800` credits**.
  - If all 33 `"model": "flow_omni_1_2_flash"` rows actually ran on Omni at v04 durations (`636` cr) + 94 Lite (`470` cr): **`1,106` credits** first try alone (before retries).

---

## 4. Edit Notes & PR Hygiene (listed clearly; hold nothing on their own)

1. **Broken scratch script & PR cleanup (`_j6867/`):** `07_Edit-Project/_j6867/scan.py` has a stray leading `0` on every line (`0import json,re,sys`), causing a Python `SyntaxError`. Remove `_j6867/` before merge (film 128 kept only `CHIEF_ROW_CHANGES_v03.json`), and update or remove `J6867_WIP.md` (which currently inaccurately states `"0 prompts carry a real name"`).
2. **Shorts 9:16 vertical framing cues (`S01:R1`, `S01:R3`, `S01:R4`, `S02:R1`, `S02:R3`, `S02:R4`):** All 6 remaining Short prompts dropped v04's `"vertical 9:16 framing"` / `"full-bleed 9:16 vertical composition"` wording. Restoring a brief vertical composition cue helps keep subjects centred inside 9:16 safe zones clear of `CAPTION_F0`, `TITLE_BANNER`, and the R7 lower-third.
3. **`S01:R2` & `S02:R2` vertical graphic rules:** Supersede `S01:OV02` (`10kΩ → 1MΩ`) inside `S01:R2` so resistor text is not doubled; render both graphics full-bleed 9:16 (zero letterbox bars or blurred bands, per `gate_shorts_open.py`) with text in the 16:9 centre band and no static hold `>4.0 s`.
4. **Institution name `"St Mary's Hospital"` (`P4:02.1`, `P4:02.2`, `P4:02a.1`, `P4:02a.2`, `P4:02b`, `P4:02c.1`, `P4:02c.2`):** Lower risk than `Sir William Dunn`, but replacing with `"a London hospital basement laboratory"` / `"a London hospital laboratory"` removes any risk of painted hospital signage or proper-name filtering.
5. **Minor prompt wording tightenings (optional while fixing Faults 1–6):**
   - **`P1:03.1`:** `"a small brass-and-bakelite circuit with no visible components"` reads oddly; `"a small brass-and-bakelite transistor oscillator"` (or `"a compact sealed pacemaker"` matching `"From a beating heart"`) is clearer while still avoiding resistor bands.
   - **`P3:03d.2`:** `"under drifting dust"` + `"warm sunlight slowly gives way to cool shadow"` puts two motions in one row, and `"Camera: locked slow push-in"` mixes `"locked"` with `"slow push-in"`. Change to `"under a thin layer of dust"` and `"Camera: slow push-in."`
   - **`P3:04b.3`:** `"flat laminated windscreen"` is more period-accurate for late-1920s touring cars than `"curved laminated windscreen"`.
   - **`P4:02.1`:** `"The only motion in the scene: sunlight falls through the window."` is static wording; `"dust motes drift in the window sunlight"` (or camera-only) is clearer.
   - **`P4:04c.2`:** `"the mice groom and scurry"` asks for two active motions on 4 mice in `4.0 s`; `"the mice sniff gently"` (like `P4:04b.1`) lowers morph risk in Lite.
   - **`P4:04d.3`:** Prompt sets `"1944, an American penicillin production laboratory"` under spoken `"in 1941, their laboratory proof launched the antibiotic era"` (`P4:OV15`: `Oxford, 1941`). Visually safe (no year/flag on screen; US mass production indeed launched the antibiotic era by 1944), noted for awareness.
   - **Bench-instrument start-still QA (`P1:01`, `P1:02.1`, `P1:02.2`, `P1:04a.1`):** Remember `PILOT_REVIEW_J6620.md` §3 caught faint garbled pseudo-glyphs on a meter face in `P1:04a.1`; verify clean instrument faces at still QA (or add `"no dial or meter faces"`).
   - **Lighting-shift rows (`P2:05.2`, `P3:03d.2`, `P4:03.1`, `P4:03.3`, `P4:04d.2`):** Slow light fades/sweeps sit beside `"Stable warm light, zero flicker."` Check for unwanted flicker on those 5 rows at QA.

---

## 5. Next Step

PR #1263 stays **unmerged and parked for the Chief**. Once the Chief rules on Faults 1–6 (especially Fault 5 `P1:04b.1` and Fault 6 Lite vs Omni model locking), `claudecode` applies the fixes on PR #1263 and the Chief issues the final PASS and merge. GBP 0, nothing generated, no Flow opened.
