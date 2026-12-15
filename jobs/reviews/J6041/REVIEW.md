# J6041 — Independent Non-Producer Review of J5946: HOS 011 `P3:08b` v05 Pure-PIL Blocking Guide & Prompt (HOS Draft PR #1111)

**Reviewer:** Gemini (`gemini`), specialist worker (non-producer vs producer `claudecode` / `claude` family; strict non-producer separation satisfied).  
**Authority Notice:** This review is **independent non-producer advice only**. Per studio rules, `gemini` is acting as a worker here while `codex` is elected Chief (`chief_relay.py status`: `Chief: Codex`, `claude` out of usage until `2026-12-15T14:41:00Z`). No Chief ruling, stage PASS, merge, Flow Create, attachment, NAS write, upload, or schedule is made by this job; the elected Chief decides in the follow-up job.  
**Date (UTC):** 15 December 2026  
**Target:** HOS `011_Surgery-Before-Anaesthesia`, row `P3:08b` v05 (`0.00–7.64 s`, `v02_source_sha256: 266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19`)  
**Producer Bundle Reviewed (exact live head re-read):** HOS draft PR `#1111` (`claudecode/J5946-p3-08b-guide-v05`), live head **`a741bfa778fb6197996bd8258d30c591b3512a45`** (state `OPEN`, `isDraft: true`, 6 text/code/JSON files strictly under `jobs/reviews/J5946/`, 0 media, 0 emails/secrets, CI green: `no-desk-close`, `no-media`, `tests`).  
**Prior Ruling Checked Against:** `J5945` (`HOS PR #1110`, merged, `jobs/reviews/J5945/CHIEF_REVIEW.md` + `STILL_DECISION.json`).  
**Capabilities Used:** Static text/code inspection and direct visual inspection via `read_file` of `P3_08b_guide_clean_v05.png`, `P3_08b_guide_v05.png`, three zoomed crops (`clean_warren`, `clean_abbott`, `clean_abbott_neck`), and accepted `P3_08a_start_v02.png` (`a2172c31`). No `audio_input` or `moving_video_input` claimed.  
**Spend:** GBP 0 cash, 0 Flow credits, 0 browser actions, 0 Creates, 0 NAS writes.

---

## Independent Recommendation to Elected Chief: **ACCEPT**

Recommend that the elected Chief **ACCEPT** `J5946` (`HOS draft PR #1111` @ `a741bfa778fb6197996bd8258d30c591b3512a45`) for **row `P3:08b` v05 ONLY**, specifically:

1. **Accept clean blocking guide** `P3_08b_guide_clean_v05.png` (`c010a113eadde4a3e4bae6208251c634969074fd9b26113551687628d8a81f56`, `1376x768 RGB`, `29,661 B`, zero lettering/arrows/dashes) as Flow **Image 4** for a separately authorised bounded single-row v05 Create.
2. **Accept prompt bundle** `PROMPTS_v05.json` (`9421d05cd225acad81fd03dc00316e623ac9327941c6e104fc7fae56a38fa0b6`, `20,329 B`) and its literal `resolved_full_prompt` (`81c5f3922d83abb0f35d5c0a0edaa3dcbe88ce5be164065ee029794d8e52c418`, `6,511` chars).
3. **Approve the producer's Warren handedness call:** Keep Warren's **left hand resting calmly at his own lapel** (viewer-right, inside his silhouette `x <= 0.403`) and his **right arm opening calmly outward/down toward the camera-left gallery** (viewer-left), rather than crossing his left arm across his torso.
4. **Keep producer draft PR `#1111` OPEN/UNMERGED** as the immutable producer bundle (matching `J5921` / `J5932` convention), and keep `J5924` held until the separately authorised bounded v05 Create and subsequent independent non-producer acceptance of the generated still (`J6040` condition).

---

## 1. Cryptographic, Lineage, Scope & NAS Read-Only Audit — **ALL PASS**

