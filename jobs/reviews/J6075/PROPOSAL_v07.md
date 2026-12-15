# J6070 — Corrected Offline Proposal: HOS 011 `P3:08b` v07 (correction of J6056 v06 after J6058 FIX)

> **J6075 documentation correction (claudecode, 15 December 2026).** Applies J6071 F1–F3 (HOS PR #1145 @ `75eac261`) exactly as adopted by the J6072 elected-Chief FIX (HOS PR #1146, `c4af9fd9`, merged `75a70a41`), on a new main-based evidence PR. The J6070 draft (HOS #1144 @ `14a856c3`) is left untouched. **F1:** `GUIDES_v07.json` now records the J6058 + J6072 rulings, the approval chain J6070 → J6071 → J6072 → J6075 → `J6076` (independent different-family review, pending) → `J6077` (separate elected-Chief decision, pending), and the verifier asserts both. **F2:** `CHECKS_v07.md` NEVER-attach line puts `5a32857b` against the labelled v07 guide. **F3:** the remaining mechanism/outcome claims are hedged as hypotheses or targets, the Criterion 6 self-reference reads "unchanged from v06", and §5 holds include `#1141`. **Payload unchanged and asserted by full hash:** clean guide `c1593c58…`, labelled guide `5a32857b…`, measure `af488ff4…`, `PROMPTS_v07.json` `fd9af16a…`, `resolved_full_prompt` `fbd3900b…`. Because `PROMPTS_v07.json` bytes are frozen, its own `status` string still names the earlier J6071/J6072 gates; that text is historical, and `GUIDES_v07.json` carries the live chain. Criterion 6 stays **FIX-open**. Zero Creates, attachments, browser sessions, live driver runs, NAS writes, credits; GBP 0. Prior completed jobs below (J6057, J6058, J6070–J6072) are provenance only.

- **Job:** `J6070` (`kind: review`, specialist worker `claudecode` — worker only, **not** elected Chief; elected Chief is `codex`).
- **Authorised by:** Codex, elected acting Chief, `J6058` FIX (HOS PR #1143 @ `bcea614e`, `jobs/reviews/J6058/REVIEW.md` + `NEXT_STEP.md`, 15 December 2026), under `J6049`.
- **Corrects:** `J6056` v06 at HOS PR #1141 exact head `44d2290ad31971913ccbbe6b19cbd1f08492f903` (draft left untouched), applying `J6057` R1–R4 (HOS PR #1142 @ `50944c31`) as adopted by J6058.
- **Preparation Scope Only:** **`0` Flow Creates, `0` Flow attachments, `0` browser generation sessions, `0` live driver runs, `0` NAS writes, `0` credits, `GBP 0`**. No accepted art, rejected still, producer draft (`HOS #1139` / `#1140` / `#1141`), shared base script, or `HOS 011 status.json` is modified.
- **Target Row (Single Row Only):** `HOS 011_Surgery-Before-Anaesthesia`, `P3:08b` v07 (`v02_source_sha256: 266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19`, locked source window `0.00–7.64 s`, locked VO unchanged).
- **Prior Evidence Reviewed Directly:** `J6044`, `J6045`, `J6046`, `J5946 PROMPTS_v05.json` (`9421d05c`), `J6048` independent review (`OWB PR #2024` exact head `8c4ea158827e5e5394ce2393de2039c7365a3bb6`), `J6049 REVIEW.md` + `NEXT_STEP.md`, plus direct full-resolution visual inspection of rejected `P3_08b_start_v05.png` (`6d7e26f1`), accepted `P3_08a_start_v02.png` (`a2172c31`), accepted `P3_06b_start_v02.png` (`8133e3fb`), and v05 clean guide (`c010a113`).

---

## 0. What changed in v07 (J6057 R1–R4 as adopted by J6058)

| Item | v06 (J6056) | v07 (this proposal) |
|---|---|---|
| **R1 precedent** | Claimed the 3-image setup "passed Chief review" on P4:08a v05, P5:15a v05, P4:09a v06 | Claim withdrawn: P4:09a v06 (`c1b1d304`) was Chief FIX (J5956); P4:08a/P5:15a are monument/spray rows. No precedent claimed. |
| **R2 criterion 6** | "Likeness drift risk explicitly flagged" | **FIX-open**; route (a) selected for preparation only; route (b) not commissioned; closing it is the elected Chief's decision (J6072 kept it FIX-open; next `J6077`) |
| **R3 blocking** | `(P3:08a likeness: …)`, `(P3:06b/P3:08a likeness: …)` name unattached images | Both now `(continuity likeness: …)`; descriptive words unchanged; builder asserts the reverse substitution re-hashes to v06 blocking `667b6106` |
| **R4 Abbott gaze** | Pupils centred/level | Iris/pupil/catchlight lowered `2` px inside the sclera; `2` px open sclera above the iris; lower lid rim redrawn |
| **Compress advisory** | Rounded box + two fold arcs | Adds one turned-back folded corner inside the same box; box `[1004,296,1024,316]` and `26` px bare-skin collar gap unchanged (asserted `== 26`) |
| **Mechanism claims** | "dominated … attention maps", "empirically proven", "direct pixel copy-paste" | Stated as hypotheses from visual comparison; nothing about Flow's attention/copy behaviour has been measured |
| **Hashes** | clean `090fcf37`, labelled `d7153fe0`, measure `c0b1fb92`, PROMPTS `b874fd13`, GUIDES `12c7ff59`, prompt `97e2d22c` | clean `c1593c58`, labelled `5a32857b`, measure `af488ff4`, PROMPTS `fd9af16a`, GUIDES `8e406d4e` (J6075 F1; J6070 draft `ce8f9c20`), prompt `fbd3900b` (6,425 chars) |

Unchanged: all six criteria, the three-slot order, locked VO/window `0.00–7.64 s`, source `266c67e0`, `prompt_v03` `a1757a7c`, `brief` `36833657`, `guided_style_lock` `f64f0247`, `chief_suffix` `15a9bea3`, every exclusion, and every live guard and hold. Superseded v06 guides (`090fcf37…`, `d7153fe0…`) are added to `never_attach`.

---

## 1. Executive Summary & Core Diagnosis

Across five attempts (`v01`–`v05`), `P3:08b` failed. **Working hypothesis (not experimentally isolated; no Flow attention or copy mechanism has been measured):** the full-scene continuity references outweighed the text and guide, even when contradicted by negative text (`"do NOT copy..."`) and a flat 2D PIL guide:

| Defect in Rejected v05 (`6d7e26f1`) | Likely cause in v05 (hypothesis from visual comparison) | v07 Structural Fix |
|---|---|---|
| **1. Warren faces 3/4 front-RIGHT & gestures toward Abbott** | (a) `Image 3` (`a2172c31`) shows Warren left-of-centre facing right and extending both arms right toward Abbott; (b) v05 prose had an **anatomical shoulder contradiction** (*"his right shoulder turned away from Abbott"* while facing 3/4 front-left); (c) v05 guide drew a **symmetric front-on torso** with a **raised viewer-right hand at lapel**, which (hypothesis from visual comparison, not measured) Flow may have mirrored and extended across the gap. | (a) **Withhold full-scene `a2172c31`** from v07 Flow inputs (3-image setup); (b) fix prose/guide anatomy to agree 100% (chest shifted viewer-left, near **anatomical LEFT shoulder** on viewer-right turned forward as a closed barrier away from Abbott); (c) **drop Warren's anatomical LEFT arm (viewer-right) straight down at his hip** (`y = 465`, `x_max = 0.405`), removing any raised viewer-right limb near the gap; (d) open **anatomical RIGHT arm** (viewer-left) toward **3 foreground lower-left male spectators**. |
| **2. Forearm/hand enters `x 0.45–0.58` gap** | Hypothesis from visual comparison (not measured): mirroring of v05's raised lapel hand plus the `a2172c31` right-reaching prior may have drawn Warren's left hand to `x ≈ 0.41–0.52`. | Zero raised viewer-right arm in guide + zero `a2172c31` right-reach prior + verified `gap_character_pixels = 0` across `x 0.45–0.58` (actual character-free corridor `x 0.405–0.624`, `301 px` wide). |
| **3. Abbott's eyes read closed / asleep** | Likely carry-over from deeply sleeping Abbott in `Image 3` (`a2172c31`), compounded by verbatim `prompt_v03`'s word `"waking"` and tiny eyes in `c010a113`. | Withhold `a2172c31` (removes sleeping-eye pixels); draw crisp, large **OPEN AWAKE eyes** in `P3_08b_guide_clean_v07.png` (bright sclera, warm brown iris, dark pupil looking forward/down, white catchlight); explicitly disambiguate `"waking"` in `blocking` (*"fully AWAKE and calm (NOT drowsy, eyelids NEVER closed)"*). |
| **4. Compress reads as stiff collar-tab fused to shirt collar** | In `c010a113`, `comp = [1006, 298, 1032, 320]` sat only `14 px` above the collar junction (`y = 334`), jutted `14 px` past the right neck edge into mid-air, and used the exact same flat `LINEN` fill/outline as the shirt. | Raise a compact softly pillowed woven linen compress (`[1004, 296, 1024, 316]`, rounded `radius=7`, distinct brighter cream + curved soft fold creases) **higher on the upper-mid anatomical LEFT lateral neck** (flush to lateral neck contour) with **`26 px` (`>= 20 px` asserted) of uninterrupted bare warm neck skin above the turned-down pale shirt collar** (`collar_top_y = 342`) and 100% bare front throat (`x 980..1002`). |
| **5. Rear-right female-reading & near-Abbott juvenile-reading gallery outliers** | Likely carry-over of the exact upper-right window spectator (`x ≈ 0.68, y ≈ 0.30`) and smooth-faced near-Abbott front-row spectator (`x ≈ 0.62, y ≈ 0.56`) from `Image 3` (`a2172c31`). | Withhold `a2172c31` (hypothesised to remove the likely source of both outliers); enforce broad-shouldered mature adult male geometry across all `85` guide figures (`min shoulder/head ratio = 2.986 >= 2.5`); explicitly specify 100% adult male physicians/students in rear-right arched-window and near-Abbott front-row positions. |

---

## 2. Explicit Reference-Contamination Strategy (Proposed Reference Change)

> **Governance notice:** Reference changes below are an **offline proposal requiring independent different-family review (`J6076`) and separate elected-Chief decision (`J6077`)** (`J6071`/`J6072` completed: FIX F1–F3, corrected in `J6075`). They do **not** alter accepted continuity (`P3:08a` v02 `a2172c31` and `P3:06b` v02 `8133e3fb` remain untouched accepted start stills on NAS) and do **not** authorise sending any reference to Flow.

### Why Every Alternative Containing Generated Anchor Pixels Fails or Breaks Studio Rules
1. **Attaching full-scene `a2172c31` (`P3:08a` v02) as Image 3 (v05 approach) — REJECTED:** Observed in `J6046`/`J6048`/`J6049` alongside all four contamination defects (sleeping Abbott, right-facing/right-reaching Warren, rear-right female-reading spectator, near-Abbott smooth-faced outlier) despite negative prose and a clean pure-PIL blocking guide.
2. **Attaching full-scene `8133e3fb` (`P3:06b` v02) — REJECTED:** Observed in `v01`–`v04` alongside Morton/ether-globe contamination, mutual-gaze lock, pit two-shot lock, and the exact same two gallery outliers.
3. **Cropping, masking, flipping, or compositing heads out of `a2172c31` / `8133e3fb` — REJECTED (RULE CONFLICT):**
   - Violates the standing rule (*"do not paint-patch or edit generated pixels"*).
   - Even an unmodified rectangular head crop from `a2172c31` STILL supplies **right-facing Warren** and **closed-eye sleeping Abbott** (plus background gallery pixels behind their heads unless masked/painted out), and a crop from `8133e3fb` supplies **left-staring Abbott with Morton's glass mouthpiece touching his lips**.

### Proposed v07 Reference Architecture: **3-Image Pure-Guide-Assisted Setup (`exact_ref_count = 3`)**
**No precedent is claimed (J6057 R1, adopted J6058).** v06 said this setup "passed Chief review" on `P4:08a` v05, `P5:15a` v05 and `P4:09a` v06. That was wrong: `P4:09a` v06 (`c1b1d304`) was a Chief **FIX** (`J5956`), and `P4:08a`/`P5:15a` are monument/spray rows, which do not show a 3-image start can carry Warren/Abbott likeness. The setup restores Chief-locked `guided_style_lock` (`f64f0247`) **verbatim with zero substitution**:

| Slot | File | Verified SHA-256 | Role |
|---:|---|---|---|
| **1** | `04_sunny_window_v01.jpg` | `cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45` | House style, look only |
| **2** | `10_mint_jar_v01.jpg` | `311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720` | House style, look only |
| **3** | `J6070_p3_08b_guide_v07/P3_08b_guide_clean_v07.png` | `c1593c582e684d46ab064c763b2d081927fbda9e93fa485e002fc27f0c97766f` | Clean zero-lettering pure-PIL blocking, camera, pose, open-eyes, collar-separated lateral-neck compress, and 100% adult-male gallery schematic |

- **`detail_prefix`:** `"THREE ATTACHED IMAGES"`
- **Withheld (NOT rejected):** Accepted `P3:08a` v02 (`a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f`) is **withheld from Flow attachments for `P3:08b` v07 only**, remaining completely untouched on NAS as the accepted `P3:08a` start still and mandatory side-by-side post-Create likeness benchmark (alongside accepted `P3:06b` v02 `8133e3fb`).
- **Complete `never_attach` Exclusion List (all earlier exclusions preserved + v05 added):**
  - Rejected `P3:08b` v01 `a88a81cc3679f8f491c925956f8edf42e6445ad07fc36511bd1c7f29599206d1`
  - Rejected `P3:08b` v02 `da12bfc55bc9d1384cf4ea1c42c1aa55ab7a65c7072454381ab31237ac3fe871`
  - Rejected `P3:08b` v03 `d3057360caa25ae58eb5059b73c50c0b7794f9f80eb090070faf202935dc7d2b`
  - Rejected `P3:08b` v04 `9d5cc385b5f15cb14a1929a99e45ac7899744ec6421a865fb7f39d10188465ad`
  - **Rejected `P3:08b` v05 `6d7e26f140f811f4e18d5f5fd5402fa698345031f9b90fa6d64c1b56a1911ddc`** (newly added)
  - Dropped `P3:06b` v02 `8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97`
  - Withheld (v07 Flow inputs only) `P3:08a` v02 `a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f`
  - Superseded v05 guides: clean `c010a113...` and labelled `5d784d0f...`
  - Labelled v07 review guide `P3_08b_guide_v07.png` (`5a32857bcd2c702f1e1cc3509a27257a9f3901baf780c8a7494dbf7e34b0f71c`) — review ONLY
  - Superseded J6056 v06 guides: clean `090fcf376de1b6b02c5190ee6e63d0ed072beda9e5088f7635cfe5327eb3d168` and labelled `d7153fe0b12dbbc3769e42cac602f3ad86871d4c3402b0ffca328d5ba16642ef`
  - Prior rejected stills `b0b89ce5`, `727acc35`, `ee1bcbd8`, `cc2161ec`, archive pixels (`warren_1855.jpg`, `L0018234`, any archive pixels), and any cropped/masked/flipped/paint-patched derivative of generated pixels.

### Criterion 6 — FIX-open (J6057 R2, adopted by J6058)
- **Status:** Withholding full-scene `a2172c31` is expected (hypothesis, not proven) to remove the likely source of the criterion 1–5 defects, but it removes every pixel anchor for Warren's and Abbott's faces. Criterion 6 likeness is therefore **FIX-open**, not a carried risk.
- **Route (a), selected by J6058 for preparation only:** two style refs + clean guide; likeness from the text cues in `blocking` (now labelled `(continuity likeness: …)`, J6057 R3; descriptive words unchanged from v06). Text-only reconstruction may be proposed for **one later bounded zero-credit attempt** only if the Chief scopes it, with mandatory independent side-by-side review against untouched `a2172c31` and `8133e3fb`; **material likeness drift = automatic FIX**.
- **Route (b), not commissioned:** an isolated, freshly generated neutral character plate (never cropped, paint-patched or edited from `a2172c31`). J6058: "Route (b) … is not commissioned now." No clean accepted alternative Abbott anchor exists (J6057 evidence, adopted J6058).

---

## 3. Complete Diff vs v05 (`J5946`) & Contradiction Resolution

| Component | v05 (`J5946`, `PROMPTS_v05.json` `9421d05c`) | v07 Proposal (`J6070`, `PROMPTS_v07.json` `fd9af16a`) | Contradiction / Failure Resolved |
|---|---|---|---|
| **Attachments** | 4 images (`cdb8b421`, `311fe7b8`, `a2172c31`, `c010a113`) | **3 images** (`cdb8b421`, `311fe7b8`, `c1593c58`); `a2172c31` withheld from Flow inputs | Hypothesised to remove the four likely contamination sources traced to `a2172c31` (not proven before generation). |
| **Style wrapper** | `four_image_lock` (`6059e7e2`, substituted copy of `f64f0247`) | **Verbatim `guided_style_lock` (`f64f0247`)**, `detail_prefix: "THREE ATTACHED IMAGES"` | Removes wrapper substitution; same wrapper as other HOS 011 3-image guided starts (not a likeness precedent, see R1). |
| **Warren shoulder & torso anatomy** | Prose: *"his right shoulder turned away from Abbott"* + guide: symmetric front torso (`chest_x == cx`) | Prose + guide: **true 3/4 front-left turn** (`chest_x = 457 < torso_cx = 475`); **anatomical LEFT shoulder (viewer-right)** turns forward as closed barrier away from Abbott; **anatomical RIGHT shoulder (viewer-left)** angles back toward left tiers | Resolves v05's anatomical/screen-direction contradiction between shoulder naming and 3/4 front-left turn. |
| **Warren left arm (viewer-right, near gap)** | Raised/bent to lapel (`y ≈ 330`), right next to `x 0.45–0.58` | Hangs calmly **STRAIGHT DOWN at his left hip** (`left_hip_hand = [533, 465]`, `warren_left_hand_below_waist = true`, `x_max = 0.405`) | Removes the raised viewer-right arm anchor that, by hypothesis, Flow mirrored/extended into `x 0.45–0.58`. |
| **Camera-left foreground audience** | 2 small corner figures (`x = 0.035, 0.115`) facing front | **3 broad-shouldered foreground adult male spectators** (`x = 0.042, 0.128, 0.205`) along curved wooden balcony rail angled up-right toward Warren | Gives Warren a clear visual audience on camera-left matching his open right palm and sightline. |
| **Abbott awake eyes** | Small eyes in `c010a113`; `"waking"` in `prompt_v03` + sleeping `a2172c31` | `a2172c31` withheld; larger crisp open eyes (white sclera, warm brown iris, dark pupil, catchlight) in `c1593c58`; explicit *"fully AWAKE and calm (NOT drowsy, eyelids NEVER closed)"* | Disambiguates verbatim `prompt_v03`'s `"waking"` and removes closed-eye pixel prior. |
| **Abbott compress & collar gap** | `comp = [1006, 298, 1032, 320]`, only `14 px` above collar (`y = 334`), jutting `14 px` off neck in flat shirt `LINEN` | `comp = [1004, 296, 1024, 316]` (`radius=7`, soft curved folds, distinct brighter cream), flush on upper-mid anatomical LEFT lateral neck with **`26 px` bare neck skin above turned-down shirt collar** (`collar_top_y = 342`), bare front throat `[980..1002]` | Prevents collar-tab fusion; satisfies *"visible skin separation from the shirt collar. Guide placement must not meet the collar junction."* |
| **Gallery adult-male lock** | 93 figures in guide, overridden by `a2172c31` rear-right & near-Abbott outliers | `a2172c31` withheld; `85` broad-shouldered adult male guide figures (`min shoulder/head ratio = 2.986 >= 2.5`); explicit prose locking rear-right arched-window & near-Abbott front-row positions | Targets both `J6048` gallery outlier defects in guide and prose (not guaranteed before generation). |
| **Prompt length & verbatim locks** | `6,511` chars; `v03` `a1757a7c`, `brief` `36833657`, `chief_suffix` `15a9bea3`, `taped=0`, `NO EXPLORER` | **`6,425` chars** (`<= 6,511`, the v05 prompt length Flow accepted); all verbatim locks (`a1757a7c`, `36833657`, `f64f0247`, `15a9bea3`, `taped=0`, `NO EXPLORER`, `[0.0, 7.64]`, `266c67e0`) asserted unchanged | Preserves every historical, VO, window, anti-leakage, and hygiene lock. |

---

## 4. Six Acceptance Criteria Compliance Matrix

1. **Criterion 1 (Warren 3/4 front-left addressing camera-left gallery, readable face, no gesture toward Abbott):** **MET in guide + prose** (`warren_chest_x_px = 457 < torso_cx = 475`, head/eyes/nose and anatomical right open palm oriented viewer-left toward 3 foreground spectators; `a2172c31` right-reaching prior removed).
2. **Criterion 2 (Empty separation gap `x ≈ 0.45–0.58`, guide and prose agree on anatomy/screen direction):** **MET & ASSERTED** (`gap_character_pixels = 0`, Warren `x 0.176–0.405`, Abbott `x 0.624–0.821`, anatomical left arm straight down at hip `y = 465`, zero anatomical contradiction).
3. **Criterion 3 (Abbott upright, calm, visibly awake with readable iris/sclera, looking forward/down independently):** **MET** (`a2172c31` sleeping-eye prior removed; crisp open eyes with sclera/brown iris/pupil/catchlight drawn in guide and locked in prose; **v07 R4:** iris/pupil/catchlight lowered `2` px inside the sclera, `abbott_gaze_drop_px = 2`, `abbott_sclera_above_iris_px = 2`, so the guide now shows forward/slightly down as the prose says).
4. **Criterion 4 (One compact soft folded woven off-white linen compress on anatomical left lateral neck; bare front throat & visible skin separation from shirt collar; guide does not meet collar junction):** **MET & ASSERTED** (`compress_right_of_throat = true`, `front_throat_bare = true`, `compress_collar_skin_gap_px = 26 >= 20`, soft rounded pillowed folds plus one turned-back folded corner drawn inside the compress box (J6058 advisory: reads as folded cloth, not a button; box and 26 px gap unchanged, asserted `== 26`), `"taped"` count = `0`, zero adhesive/tab/gore).
5. **Criterion 5 (Every gallery figure reads as adult period male including rear-right and near-Abbott positions):** **MET & ASSERTED** (`a2172c31` outlier prior removed; `85` broad-shouldered male figures, `min_gallery_shoulder_head_ratio = 2.986 >= 2.5`; rear-right and near-Abbott zones explicitly locked in prose).
6. **Criterion 6 (House 3D finish & character likeness consistent; no text, Explorer, modern objects, or flat-guide leakage):** **FIX-OPEN (J6057 R2, adopted J6058).** House style and hygiene locks are verbatim (`guided_style_lock` `f64f0247`, `chief_suffix` `15a9bea3`, `GUARD`, `HARD_REJECT`). Likeness is **not met at proposal level**: no Warren/Abbott pixels are attached, so it rests on text only. Route (a) (text-only reconstruction) is the J6058-selected preparation route, not an acceptance; `J6072` kept criterion 6 FIX-open; closing it is a separate elected-Chief decision (next `J6077`).

---

## 5. Preserved Accounting, Attribution, Duplicate & Hold Guards (For Any Later Chief-Authorised Create)

Even a **KEEP** on this offline proposal authorises **ZERO generation**. Any subsequent Create requires a separate elected-Chief bounded one-attempt scope (after `J6077`) preserving every standing live guard:
- Isolated job-specific driver copied from Chief-accepted `still_driver.py` (`9822355d569126256d01c4eaeb92f7f2c22f6c893e18830322aa49e3d8cc44ad`) and untouched base `_mint_flow_v01_pass1.py` (`aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec`), keeping all **13 durability/recovery/Create-guard functions AST-identical**.
- Exactly **1 Flow Nano Banana 2.1 still Create max, 0 retries, exact 0 credits / GBP 0** (`x1`, `16:9`, `High`, verified Ultra account, `"Generating will use 0 credits"`).
- Shared writer lock, tab reuse (`cdp_tabs.py`), pre-snapshot library settlement of all 3 exact refs (`exact_ref_count = True`), fsynced pre-Create accounting/balance/liability/reservation receipts, single new media ID attribution, exact detail prompt SHA-256 (`fbd3900b9c90aa5040a5c84fbf9c55cfa991367f2548edb14fc47ca522bfae08`), `=s0` download/re-encode byte match, and duplicate rejection against all prior HOS 011 stills including rejected `P3:08b` `v01`–`v05` (`6d7e26f1`).
- **Holds kept 100% intact:** `J6044`, `J6046`, `J5924`, HOS draft PRs `#1139`, `#1140` & `#1141`, `J5717`, `J5729`, `J5895`, `J5909`, `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, `HOS 011 status.json` (`50994280...`), all accepted/rejected NAS assets, and Ben's final watch.

---

## 6. Reproducible Offline Artifacts & Verification

All proposal files under `jobs/reviews/J6075/` are verified offline by `python3 jobs/reviews/J6075/verify_proposal_v07.py` (needs the NAS mounted read-only for input hashes):
- `draw_p3_08b_guide_v07.py` — pure-PIL deterministic guide generator (2-of-2 byte-identical rebuilds: clean `c1593c58…`, labelled `5a32857b…`, measure `af488ff4…`).
- `mkprompts_v07.py` — deterministic manifest builder (`PROMPTS_v07.json` `fd9af16a…`, `GUIDES_v07.json` `8e406d4ea69e90e4629f41eac256294071431f992a157f9337266d715da40061` (J6075; J6070 draft was `ce8f9c20…`), `resolved_full_prompt` `fbd3900b…`).
- `PROMPTS_v07.json`, `GUIDES_v07.json`, `P3_08b_guide_v07.measure.json`, `CHECKS_v07.md`, `PROPOSAL_v07.md`, `verify_proposal_v07.py`.

**Next steps (workflow separation):**
1. `J6076`: independent review of the J6075 correction by a **different model family from the producer (not Claude)** at the J6075 PR's exact head; runs `verify_proposal_v07.py`, inspects the clean/labelled guide PNGs, recommends KEEP or FIX.
2. `J6077`: separate elected-Chief KEEP/FIX decision. Even KEEP authorises no Create; all film and watch holds remain.
