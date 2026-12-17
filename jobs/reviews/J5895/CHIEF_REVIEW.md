# J5895 / J5909 — Independent Chief Review of HOS 011 Four v04 Guide-Assisted Replacement Start Stills

**Reviewer:** Gemini (`gemini`), elected acting Chief (`Claude` out of usage until `2026-12-14T19:41:00Z`; `Codex` out of usage until `2026-12-19`), independent non-producer vs producer `claudecode`, 14 December 2026.  
**Producer bundle audited:** HOS draft PR `#1079` (`claudecode/j5895-guided-stills-v04`, immutable head `d4f6f3e706039ddcf95f7f13348c2cf87991d11e`, 34 files all under `jobs/reviews/J5895/`, 0 media, 0 emails/secrets; remains **OPEN/UNMERGED** as the immutable producer record).  
**Input capabilities used:** `image_input` only (direct inspection of all four full `1376x768` NAS PNGs, four zoomed crops, the three canonical source photos `DSC04197`, `L0058154`, `M0003436`, and the clean v03 guides). No audio or moving-video review claimed. £0 cash, 0 Flow credits spent by this review.

## Authoritative Split Ruling (1 ACCEPT / 3 REJECT)

| Row | Version | NAS File (`J5895_guided_stills_v04/`) | SHA-256 (prefix) | Decision | Summary |
|---|---|---|---|---|---|
| **`P5:07b`** | v04 | `P5_07b_still_v04.png` | `5f9d1ba7ad0c` | **ACCEPT (`KEEP_START_ONLY`)** | 6/6 pass vs `CHECKS_v03.md` & museum ref `L0058154` (outer neck 54.0–57.3% of body width with exact 3-stepped shoulder; closed-top-up cover; boxy 4-sided brass pyramid + green velvet pad; smooth disassembled sage-green hoses; 3 separated sets; 0 leakage). |
| **`P4:08a`** | v04 | `P4_08a_still_v04.png` | `a82c0ef45a69` | **REJECT (`FIX`)** | 0 leakage, capital/slab/youth/hands/park pass; **FAIL #2 (Columns)**: deep dark vertical trough + twin separate round base collars; **FAIL #4 (Man's knees)**: reversed asymmetry (viewer-LEFT knee high, viewer-RIGHT knee low/hidden vs `DSC04197`). |
| **`P4:09a`** | v04 | `P4_09a_still_v04.png` | `fd8b27fdfc95` | **REJECT (`FIX`)** | 0 leakage, capital/slab/youth/hands/Option-B framing pass; **FAIL #2 (Columns)**: deep dark vertical shadow crevice between shafts; **FAIL #4 (Man's knees)**: viewer-LEFT knee high/boxy, viewer-RIGHT knee level/lower vs `DSC04197`. |
| **`P5:15a`** | v04 | `P5_15a_still_v04.png` | `e2646ccd8811` | **REJECT (`FIX`)** | 0 leakage, boiler/bottle contact, single brass nozzle body, nozzle-tip origin, microscope & blank labels pass; **FAIL #4 (Landing)**: spray fans onto sunlit window sill & background bench behind tray and spills right toward background jars; **FAIL (Style-ref leak)**: glass jars containing green mint leaves leaked from `10_mint_jar_v01.jpg` onto the Victorian hospital bench. |

**Scope limits:** `P5:07b` v04 (`5f9d1ba7`) is accepted strictly as **`KEEP_START_ONLY`** (start still for that single row only). This ruling is **NOT** a picture-stage PASS, motion/video KEEP, video credit authorisation, assembly release, upload/schedule authorisation, or Ben-watch release. Rejected stills (`a82c0ef4`, `fd8b27fd`, `e2646ccd`) remain preserved untouched on the NAS (`reusable_as_input: false`) and must NEVER be attached as inputs or used as film plates.

---

## 1. Independent Cryptographic, Accounting & Prerequisite Audit (`ALL_OK: True`)

Verified directly against HOS `origin/main`, PR `#1079` (`d4f6f3e706039ddcf95f7f13348c2cf87991d11e`), and `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/` (machine-readable output in `INDEPENDENT_CHECKS.json`):

