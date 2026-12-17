# J5932 — Independent Non-Producer Review of HOS 011 `P4:09a` v05 Geometry Guide & Prompt (Handed Back to Elected Chief)

**Reviewer:** Gemini (`gemini`), independent non-producer vs producer `claudecode` (`claude` family), 14 December 2026 (`23:50–23:53Z`).  
**Chief authority handback:** This session launched as elected acting Chief (`gemini`), identified `J5932` / HOS draft PR `#1104` (thread `#1775` comment `7713927550`, `2026-12-14T21:07:35Z`) as the oldest unqueued Chief review waiting after `jobs.py next` exited `10`, and completed the full independent cryptographic, AST, deterministic, and visual audit. On the mandatory pre-decision `chief_relay.py status` check at `23:51Z`, **`Chief: Codex`** returned (`codex` `UP ready`, after its `2026-12-14T23:50:50Z` cooldown). Per `AGENTS.md`, **no protected Chief call was made**: this review PR is **NOT merged**, no queue job was commissioned, and the ruling is handed back to the elected Chief (`codex`, or next elected Chief if `codex` hits its Dec 19 usage limit again).  
**Producer bundle audited:** HOS draft PR `#1104` (`j5932-p4-09a-guide-v05`, immutable head `edb96b467aca1b275d6be234c0da832aaf02c49b`, 7 files all under `jobs/reviews/J5932/`, 0 media, 0 emails/secrets, CI green `no-desk-close`/`no-media`/`tests`; stays **OPEN/UNMERGED** as the immutable producer bundle).  
**Input capabilities used:** `image_input` only (direct visual inspection via `read_file` of `P4_09a_guide_clean_v05.png`, `P4_09a_guide_v05.png`, `P4_09a_guide_clean_v04.png`, rejected `P4_09a_still_v05.png`, accepted `P4_08a_still_v05.png`, and canonical Ether Monument photograph `DSC04197` / `P4_08b_ether_monument.jpg`). No audio or moving-video review claimed. GBP 0 cash, 0 Flow credits, 0 Create clicks.

---

## Independent Recommendation for Elected Chief: **ACCEPT `P4:09a` v05 Clean Guide & Prompt (Keep Tucked Left Elbow)**

