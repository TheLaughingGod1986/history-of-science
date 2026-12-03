# J4532 — Independent Gemini Re-Review of HOS PR #888 (`90146c98`)

- **Verdict:** **PASS** *(independent code review ONLY — NOT Chief runner PASS, NOT PR merge, NOT still PASS, NOT clip/motion PASS, NOT KEEP, NOT generation approval)*
- **Reviewer:** `gemini` (independent non-maker reviewer; outside both producing families Codex and Claude)
- **Reviewer Model Identity:** Gemini 4 Neon (High)
- **Reviewed PR & Exact Commit:** HOS PR #888 (`codex/j4515-row63-t4` → `main`), commit `90146c98df1f6161fc41f3813d18d3332eede839`
- **PR Head Movement Check:** Re-verified via `gh pr view 888` at start and end of review: head remains unchanged at `90146c98df1f6161fc41f3813d18d3332eede839` (`OPEN`, `MERGEABLE`, base `main`, owner-authored, 5/5 GitHub CI checks `SUCCESS`).
- **Producers of Reviewed Code:** Codex, `macbook`, `macbook-2`, and Claude Code (J4515, J4518).
- **Authority Boundary:** The elected Chief (`codex`) still decides the formal runner PASS and PR #888 merge in **J4516**. **J4517** stays locked until then. Zero browser Create, zero generation, zero spend (£0 / 0 Flow credits), zero code edits, zero merge.
- **Review Environment:** Separate clean detached sparse worktree pinned to `90146c98df1f6161fc41f3813d18d3332eede839` (no edits to tracked files). This session demonstrated text-only code review; no audio or moving-video input was claimed or used.

---

## Pinned Inputs Independently Verified

