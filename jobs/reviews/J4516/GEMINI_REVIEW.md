# J4516 — Independent Code Review (Gemini)

- **Verdict:** **FIX** (NO production PASS; production remains locked)
- **Reviewer:** Gemini (independent non-maker code reviewer)
- **Author / Acting Chief:** Codex
- **PR / Commit Reviewed (pinned):** HOS PR #888, commit `81ea79845ff9b027f343b7d8aea0c8b779ddc22a`
- **Target Files Reviewed:**
  - `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_retake3.py`
  - `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake3.py`
- **Called Dependencies Inspected:**
  - `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py`
  - `04_Audio/tools/orbit_flow_veo_ui.py`
  - `04_Audio/tools/orbit_gemini_veo.py`
  - `02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py`
  - `02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/_mint_covers_live_v02_stills_cdp.py`
- **Scope / Board Pins Independently Verified:**
  - `RETAKE_BOARD_v03_row63.json` SHA-256: `aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7` (matches board, J4514, and `_mint_flow_v01_retake3.py:23`)
  - Still prompt SHA-256: `1ea5fa1d66710d6b8b40b2d7969a03b912d1f43f97ea532b50b961403255a700` (matches board, J4514, and `_mint_flow_v01_retake3.py:24`)
  - Video prompt SHA-256: `ebf263eb5fa952125dc196cfd22eec49e075abb4f65135f6e82b583ce8fc2a1e` (matches board, J4514, and `_mint_flow_v01_retake3.py:25`)
  - Offline checks run (`PYTHONDONTWRITEBYTECODE=1`, no browser, £0 / 0 credits): 13/13 unit tests in `test_mint_flow_v01_retake3.py` pass in 0.019 s; `dry-run` exits 0 with `create_clicks: 0`, `submissions: 0`, `spend_credits: 0`, `keep: false`, `generation_armed: false`.
  - Commit diff scope verified: PR #888 adds only `_mint_flow_v01_retake3.py`, `test_mint_flow_v01_retake3.py`, and 5 `jobs/reviews/J4515/*` files. No old boards, media, receipts, or plans were altered.

---

## Executive Summary

The runner's core safety intent is strong (hard row-63/take-4 board and prompt hash pinning, strict `< 2026-12-05T00:00:00Z` cutoff with no fallback, atomic `O_EXCL` local intent, canonical `SharedFlowAccounting` with floor 3,000, trusted CDP mouse click, and new `_t4` / `archive_v01_retake3` paths).

However, **commit `81ea79845ff9b027f343b7d8aea0c8b779ddc22a` must be marked FIX** due to **8 blocking defects** across real adapter call paths, live DOM sequencing, shared-ledger failure handling, non-maker identity enforcement, NAS directory setup, dependency pinning, recovery crash-safety, and severe mock-test blind spots. Several of these bugs will deterministically break the first live run or risk attaching a prior take's start still / leaking a global `PENDING` charge that freezes Flow across both channels.

---

## Blocking Findings (Must Fix Before Approval)

