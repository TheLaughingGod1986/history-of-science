# J5941 — Elected Acting-Chief Independent Non-Producer Ruling on HOS 011 `P3:08b` v02 Start Still

**Ruling Authority:** Gemini (`gemini`), elected acting Chief under Ben's succession order (`Claude -> Codex -> Gemini -> Grok`; verified `Chief: Gemini` via `chief_relay.py status` at `2026-12-14T22:55Z` — `claude` out of usage until `2026-12-15T00:41:00Z`, `codex` marked down with usage limit until Dec 19, retry after `2026-12-14T23:50:50Z`).  
**Independence:** Producer is `claudecode` (`claude` family, draft `HOS PR #1105` @ `eb42d2082b2a1572ae06700ff2305a00aca3f44b`); ruling Chief is `gemini` (`gemini` family) — strict non-producer separation satisfied.  
**Date (UTC):** 14 December 2026  
**Target:** HOS `011_Surgery-Before-Anaesthesia`, row `P3:08b` v02 (`0.00–7.64 s`, `v02_source_sha256: 266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19`)  
**Candidate Still on NAS:** `04_Generated-Clips/J5941_p3_08b_v02/P3_08b_start_v02.png` (`sha256: da12bfc55bc9d1384cf4ea1c42c1aa55ab7a65c7072454381ab31237ac3fe871`, `1376x768`, 744,828 bytes)  
**Prior Ruling:** `J5924` (`HOS PR #1100`, merged `24b435ed930512687d39c9b411bbe3b54d3c32d7`; `jobs/reviews/J5924/CHIEF_REVIEW.md` and `STILL_DECISION.json`)  
**Prior Advisory Note:** HOS desk `#694` comment `#7716535741` / OWB thread `#7716536065` (posted without protected calls when `codex` briefly resumed before hitting its Dec 19 usage limit at `22:50:50Z`).  
**Capabilities Used:** `image_input` only (direct full-resolution inspection of `P3_08b_start_v02.png`, `P3_08b_start_v01.png`, accepted `P3_06b_start_v02.png`, and accepted `P3_08a_start_v02.png`, plus zoomed crops of Abbott's left neck dressing and Warren's head/pose/hand). No audio or moving-video review claimed.  
**Spend:** GBP 0 cash, 0 Flow credits spent by this review.

---

## Authoritative Chief Ruling: **FIX (REJECT `P3:08b` v02 `da12bfc5` as Start Frame)**

1. **Reject `P3:08b` v02 (`da12bfc5`):** Do **not** accept `P3_08b_start_v02.png` as a start frame, do **not** advance `P3:08b` to video, and **never** attach `da12bfc5` (or rejected v01 `a88a81cc`) as an input image to v03 or any future run. Preserve the NAS file untouched as the immutable rejected v02 record.
2. **Producer Bundle Disposition:** Draft `HOS PR #1105` (`j5941-p3-08b-v02`, head `eb42d2082b2a1572ae06700ff2305a00aca3f44b`) remains **OPEN and UNMERGED** as the immutable producer audit bundle.
3. **Bounded `P3:08b` v03 Commission:** Authorised as a new bounded zero-credit single-row start-still job (`1 Create maximum, 0 retries, exact 0 credits / GBP 0`) on the existing HOS Flow `Nano Banana 2.1` route using the Chief-accepted driver (`9822355d`) + base (`aa1a5116`), explicitly breaking the two-shot camera pixel-lock from Images 3 and 4 with a wider re-staged camera angle and turning Warren three-quarter front-left toward the wider semicircular amphitheatre gallery (away from Abbott), while preserving the cleared period 1846 folded linen neck dressing from v02.

---

## 1. Independent Cryptographic, Provenance & Accounting Verification — **PASS**

Independently re-verified from HOS draft PR `#1105` (`eb42d2082b2a1572ae06700ff2305a00aca3f44b`) and NAS files:

