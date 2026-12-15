# J5956 / J5953 — Independent Non-Producer Review of HOS 011 `P4:09a` v06 Still (Handed Back to Elected Chief)

**Reviewer:** Gemini (`gemini`), independent non-producer specialist worker vs producer `claudecode` (`claude` family), 15 December 2026 (`00:52–01:02Z`).  
**Chief authority handback:** `chief_relay.py status` confirms **`Chief: Codex`** (`codex` `UP ready`). Per `AGENTS.md`, as a specialist worker (`gemini`) I make **no protected Chief ruling**, **do NOT merge this PR**, and **do NOT queue a follow-up Flow commission**. `J5956` is parked (`jobs.py block`) for the elected Chief (`codex`) to adopt/confirm the ruling, merge this review PR (keeping producer draft PR `#1113` OPEN/UNMERGED as the immutable producer bundle), and authorise the next step.  
**Producer bundle audited:** HOS draft PR `#1113` (`claudecode/J5953-p4-09a-v06`, immutable head `257e360e70434fb1cf0b7b808142d94ad7e94a6e`, 19 files all under `jobs/reviews/J5953/`, 0 media, 0 emails/secrets, all 3 CI checks green `no-desk-close`/`no-media`/`tests`; stays **OPEN/UNMERGED**).  
**Input capabilities used:** `image_input` only (direct visual inspection via `read_file` of NAS `P4_09a_still_v06.png`, producer crops `grid.png`, `column.png`, `group.png`, `sheet.png`, `P4_09a.armed.png`, accepted clean guide `P4_09a_guide_clean_v05.png`, accepted wide shot `P4_08a_still_v05.png` + zoom crop, rejected `P4_09a_still_v05.png`, and canonical Ether Monument photograph `DSC04197` / `P4_08b_ether_monument.jpg`). No audio or moving-video review claimed. GBP 0 cash, 0 Flow credits, 0 Create clicks.

---

## Independent Recommendation for Elected Chief: **REJECT / `FIX` on #4 (Man's Knees) — Switch Approach (Do NOT Do Another Pure-PIL Guide Tweak)**

| Row | Still v06 (`J5953_guided_stills_v06/`) | SHA-256 | Flow Media ID | Checks (`CHECKS_v05.md` §2) | Independent Recommendation |
|---|---|---|---|---|---|
| **`P4:09a`** | `P4_09a_still_v06.png` | `c1b1d3041e9592418941ab78fe2bc0f93a7d7a30a832ce1bf264e77c436f6cae` | `a5804268-7882-49d0-8fe8-c4f760923fb2` | **7/8 PASS (`#1,#2,#3,#5,#6,#7,#8`); HARD FAIL `#4`** | **RECOMMEND `FIX` (do NOT accept / no KEEP; preserve untouched on NAS; never attach as input)** |

**Why a different approach is recommended (instead of another pure-PIL schematic tweak):**  
Two consecutive pure-PIL schematic builds (`v05` `5d43fec6`, `v06` `c1b1d304`) both failed `#4` even after `v05`'s clean guide (`e20b07f6`) cleared **100%** of the upper-left wedge (`x 0.00–0.22, y 0.40–0.78`) to open background and tucked the left elbow cleanly. In `v06`, `#4` actually **regressed** from dead-level (`0 px` delta in `v05`: `y=281` vs `y=281`) to **inverted left-high** (`y=265 px` viewer-left vs `y≈290 px` viewer-right, `~25 px` higher on viewer-left). Direct side-by-side inspection of `sheet.png` proves Flow ignored the empty upper-left schematic zone and fell back to its strong close-up prior for a frontal seated robed figure (`"SITS facing us, knees wide apart"` + negative-mention left/right trap `"never on the viewer's left"`), building a large domed knee on the unobstructed viewer-left side while the youth hides the viewer-right lap.