### B1. Live Settings / `FRAMES_JS` Ordering & Control Mismatch Guarantees Failure on Real Video Path
- **Evidence:**
  - `_mint_flow_v01_retake3.py:150` calls `frame_settings(page.evaluate(FRAMES_JS))` **before** `_mint_flow_v01_retake3.py:156` calls `p1.read_live_evidence(page, quality='Quality', balance=balance, open_overlay=True)`.
  - `04_Audio/tools/orbit_flow_veo_ui.py:1095` closes the settings popover (`page.keyboard.press("Escape")`) at the end of `configure_veo_settings`. When `create()` begins, the settings popover is closed, so `Frames` / resolution ARIA controls are hidden (`getBoundingClientRect().width === 0`), causing `FRAMES_JS` (`_mint_flow_v01_retake3.py:110-115`) to fail immediately at line 150.
  - `_mint_flow_v01_retake3.py:115,121` requires `resolution=['720p']` among `[aria-selected="true"],[aria-pressed="true"],[aria-checked="true"]`. Yet `04_Audio/tools/orbit_flow_veo_ui.py:1005-1034` only clicks a `720p` toggle when `is_omni_model(model)` is true (`Veo 3.1 - Quality` only has duration `8s`, aspect, `x1`, model, and `Frames`/`Ingredients`; `p1.CREATE_EVIDENCE_JS` at `_mint_flow_v01_pass1.py:2307-2316` likewise has no `resolution` field).
  - Additionally, `04_Audio/tools/orbit_flow_veo_ui.py:1063-1069` takes the `_lock_veo_in_agent_settings` fast path whenever `aspect == "16:9" and duration_s == 8 and not is_omni_model(model)` and returns early **without** opening the prompt-bar popover or selecting `Frames` mode (even though `RETAKE_BOARD_v03_row63.json:52` specifically warns: *"Panel left on Veo 3.1 - Quality, 9:16, x1; the Frames/Ingredients tab may have changed, so the mint job sets Frames itself"*).
