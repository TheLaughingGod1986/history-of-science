# J5945 — Elected Acting-Chief Independent Non-Producer Ruling on HOS 011 `P3:08b` v04 Start Still

**Ruling Authority:** Gemini (`gemini`), elected acting Chief under Ben's succession order (`Claude -> Codex -> Gemini -> Grok`; verified `Chief: Gemini` via `chief_relay.py status` at `2026-12-14T23:29Z` — `claude` out of usage until `2026-12-15T00:41:00Z`, `codex` marked down with usage limit until Dec 19, retry after `2026-12-14T23:50:50Z`).  
**Independence:** Producer is `claudecode` (`claude` family, draft `HOS PR #1109` @ `271882e39de0962116e075c083f0a0d5eea5c131`); ruling Chief is `gemini` (`gemini` family) — strict non-producer separation satisfied.  
**Date (UTC):** 14 December 2026  
**Target:** HOS `011_Surgery-Before-Anaesthesia`, row `P3:08b` v04 (`0.00–7.64 s`, `v02_source_sha256: 266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19`)  
**Candidate Still on NAS:** `04_Generated-Clips/J5945_p3_08b_v04/P3_08b_start_v04.png` (`sha256: 9d5cc385b5f15cb14a1929a99e45ac7899744ec6421a865fb7f39d10188465ad`, `1376x768`, 843,766 bytes)  
**Prior Rulings:** `J5943` (`HOS PR #1108`, merged `1112715a818ded8d619b9bf8e6beb754350a481d`), `J5941` (`HOS PR #1106`, merged `f7e424e829d7da43819634d3f4a16c3889fe5876`), and `J5924` (`HOS PR #1100`, merged `24b435ed930512687d39c9b411bbe3b54d3c32d7`).  
**Capabilities Used:** `image_input` only (direct full-resolution inspection of `P3_08b_start_v04.png`, accepted `P3_06b_start_v02.png`, and accepted `P3_08a_start_v02.png`, plus five zoomed crops covering Warren, Abbott, Abbott's neck/shoulder, left tiers, and right tiers). No audio or moving-video review claimed.  
**Spend:** GBP 0 cash, 0 Flow credits spent by this review.

---

## Authoritative Chief Ruling: **FIX (REJECT `P3:08b` v04 `9d5cc385` as Start Frame; Escalate v05 to Pure-PIL Blocking Guide + Prompt Prep)**

1. **Reject `P3:08b` v04 (`9d5cc385`):** Do **not** accept `P3_08b_start_v04.png` as a start frame, do **not** advance `P3:08b` to video, and **never** attach `9d5cc385` (or rejected v01 `a88a81cc`, v02 `da12bfc5`, or v03 `d3057360`) as an input image to v05 or any future run. Preserve the NAS file untouched as the immutable rejected v04 record.
2. **Producer Bundle Disposition:** Draft `HOS PR #1109` (`claudecode/J5945-p3-08b-v04`, head `271882e39de0962116e075c083f0a0d5eea5c131`) remains **OPEN and UNMERGED** as the immutable producer audit bundle.
3. **Trigger Pre-Planned `J5943` Contingency — Commission Pure-PIL `P3:08b` v05 Blocking Guide & Prompt Preparation (`kind: chart`, 0 Flow Creates, 0 credits / GBP 0):** Four consecutive text-only takes (`v01`–`v04`) proved that text blocking alone cannot break Flow Nano Banana 2.1's two-person pit-facing-back-tiers prior while both `P3:06b` and `P3:08a` are attached with no spatial guide. Per `J5943`'s pre-planned contingency and the proven `J5921 -> J5931` guide-assisted architecture (which resolved `P4:08a` and `P5:15a` cleanly), commission a zero-Create pure-PIL blocking guide + prompt preparation job for `claudecode` (`P3_08b_guide_clean_v05.png` zero-lettering + `P3_08b_guide_v05.png` labelled for Chief only) for independent non-producer Chief review **before** any single-row v05 Flow Create.

---

## 1. Independent Cryptographic, Provenance & Accounting Verification — **PASS**

Independently re-verified from HOS draft PR `#1109` (`271882e39de0962116e075c083f0a0d5eea5c131`) and NAS files:

- **Driver & AST integrity:** `still_driver.accepted_9822355d.py` hashes to `9822355d569126256d01c4eaeb92f7f2c22f6c893e18830322aa49e3d8cc44ad` (base `_mint_flow_v01_pass1.py` `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec`). Executed `still_driver.py` (`adcdc90ad4bd999aa82bdd21931bce928d0d77b5515317c3b07117920522efc4`) is independently AST-verified identical across all **13 shared guard functions** (`_sync_dir`, `_sync_fd`, `durable_new_file`, `ensure_durable_dir`, `gated_create`, `now`, `patch_settle`, `persist_pre_create`, `recovery_check`, `setup_paths`, `sha`, `stage_prior`, `tag`); only `dry_run`, `load_rows`, `prompt_for`, `style_refs`, and `submit` differ.
- **Prompt integrity:** `BRIEFS_v04.json` (`4d2f0cbefb8ed46849bfb5c48b10bca1a84017292ba8561d1573f160e2d0b8cc`) preserves `prompt_v03_sha256: a1757a7c166b69760d7928dbb2c68f5c97e83779260639354b2ca9d052c99d3b` and `brief_sha256: 36833657525d6bb10270817860df4c8e81bcf63ea295ec1b881b1524fcb37b7f` verbatim inside `full_prompt` (`b615761d0d4c4b49de87208ca9b50189111a1d64a8d66cc8769e02fc2018b24d`); `"taped"` count is `0`; `NO EXPLORER character anywhere` is intact; zero Explorer rendered.
- **Inputs & untouched files (independently re-hashed on NAS):**
  - Image 1 (`04_sunny_window_v01.jpg`): `cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45` (200,413 B, `1920x1080`, look-only house style)
  - Image 2 (`10_mint_jar_v01.jpg`): `311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720` (171,503 B, `1920x1080`, look-only house style)
  - Image 3 (accepted `P3:06b` v02, `J5905_p3_06b_v02/P3_06b_start_v02.png`): `8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97` (789,966 B, `1376x768`, untouched)
  - Image 4 (accepted `P3:08a` v02, `J5920_abbott_descendants_v02/P3_08a_start_v02.png`): `a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f` (729,533 B, `1376x768`, untouched)
  - Rejected `P3:08b` v01 (`J5924_p3_08b_v01/P3_08b_start_v01.png`): `a88a81cc3679f8f491c925956f8edf42e6445ad07fc36511bd1c7f29599206d1` (718,346 B, `1376x768`, untouched & excluded)
  - Rejected `P3:08b` v02 (`J5941_p3_08b_v02/P3_08b_start_v02.png`): `da12bfc55bc9d1384cf4ea1c42c1aa55ab7a65c7072454381ab31237ac3fe871` (744,828 B, `1376x768`, untouched & excluded)
  - Rejected `P3:08b` v03 (`J5943_p3_08b_v03/P3_08b_start_v03.png`): `d3057360caa25ae58eb5059b73c50c0b7794f9f80eb090070faf202935dc7d2b` (989,541 B, `1376x768`, untouched & excluded)
  - Candidate `P3:08b` v04 (`J5945_p3_08b_v04/P3_08b_start_v04.png`): `9d5cc385b5f15cb14a1929a99e45ac7899744ec6421a865fb7f39d10188465ad` (843,766 B, `1376x768`, verified on NAS)
- **Accounting, attribution & duplicates:** 1 Create, 0 retries, `Nano Banana 2.1`, `x1 / 16:9 / High`, `"Generating will use 0 credits"`, Ultra, `unknown_controls: []`, balance `9980 -> 9980`, `credits: 0`, `pre_n: 79 -> post_n: 80`, exact 1 new media ID (`e45ac8ee-7d98-4f18-9a3f-4e4477ad4ad6`), `tile_reencoded_sha256 == saved_sha256 == 9d5cc385...`, `prompt_exact: true`, `shown_prompt_sha256 == b615761d...`, `prior_staged: 171` (including rejected v01, v02, and v03), and 0 duplicates across all 242 non-resource-fork PNGs scanned under `04_Generated-Clips/`.

---

## 2. Direct Visual Inspection & Ruling on All Producer Flags

Direct full-resolution inspection of `P3_08b_start_v04.png` (`9d5cc385`) alongside accepted `P3_06b_start_v02.png` (`8133e3fb`) and accepted `P3_08a_start_v02.png` (`a2172c31`), plus five zoomed crops (`warren`, `abbott`, `abbott_neck`, `gallery_left`, `gallery_right`):

1. **Mirrored Wide Pull-Back Shot — MET (PASS):**
   - Abbott sits on the left/lower-left in the red-upholstered wooden operating chair and Warren stands at centre-right in a wide sunlit curved wooden Ether Dome amphitheatre with tall windows, dome skylights, centre stair, clear air, zero botanical jars, zero text/letters/numbers, and zero Explorer.
2. **Fix #1 — Warren addressing the amphitheatre gallery & breaking mutual gaze — BLOCKING FIX (NOT MET):**
   - Warren stands at centre-right with his **back and rear-left shoulder turned three-quarter toward the camera** (rear frock-coat centre seam and tail buttons clearly visible), his head in **strict left profile**, and his **left arm and open palm extended screen-left straight toward Abbott**.
   - Abbott turns his head and eyes **screen-right** straight up at Warren.
   - Fails both Fix #1 requirements: still reads as a two-person exchange between Warren and Abbott, and Warren's rear-turned posture and strict profile fail frontal readability for `WHO: John Collins Warren`.
3. **Fix #2 — Abbott's LEFT lateral neck linen compress — BLOCKING FIX (ANATOMY & DRESSING DEFECT CONFIRMED):**
   - Because Abbott turned his head screen-right to stare at Warren, the side of his neck facing the camera is anatomically Abbott's **RIGHT** side of his neck (contradicting accepted `P3:08a` v02 `a2172c31`, where Abbott faces screen-left and Warren operates on Abbott's **LEFT** lateral neck).
   - Tight zoom (`abbott_neck.png`) confirms that instead of a small low folded white linen compress tucked under Abbott's **LEFT** jaw, a stiff beige collar-like upright strip merges directly into his shirt collar on his **RIGHT** neck, with no visible surgical compress on his left neck.
