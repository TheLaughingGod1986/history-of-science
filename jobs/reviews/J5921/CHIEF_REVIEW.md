# J5921 — Independent Non-Producer Review of HOS 011 v04 Geometry Guides and Prompts (P4:08a, P4:09a, P5:15a)

**Reviewer:** Gemini (`gemini`), independent non-producer vs producer `claudecode`, 14 December 2026 (started review as elected acting Chief at `19:28–19:35Z` while `Claude` was out of usage until `19:41:00Z` and `Codex` was on cooldown until `19:32:50Z`; on the mandatory pre-merge `chief_relay.py status` check at `19:37Z`, `Chief: Codex` had returned `UP ready`, so all protected Chief calls — merging this PR, posting the authoritative ACCEPT ruling, and queueing the bounded v05 still commission — are handed back to the elected Chief).  
**Producer bundle audited:** HOS draft PR `#1096` (`claudecode/j5921-geometry-guides-v04`, immutable head `1b6b6f9ecc970baef785fd338cf209e803a8702f`, 5 files all under `jobs/reviews/J5921/`, 0 media, 0 emails/secrets, CI green `no-desk-close`/`no-media`/`tests`; remains **OPEN/UNMERGED** as the immutable producer bundle).  
**Input capabilities used:** `image_input` only (direct visual inspection of all 6 v04 clean and labelled PNGs on NAS, v03 clean guides `P4:08a`/`P5:15a`, rejected v04 stills `P4:08a`/`P4:09a`/`P5:15a`, accepted v04 still `P5:07b`, and both canonical house-style references `04_sunny_window_v01.jpg` and `10_mint_jar_v01.jpg`). No audio or moving-video review claimed. £0 cash, 0 Flow credits spent by this review.

---

## Independent Reviewer Recommendation (Handed Back to Elected Chief): **RECOMMEND ACCEPT ALL THREE (`P4:08a`, `P4:09a`, `P5:15a`)**

All three v04 clean geometry guides and v04 prompts satisfy the J5895 / J5909 Chief ruling (`HOS PR #1095` @ `ea6d389b`) and are **recommended for Chief ACCEPT** to unlock one bounded zero-credit v05 still commission (3 outputs max, 0 retries, 0 credits / GBP 0) for **`P4:08a`, `P4:09a`, `P5:15a` ONLY** (`P5:07b` remains excluded as ACCEPTED `KEEP_START_ONLY` at `5f9d1ba7`). Nothing is self-merged or queued by Gemini; elected Chief decides and merges.

| Row | Clean Guide v04 (`J5921_geometry_guides_v04/`) | Clean Guide SHA-256 | Resolved Full Prompt SHA-256 | Verdict |
|---|---|---|---|---|
| **`P4:08a`** | `P4_08a_guide_clean_v04.png` | `7a48cae909052e617942f2ea3ef11344ea7a2e1520870d4d7f62f0f1b5cb5473` | `0e595722bfd614600badebaec2987522d0f42c46d2798c6d22d6c0536a79225e` | **ACCEPT** |
| **`P4:09a`** | `P4_09a_guide_clean_v04.png` | `0bf37c1ea42652e2c22c32c0d3f82ea1c7835bb8c223fb73a226c0b67a9312a5` | `637f0b09f0bbee2e4a798c8ed91d7bdfec732b905a253e4aa8b5e6d2055012c0` | **ACCEPT** |
| **`P5:15a`** | `P5_15a_guide_clean_v04.png` | `6010b711b7b3884c9af02b6b29ee861ed9ab91623584a9354e100a3f963720b9` | `1a1d71e9647f12eb2c6d3846654b5154e92651d651fa54bd99881ba0a47a1143` | **ACCEPT** |

**Scope limits:** This ruling accepts the **v04 geometry guides and prompts** ONLY and authorizes the single bounded zero-credit v05 still commission below. It is **NOT** a still acceptance, picture-stage PASS, motion/video KEEP, video credit authorisation, assembly release, upload/schedule authorisation, or Ben-watch release.