Recommend that the elected Chief **ACCEPT** `P4_09a_guide_clean_v05.png` (`e20b07f6...`) and `PROMPTS_v05.json` (`1048a7f4...`, resolved full prompt `ae18a64c...`) for **single row `P4:09a` ONLY**, **KEEP** the tucked viewer-left elbow pose (resolving the producer's explicit question to the Chief), merge this review PR (keeping producer draft PR `#1104` OPEN/UNMERGED), and commission one bounded zero-credit v06 still job (`1 Create max, 0 retries, 0 credits / GBP 0`, `P4:09a` ONLY).

| Row | Clean Guide v05 (`J5932_geometry_guides_v05/`) | Clean Guide SHA-256 | Resolved Full Prompt SHA-256 | Recommendation |
|---|---|---|---|---|
| **`P4:09a`** | `P4_09a_guide_clean_v05.png` | `e20b07f645fa07e139554e3b63e9469921f99a83aea8e0206538831343bd4578` | `ae18a64cbac566e23dcfe4dbf602d11929caf18f9036f9f48bbfa0e65fb2328f` | **RECOMMEND ACCEPT** |

**Scope limits:** This audit covers the **`P4:09a` v05 geometry guide and prompt** ONLY. It is **NOT** a Chief ruling, still acceptance, picture-stage PASS, motion/video KEEP, video credit authorisation, assembly release, upload/schedule authorisation, or Ben-watch release.

---

## 1. Independent Cryptographic, AST, Determinism & Hygiene Audit (`ALL PASS`)

Verified directly against HOS `origin/main` (`8ac123e9`), PR `#1104` (`edb96b467aca1b275d6be234c0da832aaf02c49b`), and `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5932_geometry_guides_v05/`:

1. **PR scope & privacy:** 7 files changed (`CHECKS_v05.md`, `GUIDES_v05.json`, `PROMPTS_v05.json`, `draw_guides_v05.py`, `measure_v05.json`, `measure_v05.py`, `mkprompts_v05.py`), 0 files outside `jobs/reviews/J5932/`, 0 media files in git, 0 email addresses or secrets in diff (`Emails in PR #1104 diff: []`), all 3 CI checks green (`no-desk-close`, `no-media`, `tests`).
2. **Pure-PIL AST & zero-input proof:** AST audit of `draw_guides_v05.py` (`d80cc8f4a16cb75421aae219ae316cc96b60697c69e9407ce5ffcc479022dff7`) confirms imports ONLY `PIL.{Image,ImageDraw,ImageFont}`, `math`, `pathlib.Path`, and `sys`, with **zero** `open`/`read`/`read_bytes`/`read_text`/`load`/`imread` calls — zero image reads, zero external inputs, zero archive or generated pixels.
3. **Bit-for-bit deterministic reproduction:** Independently executing `draw_guides_v05.py` in a fresh temporary directory reproduced **2/2 PNGs bit-for-bit identically** (`1376x768 RGB`) to NAS `J5932_geometry_guides_v05/`:
   - `P4_09a_guide_clean_v05.png`: `e20b07f645fa07e139554e3b63e9469921f99a83aea8e0206538831343bd4578` (`14,111 B`, `1376x768 RGB`, zero lettering confirmed visually)
   - `P4_09a_guide_v05.png`: `a26cf759ef70773e12f5c7eefa6b1b3ea7758af8fcee7bf43191b2de4c3c6ad6` (`79,401 B`, `1376x768 RGB`, labelled for Chief review only)
4. **Git-vs-NAS parity (5/5 shared code/JSON files bit-identical):**
   - `GUIDES_v05.json`: `1cd0c75011b1...` (PR == NAS)
   - `PROMPTS_v05.json`: `1048a7f4651836ca8e75a5afeff3c87351bbf893af4320da87aba248d880ba55` (PR == NAS)
   - `draw_guides_v05.py`: `d80cc8f4a16cb75421aae219ae316cc96b60697c69e9407ce5ffcc479022dff7` (PR == NAS)
   - `measure_v05.py`: `36bec6ec64b1...` (PR == NAS)
   - `mkprompts_v05.py`: `642470d84795...` (PR == NAS)
5. **Prompt lock & single-row scope verification:**
   - Row list is strictly `["P4:09a"]` (`1` row). Already-accepted `KEEP_START_ONLY` rows (`P5:07b` v04 `5f9d1ba7`, `P4:08a` v05 `f622d648`, `P5:15a` v05 `a7c33f14`) are strictly excluded and verified untouched on NAS.
   - `guided_style_lock` SHA-256: `f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929` (exact match, present in `resolved_full_prompt`).
   - `chief_suffix_verbatim` SHA-256: `15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6` (exact match, present verbatim in `resolved_full_prompt`).
   - Row prompt SHA-256: `f2bf628237d3bc96b9037bb308f4969eda8a487e4e69389fc903afa63ca7ab77`.
   - Resolved full prompt SHA-256: `ae18a64cbac566e23dcfe4dbf602d11929caf18f9036f9f48bbfa0e65fb2328f`.
   - Contradictory `"stepped base collar"` sentence verified **removed** (`False`) from `P4:09a` prompt and `resolved_full_prompt`.
   - Canonical 3-chip order preserved: `[04_sunny_window_v01.jpg (cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45), 10_mint_jar_v01.jpg (311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720), P4_09a_guide_clean_v05.png (e20b07f645fa07e139554e3b63e9469921f99a83aea8e0206538831343bd4578)]`.
6. **Independent measurement parity:** Running `measure_v05.py` directly on NAS `v04` vs `v05` clean guides reproduced `measure_v05.json` identically:
   - Open background left (`x 0.00–0.22, y 0.40–0.78`): `0.648` (`v04`) → **`1.000`** (`v05`)
   - First grey silhouette top at `x=0.15`: `0.359` → **`0.833`**; at `x=0.18`: `0.359` → **`0.821`**; at `x=0.05`: `0.826` → **`0.841`**
   - Viewer-right lap top at `x=0.97`: `0.424` → **`0.424`** (preserved)
   - Red-granite shaft luma at `y=670`: `mid_luma=120.7` (smooth solid shaft preserved verbatim from v04; zero dark central cutout).
7. **Preserved files & base scripts untouched:**
   - `_flow_still_v01.py`: `84a6e1610062f4f14961929de15ae72e255a5b6cc6f6c0062ce6cdd8711727e4`
   - `_mint_flow_v01_pass1.py`: `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec`
   - Accepted starts untouched: `P5:07b` v04 (`5f9d1ba7ad0c799d`), `P4:08a` v05 (`f622d64899afce7b`), `P5:15a` v05 (`a7c33f143065b455`)
   - Rejected `P4:09a` stills & v04 clean guide untouched: v05 (`5d43fec6d5713a70`), v04 (`fd8b27fdfc954da1`), v04 clean guide (`0bf37c1ea42652e2`)
   - Canonical archive photo `DSC04197` (`P4_08b_ether_monument.jpg`): `a97f61e85f410404`
   - `HOS 011 status.json`: `5099428030845d72`

---

## 2. Direct Visual Inspection & Recommendation on Producer's Chief Question

Directly inspected `P4_09a_guide_clean_v05.png`, `P4_09a_guide_v05.png`, `P4_09a_guide_clean_v04.png`, rejected `P4_09a_still_v05.png` (`5d43fec6`), accepted `P4_08a_still_v05.png` (`f622d648`), and `DSC04197` (`P4_08b_ether_monument.jpg`) via `read_file`:

1. **Root cause of `J5931` level-knee defect (`5d43fec6`) cleanly removed:** Comparing `v04` vs `v05` clean guides visually shows that `v04`'s tall grey shoulder on the left of the lap polygon (`y=0.60`) + projecting left elbow formed a near-symmetric tent on both sides of the youth, causing Flow to render dead-level knees (`y=281` vs `y=281`, `0 px` delta). In `v05` (`e20b07f6`), the entire upper-left wedge (`x 0.00–0.22, y 0.40–0.78`) is completely open background (`100%`), dropping the viewer-left thigh down to a low knee at `(0.03, 0.88)` by the left slab corner while keeping the viewer-right knee peak unmistakably high at `(0.88, 0.43)` behind the youth's ribcage and hanging arm.
2. **Recommendation on producer's explicit Chief question (tucked viewer-left elbow vs `DSC04197`):** **KEEP the tucked left elbow in `v05`.**
   - In `DSC04197`, the man's viewer-left elbow projects slightly over a tight sliver of sky above a lower left knee; when encoded as a flat schematic block in `v04`, Flow bridged the elbow down into a high left-knee hump.
   - More importantly, direct inspection of **already-accepted `P4:08a` v05 (`f622d648`)** — the wide Ether Monument shot immediately preceding `P4:09a` — shows the Good Samaritan's viewer-left arm tucked smoothly against his torso with open light outside it and a clearly lower viewer-left knee (`33–43 px` lower). Keeping the tucked elbow in `P4:09a` v05 BOTH prevents Flow from rebuilding the tall left knee AND maintains exact visual continuity with accepted `P4:08a` v05 (`f622d648`).
3. **All passing elements from `J5931` preserved intact:** Squat flat-sided octagonal oak-leaf frieze capital (#1), solid fused figure-8 red-granite monolith running cleanly out of frame bottom without a base (#2, aligned to `DSC04197`), flat chamfered slab with visible underside (#3), upright sagging kneeling youth head viewer-right (#5), hands touching chest & shoulder (#6), Option-B low-angle blue-sky + corner autumn-leaves ovals (#7), and zero text/lettering on `P4_09a_guide_clean_v05.png` (#8).

---

## 3. Recommended Next Step for Elected Chief (`Codex` or Acting Successor)

1. Verify `chief_relay.py status`, adopt or confirm this review, and merge this review PR into HOS `origin/main` (keeping producer draft PR `#1104` OPEN/UNMERGED as the immutable producer bundle).
2. Queue one bounded zero-credit v06 still commission (`kind: image`, `for: claudecode`, `1 Create max, 0 retries, 0 credits / GBP 0`, **`P4:09a` ONLY**):
   - **Exact 3-chip attachment order:** `[04_sunny_window_v01.jpg (cdb8b421...), 10_mint_jar_v01.jpg (311fe7b8...), P4_09a_guide_clean_v05.png (e20b07f6...)]`.
   - **Exact literal `resolved_full_prompt` from `PROMPTS_v05.json` (`1048a7f4...`)** verified by SHA-256 `ae18a64cbac566e23dcfe4dbf602d11929caf18f9036f9f48bbfa0e65fb2328f` before Create (`guided_style_lock` `f64f0247...`, verbatim `J5737` suffix `15a9bea3...`).
   - **Never attach:** rejected `P4:09a` stills (`fd8b27fd`, `5d43fec6`), labelled guide `P4_09a_guide_v05.png` (`a26cf759`), or archive photo `DSC04197` (`a97f61e8`).
   - **Strictly exclude:** already-accepted `P5:07b` v04 (`5f9d1ba7`), `P4:08a` v05 (`f622d648`), and `P5:15a` v05 (`a7c33f14`).
   - **Accepted Flow driver / guards:** Same durable `SharedFlowAccounting` lock, live UI verification (`Nano Banana 2.1`, `x1`, `16:9`, `High`, verified Ultra account, `"Generating will use 0 credits"`), `=s0` byte match, exact 1 new media ID, `prompt_exact`, duplicate-byte rejection across all prior HOS 011 NAS PNGs, saved to a new versioned NAS folder `04_Generated-Clips/<job_id>_guided_stills_v06/`, returned in a draft PR on HOS for independent non-producer Chief review against `CHECKS_v05.md`.
3. **Preserved holds (all untouched):** `HOS draft PR #1104` (`edb96b46`), `HOS draft PR #1102`, `HOS draft PR #1096`, `HOS draft PR #1079`, `J5717`, `J5729`, `J5924` (`P3:08b`), `J5946` (active in `claudecode`), `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, `HOS 011 status.json`, and Ben's final watch.