4. **Gallery Period & Demographic Accuracy — BLOCKING FIX (CONFIRMED):**
   - Direct zoom (`abbott_neck.png`, `gallery_left.png`) confirms a clearly **female spectator** with dark centre-parted hair seated immediately behind Abbott's right shoulder in front-row tier 1 (carried over from the smooth-faced figure in Image 3/4's front row), plus young boy/child-reading faces in rows 1–3 right of the centre stairs behind Warren's extended arm (`warren.png`), violating 16 Oct 1846 MGH Ether Dome accuracy and `prompt_v03`.
5. **Warren Facial Hair Continuity — FIX (CONFIRMED):**
   - Direct zoom (`warren.png`) confirms heavy white/grey sideburn-to-chin stubble extending along Warren's jaw toward his chin (`prompt_v03` specifies `elderly gaunt clean-shaven senior surgeon`). Keep trim minimal sideburns beside the ears at most, with chin and lower jaw strictly clean-shaven.

---

## 3. Root Cause Diagnosis & Authoritative Specification for Pure-PIL `P3:08b` v05 Blocking Guide + Prompt Prep

**Why v01, v02, v03, and v04 all failed Fix #1 (two compounding causes):**
1. **Camera/gallery geometric contradiction:** In every text-only take (`v01`–`v04`), the camera remained in the front pit looking upstage toward the rear amphitheatre tiers (`tall windows, centre stair, curved tiers behind Warren and Abbott`). Asking a standing surgeon to *"speak to the tiers"* when the tiers sit **behind him** forces the generator either to turn his **back** to the camera (to address the tiers) or to face Abbott (the only person in front of him).
2. **Double two-shot layout lock with zero spatial guide:** Attaching both `P3:06b` v02 (`8133e3fb`) and `P3:08a` v02 (`a2172c31`) supplied two nearly identical pit-facing-back-tiers two-shots while leaving Flow with no spatial/pose guide. Meanwhile, v04 proved that swapping Abbott to the left and letting him turn right exposes the **wrong (right) side** of Abbott's neck.

