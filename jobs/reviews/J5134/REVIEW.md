# J5134 — Independent Chief Runner Review of HOS PR #962 (`J5133`) + `J4806` Pass-1 Change

- **Verdict:** **FIX** (do not merge HOS PR #962; no `RUNNER_PASS.json` issued; `J5133` reopened; `J4517` stays blocked).
- **Reviewer:** `gemini` (elected acting Chief, non-producer; `claude` down until `2026-12-08T07:50:00Z`, `codex` down/usage limit, `chief` Grok Bot down; `J5133` and `J4806` final fixes authored by `claudecode`).
- **Date:** 2026-12-08 UTC
- **Reviewed PR / commit:** HOS PR #962 (`claudecode/j5133-row63-option-b1`, head `6a67fad654cb9495f2328b7552d7bd338f4e80a4`, base `d694432a5fc4ff75fcd1623a5d53cc300b9f4b48`, same-repo owner-authored, CI green).
- **Spend / side effects:** £0, 0 Flow credits, 0 Create clicks, 0 generation, no media KEEP and no film-stage PASS granted.

---

## 1. Pinned Dependencies Review (since `J4546` commit `24efd2c0`)

| Dependency | SHA-256 (at PR #962 HEAD) | Commits since `24efd2c0` | Verdict |
|---|---|---|---|
| `04_Audio/tools/orbit_flow_veo_ui.py` | `6fa13f2701e3506988ab86cdec04a6368b6b4208b8cf5e5c17b7f9dece2e6037` | None | PASS |
| `04_Audio/tools/orbit_gemini_veo.py` | `9b98af63f26462810353f00b9d7a4c845518ca12fc1c4d23a1b872401f13f7f8` | None | PASS |
| `02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/_mint_covers_live_v02_stills_cdp.py` | `e53edf717a19e281d4b7cb4338fb9744d8fdc450b93c7bb1b9af21119600fea2` | None | PASS |
| `02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py` | `84a6e1610062f4f14961929de15ae72e255a5b6cc6f6c0062ce6cdd8711727e4` | `J4806` (`17b277af`..`b8020d37`, PR #928 merge `34f1b62f`) | PASS |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` | `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec` | `79c64a56` (`J4656` strictly-scoped J2241 reversal) + `J4806` (PR #928 merge `34f1b62f`) | PASS |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_retake3.py` | `4c1b48a9715a1dd0154f44d81313948486ff335be2aaaea75db2e32ff67f9a2f` | `J5133` (`ee6f1730`, PR #962) | **FIX** |

**`J4806` (`_mint_flow_v01_pass1.py` + `_flow_still_v01.py`) verification:**
- Verified full diff from `24efd2c0` to `HEAD`: `79c64a56` pins exact literal JSON proof for `HOS:008:P05:13_rods_spread:J2241:t1` only (cannot reverse any other charge); `J4806` hardens free-still selection (explicit `image Image` / `Image`, `16:9 Widescreen`, `x1`, `High`, exact readback), rejects disabled/duplicate/unknown still controls, adds two-step Account-only -> close (`backdrops == 0`) -> Settings-only entitlement validation with 30 s monotonic freshness (`_read_still_entitlement` + `_validate_still_raw`), and preserves `PRICE_BY_QUALITY = {'Quality': 100}` and shared accounting untouched.
- Local test run in detached worktree at `6a67fad6`:
  - `test_mint_flow_v01_retake3.py`: 54 passed, 1 skipped (opt-in offline Chrome).
  - `tests/test_flow_still_controls.py` + `tests/test_flow_guard_boundary.py` + `tests/test_j4682_flow_compatibility.py`: 69 passed, 2 skipped (real ledger snapshot opt-in).
  - `_mint_flow_v01_retake3.py dry-run`: exited 0, `create_clicks: 0`, `spend_credits: 0`, exact board/prompt/style pins preserved.

---

## 2. Blocking Defects on HOS PR #962 (`_mint_flow_v01_retake3.py`)

### Defect 1 (Blocking) — Live Flow deadlock in `video_evidence()` / `create(mode='video')` (`ultra=True` in Settings-only read)
- **Where:** `_mint_flow_v01_retake3.py:261-278` (`video_evidence`) and `483-526` (`create`, `mode == 'video'`).
- **Proof:**
  1. `create()` calls `balance = p1.read_live_balance(page)` (line 483). `p1.read_live_balance()` (`_mint_flow_v01_pass1.py:2254-2294`) opens Account details, reads `ULTRA` + balance, and closes Account details in `finally: _close_flow_overlays(page)`.
  2. Line 485 then calls `video_evidence(page, balance=balance, open_overlay=True)`, which calls `p1._open_settings_trigger_if_needed(page)` — opening **Settings only** while Account details remains closed.
  3. On live Flow, `ULTRA` does **not** render in `document.body.innerText` when Account details is closed — directly proven by `J5133`'s own live probe `jobs/reviews/J5133/MINI_PROBE_LIVE.json:44` (`"ultra": false`) and `J4806` `jobs/reviews/J4806/REPAIR.md:61` (`"ultra reads false in this Settings-only read, which is expected: Ultra comes from the separate Account step"`).
  4. Line 272 requires `ultra=True` inside that Settings-only snapshot, guaranteeing a live `GuardError("live Flow controls/entitlement/price do not match Omni 1.2 Flash 720p (24 credits)")` on every video run.
  5. Conversely, opening Account details alongside Settings cannot be passed directly to `VIDEO_EVIDENCE_JS(raw)` at lines 496/520 because Account details mounts a full-viewport `.cdk-overlay-backdrop` that fails `document.elementFromPoint(cx, cy)` (`Create obstructed`, `J4815` Defect 1).
- **Required fix:**
  - Replace the single-snapshot `ultra=True` check in `video_evidence()` with a fresh **two-step Account-then-Settings-only** protocol matching `J4806` (`p1._read_still_entitlement` -> close Account & verify `backdrops == 0` -> open Settings-only -> verify `backdrops == 0`, `settings == 1`, same `account_sha256`, monotonic entitlement age <= 30 s, `Omni 1.2 Flash`, `720p`, `8s`, `x1`, `16:9`, `Generating will use 24 credits`, `create_count == 1`, unobstructed `elementFromPoint` Create target — OR if the live Omni Settings popover itself obstructs Create, follow `still_ready`'s pattern of validating the open Settings popover, closing overlays, and synchronously verifying the closed composer pill + `0` backdrops + unobstructed Create target before `mouse.click`).
  - Verify on live CDP 9222 (read-only, zero Create) with **Omni 1.2 Flash + `Frames` selected** (see Non-blocking Note 1) whether the Omni Settings popover has `backdrops == 0` and leaves Create unobstructed.
  - Update unit tests to mirror real live Flow DOM (`ultra: False` in Settings-only snapshot, `ultra: True` only in Account-only snapshot), plus tests refusing stale entitlement, account digest mismatch, and leftover backdrop / obstructed Create.

### Defect 2 (Blocking) — `exact_adapter_scope` breaks `attach_image_to_prompt`'s attachment-time `Frames` reconfiguration
- **Where:** `_mint_flow_v01_retake3.py:292` (`configure_exact_video`) and `587` (`exact_adapter_scope`), interacting with `04_Audio/tools/orbit_flow_veo_ui.py:1608-1615`.
- **Proof:**
  1. During start-frame attachment, `orbit_flow_veo_ui.py:1608-1613` calls:
     `configure_veo_settings(page, model=os.environ.get("ORBIT_FLOW_VEO_MODEL", DEFAULT_MODEL), frames_mode=True, ingredients_mode=False)`
     **without** `allow_omni=True`.
  2. `exact_adapter_scope` (`_mint_flow_v01_retake3.py:587`) wires `flow.configure_veo_settings = lambda page, **kw: configure_exact_video(flow, page, **kw)`.
  3. `configure_exact_video` line 292 requires `kwargs.get('allow_omni') is True`, raising `GuardError('unexpected video adapter settings')`.
  4. `attach_image_to_prompt` (`orbit_flow_veo_ui.py:1614-1615`) catches and swallows it, printing `frames settings warn: unexpected video adapter settings` — reproduced on stdout in all five video integration tests of `test_mint_flow_v01_retake3.py`!
  5. Uploading a start frame can knock Flow out of `Frames` mode; `J4518` explicitly required attachment-time reconfiguration through `configure_exact_video` to succeed.
- **Required fix:**
  - Keep direct calls to `configure_exact_video(...)` strictly requiring `allow_omni=True` (and refusing `allow_omni=False`).
  - Inside `exact_adapter_scope(..., mode='video')`, bridge only the exact `attach_image_to_prompt` call shape (when `kw.get('model') == VIDEO_MODEL` and `'allow_omni' not in kw`, supply `allow_omni=True`; still refuse explicit `allow_omni=False` or any wrong model/mode/aspect/duration/resolution).
  - Add a regression test asserting that `test_run_video_through_real_adapter_to_receipt` runs `configure_exact_video` cleanly during `attach_image_to_prompt` with zero `frames settings warn`.

### Defect 3 (Blocking) — `OMNI_LENGTH_JS`, `SETTINGS_JS`, and `VIDEO_EVIDENCE_JS` do not reject disabled or CSS-hidden controls
- **Where:** `_mint_flow_v01_retake3.py:210-228` (`OMNI_LENGTH_JS`, `SETTINGS_JS`) and `244-256` (`VIDEO_EVIDENCE_JS`).
- **Proof:**
  1. `OMNI_LENGTH_JS` (`vis2`) and `SETTINGS_JS` (`vis`) check only `r.width>0 && r.height>0` without `getComputedStyle` (`visibility !== 'hidden' && display !== 'none'`), and neither checks `!e.disabled && e.getAttribute('aria-disabled') !== 'true'` on the checked radios, model-family button, or `Length` range input (`s.disabled` / `aria-disabled`).
  2. `VIDEO_EVIDENCE_JS` derives from `p1.CREATE_EVIDENCE_JS`, which (unlike `J4806`'s hardened `STILL_EVIDENCE_JS`) does not filter `.filter(enabled)` on `selected` checked controls.
- **Required fix:**
  - Apply the same `visible` (`visibility !== 'hidden' && display !== 'none'`) and `enabled` (`!e.disabled && e.getAttribute('aria-disabled') !== 'true'`) checks in `OMNI_LENGTH_JS`, `SETTINGS_JS`, and `VIDEO_EVIDENCE_JS` (matching `J4806` Defect 2).
  - Add unit tests proving a disabled `Length` slider, disabled `720p`/`x1`/`16:9`/`Frames` radio, or CSS-hidden duplicate control refuses.

---

## 3. Verified Option B1 Guards (Passing)

- Exact pins preserved byte-for-byte: board `aa6bfc994f623b39b4ef412bc150c3d15b2fd31fead4830260cbd7003fe19ac7`, still prompt `1ea5fa1d66710d6b8b40b2d7969a03b912d1f43f97ea532b50b961403255a700`, video prompt `ebf263eb5fa952125dc196cfd22eec49e075abb4f65135f6e82b583ce8fc2a1e`, mint-jar style ref `311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720`.
- Post-cutoff guard (`CUTOFF = 2026-12-05T00:00:00Z`, refuses pre-cutoff and naive datetimes).
- Strict model allowlist (`Omni 1.2 Flash` only; refuses retired `Veo 3.1 - Quality`, `Veo 3.1 - Fast`, `Omni 1.1 Flash` and refuses `Veo 3.1 - Lite` / `Veo 3.1 - Lite [Lower Priority]` fallback).
- Hard 24-credit cap (reservation = 24, paid intent = 24, floor = 3,000, live price = `Generating will use 24 credits`, post-Create balance == `before - 24`).
- Stage 1 still unchanged: Nano Banana 2.1, 0 credits, `x1`, `16:9`, `High`, separate non-maker still PASS gate before video Create.
- Audio strip (`ffmpeg -an`, raw download preserved untouched) + `ffprobe` zero-audio-stream verification (`audio_streams(video) == 0`).
- Uncertain-submit recovery-only (`O_EXCL` + `fsync` intent, never cleared or retried).

---

## 4. Non-Blocking Notes

1. **Live DOM probe of `Omni 1.2 Flash` in `Frames` mode:** `jobs/reviews/J5133/MINI_DOM_CONTROLS.json` inspected `Omni 1.2 Flash` only while `Ingredients` was selected. During the `J5133` fix round's zero-Create read-only probe, verify `Omni 1.2 Flash` with `Frames` selected (confirming `crop_free Frames`, `720p`, `Length 8 sec` slider, `x1`, `16:9`, `Generating will use 24 credits`, `Start`/`End` slot `aria-label`s, closed pill text, and whether Settings-only has `backdrops == 0` and leaves Create unobstructed), then restore the tab's prior state with zero Create.
2. **`still_ready()` consistency (optional):** `_mint_flow_v01_retake3.py:450-468` passes with `J4806`, though adopting `p1._read_and_validate_live_still_evidence(page, balance=balance, open_overlay=True)` inside `still_ready` (while keeping `STILL_CLOSED_JS` after closing overlays) would unify the still and video two-step entitlement flow.
3. **`J4517` brief:** Still holds pre-cutoff Route A text (`Veo 3.1 - Quality`, 100 cr cap). Kept blocked until PR #962 passes re-review, merges, and a fresh `RUNNER_PASS.json` pins the merged commit on HOS `origin/main`.
4. **`J4682/REGISTRY.json` awareness:** Modifying `_mint_flow_v01_retake3.py` and `test_mint_flow_v01_retake3.py` changes their content hashes relative to `jobs/reviews/J4682/REGISTRY.json` (`test_j4682_flow_compatibility.py` still passes; noted for J4682 awareness).