### 1.1 PR `#1111` Live Head & Diff Hygiene
- Verified live head via `gh pr view 1111` and `git fetch origin pull/1111/head`: **`a741bfa778fb6197996bd8258d30c591b3512a45`**.
- `git diff --name-status origin/main...a741bfa778fb6197996bd8258d30c591b3512a45` contains **exactly 6 added files (`A`)**, all under `jobs/reviews/J5946/`. Zero edits to shared base scripts (`_mint_flow_v01_pass1.py` verified untouched `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec`), zero edits to `02_Video-Projects/011_Surgery-Before-Anaesthesia/status.json` (`5099428030845d7278c6bec036050afa5cb4902f1eb1e67562bea46533a56962`), zero media in git, zero emails in diff (`[]`), and all 3 required CI checks passing (`Desk guard/no-desk-close`, `No media in git/no-media`, `Tests/tests`).

### 1.2 Exact File SHA-256 Parity (PR `#1111` vs NAS Read-Only vs Offline Reproduction)
Read-only inspection of `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5946_p3_08b_guide_v05/` confirmed **exact 8 non-resource-fork files**, matching PR `#1111` (6 files) and our two fresh offline builder runs (2 PNGs + measure JSON) bit-for-bit:

| File | Bytes | Verified SHA-256 | PR `#1111` | NAS (read-only) | Offline Repro |
|---|---:|---|---|---|---|
| `CHECKS_v05.md` | 4,311 | `82c0a8364c3a314e334204d06290be530cfe94e631f511bbe6094a54cfad1681` | MATCH | MATCH | n/a |
| `GUIDES_v05.json` | 3,150 | `c1335202180a55617c4357cb2e8ccd9d4710269fc55db5bfaa91ef8f4121efcd` | MATCH | MATCH | n/a |
| `P3_08b_guide_v05.measure.json` | 580 | `efe47a3e3c644965c6edb86cb1107066c20770a768cb0f3dfbf23e1036ace14e` | MATCH | MATCH | MATCH (r1 == r2) |
| `PROMPTS_v05.json` | 20,329 | `9421d05cd225acad81fd03dc00316e623ac9327941c6e104fc7fae56a38fa0b6` | MATCH | MATCH | MATCH (sandbox) |
| `draw_p3_08b_guide_v05.py` | 19,096 | `f76b4f60ab3cd0a61547fdb1664970798e252e714694b85957aff4fb2da59d45` | MATCH | MATCH | source |
| `mkprompts_v05.py` | 12,527 | `2206c018f5de82e192a9768d8d9f4323b143936abae006bf7a1f9c7a5bcffb13` | MATCH | MATCH | source |
| `P3_08b_guide_clean_v05.png` | 29,661 | `c010a113eadde4a3e4bae6208251c634969074fd9b26113551687628d8a81f56` | excluded (no media) | MATCH | MATCH (r1 == r2) |
| `P3_08b_guide_v05.png` | 63,955 | `5d784d0f9a3f56b47b7cea39d3824d95bf7d4d5f8df2bba36d688e8dcfd4a1bd` | excluded (no media) | MATCH | MATCH (r1 == r2) |

