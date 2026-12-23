# HOS 128 — Independent Re-Check of Picture Plan v03 (J6802)

- **Job:** `J6802` (independent non-maker review following the J6793 Chief FIX)
- **Reviewer:** `gemini` (specialist worker — non-maker; PR `#1255` / `J6801` was authored on `claude/J6801-hos128-picture-v03`; elected Chief is `codex`, who owns final rulings, merges, and spend)
- **Date:** 2026-12-23 UTC
- **Reviewed immutable commit:** HOS PR `#1255` (`claude/J6801-hos128-picture-v03`, head `f0f2be187c9b13cc252577ade1ffab3d13dd4fc6`) — `PICTURE_PLAN_v03.json`, `PICTURE_PLAN_v03_NOTES.md`, `CHECK_ALL_v03_J6801.txt`, `parts/part-01..06_plates_v03.json`, `tools/retime_v03_j6801.py`, `tools/beats_v03_j6801.py`, and `tools/archive_v03_j6801.py`
- **Checked against:**
  - Prior review: HOS PR `#1254` (`80c60f92cccfd1abf399a1134de74ada76e60e1a`, `PICTURE_PLAN_v02_REVIEW_J6792.md`, F1–F11 / M1–M3)
  - Locked script: `01_Script/edison_tesla_ac_dc_script_master_v03.md` (`sha256 c389c3cfbf758f5f261103bc6aa174cdb85dcc6f48c7e546f50ae63c98d3bb8b`)
  - Locked fact notes: `01_Script/FACT_NOTES_v03.md`
  - Passed narration & timings: `02_Voiceover/CHIEF_RULING_VO_natural_v02.md`, `hos128_long_natural_v02.wav` (`634.734 s`, verified on both shared checkout and NAS `sha256 b9e7988f1265783e558c0d30b79cb64802f07098d134f6d006f792a35161eda0`), `delivery_natural_v02/CHAPTER_TIMINGS.json`, and `delivery_natural_v02/WORD_TIMINGS.json` (`1,272` words, verified `sha256 016fa709337a08fca49536365eaf510ec3c8f6bdbd32eff5f975bfea94ed3431`)
  - Live Flow pricing reference: `02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/FLOW_PRICING_LIVE_2026-12-22_J6232.json`
  - Live archive verification: Wikimedia Commons API (`imageinfo`/`extmetadata`) + USPTO/Google Patents HTTP read + **direct visual inspection of all 21 archive images** (23 Dec 2026 UTC)
  - Rules: `AGENTS.md`, `studio/RULES.md`, and `00_Brand/Channel-Setup/STUDIO_PLAYBOOK.md`
- **Spend:** 0 credits, GBP 0 (no generation, no script/VO changes, no media touched)

## Verdict: **FIX**

Do **not** merge PR `#1255` (`f0f2be18`) or reopen `J6793` yet. **Preserve the production hold on `J6793`.**

v03 closed the major structural problems from `J6792`: actual file hashes, exact `1,272 / 1,272` word coverage with `0` in-word cuts, `0` spoken chapter-card overlap, hard `<= 6.0 s` non-card cut ceiling (`max 5.98 s`), cut-specific Flow prompts (`105` unique prompts, `0` famous/company names), broken-up diagram walls (max `2` consecutive cuts of the same diagram, `0` back-to-back distinct diagrams even across cards), full part titles (`M1`), accurate notes counts (`M2`), and verified arithmetic on the 105-clip Flow scenarios (`525 cr` try-1, `<= 600 cr` cap, `GBP 0`).

However, checking every one of the 154 rows and visually inspecting all 21 archive files exposed **4 concrete residual blocking defects (`R1`–`R4`)** that must be repaired in a bounded `v04` pass (followed by an independent KEEP and elected-Chief plan/price/pilot authorization) before `J6793` can reopen.

---

## Summary Scorecard (Immutable Head `f0f2be18`)

