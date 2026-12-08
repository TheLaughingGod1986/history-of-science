# J5135 — Independent Chief Re-Review of HOS PR #962 (`J5133`)

- **Verdict:** **FIX** (do not merge HOS PR #962 yet; no `RUNNER_PASS.json` issued; `J5133` reopened for one final surgical fix; `J4517` stays blocked).
- **Reviewer:** `gemini` (elected acting Chief, non-producer; `claude` down until `2026-12-08T07:50:00Z`, `codex` down/usage limit, `chief` Grok Bot down; PR #962 `J5133` and `J4806` final fixes authored by `claudecode`).
- **Date:** 2026-12-08 UTC
- **Reviewed PR / commit:** HOS PR #962 (`claudecode/j5133-row63-option-b1`, head `071f192005a93873c269131b5f63691314ef9329`, base `d694432a5fc4ff75fcd1623a5d53cc300b9f4b48`, same-repo owner-authored, CI green).
- **Spend / side effects:** £0, 0 Flow credits, 0 Create clicks, 0 generation, no media KEEP and no film-stage PASS granted.

---

## 1. J5134 Blocking Defects — All 3 Verified Fixed (PASS)

1. **Defect 1 (two-step Account-then-Settings-only video entitlement) — PASS:**
   - `video_evidence(page, balance=balance, open_overlay=True)` runs `p1._read_still_entitlement(page)` (Account-only read -> close -> `backdrops == 0`), opens Settings only, enforces `_overlay_state == {'backdrops': 0, 'settings': 1}`, accepts `ultra: false` in the Settings-only snapshot while requiring `entitlement['ultra'] is True`, matching `account_sha256`, monotonic age `<= 30 s`, matching balance, `Omni 1.2 Flash`, `720p`, `8s`, `x1`, `16:9`, `Generating will use 24 credits`, and `create_count == 1`. Legacy `open_overlay=False` still requires `ultra=True`.
   - Verified on live Flow CDP 9222 (read-only, zero Create, `Omni 1.2 Flash` + `Frames`): Account-only read returns `ultra: true`, 1 account, 1 balance; Settings-only read returns `overlay: {'backdrops': 0, 'settings': 1}`, `SETTINGS_JS` matches `video_settings()` exactly (`['720p', 'crop_16_9 16:9', 'crop_free Frames', 'videocam Video', 'x1']`, `['Omni 1.2 Flash']`, `['8s']`, `['720p']`), `VIDEO_EVIDENCE_JS` returns `Omni 1.2 Flash`, `x1`, `16:9`, `8s`, `720p`, `Generating will use 24 credits`, `ultra: false`. Also live-verified `still_ready()`'s simultaneous Account + Settings read (`Nano Banana 2.1`, `x1`, `High`, `16:9`, `unknown_controls: []`, `Generating will use 0 credits`, `ultra: true`).
2. **Defect 2 (`exact_adapter_scope` attach-time `Frames` bridge) — PASS:**
   - Inside `exact_adapter_scope(..., mode='video')`, only the exact `attach_image_to_prompt` call shape (`model == 'Omni 1.2 Flash'` and `'allow_omni' not in kw`) is bridged to `allow_omni=True`; explicit `allow_omni=False` and wrong models still refuse, and direct `configure_exact_video(...)` calls still require `allow_omni=True`.
   - `test_real_adapter_attach_reconfigures_without_frames_warning` passes with zero `frames settings warn`.
3. **Defect 3 (visibility/display + enabled checks in `OMNI_LENGTH_JS`, `SETTINGS_JS`, `VIDEO_EVIDENCE_JS`) — PASS:**
   - Verified in code and in real Node.js JS tests (`test_settings_probe_rejects_disabled_and_hidden_controls_in_real_javascript`, `test_video_evidence_probe_drops_disabled_checked_controls`).

---

## 2. Pinned Dependencies & Local Tests (at `071f1920`)

- All 5 other `runner_pass()` dependencies are byte-identical to `J5134` (`jobs/reviews/J5134/REVIEW.md`):
  - `04_Audio/tools/orbit_flow_veo_ui.py`: `6fa13f2701e3506988ab86cdec04a6368b6b4208b8cf5e5c17b7f9dece2e6037` — PASS
  - `04_Audio/tools/orbit_gemini_veo.py`: `9b98af63f26462810353f00b9d7a4c845518ca12fc1c4d23a1b872401f13f7f8` — PASS
  - `02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/_mint_covers_live_v02_stills_cdp.py`: `e53edf717a19e281d4b7cb4338fb9744d8fdc450b93c7bb1b9af21119600fea2` — PASS
  - `02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py`: `84a6e1610062f4f14961929de15ae72e255a5b6cc6f6c0062ce6cdd8711727e4` — PASS
  - `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py`: `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec` — PASS
  - `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_retake3.py`: `c1a364730af4eb3c164b4521ec1f72caa806e8db31f59af0b66a16b5bf24dba2` — **FIX** (1 live-proven blocking defect below)
- Local test runs in detached worktree at `071f1920`:
  - `test_mint_flow_v01_retake3.py`: 64 passed, 1 skipped (opt-in offline Chrome).
  - `tests/test_flow_still_controls.py` + `tests/test_flow_guard_boundary.py` + `tests/test_j4682_flow_compatibility.py`: 69 passed, 2 skipped (real ledger snapshot opt-in).
  - `_mint_flow_v01_retake3.py dry-run`: exited 0, `create_clicks: 0`, `spend_credits: 0`, exact board/prompt/style pins intact.

---

## 3. Single Remaining Blocking Defect (Live-Proven on CDP 9222)

### Blocking Defect — `FRAMES_JS` and `ATTACHED_JS('video')` require `aria-label="Start"` / `aria-label="End"`, but live Flow's `Start` and `End` frame-slot buttons have `aria-label: null`
- **Where:** `_mint_flow_v01_retake3.py:172-180` (`FRAMES_JS`) and `184-199` (`ATTACHED_JS`).
- **Live Proof (CDP 9222, read-only, zero Create, 8 Dec 2026, `Omni 1.2 Flash` + `Frames`):**
  1. Live Flow renders the empty `Start` and `End` frame-slot buttons as:
     - `<button type="button" class="empty-chip"> Start </button>` (`aria-label: null`, `innerText: "Start"`, `imgs: 0`)
     - `<button type="button" class="empty-chip"> End </button>` (`aria-label: null`, `innerText: "End"`, `imgs: 0`)
     (Consistent with `J5133`'s own `MINI_FRAMES_PROBE.json:128-131`, where the `aria-label` query returned only `["Swap first and last frames", "Start generation"]` and missed `Start` and `End` completely.)
  2. Evaluating `FRAMES_JS` on live Flow with `Omni 1.2 Flash` + `Frames` returned:
     `{"frames": true, "resolution": ["720p"], "start": false, "end_empty": false}`.
  3. Because the `End` slot is **always empty** in our start-frame-only take, `slot('End')` in `FRAMES_JS` matches `0` elements on live Flow, guaranteeing `end_empty: false` and a guaranteed `GuardError("unknown/mismatched Frames, one start image, empty End or 720p settings")` at `create()` line 525 on every live video run.
  4. `ATTACHED_JS('video')` (line 190) likewise checks only `(e.getAttribute('aria-label')||'').trim()==='Start'`, which fails whenever the live `Start` button uses `innerText` `"Start"` rather than `aria-label="Start"`.
  5. Additionally, `FRAMES_JS` currently checks only `r.width > 0` (missing `r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'`), does not filter disabled controls on `selected` or `slot`, and does not exclude gallery/dialog/overlay elements (`gone(e)`) from `slot(name)` (same `gone(e)` + `getComputedStyle` visibility gap in `ATTACHED_JS` `video` branch).
- **Required fix:**
  1. In `FRAMES_JS` and `ATTACHED_JS`:
     - Enforce full visibility (`r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none'`), enabled (`!e.disabled && e.getAttribute('aria-disabled') !== 'true'`), and composer-only scope (exclude `flow-image-tile,flow-tile-container,flow-grid-tile-container,.cdk-overlay-pane,[role="dialog"]` via `gone(e)`).
     - Match `Start` / `End` frame-slot buttons by exact accessible label: `((e.getAttribute('aria-label') || e.innerText || '').trim().replace(/\s+/g, ' ')) === name` (preserving exact uniqueness `length === 1` and rejecting any duplicate/ambiguous match or overlay/gallery impostor). Note: if a live filled `Start` slot replaces its text with an image-only button without `aria-label="Start"`, fail-closed refusal at `create()` before any reserve/click remains intact (`J4518/FINAL.md:21`).
  2. Re-run the zero-Create live CDP 9222 probe with `Omni 1.2 Flash` + `Frames` selected and record `FRAMES_JS` returning `{"frames": true, "resolution": ["720p"], "start": false, "end_empty": true}` (proving live `End` slot detection passes cleanly), then restore prior tab state with `backdrops: 0, settings: 0` and 0 Create clicks.
  3. Add real Node.js JS regression tests for `FRAMES_JS` and `ATTACHED_JS` covering:
     - Live Flow's `<button type="button" class="empty-chip"> End </button>` (no `aria-label`) + `<button>Start<img ...></button>` (both with and without `aria-label`),
     - Refusal when `End` has an `<img>` or is missing/duplicated,
     - Refusal of disabled `crop_free Frames` radio, CSS-hidden `Start`/`End` impostors, and gallery/dialog/overlay `Start`/`End` buttons.
  4. Minor cleanup while editing `_mint_flow_v01_retake3.py`: remove the duplicate `import time` (lines 22 and 26).

---

## 4. Queue & Hold State

- **HOS PR #962:** Not merged (remains open for `J5133`'s fix commit).
- **`RUNNER_PASS.json`:** Not issued.
- **`J5133`:** Reopened for this single blocking defect (`FRAMES_JS` / `ATTACHED_JS` live `Start`/`End` slot mismatch).
- **Follow-up Chief re-review:** Queued `--after J5133` (`kind=chief`, non-producer) to re-review, merge PR #962, pin fresh `RUNNER_PASS.json` on HOS `origin/main`, and update/reopen `J4517`.
- **`J4517`:** Remains blocked until PR #962 merges and a fresh `RUNNER_PASS.json` passes against HOS `origin/main`. Unrelated holds (`row 49`/`J4513`, `J3178`, `J3760`, `J3756`, `J2529`, `J4861`) untouched.