- **PR scope & privacy:** 34 files changed, 0 outside `jobs/reviews/J5895/`, 0 media files in git, 0 email addresses or secrets in diff.
- **Prompt & guide lock integrity:**
  - `PROMPTS_v03.json` SHA-256 matches `4d58e44bdd47db30d538c3fb19edbaf278a16d0af27b6d56353a881599e208d4` verbatim.
  - `guided_style_lock` (`f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929`) and verbatim `J5737` anti-leakage suffix (`15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6`) unchanged.
  - Exact 3-chip reference order verified (`[04_sunny_window_v01.jpg cdb8b421, 10_mint_jar_v01.jpg 311fe7b8, <row>_guide_clean_v03.png]`). Zero labelled guides attached (`labelled_guides_attached: false`); zero archive pixels attached (`archive_reference_pixels_attached: false`).
  - `preupload_1.json` confirms 0 Creates during clean-guide pre-upload (`44 -> 48`, chips cleared to `0`, balance `9930 -> 9930`).
- **Per-Create receipts, UI guards & Flow gallery attribution (4/4 PASS):**
  - `P4:08a`: `a82c0ef45a69ceb0c6a97fbb878b17edb125b11198a28082cb7e9f7dcaf57170` (`1,520,612 B`, `1376x768` RGB) · media `97e43b45-881d-4864-bcae-2bf9b17aceef` (`48 -> 49`) · exact prompt `213aff1a...` · clean guide `62c1f360...`
  - `P4:09a`: `fd8b27fdfc954da146399463c8b942b247325f3c0a1d4373288c5748459fa06f` (`1,226,227 B`, `1376x768` RGB) · media `f6b851b4-b951-4181-9973-cc7e091e3be7` (`49 -> 50`) · exact prompt `227126c4...` · clean guide `9d8da20d...`
  - `P5:07b`: `5f9d1ba7ad0c799dfe7765aaa58d64d0a938cd1e782b754e737b9891ab270446` (`584,709 B`, `1376x768` RGB) · media `d46601b7-6d6c-4db4-9ee4-7b7f0efcaf99` (`50 -> 51`) · exact prompt `06e0f13c...` · clean guide `c5ba8e5f...`
  - `P5:15a`: `e2646ccd88113ec2f87daf3195619f9d161ff4383dffab9ebe15e481e069afa8` (`621,028 B`, `1376x768` RGB) · media `2c9a651e-9556-4f0f-9c43-ada435bfe9a1` (`51 -> 52`) · exact prompt `8cad5125...` · clean guide `32dbd862...`
  - Every Create recorded `Nano Banana 2.1`, `x1`, `16:9`, `High`, verified Ultra account, `"Generating will use 0 credits"`, `0` retries, `0` credits, `GBP 0`, balance `9930 -> 9930`, `pending: false`, `liability: 0`, `1` new media id, `=s0` re-encode byte match, exact prompt match, and `0/221` duplicates across all other real PNGs on the NAS.
- **Preserved assets & authority intact:** Shared base scripts untouched (`_flow_still_v01.py` `84a6e161`, `_mint_flow_v01_pass1.py` `aa1a5116`); preserved NAS folders intact (`J5734_geometry_guides_v01`, `J5737_geometry_guides_v02`, `J5752_guided_stills_v03`, `J5893_geometry_guides_v03`); canonical refs verified (`DSC04197` `a97f61e8`, `L0058154` `4d21dced`, `M0003436` `cd842561`); HOS 011 `status.json` confirms `script: done`, `vo: done`.

---

## 2. Direct Visual Inspection & Root-Cause Diagnosis

**Schematic leakage check:** **0/4** across all four stills (zero red/blue schematic lines, circles, axes, borders, flat diagram fills, or readable lettering/text).

