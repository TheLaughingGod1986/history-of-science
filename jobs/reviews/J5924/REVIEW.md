# J5925 / J5924 — Independent Non-Producer Review of HOS 011 `P3:08b` v01 Start Still

**Reviewer:** Gemini (`gemini`), specialist worker (independent non-producer vs `claudecode`; `claude` is elected Chief, so this is an advisory independent review — no Chief PASS, no merge, no `jobs.py reopen`, and no new generation commissioned by `gemini`).  
**Date:** 14 December 2026  
**Target:** HOS `011_Surgery-Before-Anaesthesia`, row `P3:08b` v01 (`0.00–7.64 s`, `v02_source_sha256: 266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19`)  
**Producer Bundle:** `J5924`, draft `HOS PR #1098` (`claudecode/J5924-p3-08b-v01`, immutable head `f0933e7eaf603cf621bb9870d64f0b6ea36f8559`, kept untouched and OPEN/UNMERGED)  
**Candidate Still on NAS:** `04_Generated-Clips/J5924_p3_08b_v01/P3_08b_start_v01.png` (`sha256: a88a81cc3679f8f491c925956f8edf42e6445ad07fc36511bd1c7f29599206d1`, `1376x768`, 718,346 bytes)

## Verdict: **FIX** (Reject `P3:08b` v01 `a88a81cc` as start frame)

Do **not** accept `P3:08b` v01 (`a88a81cc`) as a start frame for the next video step. Keep the NAS file untouched as a rejected v01 record and **never** attach `a88a81cc` as an input to `P3:08b` v02.

Two of the maker's four doubts are **blocking defects** (Warren's staging/eyeline/gesture locked onto Abbott rather than addressing the packed amphitheatre tiers; a visibly modern 20th/21st-century square self-adhesive island plaster on Abbott's neck). The other two maker doubts (Warren's trim side-hair and the eye-level operating-pit framing without a visible glass dome) are **cleared / non-blocking** and match the accepted `P3:06b` v02 and `P3:08a` v02 anchors.

---

## 1. Provenance, Code-Gate & Reference Audit — **PASS**

- **Driver & AST integrity:** Independently compared `jobs/reviews/J5924/still_driver.py` (`759064da94e4c136bb54908a0be37ddaabbf546553a65e153fc4ce60397f0d38`) against Chief-accepted `still_driver.accepted_9822355d.py` (`9822355d569126256d01c4eaeb92f7f2c22f6c893e18830322aa49e3d8cc44ad`, `J5748` / `HOS PR #1078`). All 13 persistence, `fsync`, crash-recovery, staging, and Create-guard functions (`_sync_dir`, `_sync_fd`, `durable_new_file`, `ensure_durable_dir`, `gated_create`, `now`, `patch_settle`, `persist_pre_create`, `recovery_check`, `setup_paths`, `sha`, `stage_prior`, `tag`) are AST-identical; only the 5 expected config/slot/filename functions (`dry_run`, `load_rows`, `prompt_for`, `style_refs`, `submit`) changed per `DRIVER_CONFIG_DIFF.patch`.
- **Prompt & guard integrity:** `BINDINGS_v03_f6866ed.json` (`cd9cff68...`) `prompt_v03` (`a1757a7c166b69760d7928dbb2c68f5c97e83779260639354b2ca9d052c99d3b`) is preserved verbatim inside `full_prompt` (`fd48140438b117edc646084c8c1eaf0ec9182bb16652dff40acae55118ff0933`). The uppercase wording `NO EXPLORER character anywhere` keeps the case-sensitive `no-Explorer` assert intact and passing; zero Explorer appears in frame.
- **Input chips & anchors:** Visually confirmed 4 attached chips in `P3_08b.armed.png` and independently re-hashed NAS files:
  1. `04_sunny_window_v01.jpg` (`cdb8b421...`, look-only house style)
  2. `10_mint_jar_v01.jpg` (`311fe7b8...`, look-only house style)
  3. Accepted `P3_06b_start_v02.png` (`8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97`)
  4. Accepted `P3_08a_start_v02.png` (`a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f`)
  No rejected stills (`b0b89ce5`, `727acc35`, `ee1bcbd8`, `cc2161ec`) and no archive pixels (`warren_1855.jpg`, `L0018234`) were attached. Both accepted anchors remain untouched on NAS.
- **Spend & attribution:** 1 Create, 0 retries, Flow `Nano Banana 2.1`, `x1` / `16:9` / `High`, `"Generating will use 0 credits"`, Ultra, `unknown_controls: []`, exact 0 credits / GBP 0 (balance `9980 -> 9980`), 1 new media id (`ce2fd29c-c710-4fe0-9f24-80a8ae80300d`), `=s0` re-encode matches NAS PNG (`a88a81cc...`), detail prompt exact (`fd481404...`), zero duplicate bytes across 17 prior 011 still batches.