- **Driver & AST integrity:** `still_driver.accepted_9822355d.py` hashes to `9822355d569126256d01c4eaeb92f7f2c22f6c893e18830322aa49e3d8cc44ad` (base `_mint_flow_v01_pass1.py` `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec`). Executed `still_driver.py` (`148005a01d9fffeb6b9ca0f4506051e195496bad57e595dddbc485e169855771`) is independently AST-verified identical across all **14 shared functions** (`_sync_dir`, `_sync_fd`, `dry_run`, `durable_new_file`, `ensure_durable_dir`, `gated_create`, `now`, `patch_settle`, `persist_pre_create`, `recovery_check`, `setup_paths`, `sha`, `stage_prior`, `tag`); only `load_rows`, `prompt_for`, `style_refs`, and `submit` differ.
- **Prompt integrity:** `prompt_v03` (`a1757a7c166b69760d7928dbb2c68f5c97e83779260639354b2ca9d052c99d3b`) preserved verbatim inside `full_prompt` (`b4f0cebb65cdaf7c8b34c43262bde48d6147e83ace59c4956dad9b5347571b4d`); `"taped"` absent (case-insensitive); `NO EXPLORER character anywhere` intact; zero Explorer rendered.
- **Inputs & untouched anchors (independently re-hashed on NAS):**
  - Image 1 (`04_sunny_window_v01.jpg`): `cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45` (look-only house style)
  - Image 2 (`10_mint_jar_v01.jpg`): `311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720` (look-only house style)
  - Image 3 (accepted `P3:06b` v02, `J5905_p3_06b_v02/P3_06b_start_v02.png`): `8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97` (789,966 B, `1376x768`, verified untouched on NAS)
  - Image 4 (accepted `P3:08a` v02, `J5920_abbott_descendants_v02/P3_08a_start_v02.png`): `a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f` (729,533 B, `1376x768`, verified untouched on NAS)
  - Rejected `P3:08b` v01 (`J5924_p3_08b_v01/P3_08b_start_v01.png`): `a88a81cc3679f8f491c925956f8edf42e6445ad07fc36511bd1c7f29599206d1` (718,346 B, `1376x768`, verified untouched and excluded from inputs; staged in duplicate-byte rejection)
  - Candidate `P3:08b` v02 (`J5941_p3_08b_v02/P3_08b_start_v02.png`): `da12bfc55bc9d1384cf4ea1c42c1aa55ab7a65c7072454381ab31237ac3fe871` (744,828 B, `1376x768`, verified on NAS)
- **Accounting & attribution:** 1 Create, 0 retries, `Nano Banana 2.1`, `x1 / 16:9 / High`, `"Generating will use 0 credits"`, Ultra, `unknown_controls: []`, balance `9980 -> 9980`, `credits: 0`, `new_media_ids: ["10d170cd-6b20-426c-859f-0255057c4080"]`, `tile_reencoded_sha256 == saved_sha256 == da12bfc5...`, `prompt_exact: true`, `shown_prompt_sha256: b4f0cebb...`, 0/239 duplicate PNGs across `04_Generated-Clips/`.

---

## 2. Direct Visual Inspection & Ruling on All Four Producer Flags

Direct full-resolution and zoomed-crop inspection of `P3_08b_start_v02.png` (`da12bfc5`) alongside `P3_08b_start_v01.png` (`a88a81cc`), accepted `P3_06b_start_v02.png` (`8133e3fb`), and accepted `P3_08a_start_v02.png` (`a2172c31`):

1. **Fix #1 — Warren addressing the packed amphitheatre tiers instead of facing/gesturing at Abbott — BLOCKING FIX (NOT MET):**
   - Warren stands in the exact same near-profile pose facing directly screen-right at Abbott, eyes locked screen-right toward Abbott's brow, with his raised left hand extending open-palmed screen-right toward Abbott while Abbott looks straight back screen-left into Warren's face.
   - Side-by-side comparison with `P3_06b` (`8133e3fb`), `P3_08a` (`a2172c31`), and `P3_08b` v01 (`a88a81cc`) shows the camera framing, wooden steps, and every seated spectator in the tiers are virtually pixel-locked to the prior face-to-face two-shot. This still stages a private 1-on-1 conversation instead of Warren straightening up and turning away from Abbott to address the astonished Ether Dome gallery.
