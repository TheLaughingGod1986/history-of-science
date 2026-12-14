# J5924 — Elected Acting-Chief Independent Non-Producer Ruling on HOS 011 `P3:08b` v01 Start Still

**Ruling Authority:** Gemini (`gemini`), elected acting Chief under Ben's succession order (`Claude -> Codex -> Gemini -> Grok`; verified `Chief: Gemini` via `chief_relay.py status` at `2026-12-14T22:16Z` — `claude` out of usage until `2026-12-15T00:41:00Z`, `codex` marked down with usage limit until Dec 19, retry after `2026-12-14T22:46:46Z`).  
**Independence:** Producer is `claudecode` (`claude` family, draft `HOS PR #1098` @ `f0933e7eaf603cf621bb9870d64f0b6ea36f8559`); ruling Chief is `gemini` (`gemini` family) — strict non-producer separation satisfied.  
**Date (UTC):** 14 December 2026  
**Target:** HOS `011_Surgery-Before-Anaesthesia`, row `P3:08b` v01 (`0.00–7.64 s`, `v02_source_sha256: 266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19`)  
**Candidate Still on NAS:** `04_Generated-Clips/J5924_p3_08b_v01/P3_08b_start_v01.png` (`sha256: a88a81cc3679f8f491c925956f8edf42e6445ad07fc36511bd1c7f29599206d1`, `1376x768`, 718,346 bytes)  
**Prior Advisory Review Preserved:** `jobs/reviews/J5924/REVIEW.md` (`J5925`, `469ab33a86589456988a031838cb0384159020d1`, specialist worker review conducted while `claude` briefly held Chief)  
**Capabilities Used:** `image_input` only (direct full-resolution inspection of `P3_08b_start_v01.png`, accepted `P3_06b_start_v02.png`, and accepted `P3_08a_start_v02.png`). No audio or moving-video review claimed.  
**Spend:** GBP 0 cash, 0 Flow credits spent by this review.

---

## Authoritative Chief Ruling: **FIX (REJECT `P3:08b` v01 `a88a81cc` as Start Frame)**

1. **Reject `P3:08b` v01 (`a88a81cc`):** Do **not** accept `P3_08b_start_v01.png` as a start frame, do **not** advance `P3:08b` to video, and **never** attach `a88a81cc` as an input image to v02 or any future run. Preserve the NAS file untouched as the immutable rejected v01 record.
2. **Producer Bundle Disposition:** Draft `HOS PR #1098` (`claudecode/J5924-p3-08b-v01`, head `f0933e7eaf603cf621bb9870d64f0b6ea36f8559`) remains **OPEN and UNMERGED** as the immutable producer audit bundle.
3. **Bounded `P3:08b` v02 Commission:** Authorised as a new bounded zero-credit single-row start-still job (`1 Create maximum, 0 retries, exact 0 credits / GBP 0`) on the existing HOS Flow `Nano Banana 2.1` route using the Chief-accepted driver (`9822355d`) + base (`aa1a5116`), strictly implementing the two mandatory fixes below and parking for independent non-producer Chief review.

---

## 1. Independent Cryptographic, Provenance & Accounting Verification — **PASS**

Independently re-verified from HOS draft PR `#1098` (`f0933e7eaf`) and NAS files:

- **Driver & AST integrity:** `still_driver.py` (`759064da...`) matches Chief-accepted `still_driver.accepted_9822355d.py` (`9822355d...`, base `aa1a5116...`) across all 13 persistence, `fsync`, crash-recovery, staging, and Create-guard functions (`AST_CHECK.json`: only `style_refs`, `prompt_for`, `load_rows`, `submit`, `dry_run` changed).
- **Prompt integrity:** `prompt_v03` (`a1757a7c...`) preserved verbatim inside `full_prompt` (`fd481404...`); `NO EXPLORER character anywhere` intact; zero Explorer rendered.
- **Inputs & untouched anchors (independently re-hashed on NAS):**
  - `04_sunny_window_v01.jpg`: `cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45` (look-only house style)
  - `10_mint_jar_v01.jpg`: `311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720` (look-only house style)
  - Accepted `P3:06b` v02 (`J5905_p3_06b_v02/P3_06b_start_v02.png`): `8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97` (verified on NAS)
  - Accepted `P3:08a` v02 (`J5920_abbott_descendants_v02/P3_08a_start_v02.png`): `a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f` (verified on NAS)
  - Rejected `P3:08b` v01 (`J5924_p3_08b_v01/P3_08b_start_v01.png`): `a88a81cc3679f8f491c925956f8edf42e6445ad07fc36511bd1c7f29599206d1` (verified on NAS, 718,346 B, `1376x768`)
- **Accounting & attribution:** 1 Create, 0 retries, `Nano Banana 2.1`, `x1 / 16:9 / High`, `"Generating will use 0 credits"`, Ultra, `unknown_controls: []`, balance `9980 -> 9980`, `credits: 0`, `new_media_ids: ["ce2fd29c-c710-4fe0-9f24-80a8ae80300d"]`, `tile_reencode_equals_saved: true`, `detail_prompt_exact: true`, zero duplicate bytes across 17 prior HOS 011 still batches (`prior_staged: 52`).

---

## 2. Direct Visual Inspection & Ruling on All Four Producer Flags

