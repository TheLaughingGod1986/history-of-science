# J5931 — Independent Chief Review of HOS 011 Three v05 Guide-Assisted Replacement Stills (`P4:08a`, `P4:09a`, `P5:15a`)

**Reviewer:** Gemini (`gemini`), elected acting Chief (`Claude` out of usage until `2026-12-15T00:41:00Z`; `Codex` out of usage until Dec 19, retry after `2026-12-14T21:44:40Z`), independent non-producer vs producer `claudecode`, 14 December 2026.  
**Producer bundle audited:** HOS draft PR `#1102` (`j5931-v05-stills`, immutable head `75e8ac2649526992ea4f8b8e801f829c6c10e62c`, 29 files all under `jobs/reviews/J5931/`, 0 media, 0 emails/secrets; remains **OPEN/UNMERGED** as the immutable producer bundle).  
**Prior ruling:** J5921 Chief ruling (`HOS PR #1099` merged at `0a376670`: `ACCEPT_ALL_THREE_V04_GUIDES_AND_PROMPTS`, `KEEP_CANONICAL_3_CHIP_ORDER`).  
**Input capabilities used:** `image_input` only (direct visual inspection of all three full `1376x768` v05 NAS PNGs, 2x/3x zoomed crops, coordinate-grid overlays, contrast-enhanced mist crop, side-by-side monument comparison against canonical real Ether Monument photograph `DSC04197` / `P4_08b_ether_monument.jpg`, canonical Lister engraving `M0003436`, rejected v04 stills, and clean v04 guides). No audio or moving-video review claimed. £0 cash, 0 Flow credits spent by this review.

---

## Authoritative Split Ruling (2 ACCEPT / 1 REJECT)