| Artifact | Verified SHA-256 | Match |
|---|---|---|
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/RETAKE_BOARD_v03_row63.json` | `aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7` | Exact match to J4514, J4516, `_mint_flow_v01_retake3.py:28` |
| Still prompt bytes (board `row.still.prompt`) | `1ea5fa1d66710d6b8b40b2d7969a03b912d1f43f97ea532b50b961403255a700` | Exact match to J4514, J4516, `_mint_flow_v01_retake3.py:29` |
| Video prompt bytes (board `row.video.prompt`) | `ebf263eb5fa952125dc196cfd22eec49e075abb4f65135f6e82b583ce8fc2a1e` | Exact match to J4514, J4516, `_mint_flow_v01_retake3.py:30` |
| NAS mint-jar style ref (`04_Generated-Clips/_style_refs/10_mint_jar_v01.jpg`) | `311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720` | Exact match to `_mint_flow_v01_retake3.py:31` |
| `_mint_flow_v01_retake3.py` (at `90146c98`) | `ff7a7b680b3796837fb63b1929b9350069854152792733a286d33c6450f3a055` | Pinned in `runner_pass()` |
| `_mint_flow_v01_pass1.py` (at `90146c98`) | `5ed943a0341c2952baad79d9b4d7955cf7efe9e34a72e753b363ad3f9d3d5f43` | Pinned in `runner_pass()` |
| `04_Audio/tools/orbit_flow_veo_ui.py` (at `90146c98`) | `6fa13f2701e3506988ab86cdec04a6368b6b4208b8cf5e5c17b7f9dece2e6037` | Pinned in `runner_pass()` |
| `04_Audio/tools/orbit_gemini_veo.py` (at `90146c98`) | `9b98af63f26462810353f00b9d7a4c845518ca12fc1c4d23a1b872401f13f7f8` | Pinned in `runner_pass()` |
| `02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/_mint_covers_live_v02_stills_cdp.py` (at `90146c98`) | `e53edf717a19e281d4b7cb4338fb9744d8fdc450b93c7bb1b9af21119600fea2` | Pinned in `runner_pass()` |
| `02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py` (at `90146c98`) | `c0743308909f67e54b9dc9a7bb3ac79995da0a99a6f3c831fdbdcaff4016f5f6` | Pinned in `runner_pass()` |
| `test_mint_flow_v01_retake3.py` (at `90146c98`) | `dbbe42732cf6d0e2c4ca8b554e81bcbd369ee121de8fff0fac368ca79ae0daac` | 40 tests verified |

PR #888 diff against `origin/main` modifies only `_flow_still_v01.py` (+16/-2, opt-in flags preserving existing callers), `orbit_flow_veo_ui.py` (+31/-3, opt-in `exact_identity=False` preserving existing callers), `_mint_flow_v01_retake3.py`, `test_mint_flow_v01_retake3.py`, and review logs under `jobs/reviews/J4515/` and `jobs/reviews/J4518/`. No prior boards, plans, media, receipts, or unrelated holds were altered.

---

## Independent Verification of Prior FIX Findings (PR #890 `c1d9252d`)

### Blocking Findings B1–B8

| ID | Status | File:Line Verification |
|---|---|---|
| **B1** Live settings / `FRAMES_JS` ordering & Agent-drawer bypass | **REPAIRED** | `exact_adapter_scope()` (`_mint_flow_v01_retake3.py:449-450, 458`) scopes `flow.configure_veo_settings` to `configure_exact_video()` (`_mint_flow_v01_retake3.py:201-228`) and restores it in `finally`. `configure_exact_video` never invokes `_lock_veo_in_agent_settings`; it rejects non-Quality / non-16:9 / non-8s / non-720p / ingredients / lower-priority / omni kwargs (`207-211`), opens the prompt settings popover (`215`), selects Video (`216`), selects `'Veo 3.1 - Quality'` with `allow_omni_1_2=False` (`217-218`), clicks exact `role="radio"` controls for `'Frames'`, `'16:9'`, `'8s'`, `'x1'` requiring `count() == 1` (`220-224`), verifies `SETTINGS_JS` against exact expected radios/model/`720p` pill (`183-198, 225`), and presses Escape in `finally` (`227`). In `create()` (`351-356`), `p1._read_and_validate_live_evidence(..., quality='Quality', balance=balance, open_overlay=True)` opens the settings popover *before* `FRAMES_JS` (`354`) and `SETTINGS_JS` (`355`) run, and both are re-checked at `369-370` and immediately pre-click at `390-391`. `720p` is read from `button[aria-label="Settings trigger"]` matching live read-only Mini DOM evidence (`jobs/reviews/J4518/MINI_DOM_CONTROLS.json`), and post-delivery `ffprobe` enforces `1280x720`, `24/1`, `abs(duration - 8) < 0.05` (`554-559`). `PROMPT_JS` (`143-144`) supports both `[data-slate-editor="true"]` and `[contenteditable="true"][role="textbox"]` and refuses missing or ambiguous (`e.length !== 1`) editors. |
| **B2** Start-frame & style-ref identity (no `stem[:24]`, no `opts[0]`, pixel proof) | **REPAIRED** | Still style ref: `style_ref()` (`_mint_flow_v01_retake3.py:235-239`) pins `10_mint_jar_v01.jpg` to SHA-256 `311fe7b8...`; `run()` validates image geometry (`528`) and passes `exact_ref_count=True` (`531`), which `_flow_still_v01.py:366` enforces as `chips == len(refs) == 1`. Video start frame: `exact_adapter_scope()` wraps `flow.attach_image_to_prompt(..., exact_identity=True)` (`_mint_flow_v01_retake3.py:451`). In `orbit_flow_veo_ui.py:1568`, `exact_identity=True` uses the complete `ref.stem.lower()` (never `[:24]`), skips the legacy overlay/newest-thumb block (`1569`), evaluates `EXACT_ASSET_JS` (`1365-1376, 1625`) requiring exactly one visible overlay option whose filename token (stripped of `.png`/`.jpe?g`/`.webp`) equals the full stem, raises on `clicked != "exact"` (`1654-1655`, no `opts[0]`/`already-active` fallback), and raises instead of `try_context_animate` (`1722-1723`, plus `3386-3387`). In `create()`, `attached_identity()` (`285-317`, invoked at `362` and re-verified by `src` at `392`) extracts the single attached `<img>` via `ATTACHED_JS` (`159-174`), downloads bytes only from `blob:`, `data:image/`, or allowlisted Google/Flow HTTPS hosts (`252-266`), requires decodable RGB (`min(size) >= 48`, aspect `0.9..1.9`, and strict 16:9 `< 0.03` for video at `304-307`), proves RGB MAE `<= 6.0/255` (`179, 308-309`) against the approved file, requires non-empty look-alikes (`242-249, 310-311`, excluding `._*` and `.armed.png`), and requires every look-alike to be at least `max(2.0 * distance, 1.0)` away (`312-314`). Independently verified against real NAS assets (see Pixel Verification below). |
| **B3** Explicit `--maker`, receipt cross-check & maker/reviewer family rule | **REPAIRED** | Hardcoded `MAKER = 'codex'` removed. Explicit `--maker` validated by `worker()` (`37, 78-80, 490, 654`) across `('codex', 'gemini', 'claudecode', 'cursor', 'macbook', 'macbook-2')` and propagated to `record` (`374`), `confirmed_charge_audit`/`export_ai_spend(..., by=maker)` (`475, 485`), and `receipt` (`563`). `family()` (`83-88`) groups `('claude', 'claudecode') -> 'claude'` and `('codex', 'macbook', 'macbook-2') -> 'codex'`. `still_pass()` (`91-111`) validates canonical frame path against `board['row']['still']['file']` (`93`), loads and cross-checks `STATE / 'still_t4.receipt.json'` (`96-102`), enforces `data['maker'] == receipt['maker']` and `family(reviewer) != family(maker)` (`107`), requires all 8 acceptance items `PASS` (`109`), and non-empty `ref` (`108`). `runner_pass()` (`116-120`) restricts `reviewer` to `('gemini', 'grok')`, blocking both producing families (Codex and Claude). |
| **B4** Pre-click `PENDING` leak, reservation discipline & abandonment | **REPAIRED** | All initial pre-click checks (`cutoff`, `still_pass`, `PROMPT_JS`, `read_live_balance`, live UI evidence, `FRAMES_JS`, `SETTINGS_JS`, `attached_identity`, `outcome`, second `PROMPT_JS`/`still_pass`/`FRAMES_JS`/`SETTINGS_JS`/`cutoff`, `coords`) execute at `344-373` *before* `accounting.reserve()` (`377`), `intent_once()` (`380`), and `accounting.intent()` (`382`). Deterministic pre-click refusals inside `try:` (`379-395`) — strictly before `page.mouse.click(*final_coords)` at `406` — resolve `RESERVATION + '_VIDEO'` with `submitted=False` (`399-400`), release `RESERVATION` only if `not had_reservation` (`401-402`), write `*_t4.not_submitted.json` (`403-404`), and leave `*_t4.intent.json` intact (no automatic retry). `page.mouse.click(*final_coords)` (`406`) sits outside `try...except`, so click timeouts/errors leave `PENDING` + local intent intact for recovery without exporting spend. Still-review reserve persists intentionally (`reservation_status` -> `'held_for_still_review'`, `589-590`). Explicit `abandon()` (`594-614`) requires written Chief `ABANDON` decision JSON, refuses if any video charge or `video_t4.intent.json` exists (`606-607`), writes durable `reservation_t4.abandoned.json` before releasing (`611-613`), and permanently blocks reuse in `create()` (`342`). Released inactive reserves report `'abandoned'` or `'released'` (`585-586`), never `'held_*'`. |
| **B5** First-use NAS archive directory validation | **REPAIRED** | `prepare_archive(archive)` (`495, 573-577`) verifies `archive.parent` is mounted on `/Volumes/...` via `p1.verify_nas_archive_mounted(archive.parent)` first (preventing creation of a local stub under an unmounted `/Volumes`), runs `archive.mkdir(exist_ok=True)`, and then verifies `p1.verify_nas_archive_mounted(archive)`. |
| **B6** Transitive dependency pins & `ORBIT_FLOW_VEO_MODEL` env lock | **REPAIRED** | `runner_pass()` (`124-139`) checks `git merge-base --is-ancestor commit origin/main` and byte equality against `git show {commit}:{rel}` for all 6 in-repo files (`_mint_flow_v01_retake3.py`, `_mint_flow_v01_pass1.py`, `orbit_flow_veo_ui.py`, `orbit_gemini_veo.py`, `_mint_covers_live_v02_stills_cdp.py`, `_flow_still_v01.py`), converting `CalledProcessError` to `GuardError`. Import audit across all 6 files confirmed no other in-repo HOS Python modules are imported (only OWB's `cdp_tabs` inside `p1.open_flow_page`). `exact_adapter_scope()` (`441, 446, 460-463`) pins `ORBIT_FLOW_VEO_MODEL='Veo 3.1 - Quality'` and restores prior value or unsets it in `finally`. |
| **B7** `recover` crash safety on torn JSON & full artifact inventory | **REPAIRED** | `recover()` (`617-645`) scans both `state.glob('*_t4.*.json')` and `archive.glob('*_t4.*.json')`, catches `OSError` (`unreadable: True`) and `(ValueError, UnicodeError)` (`corrupt_or_torn: True`, `bytes`, `sha256`, `error`) per file without crashing, and inventories `still`, `video`, `raw_video`, `.armed.png` files, and `state / 'diagnostics' / '*.armed.png'`, plus `reservation_status(shared, state)` and read-only `SharedFlowAccounting.peek_readonly()`. |
| **B8** Real-adapter integration tests | **REPAIRED** | `test_mint_flow_v01_retake3.py` expanded from 13 to 40 tests, exercising real `run('still')` through `_flow_still_v01.make_still -> flow.set_prompt -> v02.submit_create -> create -> SharedFlowAccounting -> receipt/archive` (`323-443`) and real `run('video')` through `orbit_flow_veo_ui.generate_clip -> _generate_clip_once -> configure_exact_video -> attach_image_to_prompt(exact_identity=True) -> exact flow_prompt -> submit_create -> create -> SharedFlowAccounting -> ffmpeg -n -> receipt` (`726-895`), plus negative paths (wrong start image `t3`, ambiguous asset `matches:2`, click `TimeoutError`, interrupted download, post-Create balance mismatch `4800`, wrong-size download `640x360`), `runner_pass()` real git ancestry/drift/producer-family refusal (`610-647`), `abandon()` (`694-724`), `recover()` torn JSON (`593-608`), `prepare_archive()` (`577-591`), real pixel identity (`653-679`), and an opt-in offline headless Chrome probe test (`897-927`). |

### Non-Blocking Findings N1–N4

| ID | Status | File:Line Verification |
|---|---|---|
| **N1** Prompt replace & non-blocking diagnostic screenshot | **REPAIRED** | `_flow_still_v01.py:339-385` adds opt-in `replace_prompt=True` (calls `flow.set_prompt(page, prompt)`, which runs `Meta+A`/`Control+A` + `Backspace` before `insert_text`), `exact_ref_count=True`, and `diagnostic_path` (`_mint_flow_v01_retake3.py:530-532` writes to `STATE / 'diagnostics' / f'still_t4.{time.time_ns()}.armed.png'`). Pre-Create refusals no longer leave a blocking `dest.with_suffix('.armed.png')`. |
| **N2** Raw download preservation & post-Create confirmed charge audit/export | **REPAIRED** | `exact_adapter_scope()` (`438, 442-448, 456`) intercepts `flow.veo.strip_audio` so `raw_video` (`_t4_download.mp4`) is verified unchanged and never mutated in place before `ffmpeg -n` creates the separate silent delivery `_t4.mp4` (`551-552`). `confirmed_charge_audit()` (`466-485`, called in `finally:` at `548-549`) persists local + archive `video_t4.charge_audit.json` and exports confirmed `CHARGED` spend via `export_ai_spend(..., by=maker)` even on download, balance, or NAS failure; `PENDING` is never exported; post-Create balance mismatch keeps `posted=False` and liability intact. |
| **N3** Single live-evidence read | **REPAIRED** | `create()` (`352-360`) makes a single `_read_and_validate_live_evidence(..., open_overlay=True)` or `_read_and_validate_live_still_evidence(..., open_overlay=True)` call. |
| **N4** Naive datetime refusal in `cutoff()` | **REPAIRED** | `cutoff()` (`48`) requires `now.tzinfo is not None and now.utcoffset() is not None`, raising `GuardError` on naive datetimes (tested at `574-575`). |

---

## Core Invariant Verification

1. **Exact prompt transport:** No warm-light or subject-motion wrapper is called. `validate_scope()` (`59-64`) pins both prompts against `BOARD_SHA` and `PINS`; `flow.flow_prompt` is replaced inside `exact_adapter_scope` with `exact_prompt(board, mode, prompt)` (`447`); `make_still` uses `replace_prompt=True` (`530`); `create()` verifies untrimmed `PROMPT_JS` bytes three times (`349, 366, 386`) immediately up to `mouse.click`.
2. **Still-review identity & hash prerequisite:** `still_pass()` (`91-111`) is checked in `run()` (`505`) and twice in `create()` (`346, 368`), enforcing canonical board file path, SHA-256 match against both disk and `still_t4.receipt.json`, all 8 acceptance items `PASS`, non-empty `ref`, `maker == receipt['maker']`, and `family(reviewer) != family(maker)`.
3. **Maker/reviewer family rule:** `family()` (`83-88`) isolates `claude`/`claudecode` and `codex`/`macbook`/`macbook-2`; `runner_pass()` (`118`) accepts only `('gemini', 'grok')`, barring both producing families.
4. **Single submit & recovery:** `O_EXCL` + `fsync` + dir `fsync` (`320-335`), `attempts=1` (`536`), `require(not records)` guard (`523`), refusal on existing destination/intent/archive receipt/raw download (`498-506`), immutable non-retry on uncertain click (`406`), and crash-safe read-only `recover()` (`617-645`).
5. **Shared ledger, reservation, 100-credit cap & 3,000 floor:** Canonical `SharedFlowAccounting()` writer lock (`497`), `floor=3000`, `cap=100` (`377, 382`), idempotent reuse of existing `HOS013_ROW63_T4` reserve without double-counting, `live - liability >= 3000` across all open reservations on both channels, exact price checks (`Generating will use 0 credits` / `Generating will use 100 credits`), post-Create exact balance reconciliation (`541-543`), and guaranteed `confirmed_charge_audit` export (`548-549`).
6. **Strict UTC cutoff `2026-12-05T00:00:00Z` with no silent model fallback:** `CUTOFF = datetime(2026, 12, 5, tzinfo=timezone.utc)` (`35`); `cutoff()` (`46-49`) enforces `now < CUTOFF` with timezone awareness at `run()` (`492`) and four times in `create()` (`344, 371, 385, 393`). `configure_exact_video` (`207-218`) hard-pins `'Veo 3.1 - Quality'` with `allow_omni_1_2=False`, `lower_priority=False`, `allow_omni=False`; `ORBIT_FLOW_VEO_MODEL` is locked to `'Veo 3.1 - Quality'` (`446`). Zero fallback to Lite, Fast, or Omni.

---

## Plain Statement: What the Unobserved Filled Start-Slot / Ingredient-Chip DOM Means for Safety

As noted in `jobs/reviews/J4518/FINAL.md`, the live Flow DOM of a **filled** `Start` slot (video mode) and a **filled** ingredient chip (still mode) has **not** been directly observed (observing it requires uploading media and changing Flow settings, which J4518 did not authorise).

1. **Spend and wrong-image safety: FAIL-CLOSED (safe).**
   - Both `FRAMES_JS` (`_mint_flow_v01_retake3.py:354`) and `attached_identity()` (`362`) execute **strictly before** `accounting.reserve()` (`377`), `intent_once()` (`380`), `accounting.intent()` (`382`), and `page.mouse.click()` (`406`).
   - Any DOM divergence — such as a filled `Start` button changing `aria-label`, placing its preview `<img>` outside the button or inside a `<canvas>`/background-image, rendering a non-16:9 crop (`abs(w/h - 16/9) >= 0.03` at `307`), truncating the 31-character filename in Flow's asset picker (`EXACT_ASSET_JS` returning `matches:0`), or rendering the still ingredient chip outside `ATTACHED_JS`'s geometry/alt filter (`169-171`) — causes an immediate `GuardError` refusal at **0 credits, £0, 0 Create clicks, 0 leaked reservations, 0 `PENDING` charges, and no blocking local intent file**.
   - Conversely, an unobserved DOM **cannot cause a silent false-pass on a wrong image**: `attached_identity()` requires exactly one matched `<img>`, fetches its real pixel bytes from an allowlisted source, requires RGB MAE `<= 6.0/255` against the exact hash-pinned approved file, and requires at least `2.0x` margin over every look-alike on disk (`04_sunny_window_v01.jpg` for still; `_t1.png` / `_t3.png` for video).
2. **Operational / deadline risk before `2026-12-05T00:00:00Z`:**
   - Because the filled-slot DOM is inferred rather than live-probed, the first live still or video execution under J4517 carries a real possibility of a clean, zero-spend fail-closed refusal (notably on `EXACT_ASSET_JS` filename truncation, Start-slot `aria-label`/16:9 crop shape, or a tiny 64×64 square-cropped still chip sitting near the `6.0` MAE ceiling — our real NAS check measured `5.899` on `10_mint_jar_v01.jpg` at 64×64 JPEG q70).
   - If that occurs, it will cost 0 credits and require a narrow DOM-probe fix and independent re-review before the `2026-12-05T00:00:00Z` Quality cutoff.

---

## Independent Test, Dry-Run & Real-Asset Verification

Executed on clean detached worktree at `90146c98df1f6161fc41f3813d18d3332eede839` (`PYTHONDONTWRITEBYTECODE=1`, `TMPDIR=/tmp`, zero live Flow browser connections, zero spend):

- **Runner tests (default CI mode):** `39 passed, 1 skipped (opt-in T4_LOCAL_CHROME)` in `3.637 s` (`Ran 40 tests ... OK (skipped=1)`).
- **Runner tests (`T4_LOCAL_CHROME=1`, offline headless Chrome fixture):** **`40/40 OK`** in `3.962 s` (verifies `ATTACHED_JS`, `EXACT_ASSET_JS`, `PROMPT_JS`, `FRAMES_JS`, and `BLOB_JS` in a real Chromium engine with `context.set_offline(True)`).
- **Base runner tests (`tests/test_hos013_pass1_runner.py`):** **`55/55 OK`** in `5.833 s`.
- **Shared Flow tests (`tests/test_flow_guard_boundary.py`, `test_flow_model_lineup.py`, `test_flow_page_reuse.py`, `test_flow_policy_refusal.py`):** **`52/52 OK`** in `1.299 s`.
- **Offline dry-run (`_mint_flow_v01_retake3.py dry-run`):** exit `0`; `create_clicks: 0`, `submissions: 0`, `spend_credits: 0`, `keep: false`, `generation_armed: false`, `required_source_window_s: [0, 5.16]`, `cutoff: "2026-12-05T00:00:00+00:00"`, `shared_pending: false`, `shared_liability: 900`.
- **Independent real-NAS pixel distance check (`image_distance` on live NAS assets):**
  - `style_ref()` verified `10_mint_jar_v01.jpg`; `lookalikes('still', mint)` = `['04_sunny_window_v01.jpg']`; `lookalikes('video', t4)` = `['P06_06a_origin_fifth_edition_t1.png', 'P06_06a_origin_fifth_edition_t3.png']`.
  - `mint vs sunny`: 320×180 JPEG q70 `self=1.690`, `other=64.187` (38.0×); 96×54 `self=4.744`, `other=64.242` (13.5×); 64×64 square crop `self=5.899`, `other=81.279` (13.8×).
  - `t3 vs t1`: 320×180 `self=1.263`, `other=71.769` (56.8×); `t1 vs t3`: 320×180 `self=1.520`, `other=71.775` (47.2×).

---

## Non-Blocking Operational Observations (For Chief in J4516)

- **O1 (Unobserved filled-slot DOM):** Documented above; fail-closed on spend, but budget time before `2026-12-05T00:00:00Z` in case a live refusal reveals a selector or thumbnail-crop adjustment is needed.
- **O2 (`still_pass()` reviewer allowlist):** `_mint_flow_v01_retake3.py:106` allows `('claude', 'claudecode', 'gemini', 'grok', 'ben')` (omitting `'codex'`). Fail-closed; if failover assigns still creation to `gemini`/`claudecode`, still review must come from a non-same-family member of that allowlist (not `codex`).
- **O3 (Merge commit vs squash merge for `runner_pass()`):** `_mint_flow_v01_retake3.py:125` enforces `git merge-base --is-ancestor <commit> origin/main` plus byte equality of all 6 pinned files at `<commit>`. A standard merge commit preserves `90146c98df1f6161fc41f3813d18d3332eede839` as an ancestor of `origin/main`; a squash merge requires pinning the resulting merge/squash commit SHA (whose 6 files match `90146c98` byte-for-byte).
- **O4 (MiniWork disk space):** `/Volumes/MiniWork` had `32 MiB` free (100% capacity) during this review, causing `T4_LOCAL_CHROME=1` to hit `ENOSPC` when `TMPDIR` pointed to `/Volumes/MiniWork/scratch` (passed with `TMPDIR=/tmp`). Relevant to J4517 runtime stability on the Mini.
- **O5 (Fast-fail `ABANDONED` check & still tab reuse):** `run()` checks `ABANDONED` inside `create()` (`342`) rather than before CDP open (`498`), and `make_still` reuses an existing `/project/` tab (mitigated by `clear_prompt_attachments`, `exact_ref_count=True`, `replace_prompt=True`, `PROMPT_JS`, and pixel-verified `attached_identity()`). Neither weakens spend/submit safety.

---

## Sign-Off

- **Independent Code Review Verdict:** **PASS** on HOS PR #888 exact commit `90146c98df1f6161fc41f3813d18d3332eede839`.
- **Reviewer:** `gemini` (Gemini 4 Neon (High)).
- **Next Step:** Hand back to elected Chief (`codex`) in **J4516** to decide formal runner PASS and PR #888 merge. **J4517 remains locked until J4516 is approved and merged.**
