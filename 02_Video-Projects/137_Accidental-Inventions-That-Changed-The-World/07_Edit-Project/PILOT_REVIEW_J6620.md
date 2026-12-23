# HOS 137 — Independent Non-Maker Diagnostic Pilot Review (J6620)

- **Job:** `J6620` (under `J6616` commission and Claude Chief 22 Dec 2026 09:50Z three-row revision; reviewing `J6619` pilot outputs on HOS PR #1235 `gemini/j6619-pilot-evidence` and NAS working store)
- **Reviewer:** `macbook` (independent MacBook Gemini Neon run; did not generate any pilot stills or video clips)
- **Date (UTC):** 2026-12-23
- **Independence lock:** All moving-video descriptions, still checks, and per-row `KEEP`/`FIX` verdicts were inspected directly from the NAS media and pinned references and locked in writing **before** reading `PILOT_MANIFEST_J6619.json`, `PILOT_REPORT_J6619.md`, or `J6619` job output.
- **Authority boundaries:** No new generation, retries, credit spend, assembly, YouTube changes, production `KEEP`, or full-film authorization (`generation_authorized` remains `false`). HOS PR #1235 remains open until its pricing test (`test_hos137_flow_pricing.py`) passes.

---

## 1. Demonstrated `moving_video_input` capability (before judgment)

Direct video inspection was performed on both delivered silent MP4 clips via `read_file` `VideoOptions` (`FPS=3` full clip, `FPS=6` high-resolution across `0–4 s` and `4–8 s` = 48 high-res frames per clip, plus `FPS=12` high-resolution across `3.50–5.20 s` on `P2:04.1`), supplemented by half-second contact sheets (`fps=2`), exact opening (`frame 0`) and tail (`frame 191`, `7.96 s`) frame pairs, a `180×320` phone-size portrait sheet for `S02:R1`, full `ffmpeg` decode verification, raw-vs-silent video-stream MD5 matching, and per-half-second frame-to-frame luma-difference curves.

### Clip 1: `P2_04.1_lite8s_t01_silent.mp4` (`1280×720`, 24 fps, `8.00 s`, 192 frames, audio stripped)
- **What moves:** The camera performs a smooth, continuous push-in toward the Explorer in the 1839 Woburn workshop beside the frosted multi-pane window.
  - `0.00–0.67 s`: The Explorer begins holding a short diagonal dark-grey rubber strip across his chest, blinks around `0.33 s`, and moves both knitted-gloved hands inward while the rubber strip transitions into a long hanging loop.
  - `0.83–1.67 s`: Both gloved hands meet at centre chest to grip the strip as two dark vertical tails hang straight down off the bottom edge of the frame.
  - `1.67–3.83 s`: He pulls both gloved hands horizontally apart to stretch a taut horizontal span of rubber across chest height while looking steadily at the strip.
  - `3.83–4.67 s`: Tension relaxes into a downward U-sag (`3.83–4.08 s`); his left gloved hand opens and releases the right side (`4.25–4.42 s`, right vertical tail disappears below frame), he blinks (`4.42 s`) with mouth parted in mild curiosity, and reaches across (`4.58–4.83 s`) to re-grip the hanging strip near his right fist.
  - `4.83–8.00 s`: He lifts and stretches the strip horizontally a second time (`4.83–6.00 s`) as the camera pushes closer into a medium close-up, holds the stretched strip across lower-chin height (`6.00–7.96 s`), and transitions smoothly from an open-mouthed expression to a closed-mouth smile (`7.00–7.83 s`) while fine dust motes drift gently in the window light.
- **Measured motion energy (`tblend` mean luma diff per 0.5 s bin):** `2.38, 3.69, 3.56, 4.57, 4.94, 4.61, 4.54, 6.09, 4.66, 3.80, 4.69, 3.09, 2.07, 1.37, 2.12, 2.53` (continuous native motion throughout all 16 half-second bins; no freeze).

### Clip 2: `S02_R1_lite8s_t01_silent.mp4` (`720×1280`, 24 fps, `8.00 s`, 192 frames, audio stripped)
- **What moves:** The camera executes a very slow push-in toward an open cream-paged book on a warm wooden desk.
  - `0.00–2.17 s`: A canary-yellow square paper note on the left page curls further backward over itself (right edge rolling leftward) while clear glassy beads swell along the curled bottom edge.
  - `2.17–3.50 s`: At `2.33 s` the paper abruptly crumples/flips into a rigid flat diamond/square while pulling the top cream book page upward (`2.50–3.17 s`), then detaches completely into mid-air (`3.33–3.50 s`).
  - `3.50–4.83 s`: The rigid yellow square hovers unsupported in mid-air above the open book, rotating slightly while rimmed along all four edges with large shiny water-droplet/glass-pearl blobs and casting a floating shadow on the left page.
  - `4.83–5.67 s`: The floating square descends back onto the **same left page** (slightly straddling the spine/gutter, never landing on the facing right page) and flattens by `5.67–5.83 s`.
  - `5.83–8.00 s`: The yellow square remains completely motionless on the left page with large water-drop/bead blobs sitting on top of all four edges; only an almost imperceptible slow camera push continues.
- **Measured motion energy (`tblend` mean luma diff per 0.5 s bin):** `0.68, 0.78, 0.79, 1.02, 2.35, 3.36, 3.59, 2.35, 2.11, 2.68, 2.37, 1.37, 0.89, 0.87, 0.87, 0.85` (low crawl `0–2 s`, abrupt levitation spike `2–5.5 s`, dead subject stall `5.83–8.00 s`).

---

## 2. Per-row independent verdicts

**Overall pilot summary:** **0 KEEP / 5 FIX** (across the 5 originally commissioned J6616 rows; **0 KEEP / 3 FIX** across the revised 3-row Claude 22 Dec 09:50Z scope `P1:04a.1`, `P2:04.1`, `S02:R1`). Neither `P1:04a.1` nor `P2:04.1` can receive production continuity `KEEP` regardless, as their predecessors (`P1:03.2` and `P2:03b.2`) do not yet exist.

| Row | Scope status | Aspect | Required clean window | Delivered media | Verdict | Exact usable interval | Continuity status |
|---|---|---|---|---|---|---|---|
| `P1:01` | Dropped (Claude 22 Dec 09:50Z) | 16:9 | `5.92 s` (`6.42 s` w/ `0.5 s` headroom) | Start still only (`1376×768`); no video | **FIX** | None | Standalone (no missing predecessor) |
| `P1:04a.1` | Active revised pilot (0 video output) | 16:9 | `4.04 s` (`4.54 s` w/ `0.5 s` headroom) | Start still only (`1376×768`); `t01` provider-deleted, `t02` `FAILED_POLICY` | **FIX** | None | **Diagnostic-only** (pending `P1:03.2` KEEP frame) |
| `P2:04.1` | Active revised pilot (harvested) | 16:9 | `4.56 s` (`5.06 s` w/ `0.5 s` headroom) | Start still (`1376×768`) + raw/silent MP4 (`1280×720`, 24 fps, `8.00 s`, audio stripped) | **FIX** *(diagnostic style & Explorer identity PASS; clip-level FIX)* | None meeting `5.06 s` glitch-free (clean sub-windows only: `1.67–3.83 s` [`2.16 s`] and `4.83–7.96 s` [`3.13 s`]) | **Diagnostic-only** (pending `P2:03b.2` KEEP frame) |
| `S01:R1` | Dropped (Claude 22 Dec 09:50Z) | 9:16 | `4.46 s` (`5.26 s` w/ `0.5 s` headroom + `0.3 s` native preroll) | Start still only (`768×1376`); no video | **FIX** | None | Standalone (no missing predecessor) |
| `S02:R1` | Active revised pilot (harvested) | 9:16 | `3.16 s` (`3.96 s` w/ `0.5 s` headroom + `0.3 s` native preroll) | Start still (`768×1376`) + raw/silent MP4 (`720×1280`, 24 fps, `8.00 s`, audio stripped) | **FIX** | None | Standalone (no missing predecessor) |

---

## 3. Detailed row-by-row evidence

### `P1:01` — **FIX** *(dropped from video pilot by Claude 22 Dec 09:50Z ruling)*
- **Delivered:** `STILL_P1_01_16x9_t01.png` (`1376×768`, 0 cr). No video attempt consumed (`0 cr`).
- **Visual findings:**
  1. **Resistor colour-code factual fail (independently confirmed):** Locked facts (`FACT_NOTES_v01.md` / `v02.md`) specify `10 kΩ` (`brown–black–orange`) intended vs `1 MΩ` (`brown–black–green`) grabbed. The giant resistor held in the engineer's fingers shows **brown–yellow–green–red–brown** (no black band at all), failing the commission's factual lock and relying on physical size.
  2. **Style drift:** The foreground hand skin texture and oscilloscope casing lean overly photorealistic compared against the pinned HOS 16:9 house reference (`001_how_did_we_discover_germs.jpg`).
  3. **No motion clip:** Fragile emissive CRT oscilloscope glow stability and `6.42 s` clean window remain untested under Lite.
- **Usable interval:** None. Matches Claude's 22 Dec 09:50Z full-build rule that resistor colour bands must never be relied on in generated imagery and should be conveyed by our own code graphics.

### `P1:04a.1` — **FIX** *(no usable video output; diagnostic-only pending `P1:03.2`)*
- **Delivered:** `STILL_P1_04a_1_16x9_t01.png` (`1376×768`, 0 cr). Video `t01` was deleted by provider (`no output, provider deleted it, balance unchanged at 9,980`, 5 cr counted against pilot); replacement `t02` returned Flow `FAILED_POLICY` (*"This result was blocked because it may include a prominent person... You will be refunded"*, 0 cr net, no retry).
- **Visual findings on start still:**
  1. **Strong HOS 3D cartoon style & anatomy:** Wilson Greatbatch's character styling, glasses, bow tie, 5-finger hands, warm timber workbench, stethoscope, period microphone, and brass/bakelite oscillator align cleanly with HOS 16:9 house style (`001_how_did_we_discover_germs.jpg`). No Explorer, no Orbit.
  2. **Minor text-artifact caution:** The glowing amber analog meter face and knob labels on the right-hand vacuum-tube bench instrument carry faint garbled pseudo-text/glyphs; future rebuilds should keep dial faces clean of pseudo-lettering.
  3. **Prompt/policy diagnostic finding:** Flow's Veo 3.1 - Lite filter rejected the verbatim board prompt naming `"Wilson Greatbatch"`. Future prompts for historical scientists should use period visual descriptions rather than real proper names.
  4. **Continuity:** Missing predecessor `P1:03.2` KEEP frame; diagnostic-only even if later animated.
- **Usable interval:** None.

### `P2:04.1` — **FIX** *(diagnostic style & Explorer identity **PASS**; clip-level **FIX**; diagnostic-only pending `P2:03b.2`)*
- **Delivered:** `STILL_P2_04_1_16x9_t01.png` (`1376×768`, 0 cr) + `P2_04.1_lite8s_t01_raw.mp4` / `_silent.mp4` (`1280×720`, 24 fps, `8.00 s`, 192 frames, `decode_ok=True`, audio stripped in `_silent.mp4`, video stream MD5 identical between raw and silent: `a25337dbcd4650a22b25e9528211e6cd`).
- **Diagnostic strengths (important for Chief route decision):**
  1. **Explorer identity lock PASS:** Against `hos-explorer-reference-v01.jpg`, Veo 3.1 - Lite preserved messy wavy brown hair, round thin gold glasses (zero warp), teal turned-collar coat with brass buttons, intact gold atom pin on lapel (cleanly reappearing after arm occlusion at `2.17–3.67 s` and `5.67–8.00 s`), tan waistcoat with pocket-watch chain, brown bow tie, and 5-finger knitted gloves across all 8.00 s.
  2. **House style & illumination PASS:** Warm 1839 Woburn workshop, frosted window, wood grain, moulds, glass flask, zero lighting flicker, no Orbit, no generated text, full-bleed 16:9, continuous native motion through final frame.
- **Blocking clip-level defects:**
  1. **Opening prop morph (`0.00–1.00 s`):** The short finite diagonal rubber strip from `STILL_P2_04_1_16x9_t01.png` extrudes/morphs into an indefinitely long belt with two vertical tails hanging off the bottom edge of the frame.
  2. **Mid-clip prop discontinuity/reset (`4.17–4.67 s`, confirmed at 12 FPS high-res):** After stretching horizontally (`1.67–3.83 s`), the Explorer relaxes the strip, his left gloved hand opens and releases the right side (`4.25–4.42 s`), the right vertical tail vanishes below frame in 2 frames without natural fall/whip, and he reaches across to re-grip and stretch a second time (`4.67–6.00 s`), making the action read as two separate takes joined mid-shot.
  3. **No continuous `5.06 s` (`4.56 s + 0.50 s` headroom) glitch-free window:** Because the reset sits at `4.17–4.67 s` in an `8.00 s` clip, **no** `5.06 s` window can avoid it. Clean glitch-free sub-windows are only `1.67–3.83 s` (`2.16 s`) and `4.83–7.96 s` (`3.13 s`). Even in the full `1.83–7.96 s` (`6.13 s`) span, the `4.17–4.67 s` prop reset occurs mid-window and the stretched rubber strip crosses in front of the Explorer's lower mouth/chin during `6.00–6.83 s`.
  4. **Resolution note:** Delivered at `1280×720` (720p) because Flow Lite offers `native_lite_no_selector` (`context_menu_720p_original`, not 360p; 1.5× upscale to 1080p is under the 2.35× limit, but below 1080p native).
  5. **Continuity caveat:** Missing predecessor `P2:03b.2` KEEP frame; cannot receive production continuity KEEP even if the Chief chose to tolerate the `4.17–4.67 s` re-grip pause.
- **Usable interval:** **None** meeting `5.06 s` glitch-free (`4.56 s hold + 0.50 s headroom`). Clean sub-windows documented for Chief reference: `1.67–3.83 s` (`2.16 s`) and `4.83–7.96 s` (`3.13 s`).

### `S01:R1` — **FIX** *(dropped from video pilot by Claude 22 Dec 09:50Z ruling)*
- **Delivered:** `STILL_S01_R1_9x16_t01.png` (`768×1376`, 0 cr). No video attempt consumed (`0 cr`).
- **Visual findings:**
  1. **Resistor colour-code factual fail (independently confirmed):** Held hero resistor shows **brown–red–orange–yellow** (no black band; neither `1 MΩ` `brown–black–green` nor `10 kΩ` `brown–black–orange`), and uses oversized barrel geometry.
  2. **Strong photoreal style drift:** Foreground hand (realistic pores/cuticles/nails) and weathered metal test boxes diverge clearly from HOS's 9:16 3D cartoon style (`hos_004_s01_how_small_cover_live_v06.jpg`).
  3. **Faint garbled markings:** Small illegible pseudo-glyphs appear near the lower-left oscilloscope knob.
  4. **No motion clip:** Fragile CRT pulse, first-second motion, `0.3 s` native preroll, and `5.26 s` total window remain untested.
- **Usable interval:** None.

### `S02:R1` — **FIX** *(hard motion, physics, prop, and style fail)*
- **Delivered:** `STILL_S02_R1_9x16_t01.png` (`768×1376`, 0 cr) + `S02_R1_lite8s_t01_raw.mp4` / `_silent.mp4` (`720×1280`, 24 fps, `8.00 s`, 192 frames, `decode_ok=True`, audio stripped in `_silent.mp4`, video stream MD5 identical between raw and silent: `5c12117affb9861fbb48e20bea6fe4b3`).
- **Blocking visual & motion defects (verified at 6 FPS high-res, 0.5 s sheet, and `180×320` phone portrait view):**
  1. **Severe physics/subject failure:** Instead of peeling smoothly off one page and sticking cleanly onto the facing page, the yellow square rolls over on itself (`0.00–2.17 s`), abruptly crumples/flips at `2.33 s` while yanking the book page upward (`2.50–3.17 s`), **levitates rigidly unsupported in mid-air** (`3.33–4.83 s`), and drops back onto the **same left page** — never reaching the facing right page.
  2. **Severe prop artifact (unacceptable at phone size):** Instead of delicate microscopic adhesive glints along one edge, large glossy water-droplet / glass-marble blobs sprout along **all four perimeter edges** (`2.50–8.00 s`) and remain perched on top of the flat note at `5.67–8.00 s`. At `180×320` phone size it reads as a yellow tile rimmed with giant raindrops/pearls rather than a Post-it Note.
  3. **Dead subject freeze in tail (`5.83–8.00 s`):** The note is completely motionless for the final `2.17 s` (only negligible camera micro-drift, `mean_diff ~0.85`).
  4. **Style drift:** The desk, aged leather book spines, and paper grain render photorealistically rather than in HOS's premium 3D cartoon style (`hos_004_s01_how_small_cover_live_v06.jpg`).
  5. **No usable `3.96 s` (`3.16 s hold + 0.50 s headroom + 0.30 s native preroll`) window:** First-second motion is minimal slow curling (`0.00–1.00 s`), and the `2.33 s` snap/levitation ruins any continuous window longer than `2.17 s`.
  6. **Resolution note:** Delivered at `720×1280` (`native_lite_no_selector`, 720p portrait).
- **Usable interval:** **None.**

---

## 4. Cryptographic hash & manifest integrity audit

All source boards, pinned house/Explorer references, verbatim prompts, NAS stills, and NAS raw/silent MP4s were independently hashed against `PILOT_COMMISSION_J6616.json` and PR #1235 `PILOT_MANIFEST_J6619.json`. **Every hash and byte count matched 100%.**

| Artifact | Expected SHA-256 (first 16) | Verified SHA-256 (first 16) | Bytes | Match |
|---|---|---|---:|---|
| Board `part-01_plates_v04.json` (`P1:01`, `P1:04a.1`) | `990f3d3b14882e10` | `990f3d3b14882e10` | — | **YES** |
| Board `part-02_plates_v04.json` (`P2:04.1`) | `e3acddf25628e66d` | `e3acddf25628e66d` | — | **YES** |
| Board `S01_plates_v04.json` (`S01:R1`) | `dd8017fe50c7e10d` | `dd8017fe50c7e10d` | — | **YES** |
| Board `S02_plates_v04.json` (`S02:R1`) | `92b00359a1b46c1a` | `92b00359a1b46c1a` | — | **YES** |
| Ref `001_how_did_we_discover_germs.jpg` | `4dab1c5420aea0b7` | `4dab1c5420aea0b7` | — | **YES** |
| Ref `hos-explorer-reference-v01.jpg` | `24659dc1d761e937` | `24659dc1d761e937` | — | **YES** |
| Ref `hos_004_s01_how_small_cover_live_v06.jpg` | `4073a3b3c00ce8fb` | `4073a3b3c00ce8fb` | — | **YES** |
| Prompt `P1:04a.1:t02` (board vs manifest) | `4a6eabe46fe23d85` | `4a6eabe46fe23d85` | — | **YES** |
| Prompt `P2:04.1:t01` (board vs manifest) | `10a8b682dcd13148` | `10a8b682dcd13148` | — | **YES** |
| Prompt `S02:R1:t01` (board vs manifest) | `c3d2c1525fbbef33` | `c3d2c1525fbbef33` | — | **YES** |
| Still `STILL_P1_01_16x9_t01.png` | `fdf34c07b596112f` | `fdf34c07b596112f` | — | **YES** |
| Still `STILL_P1_04a_1_16x9_t01.png` | `d70d685c61b1810f` | `d70d685c61b1810f` | — | **YES** |
| Still `STILL_P2_04_1_16x9_t01.png` | `6b75e02ea2347fdb` | `6b75e02ea2347fdb` | — | **YES** |
| Still `STILL_S01_R1_9x16_t01.png` | `2aceea937e836179` | `2aceea937e836179` | — | **YES** |
| Still `STILL_S02_R1_9x16_t01.png` | `69d2c651e86ede64` | `69d2c651e86ede64` | — | **YES** |
| Clip `P2_04.1_lite8s_t01_raw.mp4` | `95b2c537b1e78645` | `95b2c537b1e78645` | 2,915,532 | **YES** |
| Clip `P2_04.1_lite8s_t01_silent.mp4` | `2f7b41cadc516632` | `2f7b41cadc516632` | 2,763,208 | **YES** |
| Clip `S02_R1_lite8s_t01_raw.mp4` | `5495e63b20e789a2` | `5495e63b20e789a2` | 1,611,638 | **YES** |
| Clip `S02_R1_lite8s_t01_silent.mp4` | `86b0667f5a8d99a0` | `86b0667f5a8d99a0` | 1,458,943 | **YES** |

---

## 5. Consumed attempts, debit & accounting audit

Audited against `PILOT_COMMISSION_J6616.json`, Claude's 22 Dec 09:50Z ruling, PR #1235 `PILOT_MANIFEST_J6619.json`, and `orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl` (lines 1434–1455):

1. **Stills consumed:** 5 × Flow Nano Banana 2.1 start stills (`P1:01`, `P1:04a.1`, `P2:04.1`, `S01:R1`, `S02:R1`), **0 credits** total (within 5-still / 0-credit cap).
2. **Video attempts consumed:** **4 total** `Veo 3.1 - Lite` 8 s x1 attempts (within original 5-attempt / 25-credit cap and revised 20-credit total cap):
   - `HOS:137:J6619:P1:04a.1:t01` — provider deleted (`no output, provider deleted it, balance unchanged at 9,980`), **5 cr counted** against pilot per Claude 22 Dec 09:50Z ruling (`0 cr` actual live balance delta; `ai_spend/ledger.jsonl` L1437–1438).
   - `HOS:137:J6619:P1:04a.1:t02` — Flow `FAILED_POLICY` (prominent person block on `"Wilson Greatbatch"`), no retry, **0 cr net** (`9,980 -> 9,980`; `ai_spend/ledger.jsonl` L1449–1451 `+5` / `-5` reversal `POLICY_REFUSED`).
   - `HOS:137:J6619:P2:04.1:t01` — harvested, **5 cr debited** (`9,980 -> 9,975`; `ai_spend/ledger.jsonl` L1452–1453).
   - `HOS:137:J6619:S02:R1:t01` — harvested, **5 cr debited** (`9,975 -> 9,970`; `ai_spend/ledger.jsonl` L1454–1455).
   - `P1:01` and `S01:R1` — **0** video attempts (dropped by Claude 22 Dec 09:50Z ruling).
3. **Totals vs caps (PASS):**
   - **Counted against pilot & net in `ai_spend/ledger.jsonl`:** **15 credits** (≤ 20 cr revised cap; ≤ 25 cr original cap).
   - **Observed live Flow balance delta:** **-10 credits** (`9,980 -> 9,970`).
   - **Real money spent:** **£0**.
   - *Minor ledger hygiene note (non-blocking):* `ai_spend/ledger.jsonl` records `left: 9975` immediately before `S02:R1:t01` (L1454) plus `spend: 5` (L1455), without a trailing `left: 9970` balance-read record line (`PILOT_MANIFEST_J6619.json` records `live_balance_end: 9970`).
4. **Preserved reservations & historical items (PASS):**
   - Other jobs' reservations (`OWB_QUADRANTIDS_J6433` 10 cr remaining, `OWB_QUADRANTIDS_J6480` 5 cr remaining; `remaining_reservations: 15`) untouched.
   - Pilot reservations (`HOS137_PILOT_J6619` and `HOS137_PILOT_J6619_R2`) both released (`unposted: 0`, `pending: false`).
   - Historical unexplained **`+15`** discrepancy vs 20 Dec `9,965` preserved unchanged (`UNEXPLAINED_UNCHANGED`; no invented refund). Historical pending items (`J4659 -100`, `HOS:011` 0-cr stills) preserved untouched.
5. **PR #1235 pricing-test note:** `verify_flow_pricing_v04.py` passes on `main`, whereas HOS PR #1235 failed CI `Tests/tests` because its `status.json` edit dropped verified pricing tokens required by `tests/test_hos137_flow_pricing.py`. PR #1235 stays open until fixed.

---

## 6. Key diagnostic takeaways for the elected Chief decision

1. **Lite CAN hold Explorer identity and HOS 3D cartoon style (`P2:04.1`):** This is a major positive signal — Lite kept hair, glasses, coat, gold atom pin, waistcoat, bow tie, knitted gloves, and warm 3D cartoon workshop lighting stable for 8 s at 5 cr. However, Lite still introduced a mid-clip prop reset (`4.17–4.67 s`) on continuous two-handed object manipulation and outputs 720p (`native_lite_no_selector`).
2. **Lite failed autonomous prop physics + style lock on `S02:R1`:** Asking Lite to peel a note *without a hand* ("peels smoothly... tiny glassy spheres") produced levitation, giant water-droplet blobs on all four edges, wrong-page landing, a 2.17 s tail freeze, and photorealistic style drift. Future prompts should anchor physical actions (e.g., stylized 3D cartoon fingers peeling a plain matte yellow note, leaving microspheres to a dedicated macro/code-graphic beat) and reinforce stylized 3D cartoon materials.
3. **Avoid real proper names in Lite video prompts (`P1:04a.1:t02`):** Naming `"Wilson Greatbatch"` triggered Flow's prominent-person policy refusal. Board prompts naming historical figures (Greatbatch, Goodyear, Fleming, Silver, Fry, Benedictus, etc.) should describe them visually in period dress without proper names before any wider commission.
4. **Resistor colour bands stay in code graphics (`P1:01`, `S01:R1`):** Confirmed independently — Nano Banana 2.1 invented wrong bands on both rows; Claude's 22 Dec 09:50Z ruling to convey resistor values via our own code graphics stands.
5. **Fragile emissive CRT glow remains untested on Lite:** Because `P1:01` and `S01:R1` were dropped before video generation, Lite has still NOT been tested on fragile oscilloscope glow.
6. **Next step:** Queue the separate elected-Chief decision job to decide reuse/fix/prompt-revision and full-film vs Omni 1.2 Flash routing (no automatic pilot expansion, retries, or full-film authorization here).