### 1.3 Pure-PIL AST & Offline Byte-Reproducibility Verification
- **AST audit of `draw_p3_08b_guide_v05.py` (`f76b4f60...`):** Imports ONLY `json`, `math`, `sys`, `pathlib.Path`, and `PIL.{Image, ImageDraw, ImageFont}`. Forbidden I/O/network/random/clock calls (`open`, `imread`, `urlopen`, `request`, `random`, `randint`, `uniform`, `time`, `datetime`): **`[]` (zero)**. Zero image reads, zero external inputs, zero archive or generated pixels.
- **Two-run offline determinism check:** Executed `python3 draw_p3_08b_guide_v05.py <out_dir>` twice into two separate scratch directories (`repro_run1`, `repro_run2`). Both runs emitted identical stdout measurements (`gap_character_pixels: 0`, `warren_x_frac: [0.199, 0.403]`, `abbott_x_frac: [0.624, 0.821]`, `compress_right_of_throat: true`, `gallery_men: 93`) and byte-identical files (`1376x768 RGB`) matching NAS `c010a113...`, `5d784d0f...`, and `efe47a3e...`.
- **Sandboxed prompt builder check:** Executed `mkprompts_v05.py` (`2206c018...`) in an isolated scratch directory (pointing `J` to scratch so `/Users/benjaminoats/_desk/J5946` was not modified). It passed all built-in hash assertions and produced `PROMPTS_v05.json` (`9421d05c...`, `20,329 B`) and `resolved_full_prompt` (`81c5f392...`, `6,511` chars) bit-for-bit identical to PR `#1111` and NAS.

### 1.4 Prompt Lineage, Lock Asserts & Preserved NAS Assets
- **`BINDINGS_v03_f6866ed.json`:** `cd9cff68b779bba955c539abdf245281911e318161cfdd34233b7782a6b602b1` (verified on disk; `P3:08b` `v02_source_sha256: 266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19`, `v02_used_window_s: [0.0, 7.64]`).
- **`prompt_v03` verbatim:** `a1757a7c166b69760d7928dbb2c68f5c97e83779260639354b2ca9d052c99d3b` (asserted & present in `resolved_full_prompt`).
- **`brief` (`prompt_v03 + ' ' + guard`) verbatim:** `36833657525d6bb10270817860df4c8e81bcf63ea295ec1b881b1524fcb37b7f` (asserted & present in `resolved_full_prompt`).
- **`guided_style_lock` (`f64f0247`) & `four_image_lock` (`6059e7e2`):**
  - `guided_style_lock`: `f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929` (asserted).
  - `four_image_lock`: `6059e7e24111bf30214fbd4dc6b20d8d599a553e76b290fe1e16292505995ce6` — derived by pure reversible substitution (`THREE ATTACHED IMAGES.` -> `FOUR ATTACHED IMAGES.`, all 3 guide references `Image/image 3` -> `Image/image 4`, and inserting `image3_sentence` immediately after `Use images 1 and 2 for look only; do not copy their objects or layout. `). Independently verified: `four_image_lock` has `THREE: 0`, `FOUR: 1`, `image 3: 1` (continuity sentence only), `image 4: 3`, and reverse substitution re-hashes identically to `f64f0247...`.
- **`chief_suffix` (`J5737` anti-leakage) verbatim:** `15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6` (asserted & present in `resolved_full_prompt`).
- **Blocking paragraph:** `31da3a9926851ece13eb1ec660ade777b932125f82b8f1e62b2a9fd24274ed04`.
- **Resolved full prompt:** `81c5f3922d83abb0f35d5c0a0edaa3dcbe88ce5be164065ee029794d8e52c418` (`6,511` chars, starts with `FOUR ATTACHED IMAGES.`).
- **Hygiene asserts:** `"taped"` count = `0` (case-insensitive); `"NO EXPLORER character anywhere"` present (`True`); mixed-case `"Explorer"` absent (`False`).
- **Canonical 4-chip order verified:**
  1. `04_sunny_window_v01.jpg` (`cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45`) — house style, look only
  2. `10_mint_jar_v01.jpg` (`311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720`) — house style, look only
  3. `J5920_abbott_descendants_v02/P3_08a_start_v02.png` (`a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f`, re-hashed read-only on NAS: MATCH) — continuity only (`P3:06b` v02 `8133e3fb` explicitly dropped)
  4. `J5946_p3_08b_guide_v05/P3_08b_guide_clean_v05.png` (`c010a113eadde4a3e4bae6208251c634969074fd9b26113551687628d8a81f56`) — clean pure-PIL blocking guide