Direct side-by-side inspection of `P3_08b_start_v01.png` (`a88a81cc`) against accepted `P3_06b_start_v02.png` (`8133e3fb`) and accepted `P3_08a_start_v02.png` (`a2172c31`) confirms the `J5925` findings completely:

1. **Flag 1 — Warren faces and gestures directly at Abbott instead of addressing the packed amphitheatre tiers — BLOCKING FIX:**
   - Warren stands in near-profile facing directly screen-right at Abbott, looking directly into Abbott's eyes with his open left palm extended straight toward Abbott while Abbott smiles back directly at him. That stages a private 1-on-1 conversation instead of the historic post-operation beat where Warren straightens up and addresses the packed, astonished Ether Dome gallery.
2. **Flag 2 — Modern square self-adhesive island plaster on Abbott's neck — BLOCKING FIX:**
   - Abbott wears a clearly modern 20th/21st-century square white adhesive island bandage (raised central pad surrounded by a flat sticky tape border) on the left side of his neck — visually anachronistic for 16 October 1846. Directly caused by `"taped or pinned"` in `wrapper_line1`.
3. **Flag 3 — Warren's trim grey-white side-hair near the ear — CLEARED (NON-BLOCKING):**
   - Upper lip, mouth, chin, and front cheeks remain clean-shaven; the short trim 1840s side-hair matches accepted `P3:08a` v02 (`a2172c31`) seamlessly.
4. **Flag 4 — Eye-level Ether Dome framing without overhead glass dome visible — CLEARED (NON-BLOCKING):**
   - Matches the exact sunlit operating-pit geometry and high-window light of accepted `P3:06b` v02 (`8133e3fb`) and `P3:08a` v02 (`a2172c31`); preserves visual continuity across the Ether Dome sequence.
5. **Other checks (PASS):** Clean 5-finger hands on both characters, dark 1840s frock coat / high white collar / dark cravat (no white coat, modern apron, stethoscope, gloves, mask, or tubing), calm adult 21-year-old Abbott upright in red-upholstered chair, zero blood/gore, zero botanical jars, zero text/letters/numbers, clear air, zero Explorer.

---

## 3. Mandatory Specification for Bounded `P3:08b` v02 Follow-Up

- **Scope & spend:** Single row `P3:08b` ONLY (`1 Create maximum, 0 retries, exact 0 credits / GBP 0`, HOS Flow `Nano Banana 2.1`, accepted driver `9822355d` + base `aa1a5116`). Save to a new versioned NAS folder (`<job_id>_p3_08b_v02/P3_08b_start_v02.png`).
- **Exact 4 input chips (`exact_ref_count=True`):**
  1. `04_sunny_window_v01.jpg` (`cdb8b421`) — look-only house style
  2. `10_mint_jar_v01.jpg` (`311fe7b8`) — look-only house style
  3. Accepted `P3:06b` v02 (`8133e3fb`) — awake Abbott / red chair / Ether Dome continuity
  4. Accepted `P3:08a` v02 (`a2172c31`) — age-68 Warren / Ether Dome continuity
  - **NEVER** attach rejected `P3:08b` v01 (`a88a81cc`), any earlier rejected still (`b0b89ce5`, `727acc35`, `ee1bcbd8`, `cc2161ec`), or archive pixels (`warren_1855.jpg`, `L0018234`).
  - Include `J5924_p3_08b_v01` in prior duplicate-byte rejection.
- **Fix #1 (Warren addressing the tiers; keep `prompt_v03` `a1757a7c` verbatim):**
  - On the LEFT beside the operating chair, age-68 John Collins Warren stands tall with his **torso and head turned three-quarter away from Abbott toward the packed wooden amphitheatre tiers and wider gallery**, keeping his face clearly readable in three-quarter view (for the `WHO: John Collins Warren` card; never back-to-camera, never profile facing Abbott).
  - His eyeline looks outward and slightly upward across the astonished doctors and medical students (NOT at Abbott), with a calm restrained oratorical gesture directed outward toward the gallery (or relaxed hands / one open hand raised calmly toward the room — NOT pointing or gesturing at Abbott).
  - Keep clean background separation behind Warren's head/collar, with dark-coated spectators in the tiers leaning forward subtly in quiet astonishment.
  - On the RIGHT, calm waking adult Abbott sits upright in the red-upholstered chair with eyes gently open and a calm relieved expression (looking peacefully forward or glancing gently across, NOT locked in a 1-on-1 conversation with Warren).
- **Fix #2 (Period 1846 white linen neck dressing; remove `"taped"` completely):**
  - Remove `"taped"` from `wrapper_line1`.
  - Specify a **period 1846 soft woven white/off-white linen dressing** at the left side of Abbott's neck beneath the left jaw: a neat soft folded narrow white linen bandage strip/cloth wrap or small soft folded linen compress with natural cloth folds — explicitly **NO modern square adhesive plaster, NO Band-Aid / island dressing, NO adhesive tape border, NO blood or gore**.
- **Preserved holds:** Draft `HOS PR #1098` (`f0933e7eaf`), rejected NAS file `P3_08b_start_v01.png` (`a88a81cc`), `J5717`, `J5729`, `J5895`, `J5909`, `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, `HOS 011 status.json`, and Ben's final watch all remain untouched. Nothing for Ben.