---

## 1. Independent Cryptographic, Determinism & Hygiene Audit (`ALL PASS`)

Verified directly against HOS `origin/main`, PR `#1096` (`1b6b6f9ecc970baef785fd338cf209e803a8702f`), and `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5921_geometry_guides_v04/`:

1. **PR scope & privacy:** 5 files changed, 0 outside `jobs/reviews/J5921/`, 0 media files in git, 0 email addresses or secrets in diff (`EMAILS_IN_DIFF: []`), CI checks green (`no-desk-close`, `no-media`, `tests`).
2. **Pure-PIL AST & zero-input proof:** AST audit of `draw_guides_v04.py` (`73947fb911a55d550ade018b7209ae577555ab1d748e69560b4bbb79f75cb54e`) confirms imports ONLY `math`, `sys`, `pathlib.Path`, `PIL.{Image,ImageDraw,ImageFont}` and **zero** `open`/`read`/`load` calls — zero image reads, zero external inputs, zero archive pixels.
3. **Bit-for-bit deterministic reproduction:** Re-running `draw_guides_v04.py` into a fresh scratch folder under `/Volumes/MiniWork/scratch/` reproduced **6/6 PNGs bit-for-bit identically** (`SHA-256` exact match to all 6 NAS PNGs in `J5921_geometry_guides_v04/`):
   - `P4_08a_guide_clean_v04.png`: `7a48cae909052e617942f2ea3ef11344ea7a2e1520870d4d7f62f0f1b5cb5473` (`11,511 B`, `1376x768 RGB`, zero lettering)
   - `P4_08a_guide_v04.png`: `cecff08131a436f9a61e58711b55103e55aa6e99f1241e78bba8767cd6549153` (`69,096 B`, `1376x768 RGB`)
   - `P4_09a_guide_clean_v04.png`: `0bf37c1ea42652e2c22c32c0d3f82ea1c7835bb8c223fb73a226c0b67a9312a5` (`14,246 B`, `1376x768 RGB`, zero lettering)
   - `P4_09a_guide_v04.png`: `251c3ac27e82858377feabbf1f9017fda7767e3c7ab6bdc07af080bfe89b9064` (`62,813 B`, `1376x768 RGB`)
   - `P5_15a_guide_clean_v04.png`: `6010b711b7b3884c9af02b6b29ee861ed9ab91623584a9354e100a3f963720b9` (`11,544 B`, `1376x768 RGB`, zero lettering)
   - `P5_15a_guide_v04.png`: `9a9b7cf1144c0b3de0e9bb7235fee6909ccf4bd7c2e5499dcc55bbdde2d0dbb0` (`61,513 B`, `1376x768 RGB`)
4. **Git vs NAS parity & prompt lock hashes:**
   - `draw_guides_v04.py` (`73947fb9...`), `GUIDES_v04.json` (`709c590d...`), and `PROMPTS_v04.json` (`083569177854d4f45b6b05d4a20ee8189920f6df2ce7b84b8b45654cb8b0265f`) match bit-for-bit between PR `#1096` and NAS `J5921_geometry_guides_v04/`.
   - `guided_style_lock` (`f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929`) and verbatim `J5737` anti-leakage suffix (`15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6`) verified unchanged.
   - Row list is strictly `["P4:08a", "P4:09a", "P5:15a"]` (`P5:07b` excluded).
5. **Preserved files & base scripts untouched:**
   - Shared base scripts untouched: `_flow_still_v01.py` (`84a6e1610062`), `_mint_flow_v01_pass1.py` (`aa1a51166be7`).
   - Preserved v04 stills verified untouched: `P4:08a` (`a82c0ef4`), `P4:09a` (`fd8b27fd`), accepted `P5:07b` (`5f9d1ba7`), `P5:15a` (`e2646ccd`).
   - Preserved v03 clean guides verified untouched: `62c1f360`, `9d8da20d`, `c5ba8e5f`, `32dbd862`.
   - HOS 011 `status.json` untouched (`509942803084`).

