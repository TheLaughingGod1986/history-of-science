# J6056 — Offline Composition Correction Proposal: HOS 011 `P3:08b` v06

- **Job:** `J6056` (`kind: review`, specialist worker `gemini` — worker only, **not** elected Chief; elected Chief is `codex`).
- **Authorised by:** Codex, elected acting Chief, under `J6049` (`OWB PR #2026` @ `8777b895f3`, `jobs/reviews/J6049/REVIEW.md` and `NEXT_STEP.md`, 15 December 2026).
- **Preparation Scope Only:** **`0` Flow Creates, `0` Flow attachments, `0` browser generation sessions, `0` live driver runs, `0` NAS writes, `0` credits, `GBP 0`**. No existing accepted art, rejected still, producer draft (`HOS #1139` / `#1140`), shared base script, or `HOS 011 status.json` is modified.
- **Target Row (Single Row Only):** `HOS 011_Surgery-Before-Anaesthesia`, `P3:08b` v06 (`v02_source_sha256: 266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19`, locked source window `0.00–7.64 s`, locked VO unchanged).
- **Prior Evidence Reviewed Directly:** `J6044`, `J6045`, `J6046`, `J5946 PROMPTS_v05.json` (`9421d05c`), `J6048` independent review (`OWB PR #2024` exact head `8c4ea158827e5e5394ce2393de2039c7365a3bb6`), `J6049 REVIEW.md` + `NEXT_STEP.md`, plus direct full-resolution visual inspection of rejected `P3_08b_start_v05.png` (`6d7e26f1`), accepted `P3_08a_start_v02.png` (`a2172c31`), accepted `P3_06b_start_v02.png` (`8133e3fb`), and v05 clean guide (`c010a113`).

---

## 1. Executive Summary & Core Diagnosis

Across five attempts (`v01`–`v05`), `P3:08b` failed because **full-scene continuity references dominated Flow Nano Banana 2.1's spatial attention maps** even when contradicted by negative text (`"do NOT copy..."`) and a flat 2D PIL guide:

| Defect in Rejected v05 (`6d7e26f1`) | Direct Visual Root Cause in v05 | v06 Structural Fix |
|---|---|---|
| **1. Warren faces 3/4 front-RIGHT & gestures toward Abbott** | (a) `Image 3` (`a2172c31`) shows Warren left-of-centre facing right and extending both arms right toward Abbott; (b) v05 prose had an **anatomical shoulder contradiction** (*"his right shoulder turned away from Abbott"* while facing 3/4 front-left); (c) v05 guide drew a **symmetric front-on torso** with a **raised viewer-right hand at lapel**, which Flow mirrored and flung across the gap. | (a) **Withhold full-scene `a2172c31`** from v06 Flow inputs (3-image setup); (b) fix prose/guide anatomy to agree 100% (chest shifted viewer-left, near **anatomical LEFT shoulder** on viewer-right turned forward as a closed barrier away from Abbott); (c) **drop Warren's anatomical LEFT arm (viewer-right) straight down at his hip** (`y = 465`, `x_max = 0.405`), removing any raised viewer-right limb near the gap; (d) open **anatomical RIGHT arm** (viewer-left) toward **3 foreground lower-left male spectators**. |
| **2. Forearm/hand enters `x 0.45–0.58` gap** | Mirroring of v05's raised lapel hand + `a2172c31` right-reaching prior drove Warren's left hand to `x ≈ 0.41–0.52`. | Zero raised viewer-right arm in guide + zero `a2172c31` right-reach prior + verified `gap_character_pixels = 0` across `x 0.45–0.58` (actual character-free corridor `x 0.405–0.624`, `301 px` wide). |
| **3. Abbott's eyes read closed / asleep** | Direct pixel carryover from deeply sleeping Abbott in `Image 3` (`a2172c31`), compounded by verbatim `prompt_v03`'s word `"waking"` and tiny eyes in `c010a113`. | Withhold `a2172c31` (removes sleeping-eye pixels); draw crisp, large **OPEN AWAKE eyes** in `P3_08b_guide_clean_v06.png` (bright sclera, warm brown iris, dark pupil looking forward/down, white catchlight); explicitly disambiguate `"waking"` in `blocking` (*"fully AWAKE and calm (NOT drowsy, eyelids NEVER closed)"*). |
| **4. Compress reads as stiff collar-tab fused to shirt collar** | In `c010a113`, `comp = [1006, 298, 1032, 320]` sat only `14 px` above the collar junction (`y = 334`), jutted `14 px` past the right neck edge into mid-air, and used the exact same flat `LINEN` fill/outline as the shirt. | Raise a compact softly pillowed woven linen compress (`[1004, 296, 1024, 316]`, rounded `radius=7`, distinct brighter cream + curved soft fold creases) **higher on the upper-mid anatomical LEFT lateral neck** (flush to lateral neck contour) with **`26 px` (`>= 20 px` asserted) of uninterrupted bare warm neck skin above the turned-down pale shirt collar** (`collar_top_y = 342`) and 100% bare front throat (`x 980..1002`). |
| **5. Rear-right female-reading & near-Abbott juvenile-reading gallery outliers** | Direct pixel copy-paste of the exact upper-right window spectator (`x ≈ 0.68, y ≈ 0.30`) and smooth-faced near-Abbott front-row spectator (`x ≈ 0.62, y ≈ 0.56`) from `Image 3` (`a2172c31`). | Withhold `a2172c31` (eliminates both copied outlier pixels); enforce broad-shouldered mature adult male geometry across all `85` guide figures (`min shoulder/head ratio = 2.986 >= 2.5`); explicitly specify 100% adult male physicians/students in rear-right arched-window and near-Abbott front-row positions. |