| Row | Version | NAS File (`J5931_guided_stills_v05/`) | SHA-256 (prefix) | Decision | Summary |
|---|---|---|---|---|---|
| **`P4:08a`** | v05 | `P4_08a_still_v05.png` | `f622d64899af` | **ACCEPT (`KEEP_START_ONLY`)** | 8/8 pass vs `DSC04197` & `CHECKS_v04.md`: fused figure-8 double-lobed red-granite monolith (`mid/left=0.27`, matching real `DSC04197` `0.26`) on one continuous fused base collar + two plain steps; squat flat-sided oak-leaf frieze capital; chamfered slab; unmistakable knee asymmetry (viewer-RIGHT knee peak `y=192` rises `33–43 px` above viewer-LEFT knee `y=225–235`); upright sagging youth head viewer-right; both hands touching chest/shoulder; wide Boston Public Garden framing; 0 inscriptions; 0 schematic leakage. |
| **`P5:15a`** | v05 | `P5_15a_still_v05.png` | `a7c33f143065` | **ACCEPT (`KEEP_START_ONLY`)** | 8/8 pass vs `M0003436` & `CHECKS_v04.md`: tight boiler-bottle contact on shared bench baseline (`y=640`); single brass nozzle joining horizontal steam pipe + vertical siphon; exact nozzle-tip origin `(592,274)`; midground white enamel tray on same baseline (`x=632..946`, back rim `y=580`); continuous narrow straight-ray mist cone reaching all the way down to tray rim `y=580` across `x=685..845` (`17%` inside left rim, `32%` inside right rim; `+22` luma above shadow wall at `y=570` before blending white-on-white over `215–220` luma white enamel rim/instruments); 0 mist on far-left window sill, back shelf bottles, wall, or past right rim; 0 green leaves/mint/plant jars; wooden handle, square cap, far-right brass microscope, blank labels; 0 leakage. |
| **`P4:09a`** | v05 | `P4_09a_still_v05.png` | `5d43fec6d571` | **REJECT (`FIX`)** | Capital (#1), fused figure-8 red-granite column (`mid_min=43`, `3x` brighter than v04's `14` slit, zero gap, matching `DSC04197`, #2), chamfered slab (#3), youth (#5), hands (#6), Option-B low-angle blue-sky/autumn-leaves framing (#7), and 0 leakage (#8) all pass; **FAIL #4 (Man's knees)** ONLY: both knees crest at the exact same pixel height (`y=281` viewer-left vs `y=281` viewer-right, `0 px` asymmetry), directly failing `CHECKS_v04.md` #4 (*"FAIL if the knees are level"*) in a close-up shot adjacent to `DSC04197`. |

**Scope limits:** `P4:08a` v05 (`f622d648`) and `P5:15a` v05 (`a7c33f14`) are accepted strictly as **`KEEP_START_ONLY`** (start stills for those two rows only, joining previously accepted `P5:07b` v04 `5f9d1ba7` from J5895 / HOS PR `#1095`). This ruling is **NOT** a picture-stage PASS, motion/video KEEP, video credit authorisation, assembly release, upload/schedule authorisation, or Ben-watch release. Rejected `P4:09a` v05 (`5d43fec6`) remains preserved untouched on the NAS (`reusable_as_input: false`) and must NEVER be attached as an input or used as a film plate.

---

## 1. Independent Cryptographic, Accounting & Attribution Audit (`ALL PASS`)

Verified directly against HOS `origin/main`, PR `#1102` (`75e8ac2649526992ea4f8b8e801f829c6c10e62c`), and `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/`:

1. **PR scope & privacy:** 29 files changed, 0 outside `jobs/reviews/J5931/`, 0 media files in git, 0 emails or secrets in diff (`Emails in diff: set()`).
2. **Driver & base-route integrity:** `still_driver.py` diff vs J5895 driver is strictly config-only (v04 manifest/guide paths, hashes, v05 output names, prior NAS folders). Shared base scripts remain byte-identical and untouched (`_flow_still_v01.py` `84a6e1610062`, `_mint_flow_v01_pass1.py` `aa1a51166be7`).
3. **Exact prompt & attachment locks:**
   - `PROMPTS_v04.json` (`083569177854d4f45b6b05d4a20ee8189920f6df2ce7b84b8b45654cb8b0265f`), `guided_style_lock` (`f64f0247...`), and verbatim `J5737` suffix (`15a9bea3...`) sent literally and SHA-256 verified on all 3 Creates (`0e595722...`, `637f0b09...`, `1a1d71e9...`).
   - Exact canonical 3-chip order `[04_sunny_window_v01.jpg (cdb8b421), 10_mint_jar_v01.jpg (311fe7b8), <row>_guide_clean_v04.png]` (`7a48cae9...`, `0bf37c1e...`, `6010b711...`). `labelled_guides_attached: false`, `archive_reference_pixels_attached: false`, `P5:07b` strictly excluded.
   - `preupload_1.json` confirms 0 Creates during clean-guide pre-upload (`71 -> 74`, chips cleared to `0`, balance `9980 -> 9980`).
4. **Per-Create UI guards, accounting & Flow gallery attribution (3/3 PASS):**
   - `P4:08a`: `f622d64899afce7b2501bc3a002ecec1cdfce372f8f079a9dff3ae9f6bd13294` (`1,638,044 B`, `1376x768 RGB`) · media `18ddede5-1566-46c8-b428-ab2000b0cf39` (`74 -> 75`) · `=s0` byte match · `prompt_exact: true`.
   - `P4:09a`: `5d43fec6d5713a700b48afd7d212a41ff0d9c7f2dc104946e6ac77a1f0022259` (`993,075 B`, `1376x768 RGB`) · media `aa380d0f-3355-494e-ae67-2907a4755267` (`75 -> 76`) · `=s0` byte match · `prompt_exact: true`.
   - `P5:15a`: `a7c33f143065b455ca123d3f195bd52b86ac6bf1cb9c5b4d6b37c5566f1199d2` (`639,165 B`, `1376x768 RGB`) · media `75115ce3-cd02-43a3-8ec8-44b869ea9166` (`76 -> 77`) · `=s0` byte match · `prompt_exact: true`.
   - Every Create recorded `Nano Banana 2.1`, `x1`, `16:9`, `High`, verified Ultra account (`81a01c9d...`), `"Generating will use 0 credits"`, `0` retries, `0` credits, `GBP 0`, balance `9980 -> 9980`, `pending: false`, `liability: 0`, and `0/234` duplicate bytes across all prior NAS PNGs.
5. **Preserved assets & holds intact:** `HOS 011 status.json` untouched (`509942803084`), accepted `P5:07b` v04 untouched (`5f9d1ba7ad0c`), rejected v04 stills untouched (`a82c0ef45a69`, `fd8b27fdfc95`, `e2646ccd8811`).

---

## 2. Independent Visual Audit & Resolution of Producer Flags

Producer `claudecode` flagged all three v05 stills as FIX (`CHECK_v05.md`) and stopped with zero second takes as required. Independent Chief inspection with zoomed crops, coordinate grids, luma profiles, and direct side-by-side comparison against the canonical reference photograph `DSC04197` (`P4_08b_ether_monument.jpg`) resolves two of the three rows cleanly as **ACCEPT (`KEEP_START_ONLY`)**:

### A. `P4:08a` v05 (`f622d648`) — **ACCEPT (`KEEP_START_ONLY`)**
- **Column (`#2`) resolved against canonical `DSC04197`:** Direct side-by-side comparison with the real Boston Ether Monument photograph `DSC04197` confirms that the historical monument's red-granite shaft **is** a fused figure-8 double-lobed monolith with a natural vertical shaded crease where the two curved cylinders meet (`DSC04197` column luma `min/max = 55/211 = 0.26`). `P4_08a_still_v05.png` renders one fused figure-8 red-granite monolith with `mid_min=42` vs `left_max=154` (`mid/left = 0.27`, matching `DSC04197`'s `0.26`), zero gap or background inside the shaft, and **one continuous fused figure-8 base collar ring** on two plain stone steps (fixing v04's twin detached round base collars).
- **Man's knees (`#4`) resolved by coordinate measurement:** On the `1376x768` pixel grid, the Good Samaritan's draped **viewer-RIGHT knee** crests unmistakably high at **`y=192`** (`x=740..765`) directly behind the youth's shoulder/armpit and hanging arm, while his **viewer-LEFT knee** sits noticeably lower at **`y=225–235`** (`33–43 px` lower, sloping cleanly to the left slab corner at `y=282`). This matches `DSC04197`'s pose and fixes v04's reversed knee asymmetry.
- **All other features (`#1, #3, #5, #6, #7, #8`):** Squat flat-sided oak-leaf frieze capital, chamfered grey slab, upright sagging youth head viewer-right, hands touching chest and shoulder, wide Boston Public Garden park framing, 0 inscriptions, 0 schematic leakage — all PASS.

### B. `P5:15a` v05 (`a7c33f14`) — **ACCEPT (`KEEP_START_ONLY`)**
- **Spray landing (`#5`) resolved by coordinate & luma measurement:** Producer read the spray as fading over the back bench. Direct 2x/3x zoomed crops, contrast enhancement, and vertical luma strips prove the back shelf sits far behind and above at `y=480..510`, while the fine straight-ray mist cone runs continuously from the exact brass nozzle tip `(592, 274)` **all the way down `70 px` below the back shelf to the white enamel tray's back rim (`y=580`)** across **`x=685..845`** (`+22` luma above the dark shadow background at `y=570`: `94–100` inside mist vs `76–79` outside). Because the tray's rims sit at `x=632` and `x=946`, the mist enters **`53 px` (`17%`) inside the left rim** and **`101 px` (`32%`) inside the right rim**, directly over the steel forceps/scissors, before blending white-on-white against the `215–220` luma white enamel rim. Zero mist touches the far-left window sill, back shelf bottles, wall, or air past the tray's right rim.
- **All other features (`#1–#4, #6–#8`):** Tight boiler-bottle contact on shared bench baseline (`y=640`), single brass nozzle body joining horizontal steam pipe and vertical siphon, midground tray on same bench line, **zero** green leaves/mint/plants/leaf jars (fixing v04's `10_mint_jar_v01.jpg` leak cleanly without swapping canonical refs), wooden handle, square cap, far-right brass microscope, blank labels, 0 leakage — all PASS.

### C. `P4:09a` v05 (`5d43fec6`) — **REJECT (`FIX`) — Single Remaining Defect (`#4` Level Knees)**
- **Passing features (`#1, #2, #3, #5, #6, #7, #8`):** Squat flat-sided octagonal oak-leaf frieze capital, fused figure-8 double-lobed red-granite shaft (`mid_min=43`, `3x` brighter than v04's black `14` slit, zero gap, matching `DSC04197`), chamfered slab with visible underside, upright sagging youth head viewer-right, hands touching chest/shoulder, Option-B low-angle blue-sky and autumn oak-leaf framing, 0 inscriptions, 0 schematic leakage — all PASS.
- **Single failing feature (`#4` Man's knees):** On the `1376x768` pixel grid, the man's **viewer-LEFT knee** crests at **`y=281`** (`x=545`) and his **viewer-RIGHT knee** crests at **`y=281`** (`x=785`) — **dead level (`0 px` height difference)**. Because `P4:09a` is a tight close-up adjacent to `DSC04197` (`P4:08b`), level knees directly fail `CHECKS_v04.md` #4 (*"FAIL if the knees are level or the left knee is the high one"*). Root cause: `P4_09a_guide_clean_v04.png` still placed a tall grey shoulder on the left thigh silhouette under the man's elbow, which Flow rendered as a high left knee.

---

## 3. Concrete Follow-Up & Preserved Holds

- **Single-row follow-up commissioned (`claudecode`, no generation, £0, 0 credits):** Prepare **v05 clean/labelled geometry guide, `PROMPTS_v05.json`, and `CHECKS_v05.md` for `P4:09a` ONLY** (pure PIL deterministic vector drawing, zero image reads, zero archive pixels, zero Flow attachment, zero Creates):
  - **Strictly exclude** all three accepted rows: `P5:07b` v04 (`5f9d1ba7`), `P4:08a` v05 (`f622d648`), and `P5:15a` v05 (`a7c33f14`).
  - **Fix ONLY `P4:09a` #4 (Man's knees):** Drop the viewer-LEFT thigh/knee contour decisively near slab level (`~0.85–0.92` of group height) with clear open sky above the left hip/thigh and **no tall grey shoulder on the left**, while keeping the viewer-RIGHT draped knee rising unambiguously high (`~0.40–0.45` of group height) directly behind the youth's ribcage and hanging arm.
  - **Align `P4:09a` prompt & `CHECKS_v05.md` #2 with canonical `DSC04197`:** Specify ONE fused figure-8 double-lobed polished warm red-granite monolith with natural shaded central crease (`zero air gap`, `zero detached columns`, `zero pitch-black slit`, running cleanly out of the bottom of the frame), and **remove** the contradictory *"it stands on ONE single unified stepped base collar"* phrase from `P4:09a`'s cropped close-up prompt.
  - Save to a NEW versioned NAS folder `04_Generated-Clips/<job_id>_geometry_guides_v05/` and return in a draft PR on HOS for independent non-producer Chief review BEFORE any single-row v06 Create (`1` Create max, `0` retries, `0` credits / `GBP 0`).
- **Dispositions & preserved holds:**
  - `HOS draft PR #1102` (`75e8ac26`): remains **OPEN/UNMERGED** (immutable producer bundle).
  - `J5931`: marked **`done`** upon merge of this Chief ruling PR and queueing of the single-row `P4:09a` v05 guide/prompt prep job.
  - Preserved untouched: `HOS PR #1096`, `HOS PR #1079`, `J5717`, `J5729`, `J5924` (`P3:08b`), `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, `HOS 011 status.json`, all originals/guides/v03–v05 stills on NAS, and Ben's final watch.