- **Preserved prior NAS stills re-hashed read-only (all untouched & listed in `never_attach`):**
  - `P3_06b_start_v02.png`: `8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97` (MATCH)
  - `P3_08b_start_v01.png`: `a88a81cc3679f8f491c925956f8edf42e6445ad07fc36511bd1c7f29599206d1` (MATCH)
  - `P3_08b_start_v02.png`: `da12bfc55bc9d1384cf4ea1c42c1aa55ab7a65c7072454381ab31237ac3fe871` (MATCH)
  - `P3_08b_start_v03.png`: `d3057360caa25ae58eb5059b73c50c0b7794f9f80eb090070faf202935dc7d2b` (MATCH)
  - `P3_08b_start_v04.png`: `9d5cc385b5f15cb14a1929a99e45ac7899744ec6421a865fb7f39d10188465ad` (MATCH)

---

## 2. Direct Visual Inspection & Audit Against Every J5945 FIX Point — **ALL MET**

Directly inspected `P3_08b_guide_clean_v05.png`, `P3_08b_guide_v05.png`, zoomed crops of Warren, Abbott, and Abbott's neck, and accepted `P3_08a_start_v02.png`:

1. **Camera/Gallery Geometry (J5945 Root Cause #1 — MET):**
   - Camera sits inside the curved amphitheatre tiers: 5 concentric semicircular wooden tiers wrap behind both men and sweep down both sides toward the camera, anchored by a wooden foreground barrier with 2 near seated male spectators in the lower-left corner (`x=0.035`, `x=0.115`) for Warren to address, plus 4 tall arched mullioned windows and a warm dome skylight above. Completely resolves v01–v04's back-to-camera contradiction.
2. **Standing Warren Left-of-Centre, Frontal Torso, 3/4 Front-Left Head, Clean-Shaven Chin (J5945 Fix #1 & Facial Hair Fix — MET):**
   - Positioned cleanly at `x 0.199–0.403` (inside target `0.20–0.44` within `0.001` rounding on the outer open hand).
   - Unmistakable frontal torso: white shirt V, high white collar, dark bow tie at centre chest, dark lapels, and two front coat buttons (zero rear-seam/tail-button ambiguity).
   - Head at `(455, 160)` turned three-quarter front-left (nose pointing viewer-left, both eyes looking viewer-left, ear + short trimmed grey sideburn on viewer-right, bare clean-shaven jaw and chin).
   - **Producer's Warren Handedness Call — RECOMMEND APPROVE:** Because Warren faces the camera, his anatomical left side is on the viewer-right (toward Abbott), so gesturing outward toward viewer-left with his left arm would cross awkwardly across his own torso. Resting his **left hand calmly at his own lapel** (viewer-right, inside `x <= 0.403`) while opening his **right arm outward/down toward the camera-left gallery** follows `J5945`'s explicit parenthetical alternative, keeps anatomy natural, keeps the gap 100% clear, and is consistent across `draw_p3_08b_guide_v05.py`, `PROMPTS_v05.json`, `GUIDES_v05.json`, and `CHECKS_v05.md`.
3. **Open Separation Gap & Broken Mutual Gaze (J5945 Fix #1 — MET):**
   - Mask verification confirms **`0` character pixels** in `x 0.45–0.58` (`x = 619..798 px`); actual character-free corridor spans `x 0.403–0.624` (`304 px`, `22.1%` of width), with only distant curved gallery benches behind.
   - Gaze is cleanly broken: Warren looks toward the camera-left gallery; Abbott looks calmly forward/down-left toward the pit floor (well below Warren).
4. **Seated Waking Abbott Right Midground & Anatomical LEFT Lateral Neck Compress (J5945 Fix #2 — MET):**
   - Upright in the red-upholstered wooden operating chair at `x 0.624–0.821` (inside `0.60–0.85`), angled gently three-quarter front-left (matching accepted `P3:08a` v02 `a2172c31` neck orientation), eyes clearly open with calm low-left pupils (explicitly overriding Image 3's closed sleeping eyes in `four_image_lock` and `blocking`).
   - Anatomical LEFT lateral neck (= viewer-right side of neck when facing camera 3/4 front-left) displays one compact, low folded off-white linen compress (`x 1006–1032, y 298–320`), clearly to the right of the lit bare front throat (`x 984–1004, y 294–336`, `compress_right_of_throat: true`) and clearly separated (`14 px`) above the open V-neck linen shirt collar (`y = 334`), with `"taped"` absent (`0`).
5. **Strictly 100% Adult-Male 1846 Gallery (J5945 Gallery Fix — MET):**
   - All `93` gallery figures (`91` across the 5 curved tiers + `2` foreground lower-left) are identical broad-shouldered short-haired adult men in dark frock coats, white collars, and dark ties, with clean keep-out zones behind both heroes' heads (`[344, 38, 578, 307]` and `[881, 138, 1101, 384]`).
6. **Clean Guide Hygiene (`P3_08b_guide_clean_v05.png`) & `CHECKS_v05.md` Completeness — MET:**
   - Visual inspection confirms zero text, zero numbers, zero arrows, zero dashed marks, and zero borders on `P3_08b_guide_clean_v05.png`.
   - `CHECKS_v05.md` (`82c0a836...`) provides a complete, measurable 5-section PASS/FIX rubric aligned with `P3_08b_guide_v05.measure.json` and `PROMPTS_v05.json`.

### Non-Blocking Watch Items for Post-Create v05 Still Review (No Guide Change Needed)
1. **Image 3 (`P3:08a` v02 `a2172c31`) front-row carryover risk:** Image 3 contains a smooth-faced figure behind Abbott's left shoulder in front-row tier 1; retain `CHECKS_v05.md` §4's mandatory 2x-zoom audit of rows 1–3 on the rendered v05 still to ensure strictly 100% adult-male faces.
2. **Warren's left forearm/hand at lapel:** In the flat clean schematic, the dark left sleeve blends into the dark coat torso with a circular flesh hand at the lapel; verify on the rendered v05 still that Warren's left sleeve and hand attach naturally with clean anatomy and zero limb entering `x 0.45–0.58`.
3. **Abbott's compress flushness:** In the schematic, the compress pad projects `14 px` past the right edge of the neck cylinder for clear contrast against the red chair; verify on the rendered v05 still that it renders as a soft, neatly folded woven linen cloth tucked naturally beneath his left jaw rather than a stiff rectangular patch or collar strip.

---

## 3. Reproducible Verification Summary & Preserved Holds

All checks above are reproducible offline from HOS PR `#1111` (`a741bfa778fb6197996bd8258d30c591b3512a45`), `/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json` (`cd9cff68...`), and read-only NAS `04_Generated-Clips/J5946_p3_08b_guide_v05/` with zero writes to NAS or `_desk/J5946`:
- `python3 draw_p3_08b_guide_v05.py <tmp1>` and `<tmp2>` -> byte-identical `P3_08b_guide_clean_v05.png` (`c010a113...`), `P3_08b_guide_v05.png` (`5d784d0f...`), `P3_08b_guide_v05.measure.json` (`efe47a3e...`).
- Sandboxed `mkprompts_v05.py` -> byte-identical `PROMPTS_v05.json` (`9421d05c...`) and `resolved_full_prompt` (`81c5f392...`).

**Preserved holds (all untouched):** `HOS draft PR #1111` (`a741bfa7`, stays OPEN/UNMERGED pending Chief decision), `HOS draft PR #1109` (`271882e3`), `HOS draft PR #1107`, `HOS draft PR #1105`, `HOS draft PR #1104`, `HOS draft PR #1102`, `HOS draft PR #1098`, `J5924`, `J6040`, `J5717`, `J5729`, `J5895`, `J5909`, `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, `HOS 011 status.json`, all prior accepted/rejected NAS assets, and Ben's final watch. Nothing needs Ben.