---

## 2. Explicit Reference-Contamination Strategy (Proposed Reference Change)

> **Governance notice:** Reference changes below are an **offline proposal requiring independent non-producer review (`J6057`) and separate elected-Chief acceptance (`J6058`)**. They do **not** alter accepted continuity (`P3:08a` v02 `a2172c31` and `P3:06b` v02 `8133e3fb` remain untouched accepted start stills on NAS) and do **not** authorise sending any reference to Flow.

### Why Every Alternative Containing Generated Anchor Pixels Fails or Breaks Studio Rules
1. **Attaching full-scene `a2172c31` (`P3:08a` v02) as Image 3 (v05 approach) — REJECTED:** Empirically proven in `J6046`/`J6048`/`J6049` to inject all four contamination defects (sleeping Abbott, right-facing/right-reaching Warren, rear-right female-reading spectator, near-Abbott smooth-faced outlier) straight over both negative prose and a clean pure-PIL blocking guide.
2. **Attaching full-scene `8133e3fb` (`P3:06b` v02) — REJECTED:** Empirically proven in `v01`–`v04` to inject Morton/ether-globe contamination, mutual-gaze lock, pit two-shot lock, and the exact same two gallery outliers.
3. **Cropping, masking, flipping, or compositing heads out of `a2172c31` / `8133e3fb` — REJECTED (RULE CONFLICT):**
   - Violates the standing rule (*"do not paint-patch or edit generated pixels"*).
   - Even an unmodified rectangular head crop from `a2172c31` STILL supplies **right-facing Warren** and **closed-eye sleeping Abbott** (plus background gallery pixels behind their heads unless masked/painted out), and a crop from `8133e3fb` supplies **left-staring Abbott with Morton's glass mouthpiece touching his lips**.

### Proposed v06 Reference Architecture: **3-Image Pure-Guide-Assisted Setup (`exact_ref_count = 3`)**
Matches the exact proven 3-image architecture that passed Chief review on HOS 011 `P4:08a` v05 (`f622d648`), `P5:15a` v05 (`a7c33f14`), and `P4:09a` v06 (`J5953`), restoring Chief-locked `guided_style_lock` (`f64f0247`) **verbatim with zero substitution**:

| Slot | File | Verified SHA-256 | Role |
|---:|---|---|---|
| **1** | `04_sunny_window_v01.jpg` | `cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45` | House style, look only |
| **2** | `10_mint_jar_v01.jpg` | `311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720` | House style, look only |
| **3** | `J6056_p3_08b_guide_v06/P3_08b_guide_clean_v06.png` | `090fcf376de1b6b02c5190ee6e63d0ed072beda9e5088f7635cfe5327eb3d168` | Clean zero-lettering pure-PIL blocking, camera, pose, open-eyes, collar-separated lateral-neck compress, and 100% adult-male gallery schematic |