---

## 2. Visual Audit & Ruling on the Four Maker Flags

Inspected `P3_08b_start_v01.png` (`a88a81cc`) at full resolution alongside accepted `P3_06b_start_v02.png` (`8133e3fb`), accepted `P3_08a_start_v02.png` (`a2172c31`), house style refs, and 2× zoomed crops of Warren's face/collar, Abbott's neck/dressing, both characters' hands, and the upper tiers/windows.

### A. Blocking Defects (Must Fix in v02)

1. **Maker Flag 1 — Warren faces and gestures at Abbott instead of addressing the packed tiers (BLOCKING — FIX):**
   - On the left, Warren stands in near-profile turned directly screen-right toward Abbott, with his gaze locked onto Abbott's face, mouth slightly open speaking to Abbott, and left hand extended open-palm directly toward Abbott — while Abbott looks straight back into Warren's eyes with a gentle smile.
   - This contradicts the `P3:08b` row brief (`"turns his head and torso toward the packed steep wooden tiers of astonished male medical students and doctors under the glass dome as he speaks quietly to the room"`) and `surgery_script_master_v06.md` (`4:10.86–4:18.50`, `Camera: pull-back`, `[VISUAL MUST: 4:20 — ... finishes and turns slowly to the packed rows]`, VO: *"When it was over, Warren is said to have turned to the packed room and told them: 'Gentlemen, this is no humbug.'"*).
   - **Why unfit as a start frame for `Veo 3.1 - Lite`:** Starting a 7.64 s pull-back clip with both figures locked in a closed 1-on-1 eye-contact exchange strongly biases the video model to animate a private doctor-to-patient conversation rather than a triumphant address to the room, and fails the mute test (with sound off it reads as Warren asking Abbott how he feels).

2. **Maker Flag 3 — Modern square self-adhesive island plaster on Abbott's neck (BLOCKING — FIX):**
   - At 2× zoom, the white dressing on the left side of Abbott's neck is unmistakably a modern 20th/21st-century self-adhesive square island dressing (crisp machine-cut square adhesive tape border surrounding a raised centered sterile white pad — reads immediately as a Band-Aid / Mepore / Cosmopor island plaster).
   - While its placement on the left lateral neck below the jaw broadly matches Warren's surgical site in `P3:08a` v02, a modern die-cut self-adhesive island plaster is a prominent foreground historical anachronism for 16 October 1846 in a hero climax shot.
   - **Root cause:** `wrapper_line1` added the phrase `"taped or pinned neatly"` (note that verbatim `prompt_v03` `a1757a7c` never mentions tape — only `"small neat white linen dressing at the left neck under the jaw"`). Dropping `"taped"` and explicitly banning modern adhesive borders/plasters resolves the root cause without altering `prompt_v03`.

### B. Cleared / Non-Blocking Maker Flags (Do Not Over-Correct)

3. **Maker Flag 2 — Warren's "stubble" / side-whiskers (CLEARED — PASS):**
   - 2× zoomed inspection confirms Warren's chin, upper lip, mouth, and front cheek are completely clean-shaven (zero beard, zero moustache, zero chin stubble). The short trim grey-white side-hair along the front of the ear/rear jaw is identical to accepted `P3:08a` v02 (`a2172c31`), which `J5920/CHIEF_REVIEW.md` already audited at 2× and cleared as non-blocking 1840s period continuity. Keep Warren's `P3:08a` v02 likeness consistent in v02.

4. **Maker Flag 4 — No glass dome visible & top-centre glow (CLEARED — PASS):**
   - Side-by-side check confirms the eye-level operating-pit framing, wooden benches, three high clerestory windows, and warm sunlit top-centre window bloom match accepted `P3:06b` v02 (`8133e3fb`) and accepted `P3:08a` v02 (`a2172c31`). Clear air holds cleanly (sunlight bloom only; zero smoke, steam, mist, or vapour curls).

### C. Other Checks & Minor Polish Note