- **Concrete Fix:**
  1. Ensure the settings popover is opened (`open_overlay=True` or explicit settings-popover open) **before** evaluating `FRAMES_JS` (or evaluate `FRAMES_JS` only after `read_live_evidence(..., open_overlay=True)` has opened the popover and before closing it).
  2. Before `generate_clip` / inside a dedicated setup helper (or via a verified read-only DOM probe of Flow's Veo 3.1 - Quality popover), explicitly configure the prompt-bar popover to `Video` -> `Frames` -> `16:9` -> `8s` -> `x1` -> `Veo 3.1 - Quality` instead of relying on `_lock_veo_in_agent_settings` skipping `Frames`.
  3. Reconcile `FRAMES_JS`'s `resolution=['720p']` check against the actual Veo 3.1 - Quality Flow DOM (if Flow exposes no `720p` toggle on Veo 3.1 - Quality, check only the real selected controls plus closed-pill/technical 1280x720 post-check, or pin the verified selector from a read-only probe).

### B2. Start-Frame & Style-Ref Identity Not Verified Across Adapter Upload (`stem[:24]` Collides With `_t1`/`_t2`/`_t3`)
- **Evidence:**
  - `04_Audio/tools/orbit_flow_veo_ui.py:1550` computes `stem = ref.stem.lower()[:24]` inside `attach_image_to_prompt`. For `P06_06a_origin_fifth_edition_t4.png`, `ref.stem` is 31 characters, so `ref.stem.lower()[:24]` is `"p06_06a_origin_fifth_edi"` — **completely stripping `_t4`** and matching any prior take (`_t1`, `_t2`, `_t3`) in Flow's asset picker (`orbit_flow_veo_ui.py:1560, 1615`).
  - Worse, `04_Audio/tools/orbit_flow_veo_ui.py:1619-1621` falls back to blindly clicking `opts[0]` (whatever asset is first in the picker) if no option matches `stem`.
  - `_mint_flow_v01_retake3.py:116` (`FRAMES_JS`) only checks `start[0].querySelectorAll('img').length === 1` — it does **not** verify that the image wired into the `Start` slot is actually the approved `_t4.png` (as opposed to `_t3.png` or another library tile).
  - On the still path, `_mint_flow_v01_retake3.py:251-254` checks only `ref.is_file()` (no SHA-256 or image validity probe via `_probe_image_16x9_or_valid`), `_flow_still_v01.py:363` checks `chips < len(refs)` (allowing leftover chips such as `04_sunny_window_v01.jpg` if `clear_prompt_attachments` missed one), and `create()` never checks in the live DOM that exactly 1 style-ref chip (`10_mint_jar_v01.jpg`, never `04_sunny_window_v01.jpg`) is attached before Create.
- **Concrete Fix:**
  1. Pin `10_mint_jar_v01.jpg`'s SHA-256 (and validate with `p1._probe_image_16x9_or_valid`) before `make_still`, and verify in `create()` for `mode == 'still'` that the live prompt composer has **exactly 1** attached ingredient chip (refusing `!= 1` or any sunny-window ref).
  2. For `mode == 'video'`, ensure the start-frame upload/selection matches the **full** unique filename stem (`P06_06a_origin_fifth_edition_t4`, never truncated to 24 chars and never falling back to `opts[0]`), and in `create()` verify the `Start` slot image identity (e.g., via fresh project + matching uploaded asset / fetching the `Start` slot `img.currentSrc` and verifying non-prior-take identity or perceptual/pixel match to the approved `_t4.png` before Create).

### B3. Hardcoded `MAKER = 'codex'` Breaks Failover Worker Chains & Non-Maker Still-Review Enforcement
- **Evidence:**
  - `_mint_flow_v01_retake3.py:30` hardcodes `MAKER = 'codex'`, used in `still_pass()` (`line 78`: `data.get('maker') == MAKER`), `record` (`line 174`), `accounting.export_ai_spend(..., by=MAKER)` (`line 266`), and `receipt` (`line 282`).
  - `jobs/reviews/J4514/REVIEW.md:32` assigns J4517 to the *video worker chain* (`codex -> gemini -> claudecode -> cursor` per `AGENTS.md`).
  - If failover routes J4517 to `gemini` or `claudecode`:
    1. Still/video receipts and `ai_spend/ledger.jsonl` falsely record `maker='codex'` / `by='codex'`, violating `AGENTS.md`'s rule to use one's own agent id.
    2. At video stage, `still_pass()` line 78 rejects an honest approval JSON (`{"maker": "gemini", "reviewer": "claude"}`) because `maker != 'codex'`, yet would **accept** a self-approved still (`{"maker": "codex", "reviewer": "gemini"}`) if Gemini actually ran the still command!
    3. `still_pass()` also does not prevent same-family self-review (`claude` vs `claudecode`) and does not cross-check `still_t4.receipt.json` (which records the actual still maker and minted SHA-256).
- **Concrete Fix:**
  1. Require an explicit `--maker <agent-id>` CLI argument (validated against allowed worker ids) rather than hardcoding `MAKER = 'codex'`. Record that maker in `still_t4.receipt.json`, `video_t4.receipt.json`, and `export_ai_spend(..., by=maker)`.
  2. In `still_pass()`, load and cross-check `STATE / 'still_t4.receipt.json'` (verifying `receipt['sha256'] == digest` and `data['maker'] == receipt['maker']`), require `data['reviewer']` to be a different agent (and different family: treat `{'claude', 'claudecode'}` as one family), and verify `frame.resolve() == Path(board['row']['still']['file']).resolve()`.

### B4. Pre-Click Refusals After `accounting.intent` Freeze the Studio's Global Shared Flow Ledger; `reserve()` Leaks on Pre-Check Refusal / Still Failure
- **Evidence:**
  - `_mint_flow_v01_retake3.py:176-189`: `intent_once()` (line 176) and `accounting.intent(RESERVATION + '_VIDEO', RESERVATION, 100, ...)` (line 178) execute **before** five pre-click checks at lines 180–188 (`cutoff()`, `exact_prompt()`, `final = page.evaluate(script, raw)`, `frame_settings()`, `final_coords`).
  - If any of lines 180–188 deterministically refuses **before** `page.mouse.click` (line 189) is ever invoked, `HOS013_ROW63_T4_VIDEO` remains `PENDING` in `~/_desk/state/flow/shared/account.jsonl` because `accounting.resolve(..., submitted=False, ...)` is never called (contrast with `p1.guarded_create` at `_mint_flow_v01_pass1.py:2460-2475`).
  - In `SharedFlowAccounting` (`_mint_flow_v01_pass1.py:1102, 1105, 1115`), **any** `PENDING` charge blocks every `reserve()` and `intent()` across **all films on both HOS and OWB**.
  - Separately, `_mint_flow_v01_retake3.py:163` calls `accounting.reserve(RESERVATION, 'HOS:013', 100, ...)` **before** pre-click checks at lines 165–173 and during 0-credit `mode == 'still'`, with no `release()` call anywhere in the runner. If a pre-check refuses at lines 166–173 or if the still fails visual review, a 100-credit active reservation remains leaked in shared liability until manual ledger intervention.
- **Concrete Fix:**
  1. Perform all pre-intent checks (`cutoff`, `exact_prompt`, `still_pass`, `frame_settings`, live UI/target check) **before** calling `accounting.reserve()` / `accounting.intent()`, and in `mode == 'still'` check headroom (`live - state['liability'] >= 3000` and `not state['pending']`) without locking a 100-credit paid reservation prematurely (or explicitly reserve only on `mode == 'video'`).
  2. For deterministic pre-click refusals *after* `accounting.intent()` and *before* `page.mouse.click(*final_coords)`, call `accounting.resolve(RESERVATION + '_VIDEO', submitted=False, evidence=...)` just as `p1.guarded_create` does. Reserve leaving `PENDING` strictly for uncertain outcomes (when `page.mouse.click` itself is entered or raises).

### B5. `verify_nas_archive_mounted(archive)` Fails Before `archive.mkdir(...)` Can Create `archive_v01_retake3/`
- **Evidence:**
  - `_mint_flow_v01_retake3.py:198` sets `archive = Path(board['row']['video']['archive'])` (`.../04_Generated-Clips/archive_v01_retake3/`).
  - `_mint_flow_v01_retake3.py:219` immediately calls `p1.verify_nas_archive_mounted(archive)`.
  - `_mint_flow_v01_pass1.py:1824-1827` raises `GuardError(f"archive directory must already exist: {archive}")` if `archive.is_dir()` is false.
  - `_mint_flow_v01_retake3.py:256` (`archive.mkdir(parents=True, exist_ok=True)`) is unreachable in `video` mode and absent in `still` mode. On a clean NAS where `archive_v01_retake3/` does not yet exist, both `still` and `video` modes immediately abort at line 219.
- **Concrete Fix:**
  1. First verify `archive.parent` is mounted on `/Volumes/...` via `p1.verify_nas_archive_mounted(archive.parent)` (never calling `mkdir` before verifying the NAS mount, so an unmounted `/Volumes/data` can never create a local stub folder), then `archive.mkdir(exist_ok=True)`, then `p1.verify_nas_archive_mounted(archive)` (and consider a writable check like `p1.require_archive`).

### B6. Unpinned In-Repo Transitive Dependencies in `runner_pass()` & Unpinned `ORBIT_FLOW_VEO_MODEL` Env Var
- **Evidence:**
  - `_mint_flow_v01_retake3.py:95-101` claims to pin all runner dependencies against the reviewed commit, but pins only 4 files (`_mint_flow_v01_retake3.py`, `_mint_flow_v01_pass1.py`, `orbit_flow_veo_ui.py`, `_flow_still_v01.py`).
  - It omits two directly executed in-repo transitive dependencies on the Create/download path:
    - `02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/_mint_covers_live_v02_stills_cdp.py` (imported by `_flow_still_v01.py:27`; executes `v02.submit_create`, `v02.clear_prompt_attachments`, `v02.attach_style_ref_image_mode`, `v02.click_add_to_prompt`).
    - `04_Audio/tools/orbit_gemini_veo.py` (imported by `orbit_flow_veo_ui.py:37`; executes `veo.already_done`, `veo.strip_audio`).
  - Also, unlike `_mint_flow_v01_pass1.py:2799`, `_mint_flow_v01_retake3.py` never sets `os.environ['ORBIT_FLOW_VEO_MODEL'] = 'Veo 3.1 - Quality'`. Inside `04_Audio/tools/orbit_flow_veo_ui.py:1591`, `attach_image_to_prompt` calls `configure_veo_settings(page, model=os.environ.get("ORBIT_FLOW_VEO_MODEL", DEFAULT_MODEL), ...)`, so an ambient `ORBIT_FLOW_VEO_MODEL` env var (e.g. `Veo 3.1 - Lite` or `Fast`) can silently switch the Flow model dropdown during attachment (causing refusal later at `CREATE_EVIDENCE_JS`).
- **Concrete Fix:**
  1. Add both `_mint_covers_live_v02_stills_cdp.py` and `orbit_gemini_veo.py` to the pinned file list in `runner_pass()`. Convert `subprocess.CalledProcessError` from `git merge-base`/`git show` into `GuardError` with a clear message.
  2. Explicitly set `os.environ['ORBIT_FLOW_VEO_MODEL'] = 'Veo 3.1 - Quality'` (and restore in `finally`) before calling `flow.generate_clip`.

### B7. `recover` Crashes on Torn Intent Files & Omits Raw Download / Armed Screenshot / Archive Receipts
- **Evidence:**
  - `_mint_flow_v01_retake3.py:305` runs `json.loads(p.read_text())` on every `STATE.glob('*_t4.*.json')`.
  - If a crash leaves a partial/torn `*_t4.intent.json` (e.g. `b'{'`, explicitly modeled in `test_mint_flow_v01_retake3.py:69` and documented in `jobs/reviews/J4515/README.md:40`), `recover` crashes with `JSONDecodeError` (`STOP ...` exit 2) instead of producing the read-only inventory.
  - `_mint_flow_v01_retake3.py:306` inspects only `(still, video)` and omits `raw_video` (`archive / 'P06_06a_origin_fifth_edition_t4_download.mp4'`), `still.with_suffix('.armed.png')`, and `archive / f'{mode}_t4.receipt.json'`.
- **Concrete Fix:**
  1. Wrap `json.loads` in `recover` so unreadable/torn JSON files are reported cleanly as `{"corrupt_or_torn": True, "bytes": len(raw), "sha256": p1.sha256_bytes(raw), "error": str(exc)}` instead of crashing.
  2. Include `raw_video`, `still.with_suffix('.armed.png')`, `video.with_suffix('.armed.png')`, and archive receipts in `recover`'s read-only inventory.

### B8. Mock Tests Do Not Cover Real Adapter Call Paths (Zero Coverage of `run()`, `create(..., 'video')`, or Adapter Integration)
- **Evidence (`test_mint_flow_v01_retake3.py:1-153`):**
  - `run()` is **never** exercised past line 214 (`HOS013_ROW63_T4_SUBMIT` unset in `test_no_arm_without_independent_runner_review:150-151`).
  - `create()` in `mode='video'` is **never** exercised past line 149 (`test_video_guard_cannot_click_without_still_pass:130-136` fails immediately at `still_pass(approval=None)`), leaving lines 150, 155–158, 168–170, 177–178, 184–185, and 190–191 at **0% test coverage**.
  - `test_create_timeout_durable_and_no_retry:112-128` mocks out `cutoff`, `read_live_balance`, `read_live_still_evidence`, and `_read_and_validate_live_still_evidence`, and tests only `mode='still'` (never `mode='video'` timeout with `SharedFlowAccounting.intent` staying `PENDING`).
  - `test_frames_settings:59-63` passes a synthetic Python dict directly to `frame_settings()` and never tests `FRAMES_JS` or its call order relative to `open_overlay=True`.
  - `runner_pass()` is only tested with `runner_pass(None)` (`line 149`); none of commit validation, `origin/main` ancestry, dependency drift detection, or self-approval rejection are tested.
  - Because no test exercises `run('still', ...)` through `_flow_still_v01.make_still -> v02.submit_create` or `run('video', ...)` through `orbit_flow_veo_ui.generate_clip -> _generate_clip_once -> configure_veo_settings -> attach_image_to_prompt -> set_prompt(flow_prompt(...)) -> submit_create -> wait_and_download_passive`, the test suite missed **every single integration defect B1–B7 above**.
- **Concrete Fix:**
  Add offline integration tests (with fake/stubbed Playwright `page` + `browser` objects and temporary git/NAS fixtures, zero browser/network/spend) that actually execute:
  1. `run('still', ...)` end-to-end through `_flow_still_v01.make_still` and `v02.submit_create`, asserting exact prompt bytes sent to `insert_text`, `create_guard` invoked once, style-ref chip check, and refusal on second submit.
  2. `run('video', ...)` end-to-end through `orbit_flow_veo_ui.generate_clip` -> `_generate_clip_once` -> `flow.flow_prompt` patch -> `submit_create(create_guard=guard)` -> `wait_and_download_passive`, asserting exact video prompt bytes (no `IMAGE-TO-VIDEO` wrapper), `flow.flow_prompt` restored in `finally`, `ORBIT_FLOW_VEO_MODEL` locked, `open_overlay=True` before `FRAMES_JS`, `SharedFlowAccounting` reserve -> intent -> charged -> posted -> `export_ai_spend`, and refusal on `create()` timeout leaving `PENDING` + `video_t4.intent.json` vs deterministic pre-click refusal resolving `submitted=False`.
  3. `runner_pass()` positive and negative cases (valid commit in `origin/main`, non-ancestor commit, mutated runner or transitive dependency byte, invalid reviewer).
  4. `recover` on torn `*_t4.intent.json` and partial `raw_video` / `.armed.png` states.
  5. `verify_nas_archive_mounted` when `archive_v01_retake3/` does not yet exist on a mounted parent.

---

## Non-Blocking / Operational Findings (Fix in Same PR)

- **N1. `.armed.png` Left on Disk on Pre-Create Refusal & Uncleaned Still Tab (`_flow_still_v01.py:349, 369-378`; `_mint_flow_v01_retake3.py:224`):**
  `_flow_still_v01.make_still` reuses any open `/project/` tab, appends prompt text without clearing the editor (relying on `PROMPT_JS` to catch leftovers), and writes `dest.with_suffix(".armed.png")` *before* calling `v02.submit_create(page, create_guard=guard)`. If `create_guard` refuses before Create (e.g. wrong price, wrong prompt, UI drift), `.armed.png` remains on disk and blocks any subsequent `still` run at `_mint_flow_v01_retake3.py:224` even though Create was never clicked. Navigate to a fresh project or clean editor before `make_still`, and do not treat a pre-Create `.armed.png` identically to an occupied `still_t4.intent.json` (or write `.armed.png` under a unique non-blocking diagnostic path).
- **N2. `raw_video` Mutated In Place by `veo.strip_audio` & Post-Create Abort Skips `export_ai_spend`/Receipt (`orbit_flow_veo_ui.py:3496`; `orbit_gemini_veo.py:145-158`; `_mint_flow_v01_retake3.py:261-288`):**
  `orbit_flow_veo_ui._generate_clip_once` calls `veo.strip_audio(dest)` which overwrites `raw_video` (`_t4_download.mp4`) in place via `ffmpeg -y ... tmp.replace(dest)`, contradicting `jobs/reviews/J4515/README.md:36` (which says `_t4_download.mp4` is kept distinct before `_mint_flow_v01_retake3.py:270` strips audio into `_t4.mp4`). Additionally, if the post-Create balance check (`line 263`) or technical check (`line 276`, whose `< 0.05` s duration tolerance is tighter than `pass1.py:1781`'s `0.09` s) raises after Create has already succeeded, `export_ai_spend()` and receipt writing are skipped even though the charge is already `CHARGED` in `account.jsonl`. Always export confirmed `CHARGED` spend and preserve an audit receipt before raising on post-Create anomalies (only gating `reconcile_posted` on `after == before - 100`).
- **N3. Redundant Double Live-Evidence Evaluation (`_mint_flow_v01_retake3.py:156-157, 160-161`):**
  Calling `read_live_evidence(..., open_overlay=True)` (discarding its result) followed immediately by `_read_and_validate_live_evidence(..., open_overlay=False)` duplicates the DOM evaluation; one call to `_read_and_validate_live_evidence(..., open_overlay=True)` suffices.
- **N4. Naive Datetime Handling in `cutoff(now)` (`_mint_flow_v01_retake3.py:39-40, 315`):**
  Passing a naive `datetime` raises `TypeError` (not `GuardError`, uncaught by `main()`). Explicitly require `now.tzinfo is not None` via `require(...)`.

---

## Requirement-by-Requirement Assessment

| Requirement | Status | Summary |
|---|---|---|
| Exact prompt transport | **PARTIAL / FIX** | No warm-light/subject-motion wrapper is called and `flow.flow_prompt` is monkey-patched; however the real adapter path (`make_still` + `generate_clip` + `set_prompt`) is untested (B8), `make_still` can append onto dirty editor text and leave `.armed.png` (N1), and untrimmed Slate `PROMPT_JS` has no live DOM verification. |
| Still-review identity / hash prerequisite | **FAIL / FIX** | Hash/acceptance schema checks are good, but hardcoded `MAKER = 'codex'` breaks failover non-maker enforcement (B3), `still_pass()` doesn't cross-check `still_t4.receipt.json` or canonical path, and `attach_image_to_prompt`'s `stem[:24]` truncation + `opts[0]` fallback breaks start-frame identity without a live `Start`-slot identity check (B2). |
| Single-submit / recovery | **FAIL / FIX** | `O_EXCL` + `fsync` local intent and `attempts=1` are good, but deterministic pre-click refusals after `accounting.intent` leak global `PENDING` in `SharedFlowAccounting` (B4), and `recover` crashes on torn JSON and misses `raw_video`/`.armed.png`/archive receipts (B7). |
| Shared ledger / reservation / floor 3000 | **FAIL / FIX** | Canonical `SharedFlowAccounting` and `floor=3000` are wired, but `reserve()` runs before pre-click checks and during 0-credit `still` mode with no `release` path (B4), pre-click refusals leak `PENDING` (B4), `by=MAKER` is hardcoded (B3), and post-Create balance mismatch skips `export_ai_spend` (N2). |
| Strict UTC cutoff `2026-12-05T00:00:00Z` | **PASS (minor)** | Strict `< 2026-12-05T00:00:00Z` checked in `run()` and 4x in `create()` with no fallback to Omni/Lite. Minor: reject naive datetimes with `GuardError` (N4) and pin `ORBIT_FLOW_VEO_MODEL` (B6). |
| Fresh account / price / settings before Create | **FAIL / FIX** | Account/price/host/ULTRA checks inherited from `pass1.py` are solid, but `FRAMES_JS` runs before `open_overlay=True` (B1), demands a `720p` ARIA toggle absent on Veo 3.1 - Quality (B1), `configure_veo_settings` skips `Frames` via Agent settings (B1), and style-ref chip count/identity is unverified before still Create (B2). |
| Immutable old files | **PARTIAL / FIX** | New `_t4` / `archive_v01_retake3` paths never overwrite `_t1`–`_t3` or prior archives/boards/plans. However `verify_nas_archive_mounted(archive)` fails before `archive.mkdir` can create `archive_v01_retake3/` (B5), `veo.strip_audio` mutates `_t4_download.mp4` in place (N2), and transitive dependencies are unpinned in `runner_pass()` (B6). |
| Mock tests cover real adapter call paths | **FAIL / FIX** | 0% coverage of `run()`, `create(..., 'video')` past line 149, `make_still`, `generate_clip`, `flow.flow_prompt` patch, `runner_pass()` git checks, and `recover` (B8). |

---

## Sign-off

- **Decision:** **FIX** on commit `81ea79845ff9b027f343b7d8aea0c8b779ddc22a`.
- **Production Status:** **NO production PASS.** Do not arm `HOS013_ROW63_T4_SUBMIT=1`, do not generate still or video, do not merge PR #888 until B1–B8 (and N1–N4) are fixed, re-tested against real adapter call paths, and independently re-reviewed at the new commit SHA.