- **`detail_prefix`:** `"THREE ATTACHED IMAGES"`
- **Withheld (NOT rejected):** Accepted `P3:08a` v02 (`a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f`) is **withheld from Flow attachments for `P3:08b` v06 only**, remaining completely untouched on NAS as the accepted `P3:08a` start still and mandatory side-by-side post-Create likeness benchmark (alongside accepted `P3:06b` v02 `8133e3fb`).
- **Complete `never_attach` Exclusion List (all earlier exclusions preserved + v05 added):**
  - Rejected `P3:08b` v01 `a88a81cc3679f8f491c925956f8edf42e6445ad07fc36511bd1c7f29599206d1`
  - Rejected `P3:08b` v02 `da12bfc55bc9d1384cf4ea1c42c1aa55ab7a65c7072454381ab31237ac3fe871`
  - Rejected `P3:08b` v03 `d3057360caa25ae58eb5059b73c50c0b7794f9f80eb090070faf202935dc7d2b`
  - Rejected `P3:08b` v04 `9d5cc385b5f15cb14a1929a99e45ac7899744ec6421a865fb7f39d10188465ad`
  - **Rejected `P3:08b` v05 `6d7e26f140f811f4e18d5f5fd5402fa698345031f9b90fa6d64c1b56a1911ddc`** (newly added)
  - Dropped `P3:06b` v02 `8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97`
  - Withheld (v06 Flow inputs only) `P3:08a` v02 `a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f`
  - Superseded v05 guides: clean `c010a113...` and labelled `5d784d0f...`
  - Labelled v06 review guide `P3_08b_guide_v06.png` (`d7153fe0b12dbbc3769e42cac602f3ad86871d4c3402b0ffca328d5ba16642ef`) — review ONLY
  - Prior rejected stills `b0b89ce5`, `727acc35`, `ee1bcbd8`, `cc2161ec`, archive pixels (`warren_1855.jpg`, `L0018234`, any archive pixels), and any cropped/masked/flipped/paint-patched derivative of generated pixels.

### Honest Residual Risk & Explicit FIX Conflict Disclosure (Criterion 6 — No Silent Weakening)
- **Known Residual Tension (explicitly flagged, NOT hidden):** Withholding full-scene `a2172c31` cleanly resolves all four contamination vectors (`Criteria 1–5`), **at the known tradeoff of removing pixel-anchored facial likeness for Warren and Abbott (`Criterion 6`)**.
- **Mitigation inside v06:** `BLOCK_V06` locks exact textual continuity cues matching `P3:08a` v02 (`a2172c31`) and `P3:06b` v02 (`8133e3fb`) (Warren's gaunt age-68 face, silver-grey hair brushed back over high forehead, narrow nose, dark eyes, short grey ear sideburns only, clean-shaven chin, high white collar, black silk bow-cravat, dark charcoal frock coat; Abbott's tousled chestnut-brown hair, lean 21-year-old face, open pale V-neck linen shirt with rolled sleeves, dark trousers, dark-wood crimson-red plush operating chair; sunlit curved oak Ether Dome).
- **Hard FIX Gate (Criterion 6 is NEVER weakened):** If Chief accepts this 3-image proposal and authorises a bounded single v06 Create, the post-Create independent review MUST inspect Warren and Abbott side-by-side against untouched `a2172c31` and `8133e3fb`. **If either character's face/likeness drifts materially from accepted `P3:08a`/`P3:06b`, the output is an automatic FIX** — never silently accepted. If that occurs (or if Chief declines to drop `a2172c31` upfront), the only clean resolution would require a separate Chief ruling authorising an isolated neutral-background character reference plate generated fresh (never paint-patched or edited from `a2172c31`).

---

## 3. Complete Diff vs v05 (`J5946`) & Contradiction Resolution