| Check (J6802 brief) | Result | Independent Verification Evidence |
|---|---|---|
| 1. Timing-file & WAV hashes | **PASS** | `script_sha256`, `vo.timings_sha256` (`016fa709…3431`), and `vo.wav_sha256` (`b9e7988f…eda0`) all match actual file bytes on disk/NAS and `CHIEF_RULING_VO_natural_v02.md`. **F11 closed.** |
| 2. Word coverage, no in-word cuts, no card speech overlap | **PASS** | `1,272 / 1,272` words covered once (`0` missing, `0` duplicated); `0` strict in-word cuts (`word.start < film_out_s < word.end`); `0` `spoken_under_cut` mismatches; all 6 cards (`P2:01`–`P6:01`, `P6:05`) carry `0` overlapping words; `"Wrong."` lands cleanly on `P4:03a`. **F2 closed.** *(Note `R4.3`: `timelines.edit_duration_s` omits the 4.0 s end card.)* |
| 3. Shot duration ceiling (`<= 6.0 s`) & first-minute flags | **PASS** | `0` non-card cuts `> 6.0 s` (`max 5.98 s` on `P2:09c`, `min 2.07 s` on `N2:INDUCTIONb`). First-minute VO flags remain explicit (`promise` ends `+1.2 s` past 0:15; `stakes` ends `+2.7 s` past 0:25; Explorer first at `215.922 s`). **F4 & F5 closed.** *(See Minor Notes on 3.95 s Explorer action density.)* |
| 4. Picture/word match (all 154 rows) | **FAIL (`R2`)** | 105 Flow prompts are all unique and beat-matched; F1/F6/F8 mismatches fixed (`P1:01a/b`, `P1:03a–c` phone DC twist, `P2:09b/c`, `P3:05a–c`, `P3:08`, `P3:09a–d`, `P4:07–08`, `P5:03a–f`, `P5:04b`/`P5:05`, `P5:06a–f`, `P6:04a–f`). **However, `P4:04a` (`NYC_WIRES_1880S`) visually fails the mute test** (billposter building with virtually no wires), and `P1:04a` / `P5:02a` archive descriptions misstate what the files depict (**`R2`**). |
| 5. Diagram spacing & moving backgrounds | **FAIL (`R3`)** | Diagram spacing **PASS**: `0` back-to-back distinct `code_graphic` beats (card-aware); max `2` consecutive cuts of the same animated diagram (`<= 10.48 s`). **Moving-backdrop FAIL (`R3`)**: `9` `archive_parallax` rows use `(no other plate)` static 2-layer pushes (including back-to-back archive `P1:05a`→`P1:05b`), and `29` `backdrop` strings specify post-production `"defocused"` blur (`studio/RULES.md` Polish pass #5: no blur added in post). |
| 6. Sourced `<= 4`-word overlay timing | **FAIL (`R1`)** | `DATA 7 = SCALE 7`, `WHO 7`, `WHEN 16`, `FACT 4`, all factually sourced in `FACT_NOTES_v03.md` and aligned to spoken clauses. **Blocking (`R1`)**: `P3:05b` label `"TWO WAVES OUT OF STEP"` is **5 words** (`> 4`-word hard cap); **24 cards/labels** hold `4.04–5.85 s` (`> 4.0 s` hard cap); **12 `archive_parallax` rows** give `0.0 s` for the required non-overlapping archive corner credit. |
| 7. Archive identities & rights (all 21 files) | **FAIL (`R2`)** | All 20 Commons files + USPTO `US381968A` exist, match recorded pixel sizes, and are `Public domain` / `No restrictions`. **Visual audit FAIL (`R2`)**: `NYC_WIRES_1880S` (`Rose und Duane Street`) shows billposter ads with almost no overhead wires; `PEARL_STREET_EXTERIOR` is actually the interior dynamo room; `FAIR_CONSTRUCTION` is a finished chromolithograph; `COURT_OF_HONOR` carries a `"Copyright 2011, Ball State University"` scan border and `WEST_ORANGE_LAB` has a corner shadow + museum caption requiring explicit crop instructions. |
| 8. Flow prompt hygiene | **PARTIAL (`R4`)** | `0` famous person/company names in all 105 Flow prompts; `0` edit-only words (`card`, `title`, `explainer`, etc.); `0` multi-shot verbs (`cutting to`, `snapping back`); `"3D cartoon"` appears once per prompt; `P3:08` card-in-Flow removed. **Residual (`R4.1`)**: `P5:02d` says `"the industrialist"` without a look description and is missing from `look_references`. |
| 9. Credit accounting (`<= 600 cr`, `GBP 0`) | **PARTIAL (`R4`)** | Try-1 (`105 × 5 = 525 cr`), pilot (`15 cr` inside try-1), Scenario A (`525 + 15×5 = 600`), Scenario B (`550 + 10×5 = 600`), Scenario C (`571 + 5×5 = 596`), Scenario B+C (`596 + 0 = 596`), and Omni formula `3 × max(4, ceil(dur+1))` all reconcile exactly to 22 Dec live pricing (`J6232`). **Residual (`R4.2`)**: `P1:03c` is in Scenario C's `hero_rows_to_omni_720p` yet omitted from `fragile_light_rows` (along with active glow/crackle/lamp-switching cuts); Scenario B+C leaves **0 Lite retries** across 100 Lite clips (and moving `P4:04a` to Flow would breach 600 cr at `601 cr`). |

---

## Exact Residual Blocking Fix List (`R1`–`R4`)

### R1 — Enforce `<= 4`-word labels, `<= 4.0 s` card hold cap, and non-overlapping archive credit windows
1. **5-word label on `P3:05b`:** Shorten `teach_overlays.label: ["TWO WAVES OUT OF STEP"]` (**5 words**) to `<= 4` words (e.g., `"OUT-OF-STEP WAVES"` or `"TWO STAGGERED WAVES"`) and add a hard word-count assertion (`<= 4` words on every `label` and `fact`, and `<= 4` words on every `who` role) in `retime_v03_j6801.py`.
2. **24 cards/labels exceed the `4.0 s` hard hold limit (`studio/RULES.md` → *Teach on screen*, Gate #6 MOTION):**
   Because `retime_v03_j6801.py` sets `overlay_timing` equal to the full cut `[film_in_s, film_out_s]`, 24 `label`/`who`/`when`/`fact` overlays hold `4.04–5.85 s`:
   - `P3:03a` (`who`, `5.85 s`), `N2:SAFETYb` (`label`, `5.84 s`), `N3:ROTATINGa` (`label`, `5.61 s`), `N2:INDUCTIONd` (`label`, `5.60 s`), `P5:06b` (`when`, `5.60 s`), `P4:08b` (`who`, `5.50 s`), `P4:05a` (`who`, `5.45 s`), `P1:03a` (`label`, `5.36 s`), `P3:07` (`who`, `5.36 s`), `P1:04b` (`who`, `5.09 s`), `N6:RECTIFYa` (`label`, `4.90 s`), `P2:07a` (`when`, `4.80 s`), `P5:07a` (`when`, `4.75 s`), `P1:02a` (`label`, `4.73 s`), `P2:05a` (`who`, `4.68 s`), `P4:03b` (`when`, `4.58 s`), `P5:03f` (`fact`, `4.57 s`), `P1:04a` (`when`, `4.55 s`), `P3:09a` (`when`, `4.55 s`), `P3:06` (`when`, `4.46 s`), `P3:09c` (`when`, `4.22 s`), `P2:04b` (`label`, `4.18 s`), `P3:03b` (`when`, `4.13 s`), `P3:02a` (`label`, `4.04 s`).
   - **Fix:** Clamp every `label`, `who`, `when`, and `fact` `overlay_timing` to `<= 3.8 s` (e.g., `3.0–3.8 s` anchored on the exact spoken name/date/phrase inside the cut, with an assertion `out_s - in_s <= 4.0`). Also label `overlay_timing` explicitly with VO and/or edit timestamps so Parts 2–6 (`+0.8 s` to `+4.0 s` edit offset) cannot be misread during assembly.
3. **12 `archive_parallax` rows leave `0.0 s` for the mandatory bottom-left archive credit line (`studio/RULES.md` → *Polish pass* #5):**
   On `P1:04a`, `P2:05a`, `P2:06`, `P3:03a`, `P3:07`, `P3:09a`, `P3:09c`, `P4:05a`, `P4:06b`, `P5:04a`, `P5:06b`, and `P5:06e`, the card spans 100% of the cut. Because the archive credit line *"waits while any other label or card is on screen, because one label at a time wins"*, trim each archive cut's card window (e.g., `2.2–3.5 s` on `3.5–5.85 s` cuts; `1.8–2.0 s` on `2.96–3.01 s` cuts `P2:06` and `P5:04a`) and record a non-overlapping `credit_timing` window (`>= 0.9 s`) inside the cut.

### R2 — Replace failed archive image `NYC_WIRES_1880S` (`P4:04a`), correct mislabeled archive descriptions, and record mandatory crop rules
Direct visual inspection of all 21 archive files on 23 Dec 2026 verified 20 authentic public-domain images but caught the following defects:
1. **`NYC_WIRES_1880S` (`P4:04a`, `File:Amerikanischer Photograph um 1890 - Rose und Duane Street (Zeno Fotografie).jpg`) — REPLACE (mute-test FAIL):**
   The v03 notes explicitly asked the re-check to verify whether the wires show. They do **not**: the photograph is dominated by a brick corner building plastered with giant `"BILL POSTERS / BILLY THE KID / VAN BEUREN"` advertisements, with two poles at the far edges carrying bare crossarms and virtually no visible overhead wires.
   - **Fix:** Replace `NYC_WIRES_1880S` with a **visually verified** public-domain 1880s New York dense-overhead-wires photograph (0 cr, keeping the 105-clip Flow budget intact — e.g., a verified Commons/LoC 1880s Broadway/Wall Street/Cortlandt Street overhead-wires photo) **or**, if moved to Flow (`+5 cr`), re-run pricing and verify every scenario stays `<= 600 cr` (note: `+5 cr` would push Scenario `B_and_C` from `596` to `601 cr`, breaching the cap unless another row stays archive or Omni scope tightens).
2. **`PEARL_STREET_EXTERIOR` (`P1:04a`, `File:Edision PowerPlant, Pearl Street NYC.jpg`) — FIX MISLABEL:**
   The image is the famous 1882 engraving of the **interior dynamo room** (six Jumbo dynamos inside 257 Pearl Street), not the building exterior. Either rename/re-describe it accurately (and note how it leads into `P1:04b`/`P1:04c`'s 3D cartoon dynamo room) or swap to a visually verified Pearl Street exterior / Lower Manhattan 1882 engraving.
3. **`FAIR_CONSTRUCTION` (`P5:02a`, `File:Electrical building, World's Columbian Exposition, Chicago, 1892.jpg`) — FIX MISLABEL:**
   The file is a **finished colour chromolithograph illustration** (signed lower left) showing the completed, electrically illuminated Electrical Building with searchlights and lagoon crowds — not a construction photograph. It works visually for `"For the eighteen ninety-three World's Columbian Exposition in Chicago"`, provided its `shows` and `note` accurately describe it as a public-domain 1892 chromolithograph illustration.
4. **Add mandatory crop/cut-out instructions where borders, scan watermarks, or off-topic props appear:**
   - **`COURT_OF_HONOR` (`P5:04a`):** Visually inspected — the bottom scan edge carries **`"Copyright 2011, Ball State University. All rights reserved."`** and a printed tan book-plate caption. Add an explicit crop instruction to crop strictly inside the inner 1893 photographic plate.
   - **`WEST_ORANGE_LAB` (`P4:06b`):** Has a dark curved obstruction in the top-left corner and a printed museum mount caption along the bottom (`"THE LABORATORY OF THOMAS A. EDISON..."`). Note cropping cleanly inside the clean photographic frame.
   - **`EDISON_1878` (`P1:05a`):** Shows Edison seated next to his **1877 tinfoil phonograph** while the VO discusses his **1882 London Holborn Viaduct electric station**. Add an explicit edit note to cut out / crop tightly to his head-and-shoulders portrait (excluding the phonograph) so the 1877 audio machine does not contradict the 1882 lighting narration.
   - **`WESTINGHOUSE_B` (`P3:09c`), `HOLBORN_VIADUCT` (`P1:05b`), `EDISON_1889` (`P4:02a`), `FERRARIS_A` (`P3:07`):** Note cropping/cutting out the glass-negative top handwriting (`"GEO. WESTINGHOUSE 1049-12"`), bottom engraving title (`"The New Holborn Viaduct"`), studio imprint (`"V. Daireaux"`), and Italian caption text respectively.
   - *(Date-variance audit requested by v03 notes: `TESLA_A` c.1890, `NY_CAPITOL` 1900, `ADAMS_PLANT` 1904 [804×538 framed small], `NIAGARA_1890S` 1886, and `NIAGARA_LATER` 1901 [crop bottom caption] are visually authentic, clearly licensed PD/`No restrictions`, and acceptable for their lines; `STANLEY_A` 303×396 and `BROWN_A` 435×616 are authentic portraits and correctly restricted to small cut-outs, never full-frame.)*

### R3 — Fix `archive_parallax` `(no other plate)` static pushes and remove post-production `"defocused"` blur
1. **9 `archive_parallax` rows specify `(no other plate)`:**
   `P1:04a`, `P1:05b`, `P3:09a`, `P4:04a`, `P4:04c`, `P4:07a`, `P5:04c`, `P5:06b`, and `N6:NEXTa` rely on splitting a static photograph/engraving into two 2D depth layers with a slow push and **no moving plate underneath** (and `P1:05a`→`P1:05b` places two archive rows back to back for `7.14 s`).
   - `studio/RULES.md` requires archive portraits/engravings to ride **over a moving plate** and prohibits Ken Burns / still pushes in place of moving plates.
   - **Fix:** Assign each of those 9 rows an existing moving Flow backdrop plate from its own set (0 extra credits — e.g., `P1:04c` or `P1:06` under `P1:04a`/`P1:05b`, `P3:09b` under `P3:09a`, `P4:04b` under `P4:04a`/`P4:04c`, `P4:07b` under `P4:07a`, `P5:04b` under `P5:04c`, `P5:06a`/`P5:06f` under `P5:06b`, `P5:07b`/`P5:08b` under `N6:NEXTa`), framing the archive engraving/photo cleanly over the moving plate with subtle depth parallax — or explicitly flag any full-frame archive exception for Chief sign-off.
2. **29 `backdrop` fields specify post-production `"defocused"` blur (`B()` macro in `beats_v03_j6801.py`):**
   `P1:05a`, `P1:07a/b`, `P2:02c/d`, `N2:INDUCTIONd`, `P2:05a`, `P2:06`, `P2:08a/b/e/f`, `P3:03a`, `P3:05b`, `N3:ROTATINGa`, `P3:07`, `P3:09c`, `P4:02a`, `P4:05a`, `P4:06b`, `P5:02a`, `P5:04a`, `P5:06e`, `P5:08a`, `N6:AC_WAVEb/c/e`, `N6:RECTIFYa/b`.
   - `studio/RULES.md` → *Polish pass* #5: **"No blur added in post... UAT hard fail 7 (no heavy blur) wins."**
   - **Fix:** Replace `"defocused and slowed to half speed"` in `B()` with an unblurred moving plate dimmed with a clean warm translucent scrim/vignette (zero post-production blur).

### R4 — Fix `P5:02d` look reference, `fragile_light_rows` / Scenario B+C reserve disclosure, and `timelines.edit_duration_s`
1. **Missing look description & `look_references` row on `P5:02d`:**
   `P5:02d` prompts Flow with `"Fair officials in frock coats shake hands with the industrialist in the drafting room..."` without describing `"the industrialist"` (Westinghouse) and without listing `P5:02d` in `reference_pictures_needed.look_references["industrialist (Westinghouse by look)"]`. Because `retime_v03_j6801.py` only searched for `"broad-shouldered American industrialist"`, it missed `"the industrialist"`.
   - **Fix:** Use the `WESTINGHOUSE` look description in `P5:02d` (seeding from `P5:02c`) and add `P5:02d` to `look_references["industrialist (Westinghouse by look)"]`.
2. **`fragile_light_rows` omission (`P1:03c`, plus active glow/crackle/lamp-switch rows) & `B_and_C` zero-retry disclosure:**
   - **`P1:03c`** (`"steady unbroken stream of golden light flows calmly into its battery and microchip"`) is in Scenario C's `hero_rows_to_omni_720p` (`["P1:01a", "P1:03a", "P1:03c"]`) yet is missing from `pricing.fragile_light_rows` (`39` rows). Include `P1:03c` (and review active electrical/light-change rows `N2:SAFETYa` `"faint blue crackle"`, `P2:04a` `"lamp switches off and on"`, `P5:03e` `"furnace light"`, `P6:04c` `"modules brighten"`) so the tagged list matches the escalation table.
   - **Scenario `B_and_C` (`596 cr`) leaves `0` Lite retries across 100 remaining Lite clips.** Keep this explicit in `PICTURE_PLAN_v03_NOTES.md` / `pricing` so Chief's price pass evaluates whether `B_and_C` needs a fallback trim (e.g., capping Omni hero escalation to `P1:01a` + `P1:03a` if both Explorer and fragile light fail) to preserve a non-zero Lite retry margin under `600 cr`.
3. **`timelines.edit_duration_s` off by `4.0 s`:**
   `PICTURE_PLAN_v03.json` records `timelines.edit_duration_s: 638.734`, omitting the `4.0 s` end card (`P6:05`), whose actual row in `part-06_plates_v03.json` runs `edit_in_s: 638.734` → `edit_out_s: 642.734`. Record both clearly (`vo_audio_duration_s: 634.734`, `edit_with_end_card_duration_s: 642.734`, or `edit_duration_s: 642.734`).

---

## Minor / Polish Notes (fix in same `v04` pass)
1. **Stale PR title & script docstring:** PR `#1255` title still reads `not ready, 5 archive files left`; `retime_v03_j6801.py` lines 6–7 still describe v02's card-over-speech rule (`0.7 s before + 0.8 s into the part`) and retain unused v02 `anon()` / `NEW` code.
2. **`P1:02a` label alignment:** `P1:02a` (`"Because transformers lift alternating current to cross whole cities,"`) still carries v01's `LABEL: HEAT IN WIRES`, ~80 s before heat in wires is spoken (`N1:LAMPa` / `P2:02b`). A closer label for `P1:02a` is `"TRANSFORMERS LIFT AC"` (`3` words).
3. **Explorer action density (`P2:09b`, `3.95 s`):** `P2:09b` asks for 4 sequential character actions (lean close, hold compass near wire as needle trembles, widen eyes behind glasses, step back out of frame) inside `3.95 s`. Flag as a pilot watch item on `P2:09b` (simplify to 2 crisp beats if Lite rushes the exit).

---

## Next Steps & Hold Status
- **Production hold preserved:** `J6793` remains **blocked**. No stills or clips are authorized; `0` credits / `GBP 0` spent.
- **No merge of PR `#1255` (`f0f2be18`).**
- **For elected Chief (`codex`):** Review this `FIX` report and queue a small, bounded `v04` repair resolving `R1`–`R4` (plus the 3 minor notes), followed by a fresh independent non-maker `KEEP` on the immutable `v04` head and Chief's exact-head plan/price decision + bounded pilot authorization before `J6793` may reopen.