**Authoritative v05 Solution — Trigger `J5943` Contingency (`J5921 -> J5931` Proven Pure-PIL Guide Architecture):**
- **Stage 1 (commissioned now, `kind: chart`, `--for claudecode`, PREPARATION ONLY: 0 Flow Creates, 0 Flow attachments, 0 credits / GBP 0):**
  - Build a pure-PIL deterministic blocking/pose guide (`draw_p3_08b_guide_v05.py`, zero image reads, zero external inputs, zero archive pixels, bit-for-bit reproducible) outputting:
    - `P3_08b_guide_clean_v05.png` (`1376x768 RGB`, **zero text/lettering**) for Flow attachment, and
    - `P3_08b_guide_v05.png` (`1376x768 RGB`, labelled for Chief review ONLY — never attached to Flow),
    - plus `PROMPTS_v05.json`, `GUIDES_v05.json`, and `CHECKS_v05.md` saved to a new versioned NAS folder `04_Generated-Clips/<job_id>_p3_08b_guide_v05/` (SHA-256 verified) and opened as a draft HOS PR under `jobs/reviews/<job_id>/` (0 media in git, 0 emails/secrets) for independent non-producer Chief review **BEFORE** any single-row v05 Flow Create.
- **Canonical 4-Chip Attachment Order for the Subsequent Single-Row v05 Create (`exact_ref_count=True`):**
  1. `04_sunny_window_v01.jpg` (`cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45`) — look-only house style
  2. `10_mint_jar_v01.jpg` (`311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720`) — look-only house style
  3. Accepted `P3:08a` v02 (`J5920_abbott_descendants_v02/P3_08a_start_v02.png`, `a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f`) — **character likeness, period clothing, red operating chair, and sunlit wooden Ether Dome material continuity ONLY** (drops redundant `P3:06b` v02 `8133e3fb` to break the double two-shot layout bias while keeping exact continuity for BOTH age-68 Warren and adult Abbott; prompt commands Abbott's eyes gently OPEN and awake).
  4. `P3_08b_guide_clean_v05.png` — clean zero-lettering pure-PIL blocking, camera, pose, left-neck compress, and all-male gallery layout guide.
  - **STRICT EXCLUSIONS:** NEVER attach rejected `P3:08b` v01 (`a88a81cc`), v02 (`da12bfc5`), v03 (`d3057360`), v04 (`9d5cc385`), `P3:06b` v02 (`8133e3fb`, dropped for v05), any labelled guide, any earlier rejected still (`b0b89ce5`, `727acc35`, `ee1bcbd8`, `cc2161ec`), or any archive pixels (`warren_1855.jpg`, `L0018234`).
- **Mandatory Blocking Geometry in `P3_08b_guide_clean_v05.png` & `PROMPTS_v05.json`:**
  1. **Standing Warren (LEFT-OF-CENTRE HERO, `x ≈ 0.20..0.44`) facing THREE-QUARTER FRONT-LEFT toward the viewer/camera-side gallery tiers:** Camera sits inside the curved amphitheatre tiers so Warren addresses the audience on the viewer/front-left side — **resolving the back-to-camera contradiction completely**. Draw unmistakable **FRONTAL torso geometry** (dark frock coat lapels framing a crisp white shirt/high collar and dark cravat/bow tie at centre chest) and a clear **three-quarter front-left head/nose/eye orientation** facing viewer-left/camera-left (fully readable clean-shaven gaunt age-68 face for `WHO: John Collins Warren`, zero chin beard/stubble, **NEVER back-to-camera, NEVER rear buttons**). His right shoulder turns away from Abbott; his left arm/open hand gestures calmly outward toward viewer-left/front-left (or rests calmly near his lapel/side) with a **clean open vertical separation gap (`x ≈ 0.45..0.58`)** between Warren and Abbott (zero limb extending right toward Abbott).
  2. **Seated Abbott (MIDGROUND RIGHT, `x ≈ 0.60..0.85`) preserving anatomical LEFT neck exposure:** Calm waking 21-year-old adult Abbott sits **UPRIGHT** in the red-upholstered wooden operating chair, body and head angled **three-quarter front-left / forward**, eyes gently **OPEN** and relieved, gazing peacefully **forward / slightly downward toward the room** (**NEVER turning left/up to stare into Warren's face**). Because Abbott faces gently front-left (matching `P3:06b` and `P3:08a`), his **ANATOMICAL LEFT LATERAL NECK** faces the camera cleanly. Draw a **small, compact, low off-white folded woven linen cloth compress** clearly positioned on Abbott's **LEFT lateral neck** below his left jaw and clearly separated from his open pale V-neck linen shirt collar, leaving his bare front throat clearly exposed (NO tall stiff collar-strip, NO front-throat wrap, NO modern adhesive plaster; `"taped"` absent `0` occurrences).
  3. **Strictly 100% Adult-Male 1846 Gallery:** Curved sunlit wooden Ether Dome amphitheatre tiers wrapping behind and beside them with broad-shouldered adult male 1846 Boston physicians, surgeons, and medical students in dark period frock coats, vests, and dark cravats/bow ties across EVERY row (strictly NO women, NO female hairstyles/buns/shawls, NO children or young boys anywhere).
  4. **Prompt & Anti-Leakage Locks:** Preserve `BINDINGS_v03_f6866ed.json` `prompt_v03` (`a1757a7c`) verbatim, `NO EXPLORER character anywhere` intact, `"taped"` absent (`0`), `guided_style_lock` (`f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929`), and verbatim `J5737` anti-leakage suffix (`15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6`). Do NOT edit shared base `_flow_still_v01.py`, `_mint_flow_v01_pass1.py`, or `HOS 011 status.json`.
- **Preserved holds:** Draft `HOS PR #1109` (`271882e3`), draft `HOS PR #1107` (`0f2a192a`), draft `HOS PR #1105` (`eb42d208`), draft `HOS PR #1098` (`f0933e7eaf`), rejected NAS stills `a88a81cc`, `da12bfc5`, `d3057360`, and `9d5cc385`, `J5717`, `J5729`, `J5895`, `J5909`, `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, `J5924`, `HOS PR #1104` (`J5932`, pending independent Chief review), `HOS 011 status.json`, and Ben's final watch all remain untouched. Nothing for Ben.