| Component | v05 (`J5946`, `PROMPTS_v05.json` `9421d05c`) | v06 Proposal (`J6056`, `PROMPTS_v06.json` `b874fd13`) | Contradiction / Failure Resolved |
|---|---|---|---|
| **Attachments** | 4 images (`cdb8b421`, `311fe7b8`, `a2172c31`, `c010a113`) | **3 images** (`cdb8b421`, `311fe7b8`, `090fcf37`); `a2172c31` withheld from Flow inputs | Eliminates 4 copy-paste contamination vectors from `a2172c31`. |
| **Style wrapper** | `four_image_lock` (`6059e7e2`, substituted copy of `f64f0247`) | **Verbatim `guided_style_lock` (`f64f0247`)**, `detail_prefix: "THREE ATTACHED IMAGES"` | Removes wrapper substitution; aligns with proven 3-image HOS 011 guided stills. |
| **Warren shoulder & torso anatomy** | Prose: *"his right shoulder turned away from Abbott"* + guide: symmetric front torso (`chest_x == cx`) | Prose + guide: **true 3/4 front-left turn** (`chest_x = 457 < torso_cx = 475`); **anatomical LEFT shoulder (viewer-right)** turns forward as closed barrier away from Abbott; **anatomical RIGHT shoulder (viewer-left)** angles back toward left tiers | Resolves v05's anatomical/screen-direction contradiction between shoulder naming and 3/4 front-left turn. |
| **Warren left arm (viewer-right, near gap)** | Raised/bent to lapel (`y ≈ 330`), right next to `x 0.45–0.58` | Hangs calmly **STRAIGHT DOWN at his left hip** (`left_hip_hand = [533, 465]`, `warren_left_hand_below_waist = true`, `x_max = 0.405`) | Removes raised viewer-right arm anchor that Flow mirrored/extended into `x 0.45–0.58`. |
| **Camera-left foreground audience** | 2 small corner figures (`x = 0.035, 0.115`) facing front | **3 broad-shouldered foreground adult male spectators** (`x = 0.042, 0.128, 0.205`) along curved wooden balcony rail angled up-right toward Warren | Gives Warren a clear visual audience on camera-left matching his open right palm and sightline. |
| **Abbott awake eyes** | Small eyes in `c010a113`; `"waking"` in `prompt_v03` + sleeping `a2172c31` | `a2172c31` withheld; larger crisp open eyes (white sclera, warm brown iris, dark pupil, catchlight) in `090fcf37`; explicit *"fully AWAKE and calm (NOT drowsy, eyelids NEVER closed)"* | Disambiguates verbatim `prompt_v03`'s `"waking"` and removes closed-eye pixel prior. |
| **Abbott compress & collar gap** | `comp = [1006, 298, 1032, 320]`, only `14 px` above collar (`y = 334`), jutting `14 px` off neck in flat shirt `LINEN` | `comp = [1004, 296, 1024, 316]` (`radius=7`, soft curved folds, distinct brighter cream), flush on upper-mid anatomical LEFT lateral neck with **`26 px` bare neck skin above turned-down shirt collar** (`collar_top_y = 342`), bare front throat `[980..1002]` | Prevents collar-tab fusion; satisfies *"visible skin separation from the shirt collar. Guide placement must not meet the collar junction."* |
| **Gallery adult-male lock** | 93 figures in guide, overridden by `a2172c31` rear-right & near-Abbott outliers | `a2172c31` withheld; `85` broad-shouldered adult male guide figures (`min shoulder/head ratio = 2.986 >= 2.5`); explicit prose locking rear-right arched-window & near-Abbott front-row positions | Eliminates both `J6048` gallery outlier defects. |
| **Prompt length & verbatim locks** | `6,511` chars; `v03` `a1757a7c`, `brief` `36833657`, `chief_suffix` `15a9bea3`, `taped=0`, `NO EXPLORER` | **`6,424` chars** (`<= 6,511` proven Flow envelope); all verbatim locks (`a1757a7c`, `36833657`, `f64f0247`, `15a9bea3`, `taped=0`, `NO EXPLORER`, `[0.0, 7.64]`, `266c67e0`) asserted unchanged | Preserves every historical, VO, window, anti-leakage, and hygiene lock. |

---

## 4. Six Acceptance Criteria Compliance Matrix