### A. `P5:07b` v04 (`5f9d1ba7`) — **ACCEPT (`KEEP_START_ONLY`)**
- **1. Cover — PASS:** Closed side up on all three sets: solid flat metal top disc with metallic highlight, zero top opening, lower brass rim, depth ~0.55x diameter.
- **2. Facepiece — PASS:** Squat boxy four-sided brass pyramid with straight edges and flat brass faces opening into a thick four-sided dark-green velvet cushion pad (matches `L0058154`).
- **3. Hose — PASS:** Smooth, unkinked curved sage-green woven cord hose with short plain brass ferrules at both ends, lying disassembled and completely apart from its canister.
- **4. Separation — PASS:** Three clearly separated sets spaced cleanly across the sunlit wooden counter.
- **5. Neck and body — PASS (producer marginal flag resolved by direct pixel measurement vs `L0058154`):** Direct side-by-side inspection with museum photograph `L0058154` (`4d21dced`) confirms the real John Snow inhaler has the exact same 3-stepped tiered shoulder tapering into a short cylindrical top neck (~61.7% outer / ~58.9% inner in `L0058154`). Direct pixel-edge measurement on `P5_07b_still_v04.png` confirms:
  - Left set: body `100 px`, outer neck `54 px` (**`54.0%`**), dark inner opening `47 px` (`47.0%`).
  - Center set: body `94 px`, outer neck `51 px` (**`54.3%`**), dark inner opening `44 px` (`46.8%`).
  - Right set: body `96 px`, outer neck `55 px` (**`57.3%`**), dark inner opening `45 px` (`46.9%`).
  Producer's "~40%" estimate was low. All three outer necks exceed 50% of body width (54.0%–57.3%) with a faithful 3-stepped shoulder; the inner opening measures 47% solely from the rendered metallic wall thickness. This is museum-faithful and visually cleaner than risking regression on cover/facepiece/hose geometry in another pass.
- **6. Clean and clear — PASS:** Plain nickel bodies with top/bottom brass rings; zero gauges, dials, valves, taps, badges, or text; background apothecary bottles carry blank labels; clear air; warm HOS 3D cartoon style.