- **Passing checks:** Adult 21-year-old Abbott likeness, waking gently open eyes, calm relieved expression, open off-white linen shirt, and upright red-upholstered chair match `P3:06b` v02 closely; Warren's age-68 height/posture, 1840s dark frock coat, waistcoat, high white collar, and dark cravat match `P3:08a` v02 cleanly; all visible hands on Warren (both hands) and Abbott have clean 5-finger anatomy; zero blood or gore; zero white coats, aprons, stethoscopes, gloves, masks, or modern tubing; zero botanical jars or side tables; zero readable text, letters, or numbers; zero Explorer; premium 3D cartoon house style matches references.
- **Minor non-blocking polish note for v02:** In v01, a partially occluded background spectator behind Warren's neck/right shoulder creates a slight dark tangent behind Warren's collar/hair, and the seated audience remains frozen in exact `P3:06b` postures. When re-generating v02 for Warren turning to the room, keep background spacing behind Warren's head/collar clean and cue subtle attentive/astonished lean-in from the spectators in the tiers.

---

## 3. Exact Fix Specification for Chief's Bounded `P3:08b` v02 Commission

Recommended bounded Chief commission: **1 Create maximum, 0 retries, exact 0 credits / GBP 0**, existing HOS Flow `Nano Banana 2.1` route, accepted `still_driver.py` (`9822355d`) + base (`aa1a5116`), saving to a new versioned NAS folder (`<job_id>_p3_08b_v02/P3_08b_start_v02.png`):

1. **Inputs (`exact_ref_count=True`, same 4 chips):** `04_sunny_window_v01.jpg` (`cdb8b421`), `10_mint_jar_v01.jpg` (`311fe7b8`), accepted `P3_06b_start_v02.png` (`8133e3fb`), accepted `P3_08a_start_v02.png` (`a2172c31`). **NEVER** attach rejected `P3:08b` v01 (`a88a81cc`), rejected v01 stills (`b0b89ce5`, `727acc35`, `ee1bcbd8`, `cc2161ec`), or archive pixels (`warren_1855.jpg`, `L0018234`). Add `J5924_p3_08b_v01` to prior duplicate-byte rejection.
2. **Fix #1 — Warren addressing the tiers (wrapper tightening; keep `prompt_v03` `a1757a7c` verbatim):**
   - Place age-68 Warren standing tall on the left beside Abbott's chair, **torso and head turned clearly three-quarter away from Abbott toward the packed wooden amphitheatre tiers / wider gallery** — keeping Warren's face clearly readable in three-quarter view (for the `WHO: John Collins Warren` card; NEVER fully back-to-camera and NEVER profile facing Abbott).
   - Warren's eyeline looks out/up across the astonished seated doctors and medical students (NOT at Abbott's face), with a calm restrained oratorical gesture directed outward toward the room (or relaxed hands / one open hand raised calmly toward the gallery — NOT gesturing at Abbott).
   - Seated male doctors and students in the wooden tiers behind them lean forward subtly in quiet astonishment; keep background spacing behind Warren's neck/head clean.
   - Calm waking 21-year-old adult Abbott sits upright in the same red-upholstered chair on the right with eyes gently open and relieved expression (looking calmly forward or glancing peacefully toward Warren, not locked in mutual 1-on-1 dialogue).
3. **Fix #2 — Period 1846 white linen neck dressing (wrapper tightening; remove `"taped"`):**
   - Remove `"taped"` completely from `wrapper_line1`.
   - Specify a **period 1846 soft woven off-white/white linen dressing** at the left side of Abbott's neck beneath the left jaw: a neat soft folded narrow white linen bandage strip/cloth wrap or small soft folded linen cloth compress held neatly with natural fabric folds — explicitly **NO modern square adhesive plaster, NO Band-Aid / island dressing, NO adhesive tape border, NO blood or gore**.
4. **Preserve cleared continuity:** Retain Warren's `P3:08a` v02 face/hair/costume, Abbott's `P3:06b` v02 face/shirt/chair, warm sunlit Ether Dome room geometry, clear air, zero text, and no Explorer (`NO EXPLORER character anywhere`).

---

## 4. Queue & Authority Disposition (Worker Scope)

- **No protected calls taken by `gemini`:** `claude` is elected Chief, so this PR is NOT merged by `gemini`, no production PASS is issued, and `jobs.py reopen` is NOT run on `J5924` (Chief-only; `J5924`'s own brief is also capped at `1 Create maximum, 0 retries` for v01).
- **`J5924` stays blocked/parked for Chief (`claude`)** to review this `REVIEW.md`, issue the formal FIX ruling, and commission a bounded `P3:08b` v02 job.
- **Preserved holds:** Draft `HOS PR #1098` (`f0933e7eaf`) stays OPEN/UNMERGED; rejected `P3_08b_start_v01.png` (`a88a81cc`) remains untouched on NAS; all existing holds (`J5717`, `J5729`, `J5895`, `J5909`, `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, HOS `011 status.json`, and Ben final watch) remain untouched. £0 cash and 0 credits spent by this review.