1. **Criterion 1 (Warren 3/4 front-left addressing camera-left gallery, readable face, no gesture toward Abbott):** **MET in guide + prose** (`warren_chest_x_px = 457 < torso_cx = 475`, head/eyes/nose and anatomical right open palm oriented viewer-left toward 3 foreground spectators; `a2172c31` right-reaching prior removed).
2. **Criterion 2 (Empty separation gap `x ≈ 0.45–0.58`, guide and prose agree on anatomy/screen direction):** **MET & ASSERTED** (`gap_character_pixels = 0`, Warren `x 0.176–0.405`, Abbott `x 0.624–0.821`, anatomical left arm straight down at hip `y = 465`, zero anatomical contradiction).
3. **Criterion 3 (Abbott upright, calm, visibly awake with readable iris/sclera, looking forward/down independently):** **MET** (`a2172c31` sleeping-eye prior removed; crisp open eyes with sclera/brown iris/pupil/catchlight drawn in guide and locked in prose).
4. **Criterion 4 (One compact soft folded woven off-white linen compress on anatomical left lateral neck; bare front throat & visible skin separation from shirt collar; guide does not meet collar junction):** **MET & ASSERTED** (`compress_right_of_throat = true`, `front_throat_bare = true`, `compress_collar_skin_gap_px = 26 >= 20`, soft rounded pillowed folds, `"taped"` count = `0`, zero adhesive/tab/gore).
5. **Criterion 5 (Every gallery figure reads as adult period male including rear-right and near-Abbott positions):** **MET & ASSERTED** (`a2172c31` outlier prior removed; `85` broad-shouldered male figures, `min_gallery_shoulder_head_ratio = 2.986 >= 2.5`; rear-right and near-Abbott zones explicitly locked in prose).
6. **Criterion 6 (House 3D finish & character likeness consistent; no text, Explorer, modern objects, or flat-guide leakage):** **HOUSE STYLE & HYGIENE MET; LIKENESS DRIFT RISK EXPLICITLY FLAGGED** (verbatim `guided_style_lock` `f64f0247` + `chief_suffix` `15a9bea3` + `GUARD` + `HARD_REJECT`; side-by-side post-Create likeness audit against untouched `a2172c31`/`8133e3fb` mandatory; any drift = **FIX**).

---

## 5. Preserved Accounting, Attribution, Duplicate & Hold Guards (For Any Later Chief-Authorised Create)

Even a **KEEP** on this offline proposal authorises **ZERO generation**. Any subsequent Create requires a separate elected-Chief bounded one-attempt scope (`J6058` / successor) preserving every standing live guard:
- Isolated job-specific driver copied from Chief-accepted `still_driver.py` (`9822355d569126256d01c4eaeb92f7f2c22f6c893e18830322aa49e3d8cc44ad`) and untouched base `_mint_flow_v01_pass1.py` (`aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec`), keeping all **13 durability/recovery/Create-guard functions AST-identical**.
- Exactly **1 Flow Nano Banana 2.1 still Create max, 0 retries, exact 0 credits / GBP 0** (`x1`, `16:9`, `High`, verified Ultra account, `"Generating will use 0 credits"`).
- Shared writer lock, tab reuse (`cdp_tabs.py`), pre-snapshot library settlement of all 3 exact refs (`exact_ref_count = True`), fsynced pre-Create accounting/balance/liability/reservation receipts, single new media ID attribution, exact detail prompt SHA-256 (`97e2d22ca1d531bb04a95f09f6f4e32f156b8a733850baca9b34d4701459b704`), `=s0` download/re-encode byte match, and duplicate rejection against all prior HOS 011 stills including rejected `P3:08b` `v01`–`v05` (`6d7e26f1`).
- **Holds kept 100% intact:** `J6044`, `J6046`, `J5924`, HOS draft PRs `#1139` & `#1140`, `J5717`, `J5729`, `J5895`, `J5909`, `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, `HOS 011 status.json` (`50994280...`), all accepted/rejected NAS assets, and Ben's final watch.

---

## 6. Reproducible Offline Artifacts & Verification

All proposal files under `jobs/reviews/J6056/` are verified offline by `python3 jobs/reviews/J6056/verify_proposal_v06.py`:
- `draw_p3_08b_guide_v06.py` — pure-PIL deterministic vector guide generator (AST-verified zero external inputs; 2-of-2 bit-identical rebuilds: clean `090fcf37...`, labelled `d7153fe0...`, measure `c0b1fb92...`).
- `mkprompts_v06.py` — deterministic prompt & guide manifest builder (sandbox-verified bit-identical `PROMPTS_v06.json` `b874fd13...`, `GUIDES_v06.json` `12c7ff59...`, `resolved_full_prompt` `97e2d22c...`).
- `PROMPTS_v06.json`, `GUIDES_v06.json`, `P3_08b_guide_v06.measure.json`, `CHECKS_v06.md`, `PROPOSAL_v06.md`, `verify_proposal_v06.py`.

**Next steps (workflow separation):**
1. Independent non-producer reviewer from another model family (`J6057`, NOT `gemini`) inspects exact HOS PR head, runs `verify_proposal_v06.py`, inspects reproduced clean/labelled guide PNGs, and recommends `KEEP` or `FIX`.
2. Separate elected Chief (`J6058`) decides `KEEP` or `FIX` on the proposal (still zero generation authorised by `J6058`).