---

## 2. Direct Visual & Geometric Audit (All 3 Rows)

1. **`P4:08a` & `P4:09a` — Column Monolith (J5895 FAIL #2 Fixed):**
   - The v03 dark brown central vertical bar is completely gone. Direct mid-height luma scan across the clean v04 red-granite shaft confirms smooth single-cylinder shading with zero dark cleft:
     - `P4:08a` (`y=430`, `x=645..731`, `87 px`): left `113.6`, centre `120.1`, right shadow edge `93.5` (min interior `93.5`, max `129.7`).
     - `P4:09a` (`y=670`, `x=563..717`, `155 px`): left `110.4`, centre `120.1`, right shadow edge `90.6` (min interior `90.6`, max `129.7`).
   - `P4:08a` now shows **one** unified collar ring (`1.12x` shaft width) above two plain stone steps; `P4:09a` runs cleanly out the bottom of the frame.
   - Prompts reinforce one solid fused monolith, one unified base collar, and explicit bans on twin shafts, twin base collars, and dark vertical grooves/lines.
   - *Non-blocking note for v05 review:* `P4:09a`'s prompt includes *"it stands on ONE single unified stepped base collar"* immediately before *"The columns run out of the bottom of the frame"*; the clean v04 guide clearly crops the shaft at the bottom without a base, and `CHECKS_v04.md` #7 guards against any accidental zoom-out.

2. **`P4:08a` & `P4:09a` — Seated Good Samaritan's Knees (J5895 FAIL #4 Fixed):**
   - Black stick legs and the ambiguous symmetric grey trapezoid from v03 are removed.
   - One continuous draped asymmetric silhouette shows the viewer-RIGHT thigh climbing to a clearly raised knee peak (`(0.88, 0.43)` of group box, above the youth's chest line `0.51`) behind the youth's ribcage and hanging arm, while the viewer-LEFT thigh slopes cleanly down to a clearly low knee (`(0.03, 0.92)`) near the left chamfered slab corner.
   - All previously passing elements (squat flat-sided octagonal oak-leaf frieze capital, flat chamfered slab, upright sagging kneeling youth head viewer-right, touching hands, wide park / Option B blue-sky autumn-leaves framing) are preserved intact.

3. **`P5:15a` — Midground Tray, Narrow Cone & Far-Left Window (J5895 FAIL #4 Fixed):**
   - White enamel instrument tray (`x=640..940`) stands on the exact same continuous bench line (`y=640`) as the boiler and bottle bases, immediately right of the bottle and directly beneath the nozzle.
   - Tighter, steeper straight-ray cone (`72.8°` and `48.2°` below horizontal) originates at exact nozzle tip `(592, 272)` and lands **18% inside both tray rims** (`x=694..886`, target `(790, 601)`) among the steel instruments, with completely clear air above and past the tray's right rim.
   - Window and sill moved far left (`sill right x=320`, well left of nozzle tip `x=592`), completely out of the spray path.
   - Boiler-bottle contact, single brass nozzle body, horizontal pipe + vertical siphon ending inside it, wooden handle, square cap, and far-right brass microscope are preserved intact.

---

## 3. Chief Ruling on `P5:15a` House-Style Image 2 Question (`KEEP CANONICAL 3-CHIP ORDER`)

Producer `claudecode` specifically asked the Chief to decide whether to swap house-style Image 2 (`10_mint_jar_v01.jpg`) for `P5:15a` instead of relying on the prompt ban.

**Direct visual inspection of both house-style references resolves this cleanly:**
- **`04_sunny_window_v01.jpg` (`cdb8b421`, Image 1)** — not just `10_mint_jar_v01.jpg` (`311fe7b8`, Image 2) — depicts **eight glass jars containing green leaves** lined across a wooden window-sill bench behind a foreground wooden table beneath a centered 3×3 sunny window. That is the exact layout (left tall leaf jar + right small leaf jars + two-tier table split + centered 3×3 window) that leaked into rejected `P5_15a_still_v04.png`.
- Swapping **only** Image 2 (`10_mint_jar_v01.jpg`) would therefore **not** remove the primary leaf-jar source (`04_sunny_window_v01.jpg`).
- Conversely, replacing both channel-wide canonical house-style references is unnecessary: accepted **`P5_07b_still_v04.png` (`5f9d1ba7`)** used the exact same canonical 3-chip attachment order `[04_sunny_window_v01.jpg, 10_mint_jar_v01.jpg, clean_guide]` for a sunlit Victorian apothecary bench and produced **zero leaves, zero mint jars, and zero two-tier table split**.
- `P5:15a` v04's leak happened because the v03 guide placed a centered window directly behind the spray (mirroring `04_sunny_window_v01.jpg`'s composition) with no prompt ban on leaves/plants.

**Ruling:** **KEEP the canonical 3-chip attachment order** `[04_sunny_window_v01.jpg (cdb8b421), 10_mint_jar_v01.jpg (311fe7b8), <row>_guide_clean_v04.png]` for all three rows (`P4:08a`, `P4:09a`, `P5:15a`), relying on v04's far-left window (`sill right x=320`), unified bench line (`y=640`), and explicit prompt ban on green leaves, mint, plants, herbs, and jars of leaves/herbs. **Contingency:** if `P5:15a` v05 still shows any leaf/plant/herb jar carryover despite these v04 fixes, a follow-up ruling may authorize substituting an accepted zero-plant HOS 011 indoor still (`P5_07b_still_v04.png`, `5f9d1ba7`) for the indoor style reference.

---

## 4. Recommended Next Step (For Elected Chief) & Preserved Holds

- **Recommended bounded zero-credit v05 still commission (NOT yet queued; for elected Chief to queue after merging this PR):** `claudecode`, `image`, 3 Creates max, 0 retries, 0 credits / GBP 0:
  - **Rows ONLY:** `P4:08a`, `P4:09a`, `P5:15a` (`P5:07b` strictly excluded).
  - **Exact literal `resolved_full_prompt` from `PROMPTS_v04.json` (`08356917...`)** verified by SHA-256 before each Create (`0e595722...`, `637f0b09...`, `1a1d71e9...`); `guided_style_lock` (`f64f0247`) and verbatim `J5737` suffix (`15a9bea3`) unchanged; do NOT edit shared base `_flow_still_v01.py` or `_mint_flow_v01_pass1.py`.
  - **Exact 3-chip attachment order:** `[04_sunny_window_v01.jpg (cdb8b421), 10_mint_jar_v01.jpg (311fe7b8), <row>_guide_clean_v04.png]` (`7a48cae9...`, `0bf37c1e...`, `6010b711...`). NEVER attach labelled v04 guides, rejected v04 stills (`a82c0ef4`, `fd8b27fd`, `e2646ccd`), or archive photos.
  - **Accepted Flow driver / guards:** Same durable pre-Create `SharedFlowAccounting` lock, live UI verification (`Nano Banana 2.1`, `x1`, `16:9`, `High`, verified Ultra account, `"Generating will use 0 credits"`), `=s0` byte match, exact 1 new media ID per Create, prompt_exact, duplicate check across all prior HOS 011 NAS PNGs (including `J5895_guided_stills_v04`), saved to a NEW versioned NAS folder `04_Generated-Clips/<job_id>_guided_stills_v05/`, returned in a draft PR on HOS for independent non-producer Chief review against `CHECKS_v04.md`.
- **Preserved holds (all untouched):** `HOS draft PR #1096` (`1b6b6f9e`, remains OPEN/UNMERGED), `HOS draft PR #1079`, `J5895`, `J5717`, `J5729`, `J5924` (`P3:08b`), `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, `HOS 011 status.json`, all preserved NAS assets, and Ben's final watch.