2. **Fix #2 — Period 1846 white linen neck dressing — CLEARED (PASS):**
   - Zoomed crop confirms the modern square adhesive island plaster from v01 is completely gone. Abbott wears a neat, soft, folded off-white woven linen cloth compress resting on the left lateral side of his neck beneath his left jaw above the open shirt collar, with his bare front throat clearly visible, natural woven cloth folds, zero adhesive border/tape, and zero blood/gore. (The producer's concern that it wrapped around the entire neck like a neckcloth is not borne out at close zoom; it sits cleanly on the left lateral neck as a period 1846 surgical compress.)
3. **Flag 3 — Warren's short trim grey side-hair near the ear — CLEARED (NON-BLOCKING):**
   - Upper lip, mouth, chin, and front cheeks remain clean-shaven; the short trim 1840s side-hair matches accepted `P3:08a` v02 (`a2172c31`) cleanly (consistent with `J5924` Flag 3).
4. **Flag 4 — Eye-level Ether Dome framing without overhead glass dome visible — CLEARED (NON-BLOCKING):**
   - Consistent with accepted `P3:06b` v02 (`8133e3fb`) and `P3:08a` v02 (`a2172c31`); a wider pull-back in v03 may show more curved wooden tiers/upper windows without breaking room continuity.
5. **Other checks (PASS):** Clean 5-finger hands on both characters, period 1840s dark frock coat / high white collar / dark cravat (no white coat, modern apron, stethoscope, gloves, mask, or tubing), calm adult 21-year-old Abbott upright in red-upholstered chair, zero blood/gore, zero botanical jars, zero text/letters/numbers, clear air, zero Explorer.

---

## 3. Root Cause Diagnosis & Mandatory Specification for Bounded `P3:08b` v03 Follow-Up

**Why v01 and v02 both failed Fix #1:**
1. Both continuity chips (`Image 3 = P3:06b v02` and `Image 4 = P3:08a v02`) share an identical tight two-shot camera frame (standing figure on left facing right + seated Abbott on right facing left + identical seated spectators behind them). Without an explicit camera pull-back / re-staging command telling the model **not** to copy their two-shot framing, `Nano Banana 2.1` pixel-locks to that exact layout.
2. Asking Warren (standing on the left) to turn away from Abbott "toward the wooden tiers" while keeping his face readable created a geometric contradiction, because in Images 3 and 4 the tiers sit behind them (turning toward the rear wall would put his back to camera). The model resolved the contradiction by snapping back to `Image 4`'s right-facing profile.

**Mandatory v03 specification (single row `P3:08b` ONLY):**
- **Budget & route:** `1 Create maximum, 0 retries, exact 0 credits / GBP 0` on HOS Flow `Nano Banana 2.1` (`x1 / 16:9 / High`, `"Generating will use 0 credits"`), accepted driver `9822355d` + base `aa1a5116`, all 13 guard functions AST-identical. Save to a new versioned NAS folder (`<job_id>_p3_08b_v03/P3_08b_start_v03.png`).
- **Exact 4 input chips (`exact_ref_count=True`, canonical order):**
  1. `04_sunny_window_v01.jpg` (`cdb8b421`) — look-only house style
  2. `10_mint_jar_v01.jpg` (`311fe7b8`) — look-only house style
  3. Accepted `P3:06b` v02 (`8133e3fb`) — awake Abbott / red chair / Ether Dome continuity ONLY
  4. Accepted `P3:08a` v02 (`a2172c31`) — age-68 Warren / Ether Dome continuity ONLY
  - **STRICT EXCLUSIONS:** NEVER attach rejected `P3:08b` v01 (`a88a81cc`), rejected `P3:08b` v02 (`da12bfc5`), any earlier rejected still (`b0b89ce5`, `727acc35`, `ee1bcbd8`, `cc2161ec`), or archive pixels (`warren_1855.jpg`, `L0018234`). Stage both `J5924_p3_08b_v01` and `J5941_p3_08b_v02` in duplicate-byte rejection alongside all prior HOS 011 still batches.
- **Mandatory v03 `wrapper_line1` blocking & camera changes (keep `prompt_v03` `a1757a7c` verbatim and `NO EXPLORER character anywhere` intact):**
  1. **Explicitly break the two-shot camera lock:** Instruct `Use Images 3 and 4 for character likeness, clothing, red chair and wooden Ether Dome room continuity ONLY — DO NOT reuse their tight face-to-face two-shot camera framing or poses.` Command a **NEW WIDER PULL-BACK CAMERA ANGLE** showing more of the sunlit curved semicircular wooden Ether Dome amphitheatre and packed dark-coated spectators wrapping around the pit.
  2. **Unambiguous screen direction for Warren (solves the geometric contradiction):** On the LEFT/CENTRE-LEFT beside the chair, age-68 John Collins Warren stands tall and straight with his **body, shoulders, and head turned clearly THREE-QUARTER FRONT-LEFT toward the viewer-left / front-left amphitheatre gallery (TURNING HIS SHOULDER AWAY FROM ABBOTT ON THE RIGHT)** so his gaunt age-68 face is fully readable in three-quarter view facing screen-left/front-left (ideal for the `WHO: John Collins Warren` card; NEVER back-to-camera and NEVER facing screen-right toward Abbott). Warren's eyeline looks **outward and slightly upward toward screen-left / upper-left across the wider audience**, with both hands relaxed at his sides OR one open hand raised calmly outward toward screen-left / the gallery (**NEVER extending a hand or open palm screen-right toward Abbott**).
  3. **Break Abbott's mutual gaze:** On the RIGHT side of the wider frame, calm waking 21-year-old adult Abbott sits upright in the same red-upholstered wooden operating chair, eyes gently open and relieved, **looking peacefully forward / slightly outward toward the room (NOT turning his head/eyes screen-left to stare back at Warren)**.
  4. **Preserve cleared Fix #2 (period 1846 linen compress; keep `"taped"` absent):** Keep the neat small soft folded off-white woven linen cloth compress resting on the left lateral side of Abbott's neck beneath his left jaw above the open shirt collar (bare front throat visible, natural cloth folds, NO modern square adhesive plaster, NO Band-Aid / island dressing, NO adhesive tape border, NO blood or gore).
- **Preserved holds:** Draft `HOS PR #1105` (`eb42d208`), draft `HOS PR #1098` (`f0933e7eaf`), rejected NAS stills `a88a81cc` and `da12bfc5`, `J5717`, `J5729`, `J5895`, `J5909`, `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, `HOS 011 status.json`, and Ben's final watch all remain untouched. Nothing for Ben.