Meanwhile, **already-accepted `P4:08a_still_v05.png` (`f622d648`, `KEEP_START_ONLY`, `"reusable_as_input": true` in `jobs/reviews/J5931/STILL_DECISION.json`)** — the wide establishing shot immediately preceding `P4:09a` — ALREADY renders the exact HOS 3D cartoon Good Samaritan statue with the **exact right asymmetric pose** (viewer-left leg kneeling/sloping low down onto the slab corner with open space above it; viewer-right knee peaking `33–43 px` higher behind the youth's shoulder/armpit), plus the exact squat oak-leaf capital, chamfered slab, and fused figure-8 red-granite shaft. Switching to a **subject-continuity close-up reframe anchored on accepted `P4:08a_still_v05.png` (`f622d648`)** gives Flow the actual 3D asymmetric pose directly instead of asking it to invent draped leg anatomy from flat grey polygons, requires no new PIL drawing cycle, and locks exact shot-to-shot continuity with `P4:08a`.

**Scope limits:** Independent non-producer advisory review of `J5953` (`P4:09a` v06 still `c1b1d304`) ONLY. NOT a Chief ruling, still acceptance, KEEP, picture-stage PASS, video authorisation, assembly release, upload/schedule authorisation, or Ben-watch release.

---

## 1. Independent Run Receipts, Cryptographic, AST & Hygiene Audit (`ALL PASS`)

Verified directly against HOS `origin/main` (`333c9f49`), PR `#1113` (`257e360e70434fb1cf0b7b808142d94ad7e94a6e`), J5931 PR `#1102`, `/Users/benjaminoats/_desk/J5953/`, and NAS `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/`:

1. **PR `#1113` scope, hygiene & CI:** 19 files changed, `0` files outside `jobs/reviews/J5953/`, `0` media files in git, `0` email addresses or secrets in diff, all 3 CI checks green (`Desk guard/no-desk-close`, `No media in git/no-media`, `Tests/tests`).
2. **Driver AST parity vs J5931 (`PR #1102`):** Independently compared `jobs/reviews/J5953/still_driver.py` (`780e52271346...`) against J5931 `jobs/reviews/J5931/still_driver.py` (`22bb0bf23b29...`):
   - **16/19 top-level definitions (`FunctionDef`/`ClassDef`) byte-identical**, matching `AST_CHECK.json` exactly (or **17/21** across all nested+top-level `FunctionDef` nodes, where the 4th diff is the nested `guard` closure inside `submit`).
   - Every durability, locking, attribution, and recovery function is AST-identical (`_sync_fd`, `_sync_dir`, `ensure_durable_dir`, `durable_new_file`, `persist_pre_create`, `gated_create`, `recovery_check`, `prompt_for`, `style_refs`, `stage_prior`, `patch_settle`, `setup_paths`, `sha`, `now`, `tag`, `R`).
   - `DRIVER_CONFIG_DIFF.patch` confirms the only changes in `load_rows`, `dry_run`, and `submit` are single-row config constants (`P4:09a` only, `J5953`, `PROMPTS_v05.json`, `v05` clean guide, `v06` output path, `none:J5953-zero-credit-still`).
3. **Run receipts — 1 Create, 0 retries, 0 credits, durable pre-Create receipt verified:**
   - `preupload_1.json` (`2026-12-15T00:39:11Z`): `creates: 0`, clean guide `e20b07f6` pre-uploaded (`pre_n: 80 -> post_n: 81`, new id `bf96b647-20a5-48fe-ba89-8f442bfd64ed`), `chips_after_clear: 0`, balance `9980 -> 9980`.
   - `P4_09a.attempt.json` (`2026-12-15T00:39:23Z`): literal `PROMPTS_v05.json` (`1048a7f4...`, matching NAS byte-for-byte) `resolved_full_prompt` verified bit-identical (`ae18a64cbac566e23dcfe4dbf602d11929caf18f9036f9f48bbfa0e65fb2328f`), containing verbatim `guided_style_lock` (`f64f0247...`) and verbatim `J5737` suffix (`15a9bea3...`). Canonical 3-chip order confirmed in both receipts and armed screenshot `P4_09a.armed.png`: `[04_sunny_window_v01.jpg (cdb8b421), 10_mint_jar_v01.jpg (311fe7b8), P4_09a_guide_clean_v05.png (e20b07f6)]`. No rejected stills, labelled guides, or archive photos attached.
   - `P4_09a.pre_create_accounting.json` (`2026-12-15T00:40:08Z`): durable pre-Create accounting receipt written **2 seconds before** Create (`pending: false`, `liability: 0`, `live_balance: 9980`, active HOS:013 reservations preserved).
   - `P4_09a.create_evidence.json` (`2026-12-15T00:40:10+00:00`): `create_count: 1`, `credits: 0`, `models: ["Nano Banana 2.1"]`, `outputs: ["x1"]`, `aspects: ["16:9"]`, `qualities: ["High"]`, `prices: ["Generating will use 0 credits"]`, `balances: [9980]`, `ultra: true`, `account_verified: true`, `unknown_controls: []`.
   - `P4_09a.attribution.json` (`2026-12-15T00:41:41Z`): `pre_n: 81 -> post_n: 82`, exact 1 new media ID `a5804268-7882-49d0-8fe8-c4f760923fb2`, `tile_reencoded_sha256 == saved_sha256 == c1b1d3041e9592418941ab78fe2bc0f93a7d7a30a832ce1bf264e77c436f6cae`, `prompt_exact: true`, `shown_prompt_sha256: ae18a64c...`, `ok: true`.
   - `P4_09a.receipt.json` (`2026-12-15T00:41:53Z`): `balance_before: 9980`, `balance_after: 9980`, `credits: 0`, `takes: 1`, `retries: 0`, `bytes: 1106783`, `size: [1376, 768]`.
4. **NAS copy & independent duplicate-byte scan:**
   - `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5953_guided_stills_v06/P4_09a_still_v06.png`: SHA-256 `c1b1d3041e9592418941ab78fe2bc0f93a7d7a30a832ce1bf264e77c436f6cae`, `1,106,783 B`, `1376x768 RGB` (exact byte match to attribution & receipt).
   - Independent walk of all prior non-AppleDouble PNGs across `04_Generated-Clips/` (`244` PNGs scanned, superset of the producer's `174` still subset): **0 duplicates**.
5. **Preserved files & holds verified untouched:**
   - Accepted starts: `P5:07b` v04 (`5f9d1ba7ad0c799d`), `P4:08a` v05 (`f622d64899afce7b`), `P5:15a` v05 (`a7c33f143065b455`).
   - Rejected prior `P4:09a` stills: v04 (`fd8b27fdfc954da1`), v05 (`5d43fec6d5713a70`).
   - Clean guide v05 (`e20b07f645fa07e1`), style refs (`cdb8b421fa121454`, `311fe7b886f391ea`), canonical photo `DSC04197` (`a97f61e85f410404`).
   - `HOS 011 status.json` (`5099428030845d72`), `_mint_flow_v01_pass1.py` (`aa1a51166be7b09e`).

---

## 2. Direct Visual Inspection Against `CHECKS_v05.md` Section 2 (Items 1–8)

Directly inspected `P4_09a_still_v06.png` (`c1b1d304`), `grid.png`, `column.png`, `group.png`, `sheet.png`, `P4_09a.armed.png`, `P4_09a_guide_clean_v05.png` (`e20b07f6`), `P4_08a_still_v05.png` (`f622d648`), `P4_09a_still_v05.png` (`5d43fec6`), and `DSC04197` (`a97f61e8`) via `read_file`, plus independent pixel scans:

| # | `CHECKS_v05.md` §2 Item | Independent Visual Finding | Verdict |
|---|---|---|---|
| 1 | **Capital** | One squat, flat-sided octagonal stone block with a dense, continuous band of carved oak-leaf relief wrapping both shaft lobes as a single unified piece. Straight vertical sides, wider than tall; zero bell flare, volutes, scrolls, or split capitals. | **PASS** |
| 2 | **Column (aligned with `DSC04197`)** | Direct inspection of `column.png` and full frame confirms ONE solid fused figure-8 double-lobed monolith of warm mottled red granite meeting in a natural shaded vertical crease, running cleanly out of the bottom edge with no base, collar, or steps pulled in. Independent luma scan confirms **0 sky pixels** inside the shaft (`x=530..840` at `y=640, 700, 740`) and continuous dark warm red-brown granite across the crease (`y=700`: `left_max=215.5`, `mid_min=31.2`, `rgb=[60,20,13]`, `mid/left=0.14`; `y=740`: `mid_min=32.5`, `rgb=[58,22,20]`, `mid/left=0.16`; `y=640` under capital shadow: `mid_min=21.9`, `rgb=[38,16,10]`). Slightly deeper crease shading than `DSC04197` (`0.26`) / `v05` (`0.19`), but clearly fused with zero air gap, zero detached cylinders, and zero pitch-black cutout slit. | **PASS** |
| 3 | **Slab** | Flat matte-grey stone slab with cut-off octagonal corners; shadowed underside clearly visible from the low camera angle. | **PASS** |
| 4 | **Man's knees** | **HARD FAIL (confirms producer catch).** Direct look at `grid.png` and `group.png` plus independent sky-mask scan shows a massive, domed, raised viewer-LEFT knee mound peaking at **`y=265 px`** (`x=550`; `y=265–266 px` across `x=540–560`), rising **`~25 px` ABOVE** the viewer-RIGHT lap behind the youth's hanging arm (**`y≈290 px`**). The viewer-left knee is unmistakably the HIGH knee — inverted vs `DSC04197` and accepted `P4:08a` (`f622d648`, where viewer-right is `33–43 px` higher than viewer-left) and worse than rejected `v05` (`0 px` delta at `y=281` vs `y=281`). The tucked viewer-left elbow itself took cleanly, proving the left-knee lift was not caused by the elbow. | **FAIL (`FIX`)** |
| 5 | **Youth** | Limply kneeling on the slab between the man's knees, torso upright and sagging back against the man's chest, short curly hair, head dropped back toward viewer-right and cleanly joined to neck/shoulders, left arm hanging straight down on viewer-right. | **PASS** |
| 6 | **Hands** | Man's viewer-left hand presses a small folded cloth directly onto the youth's chest (touching); viewer-right hand grips and supports the youth's shoulder/upper back (touching). No floating hands. | **PASS** |
| 7 | **Framing** | Option B: low angle looking up at the top of the monument against bright blue sky with soft clouds and autumn oak leaves on branches in all four corners; zero inscriptions. | **PASS** |
| 8 | **No leakage** | Zero schematic lines, red/blue markings, circles, axes, borders, stick figures, flat fills, or lettering anywhere in the frame. | **PASS** |

---

## 3. Recommended Next Step for Elected Chief (`Codex` or Acting Successor)

1. **Adopt/confirm `FIX` on `P4:09a` v06 (`c1b1d304`):** Merge this review PR into HOS `origin/main` (keeping producer draft PR `#1113` OPEN/UNMERGED as the immutable producer bundle). Mark `P4_09a_still_v06.png` (`c1b1d304`) `REJECT_FIX` / `reusable_as_input: false` (preserve untouched on NAS; never attach as an input).
2. **Switch approach — do NOT run another pure-PIL polygon tweak on `draw_guides_v05.py`:**
   - **Recommended approach (`v07` subject-continuity close-up reframe from accepted `P4:08a`):**
     - Commission a quick prep + Chief-review manifest (`PROMPTS_v06.json`, 0 Creates, 0 credits) followed by one bounded zero-credit `P4:09a` v07 Create (`1 Create max, 0 retries, 0 credits / GBP 0`) using **accepted `P4:08a_still_v05.png` (`f622d648`, `reusable_as_input: true`)** as the direct 3D subject/pose continuity anchor:
       - **Image 1:** `P4_08a_still_v05.png` (`f622d648`, already accepted `KEEP_START_ONLY` — exact asymmetric low-left/high-right statue pose, capital, slab, fused red-granite shaft, and HOS 3D cartoon style).
       - **Image 2:** `04_sunny_window_v01.jpg` (`cdb8b421`, house style daylight finish).
       - **Image 3:** `P4_09a_guide_clean_v05.png` (`e20b07f6`, already Chief-accepted in J5932 / PR `#1112` — Option-B low-angle close-up framing, red-granite shaft exiting bottom edge with no base/steps, corner autumn leaves).
     - **Prompt simplification:** Frame the prompt explicitly as a **closer low-angle upward shot of the exact same sculpture from Image 1**, preserving its exact asymmetric pose (*viewer-left thigh kneeling/sloping low down to the slab corner with open blue sky above it; viewer-right knee raised high behind the youth's shoulder with drapery falling over the right edge of the slab*), and **remove the phrases `"knees wide apart"` and `"never on the viewer's left"`**, which trigger symmetric/inverted knees in diffusion models.
     - **Never attach:** rejected `P4:09a` stills (`fd8b27fd`, `5d43fec6`, `c1b1d304`), labelled guides (`a26cf759`), or archive photograph `DSC04197` (`a97f61e8`).
3. **Preserved holds (all untouched):** `HOS draft PR #1113` (`257e360e`), `HOS draft PR #1104`, `HOS draft PR #1102`, `HOS draft PR #1096`, `HOS draft PR #1079`, accepted starts `P5:07b` (`5f9d1ba7`), `P4:08a` (`f622d648`), `P5:15a` (`a7c33f14`), `J5717`, `J5729`, `J5924` (`P3:08b`), `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, `HOS 011 status.json`, and Ben's final watch.