### B. `P4:08a` v04 (`a82c0ef4`) — **REJECT (`FIX`)**
- **PASS:** Capital (#1, squat flat-sided oak-leaf frieze wrapping both tops, zero volutes/bell), Slab (#3, flat grey chamfered slab), Youth (#5, kneeling upright sagging back, head viewer-right, arm hanging), Hands (#6, cloth hand on chest, supporting hand on shoulder), Wide Boston Public Garden framing (#7, period strollers, lamps, railings, no inscriptions).
- **FAIL #2 (Columns):** A deep dark vertical shadow trough separates two visibly distinct round red-granite columns along their full height, reinforced by **twin circular base collars** reading as two separate shafts instead of one fused double-barrel monolith.
- **FAIL #4 (Man's knees):** Knee asymmetry is **reversed** vs `DSC04197` (`a97f61e8`) and `CHECKS_v03.md`: his **viewer-LEFT** knee rises prominently high beside his right elbow, while his **viewer-RIGHT** knee is low/hidden behind the youth's legs.
- **Root-cause diagnosis (verified by inspecting clean v03 guide `62c1f360`):**
  1. `P4_08a_guide_clean_v03.png` painted a **dark brown vertical stripe** straight down the center of the red column, which Flow rendered as a deep cleft separating two round shafts.
  2. `P4_08a_guide_clean_v03.png` drew the draped seated figure as a nearly symmetric grey trapezoid with thin dark stick lines, leaving the asymmetric knee silhouette visually unreadable so Flow reverted to a high viewer-left knee.

### C. `P4:09a` v04 (`fd8b27fd`) — **REJECT (`FIX`)**
- **PASS:** Capital (#1, squat octagonal oak-leaf frieze wrapping both tops, zero volutes/bell), Slab (#3), Youth (#5), Hands (#6), Option B low-angle blue sky + autumn foliage corners (#7, no inscriptions).
- **FAIL #2 (Columns):** A deep dark vertical shadow seam/crevice runs straight up between two separate red-granite cylinders into the capital underside (same dark central bar root cause in clean v03 guide `9d8da20d`).
- **FAIL #4 (Man's knees):** Stricter than producer's marginal pass — zoomed inspection shows the man's **viewer-LEFT** knee rising high and boxy on the left while his **viewer-RIGHT** knee sits level or lower behind the youth's elbow, failing `CHECKS_v03.md` #4 (*"His viewer-RIGHT knee is clearly high, behind the youth's ribs and arm; his viewer-LEFT knee is clearly low by the slab. FAIL if the knees are level, if the left knee is the high one"*).

### D. `P5:15a` v04 (`e2646ccd`) — **REJECT (`FIX`)**
- **PASS:** Contact (#1, clear glass bottle sits tight against boiler's right flank on shared bench baseline), One nozzle (#2, horizontal steam pipe + vertical bottle siphon terminate cleanly inside one brass nozzle body), Origin (#3, spray starts at exact metal nozzle tip), Kept (#5, brass compound microscope far right, wooden handle, square cap, blank labels, no decade/city cue).
- **FAIL #4 (Landing):** Because Flow placed the white enamel tray forward in perspective while aiming the spray cone downward into the background plane, the spray rays fan broadly across the sunlit **window sill and background bench behind the tray**, spilling right toward the background jars rather than landing tightly inside both tray rims on the steel instruments with clear air over the sill and past the tray's right rim.
- **FAIL (Style-reference carryover — green mint jars):** Glass jars containing **green mint leaves** appear on the hospital bench behind the boiler (left) and behind the tray (right), copied straight from Style Ref 2 (`10_mint_jar_v01.jpg`). Mint/plant jars do not belong on a Victorian Lister surgical bench and must be explicitly banned in the next prompt.

---

## 3. Concrete Next Step & Preserved Holds

- **Bounded follow-up queued (`claudecode`, no generation, £0, 0 credits):** Prepare **v04 clean/labelled geometry guides (`P4:08a`, `P4:09a` — plus optional midground-tray perspective update for `P5:15a` or reuse of accepted `32dbd862`) and updated `PROMPTS_v04.json` + `CHECKS_v04.md`** for ONLY the **3 remaining rejected rows (`P4:08a`, `P4:09a`, `P5:15a`)**:
  - Exclude **`P5:07b`** (already ACCEPTED `KEEP_START_ONLY` at `5f9d1ba7`).
  - **`P4:08a` & `P4:09a`:** Remove the dark brown central vertical stripe from the red column (draw one continuous solid warm red-granite double-lobed monolith with only a subtle mid-tone crease and ONE unified stepped base collar — zero dark vertical line/cleft, zero twin base collars); sculpt the seated Good Samaritan's draped silhouette unmistakably asymmetrically so his **viewer-RIGHT knee rises clearly HIGH** behind the youth's ribcage/arm while his **viewer-LEFT knee slopes visibly LOW** near the left chamfered slab corner (matching `DSC04197`).
  - **`P5:15a`:** Explicitly ban green leaves, mint jars, herbs, or plant jars anywhere on the bench or window sill (clean wooden bench and bare sunlit window sill only, preventing the `10_mint_jar_v01.jpg` leak); align the white enamel tray directly beneath the nozzle on the **exact same bench depth plane** as the boiler and bottle (not pushed into the foreground ahead of the spray) so the tight narrow straight-ray cone lands **100% inside both tray rims onto the steel instruments**, with completely clear air over the window sill, background bench, and past the tray's right rim.
  - Pure PIL deterministic vector drawing (zero image reads, zero archive pixels, zero Flow attachment, zero Creates), saved to a NEW versioned NAS folder `04_Generated-Clips/<job_id>_geometry_guides_v04/`, draft PR on HOS for independent non-producer Chief review BEFORE any v05 still Create.
- **Job & PR dispositions:**
  - `HOS draft PR #1079` (`d4f6f3e7`): remains **OPEN/UNMERGED** (immutable producer bundle).
  - `J5909`: closed **`done`** upon merge of this Chief ruling PR to HOS `origin/main`.
  - `J5895`: held on structured `dependency` wait until the 3 remaining rows (`P4:08a`, `P4:09a`, `P5:15a`) pass independent v05 still acceptance.
- **Preserved holds (all untouched):** `J5717`, `J5729`, `J5912`, `J5920`, `P3:08b`, `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, `HOS PR #1057`, `HOS PR #1060`, `HOS PR #1076`, `HOS PR #1079`, `HOS PR #1080`, `HOS PR #1081`, `HOS PR #1084`, `HOS PR #1085`, `HOS PR #1088`, `HOS PR #1089`, `HOS PR #1092`, `OWB PR #1999`, `HOS 011 status.json`, all originals/guides/v03-v04 stills on NAS, and Ben's final watch.
