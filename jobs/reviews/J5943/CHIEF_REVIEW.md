# J5943 — Elected Acting-Chief Independent Non-Producer Ruling on HOS 011 `P3:08b` v03 Start Still

**Ruling Authority:** Gemini (`gemini`), elected acting Chief under Ben's succession order (`Claude -> Codex -> Gemini -> Grok`; verified `Chief: Gemini` via `chief_relay.py status` at `2026-12-14T23:14Z` — `claude` out of usage until `2026-12-15T00:41:00Z`, `codex` marked down with usage limit until Dec 19, retry after `2026-12-14T23:50:50Z`).  
**Independence:** Producer is `claudecode` (`claude` family, draft `HOS PR #1107` @ `0f2a192a5f22cff5ff6d5293c0b0b2723dc5664d`); ruling Chief is `gemini` (`gemini` family) — strict non-producer separation satisfied.  
**Date (UTC):** 14 December 2026  
**Target:** HOS `011_Surgery-Before-Anaesthesia`, row `P3:08b` v03 (`0.00–7.64 s`, `v02_source_sha256: 266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19`)  
**Candidate Still on NAS:** `04_Generated-Clips/J5943_p3_08b_v03/P3_08b_start_v03.png` (`sha256: d3057360caa25ae58eb5059b73c50c0b7794f9f80eb090070faf202935dc7d2b`, `1376x768`, 989,541 bytes)  
**Prior Rulings:** `J5941` (`HOS PR #1106`, merged `f7e424e829d7da43819634d3f4a16c3889fe5876`) and `J5924` (`HOS PR #1100`, merged `24b435ed930512687d39c9b411bbe3b54d3c32d7`).  
**Capabilities Used:** `image_input` only (direct full-resolution inspection of `P3_08b_start_v03.png`, `P3_08b_start_v02.png`, accepted `P3_06b_start_v02.png`, and accepted `P3_08a_start_v02.png`, plus five zoomed crops covering Warren, Abbott, Abbott's tight lateral neck dressing, right tiers, and left tiers). No audio or moving-video review claimed.  
**Spend:** GBP 0 cash, 0 Flow credits spent by this review.

---

## Authoritative Chief Ruling: **FIX (REJECT `P3:08b` v03 `d3057360` as Start Frame)**

1. **Reject `P3:08b` v03 (`d3057360`):** Do **not** accept `P3_08b_start_v03.png` as a start frame, do **not** advance `P3:08b` to video, and **never** attach `d3057360` (or rejected v01 `a88a81cc` or rejected v02 `da12bfc5`) as an input image to v04 or any future run. Preserve the NAS file untouched as the immutable rejected v03 record.
2. **Producer Bundle Disposition:** Draft `HOS PR #1107` (`j5943-p3-08b-v03`, head `0f2a192a5f22cff5ff6d5293c0b0b2723dc5664d`) remains **OPEN and UNMERGED** as the immutable producer audit bundle.
3. **Bounded `P3:08b` v04 Commission (Mirrored Wide-Shot Blocking):** Authorised as a new bounded zero-credit single-row start-still job (`1 Create maximum, 0 retries, exact 0 credits / GBP 0`) on the existing HOS Flow `Nano Banana 2.1` route using the Chief-accepted driver (`9822355d`) + base (`aa1a5116`), keeping the exact 4 approved continuity chips (so neither Warren's nor Abbott's likeness drifts) while **mirroring the wide-shot blocking** (`[<- Abbott LEFT]  [Warren CENTRE-RIGHT ->]`) so the reference images' own left/right facing priors naturally turn both characters away from each other, restoring Warren's full three-quarter front-right view for `WHO: John Collins Warren`, tightening the compact lateral-neck linen compress, and enforcing a strictly 100% adult-male 1846 Ether Dome gallery.

---

## 1. Independent Cryptographic, Provenance & Accounting Verification — **PASS**

Independently re-verified from HOS draft PR `#1107` (`0f2a192a5f22cff5ff6d5293c0b0b2723dc5664d`) and NAS files:

- **Driver & AST integrity:** `still_driver.accepted_9822355d.py` hashes to `9822355d569126256d01c4eaeb92f7f2c22f6c893e18830322aa49e3d8cc44ad` (base `_mint_flow_v01_pass1.py` `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec`). Executed `still_driver.py` (`5cbaf65edb9949f395dd6d5051d872423e11d0fc2cb92760acc820db8f9e1f9a`) is independently AST-verified identical across all **13 shared guard functions** (`_sync_dir`, `_sync_fd`, `durable_new_file`, `ensure_durable_dir`, `gated_create`, `now`, `patch_settle`, `persist_pre_create`, `recovery_check`, `setup_paths`, `sha`, `stage_prior`, `tag`); only `dry_run`, `load_rows`, `prompt_for`, `style_refs`, and `submit` differ.
- **Prompt integrity:** `prompt_v03` (`a1757a7c166b69760d7928dbb2c68f5c97e83779260639354b2ca9d052c99d3b`) preserved verbatim inside `full_prompt` (`66dfe28ec4d2676e3fa11443e437b0c5bc765fa00f14e87d76ca1f2809e691f9`, `brief_sha256: 36833657525d6bb10270817860df4c8e81bcf63ea295ec1b881b1524fcb37b7f`); `"taped"` absent from `BRIEFS_v03.json` (case-insensitive count `0`); `NO EXPLORER character anywhere` intact; zero Explorer rendered.
- **Inputs & untouched files (independently re-hashed on NAS):**
  - Image 1 (`04_sunny_window_v01.jpg`): `cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45` (200,413 B, `1920x1080`, look-only house style)
  - Image 2 (`10_mint_jar_v01.jpg`): `311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720` (171,503 B, `1920x1080`, look-only house style)
  - Image 3 (accepted `P3:06b` v02, `J5905_p3_06b_v02/P3_06b_start_v02.png`): `8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97` (789,966 B, `1376x768`, verified untouched)
  - Image 4 (accepted `P3:08a` v02, `J5920_abbott_descendants_v02/P3_08a_start_v02.png`): `a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f` (729,533 B, `1376x768`, verified untouched)
  - Rejected `P3:08b` v01 (`J5924_p3_08b_v01/P3_08b_start_v01.png`): `a88a81cc3679f8f491c925956f8edf42e6445ad07fc36511bd1c7f29599206d1` (718,346 B, `1376x768`, untouched & excluded)
  - Rejected `P3:08b` v02 (`J5941_p3_08b_v02/P3_08b_start_v02.png`): `da12bfc55bc9d1384cf4ea1c42c1aa55ab7a65c7072454381ab31237ac3fe871` (744,828 B, `1376x768`, untouched & excluded)
  - Candidate `P3:08b` v03 (`J5943_p3_08b_v03/P3_08b_start_v03.png`): `d3057360caa25ae58eb5059b73c50c0b7794f9f80eb090070faf202935dc7d2b` (989,541 B, `1376x768`, verified on NAS)
- **Accounting, attribution & duplicates:** 1 Create, 0 retries, `Nano Banana 2.1`, `x1 / 16:9 / High`, `"Generating will use 0 credits"`, Ultra, `unknown_controls: []`, balance `9980 -> 9980`, `credits: 0`, `pre_n: 78 -> post_n: 79`, exact 1 new media ID (`e63e5687-efd2-4138-9a09-fa85cd482d5d`), `tile_reencoded_sha256 == saved_sha256 == d3057360...`, `prompt_exact: true`, `shown_prompt_sha256 == 66dfe28e...`, and 0 duplicates across all 482 PNGs independently scanned under `04_Generated-Clips/`.

---

## 2. Direct Visual Inspection & Ruling on All Producer Flags

Direct full-resolution inspection of `P3_08b_start_v03.png` (`d3057360`) alongside accepted `P3_06b_start_v02.png` (`8133e3fb`), accepted `P3_08a_start_v02.png` (`a2172c31`), and rejected `P3_08b_start_v02.png` (`da12bfc5`), plus five zoomed crops (Warren, Abbott, tight neck crop, right tiers, left tiers):

1. **Wider Pull-Back Camera Angle — MET (PASS):**
   - Successfully broke the tight Image 3/4 two-shot pixel-lock. The wide sunlit semicircular wooden Ether Dome amphitheatre (tall windows, overhead dome skylights, curved wooden gallery tiers, centre stair, pit railing) looks cinematic and fully consistent with the HOS 3D cartoon house style.
2. **Fix #1 — Warren addressing the amphitheatre gallery & breaking mutual gaze — BLOCKING FIX (NOT MET):**
   - Warren stands in the left foreground with his **back / rear-right shoulder turned three-quarter toward the camera** (showing the rear seams and tail buttons of his frock coat), head in **strict right profile**, and his raised right hand extending an **open palm screen-right toward Abbott**.
   - Abbott sits on the right turning his head and eyes **screen-left** straight up into Warren's face.
   - This fails both blocking goals: it still reads visually as a two-person exchange between Warren and Abbott (rather than Warren turning away from Abbott to address the packed room), and Warren's rear-turned posture / pure profile gives poor frontal readability for `WHO: John Collins Warren`.
3. **Gallery Period & Demographic Accuracy — BLOCKING FIX (NEW DEFECT IN WIDE SHOT):**
   - Direct zoomed crop of the right tiers confirms a clearly **female spectator** with centre-parted hair pulled back in an 1840s bun and a shawl/V-neck dress seated prominently in mid-right row 2 (`x~1130, y~380`), another female-reading figure at top-right (`x~1270, y~200`), and a **young child/boy (~10 years old)** seated in front-row tier 1 directly left of Abbott (`x~800, y~440`).
   - On 16 October 1846, the MGH Ether Dome operating theatre gallery consisted exclusively of adult male physicians, surgeons, and medical students (`dark-coated male doctors and students only` in `prompt_v03`).
4. **Fix #2 — Period 1846 white linen neck compress — CLARIFIED BY TIGHT ZOOM (TIGHTEN VISUAL READABILITY IN v04):**
   - The producer flagged a full-neck wrap covering the front throat. Direct tight zoom (`880..1040, 360..520`) confirms bare front throat skin is still exposed on the front-left of Abbott's neck with a vertical front edge to the folded linen pad on the left lateral neck — **not** a front-throat wrap. However, because the pad rises tall and smooth right up to the jaw in a pale shade matching the shirt collar, it visually reads like a stiff high neckcloth at wide shot scale. Tightening v04 wording to keep a **small, compact, low folded off-white woven linen cloth compress** tucked clearly below the jaw and visually distinct from the open shirt collar will make it read cleanly as a surgical compress even in the wide frame.
5. **Other checks (PASS):** Clean-shaven gaunt age-68 Warren likeness, dark 1840s frock coat / high white collar / dark cravat (no white coat, modern apron, stethoscope, gloves, mask, or tubing), calm adult 21-year-old Abbott upright in red chair, clean 5-finger hands, zero blood/gore, zero botanical jars, zero text/letters/numbers, clear air, zero Explorer.

---

## 3. Root Cause Diagnosis & Authoritative Specification for Bounded `P3:08b` v04 Follow-Up

**Why v01, v02, and v03 all failed Fix #1:**
- In `Image 3` (`P3:06b` v02) and `Image 4` (`P3:08a` v02), the standing character (`Warren` in Image 4) naturally faces **screen-RIGHT (`->`)** and seated `Abbott` naturally faces **screen-LEFT (`<-`)**.
- Whenever Warren is placed on the LEFT and Abbott on the RIGHT, those two strong visual reference orientations collide directly into a locked mutual gaze (`[Warren ->]  [<- Abbott]`), and asking Warren on the left to face left fights both Image 4's facing vector and the curved room geometry.

**Authoritative v04 Solution — Mirrored Wide-Shot Blocking (`[<- Abbott LEFT]  [Warren CENTRE-RIGHT ->]`):**
- By swapping the characters' screen sides in the wide sunlit Ether Dome shot while keeping the **exact 4 approved continuity chips**, those exact same natural reference orientations (`Abbott -> LEFT`, `Warren -> RIGHT`) turn both characters **cleanly away from each other** without losing either character's likeness:
  - **Budget & route:** Single row `P3:08b` ONLY (`1 Create maximum, 0 retries, exact 0 credits / GBP 0`) on HOS Flow `Nano Banana 2.1` (`x1 / 16:9 / High`, `"Generating will use 0 credits"`), Chief-accepted driver `9822355d` + base `aa1a5116`, all 13 guard functions AST-identical. Save to a new versioned NAS folder `04_Generated-Clips/<job_id>_p3_08b_v04/P3_08b_start_v04.png` (SHA-256 verified).
  - **Exact 4 input chips (`exact_ref_count=True`, canonical order):**
    1. `04_sunny_window_v01.jpg` (`cdb8b421`) — look-only house style
    2. `10_mint_jar_v01.jpg` (`311fe7b8`) — look-only house style
    3. Accepted `P3:06b` v02 (`8133e3fb`) — awake Abbott / red chair / Ether Dome continuity ONLY
    4. Accepted `P3:08a` v02 (`a2172c31`) — age-68 Warren / Ether Dome continuity ONLY
    - **STRICT EXCLUSIONS:** NEVER attach rejected `P3:08b` v01 (`a88a81cc`), rejected `P3:08b` v02 (`da12bfc5`), rejected `P3:08b` v03 (`d3057360`), any earlier rejected still (`b0b89ce5`, `727acc35`, `ee1bcbd8`, `cc2161ec`), or archive pixels (`warren_1855.jpg`, `L0018234`). Stage all three rejected `P3:08b` batches (`J5924_p3_08b_v01`, `J5941_p3_08b_v02`, `J5943_p3_08b_v03`) in duplicate-byte rejection alongside all prior HOS 011 still batches.
  - **Mandatory v04 `wrapper_line1` blocking, camera, dressing & gallery changes (keep `prompt_v03` `a1757a7c` verbatim, `"taped"` absent, and `NO EXPLORER character anywhere` intact):**
    1. **Wide pull-back reverse-diagonal camera with mirrored Left/Right blocking:** State that Images 3 and 4 provide character likeness, clothing, red chair, and sunlit wooden Ether Dome room continuity **ONLY — DO NOT reuse their tight two-shot layout or left-right positions**. Command a **NEW WIDER PULL-BACK CAMERA ANGLE** showing the sunlit curved semicircular wooden Ether Dome amphitheatre, tall windows, glass skylights/dome, and packed tiers wrapping around the pit, with **MIRRORED SCREEN POSITIONS: SEATED ABBOTT ON THE LEFT, STANDING WARREN AT CENTRE-RIGHT**.
    2. **Seated Abbott on the LEFT / LOWER-LEFT:** Calm waking 21-year-old adult Abbott sits **UPRIGHT** in the same red-upholstered wooden operating chair on the **LEFT / LOWER-LEFT** side of the wide frame, body and head angled gently **forward / three-quarter front-left**, eyes gently open and relieved, **looking peacefully forward / slightly screen-left out toward the room (COMPLETELY AWAY FROM WARREN ON THE RIGHT — NEVER turning right to look at Warren)**. Because Abbott angles slightly front-left, the **LEFT lateral side of his neck** faces cleanly toward the camera.
    3. **Compact period 1846 linen lateral-neck compress:** On the **LEFT lateral side of Abbott's neck** tucked low beneath his left jaw and clearly distinct from the open pale shirt collar, place a **SMALL, COMPACT, NEATLY FOLDED off-white woven linen cloth compress** with visible cloth texture and folds, leaving his **bare front throat clearly exposed and unobstructed** (explicitly NO high neckcloth/stock/band wrapping the neck, NO modern square adhesive plaster, NO Band-Aid / island dressing, NO adhesive tape border, NO blood or gore; keep `"taped"` completely absent).
    4. **Standing Warren at CENTRE-RIGHT facing THREE-QUARTER FRONT-RIGHT:** Age-68 John Collins Warren stands tall and straight beside/to the RIGHT of Abbott's chair at **CENTRE-RIGHT** in the pit, **turning his left shoulder AWAY from Abbott on the left**, with his **torso, shoulders, and gaunt age-68 face turned clearly THREE-QUARTER FRONT-RIGHT** toward the sweeping curved right-side and front-right wooden amphitheatre gallery. Camera clearly sees **Warren's FRONT chest, dark frock-coat lapels, high white collar, dark cravat, and fully readable clean-shaven age-68 face in three-quarter front-right view** (for `WHO: John Collins Warren`; **explicitly NEVER back-to-camera, NEVER showing the back or rear buttons of his frock coat, NEVER turning or gesturing screen-left toward Abbott**). Warren's eyeline looks **outward and slightly upward screen-right / front-right across the packed gallery**, with one open hand gesturing calmly outward **screen-right toward the audience** (or both hands relaxed at his sides/lapel).
    5. **Strictly 100% adult-male 1846 gallery:** Explicitly specify **exclusively ADULT MALE** 1846 Boston physicians, surgeons, and medical students in dark period coats, vests, and dark cravats/bowties across EVERY row of the curved wooden tiers — **strictly NO women, NO female hairstyles/buns/shawls, NO children or young boys anywhere in the gallery**.
  - **Contingency:** If v04 still fails to swap Left/Right blocking or turn Warren away from Abbott despite mirroring, escalate v05 to a lightweight non-pixel blocking/geometry guide (as proven on `P4:08a`/`P5:15a`).
- **Preserved holds:** Draft `HOS PR #1107` (`0f2a192a`), draft `HOS PR #1105` (`eb42d208`), draft `HOS PR #1098` (`f0933e7eaf`), rejected NAS stills `a88a81cc`, `da12bfc5`, and `d3057360`, `J5717`, `J5729`, `J5895`, `J5909`, `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, `HOS 011 status.json`, and Ben's final watch all remain untouched. Nothing for Ben.
