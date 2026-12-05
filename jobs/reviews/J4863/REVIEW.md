# J4863: Independent Gemini Re-Review of HOS PR #928 Fixes (Exact Head `52f9e6df`)

- **Reviewer:** Gemini (`gemini`, specialist worker — advisory only; no Chief authority, no Chief PASS, no merge, no generation, zero Create, zero credits)
- **Date:** 2026-12-05
- **Target PR:** History of Science PR #928 (`codex/j4806-free-still-controls` -> `main`, state `OPEN`)
- **Requested exact head SHA:** `52f9e6dfc799f2b9773e7ece8a4a7e7ce19a3115`
- **Current PR #928 head SHA (observed during review):** `d3649f9f74cb9c3ac178b7f1e4c59c3134a38b85` (J4845 merged `origin/main` at `d15e1dc7` and added runner-pin integration at `d3649f9f`; `git diff 52f9e6df..d3649f9f` across all four still-control files is empty — they are byte-identical at both commits)
- **Prior reviews referenced:** J4815 at `17b277af6dbf00fea3d12b96bfa35a71fea386e5` (HOS PR #929); J4846 at `d3649f9f74cb9c3ac178b7f1e4c59c3134a38b85` (HOS PR #932)
- **Advisory Verdict:** **FIX**
- **Decision Gate:** Parked for independent non-producer Chief (neither Codex nor Claude Code may approve PR #928; `J4847` tracks the Chief decision on PR #928). `J4654` remains held; `J4639` and original four-still scope stay unchanged.

---

## 1. Exact Reviewed File Hashes (`52f9e6dfc799f2b9773e7ece8a4a7e7ce19a3115`)

| File | SHA-256 | Identical at `d3649f9f`? |
|---|---|---|
| `02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py` | `5998099d2f1aa3b265c2eddc85a9c171e1de4f71ef179caa5b3355af099c941d` | Yes |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` | `5cae9118728235701fb0b6c0b6a86265a78f7e8af10f640b2742145a11695e73` | Yes |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake3.py` | `9fd83b684f8d1901c5885084651634c5da75c3854256abcfcfc7f12f6f84c0b9` | Yes |
| `tests/test_flow_still_controls.py` | `d1dead391579aed15509abb3aa973ff82a9ce025d96cb28257d04b31a07f2215` | Yes |
| `jobs/reviews/J4806/REPAIR.md` | `7b5ed5e5504977c3dab3e3fee41acdb7bb52737fee70d99ae189f78bc22a5769` | Updated in `d3649f9f` (J4845 notes appended) |

- **Privacy audit (`17b277af..52f9e6df`):** Clean for a public repository. Automated scan and manual diff inspection found no real email addresses, personal names, account IDs, raw balances, tokens/secrets, private RFC1918 IPs, local user paths, or screenshots.
- **Studio-core files:** Unchanged (`python3 scripts/core_sync.py check` -> `core OK (63 shared files)`).

---

## 2. Verification of the Three Blocking Defects from J4815 (HOS PR #929)

| J4815 Defect | Status at `52f9e6df` | Independent Verification |
|---|---|---|
| **1. Account overlay backdrop obstructs `Start generation`** | **FIXED** | Replaced the single Account+Settings snapshot with a two-step fresh read (`_read_still_entitlement` -> close overlays & assert `backdrops == 0` -> `_open_settings_trigger_if_needed` -> assert `{backdrops: 0, settings: 1}` -> Settings-only `STILL_EVIDENCE_JS`). Enforces matching verified account SHA-256 digest across both steps, `ultra == True`, non-negative integer balance, and `0 <= age <= 30.0 s` monotonic freshness; `guarded_still_create` always uses `open_overlay=True` and runs synchronous `STILL_EVIDENCE_JS(raw)` before `immutable_bytes`. Verified on live Flow (`overlay_state_after_step1: {backdrops: 0, settings: 0}`, `overlay_state_after_step2_open: {backdrops: 0, settings: 1}`, `step2_account_matches_step1: true`, `Start generation` hit-test `isBackdrop: false`) and in offline headless Chrome (`precheck.ready: true`). |
| **2. Disabled `x1` radio accepted as evidence** | **FIXED** | `STILL_EVIDENCE_JS` filters `selected` by `enabled` (`!e.disabled && e.getAttribute('aria-disabled') !== 'true'`) and emits `DISABLED:<text>` into `checkedRadios` -> `unknown_controls`. Confirmed by unit test (`test_disabled_x1_radio_refuses`) and offline headless Chrome (`outputs: []`, `unknown_controls: ["DISABLED:x1"]`, refused with `GuardError`). |
| **3. Unrecorded `Low / Medium / High` quality group** | **FIXED, WITH NEW LIVE-FLOW REGRESSION** | Quality group is now recorded in `STILL_EVIDENCE_JS` (`qualities`) and `STILL_SETTINGS_JS`, selected explicitly in `select_image_16x9`, and pinned to `["High"]` in `_validate_still_raw`. Live Flow read `qualities: ["High"]`, and offline headless Chrome confirmed `select_image_16x9` switches `Low -> High` and synchronous precheck catches `High -> Low` drift (`{"ready": false, "reason": "live UI changed"}`). **However, the accompanying `unknown_controls` check fails deterministically on live Flow (Blocking Defect below).** |

---

## 3. Blocking Defect Found at `52f9e6df` (Also Present at Current PR #928 Head `d3649f9f`)

### Live Flow `Image` Mode Radio Renders Material Icon Text (`"image\nImage"`), Causing Permanent `unknown_controls: ["image Image"]` Refusal

- **Location:** `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py:2545-2547, 2584` (`STILL_EVIDENCE_JS`) and line `2703` (`_validate_still_raw`).
- **Mechanism:**
  - `STILL_EVIDENCE_JS` defines `const knownRadios = new Set(['Image', 'Video', 'x1', 'x2', 'x3', 'x4', 'Low', 'Medium', 'High']);` and computes `unknown_controls: checkedRadios.filter(t => !knownRadios.has(t))` using `text(e)` (collapsed `innerText`).
  - On live Google Flow (verified directly on CDP `:9222`), the checked Image mode radio has `innerText: "image\nImage"` and `ariaLabel: null`, so `text(e)` evaluates to `"image Image"`, which is not in `knownRadios`.
  - `_validate_still_raw` requires `unknown_controls == []`.
- **Direct live + offline proof:**
  - Live Flow probe returned `models: ["Nano Banana 2.1"]`, `aspects: ["16:9"]`, `qualities: ["High"]`, `prices: ["Generating will use 0 credits"]`, `outputs: ["x2"]`, and **`unknown_controls: ["image Image"]`**.
  - Simulating `outputs=["x1"], create_count=1` against the live snapshot while keeping live `unknown_controls=["image Image"]` still raises `GuardError: live Flow still selected controls/entitlement/zero-price are missing or changed`. Clearing only `unknown_controls` to `[]` produces `PASS`.
  - Offline headless Chrome reproducing `"image\nImage"` ran `select_image_16x9` cleanly (`4:3 + x2 + Low` -> `16:9 + x1 + High`, pill `"🍌 Nano Banana 2.1 crop_16_9 x1"`), and then `read_live_still_evidence(page, open_overlay=True)` immediately refused with `unknown_controls: ["image Image"]`.
- **Required fix:** Accept live Flow's `"image Image"` (and `"Image"`) in `knownRadios` while still refusing disabled, unknown, or `Video` checked radios; add a realistic `"image\nImage"` fixture and negative tests to `tests/test_flow_still_controls.py`; re-verify on live Flow with a zero-Create read-only probe before fresh independent review.
- **Note on head drift:** `52f9e6df` is also behind PR #928's current head `d3649f9f` (which adds the J4845 runner-pin integration fix needed to pass CI `test_j4682_flow_compatibility`). The required fix should land on top of `d3649f9f`.

---

## 4. Non-Blocking Hardening Notes (Observed Directly)

1. **Duplicate `x1` radios collapse via `unique(...)` (`_mint_flow_v01_pass1.py:2582`):** `outputs: unique(selected.filter(...))` silently deduplicates two visible enabled `x1` radios into `["x1"]` (reproduced in offline Chrome: `collapsed_to_pass: true`), whereas `qualities` omits `unique(...)`. Drop `unique(...)` on `outputs` so duplicate `x1` refuses.
2. **Unchecked visibility in `_open_settings_trigger_if_needed` (`_mint_flow_v01_pass1.py:2301`):** `document.querySelector('button[aria-label="Select model family"]')` does not filter by `visible(e)`. Reproduced in offline Chrome: if a hidden settings panel stays mounted in DOM, `_open_settings_trigger_if_needed` returns `False` and refuses with `missing still settings popover`.
3. **`'Video'` listed in `knownRadios` (`_mint_flow_v01_pass1.py:2545`):** Still-only evidence should not whitelist a checked `Video` radio in `knownRadios`.
4. **Missing `count() != 1` guard on `Image` radio (`_flow_still_v01.py:125`):** `select_image_16x9` checks `count() != 1` on the aspect trigger, `16:9 Widescreen` option, `x1`, and `High`, but not on `page.get_by_role("radio", name="Image", exact=True)`.

---

## 5. Independent Tests & Probes Actually Run (Isolated Worktree at `52f9e6df`)

1. **Required still-controls, 013 runner, and guard-boundary tests (80 tests — the 75 from `17b277af` plus 5 new regressions in `52f9e6df`):**
   - Command: `python3 -m unittest -v tests/test_flow_still_controls.py tests/test_hos013_pass1_runner.py tests/test_flow_guard_boundary.py`
   - Outcome: **PASS — Ran 80 tests (11 still controls + 55 runner + 14 boundary) in 7.700s, OK.**
2. **Additional HOS 011 / retake3 / reuse / privacy suites:**
   - Command: `python3 -m unittest -v tests/test_hos011_hybrid.py tests/test_hos011_hybrid_v02.py tests/test_hos011_hybrid_batch.py tests/test_hos011_hybrid_recovery.py tests/test_flow_page_reuse.py tests/test_no_private_network.py 02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake3.py`
   - Outcome: **PASS — Ran 105 tests in 5.764s, OK (skipped=1 opt-in headless Chrome test).**
3. **Status board and studio-core checks:**
   - `python3 00_Brand/Channel-Setup/tools/status_board.py --check` -> **PASS (`37 status files and BOARD.json are in order`).**
   - `python3 scripts/core_sync.py check` -> **PASS (`core OK (63 shared files)`).**
4. **Zero-Create read-only live Flow probe (CDP `:9222`, direct page WebSocket bound to existing `flow.google.com` tab):**
   - `tabs_before=5`, `tabs_after=5`, `create_clicks=0`, `credits_spent=0`, `overlay_state_final={backdrops: 0, settings: 0}`; returned to original Flow URL in `finally:`.
   - Observed pill `"🍌 Nano Banana 2.1 crop_16_9 x2"` (`_pill_is_image_wide=False`; simulated `x1` -> `True`).
   - Step 1 `_read_still_entitlement`: `ultra=True`, studio account SHA-256 matched `REQUIRED_ACCOUNT_SHA256`, valid non-negative integer balance, `overlay_state_after_step1={backdrops: 0, settings: 0}`.
   - Step 2 `_open_settings_trigger_if_needed` + `STILL_EVIDENCE_JS(None)`: `overlay_state_after_step2_open={backdrops: 0, settings: 1}`, `step2_account_matches_step1=True`, `models=["Nano Banana 2.1"]`, `aspects=["16:9"]`, `outputs=["x2"]`, `qualities=["High"]`, `prices=["Generating will use 0 credits"]`, `unknown_controls=["image Image"]`, `create_button_hit_check` confirmed `isBackdrop=False` (button disabled only because prompt was intentionally left empty).
   - Checked radios raw inspection: `[{"innerText": "image\nImage", "ariaLabel": null, "disabled": false}, {"innerText": "High", "ariaLabel": null, "disabled": false}, {"innerText": "x2", "ariaLabel": null, "disabled": false}]`.
5. **Offline headless Chrome Playwright adversarial checks (all external network aborted, 0 Create clicks):**
   - Confirmed `select_image_16x9` configures `4:3 + x2 + Low` -> `16:9 + x1 + High`.
   - Reproduced live-Flow blocking defect (`unknown_controls: ["image Image"]`).
   - Confirmed Defect 1 fix (`precheck.ready: true`), Defect 2 fix (`disabled_x1` -> `outputs: []`, `unknown_controls: ["DISABLED:x1"]`, refused), Defect 3 drift check (`High -> Low` -> `live UI changed`), and hardening notes H1 (`duplicate_x1_radios` collapsed to pass) and H2 (`hidden_settings_dom` refused).

---

## 6. Unresolved Limitations & Holds

- Live probe connected directly to the existing `flow.google.com` page CDP WebSocket (zero new tabs, zero interaction with any other Chrome tab; browser-wide `playwright.connect_over_cdp` timed out after 10s while unrelated non-Flow tabs were open in the same Chrome instance).
- Live probe was strictly read-only: no prompt text entered, no generation settings mutated on live Flow, zero Create clicks, zero credits spent.
- **Advisory FIX only — no Chief PASS, no merge, no generation, no spend.** Parked for independent non-producer Chief decision.
