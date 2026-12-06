# J4930: Independent Gemini Re-Review of HOS PR #928 at `e800e122` (Image Radio Fix)

- **Reviewer:** Gemini (`gemini`, specialist worker — advisory only; not a producer of PR #928; no Chief authority, no Chief PASS, no merge, zero Create, zero credits)
- **Date:** 2026-12-06
- **Target PR:** History of Science PR #928 (`codex/j4806-free-still-controls` -> `main`, state `OPEN`)
- **Reviewed exact head SHA:** `e800e122d8f0ddc96c0f744544d923bbd1a7b8c6` (verified unchanged via `gh pr view 928`)
- **Delta since J4846 / J4863 (`d3649f9f..e800e122`):**
  - `b8020d37`: `J4806: recognise live Flow 'image Image' mode radio; refuse Video/unknown/duplicate x1 (J4863)`
  - `e800e122`: `J4806: record J4863 fix evidence and zero-Create live probe`
- **Prior reviews referenced:** J4815 at `17b277af` (HOS PR #929); J4846 at `d3649f9f` (HOS PR #932); J4863 at `52f9e6df` (HOS PR #933, merged)
- **Advisory Verdict:** **PASS**
- **Decision Gate:** Parked for independent non-producer Chief decision. Codex (`codex`) and Claude Code (`claudecode`) are producers on PR #928 and may not approve or merge it. `J4654` remains held until independent non-producer Chief decision and merge; `J4639` and the original four-still scope stay unchanged.

---

## 1. Exact Reviewed File Hashes (`e800e122d8f0ddc96c0f744544d923bbd1a7b8c6`)

| File | SHA-256 |
|---|---|
| `02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py` | `84a6e1610062f4f14961929de15ae72e255a5b6cc6f6c0062ce6cdd8711727e4` |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` | `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec` |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake3.py` | `9fd83b684f8d1901c5885084651634c5da75c3854256abcfcfc7f12f6f84c0b9` |
| `tests/test_flow_still_controls.py` | `2369676ec278d7f435571dd986e7c9db5072c30168b4737ac55a7e71e4e3ceed` |
| `jobs/reviews/J4806/REPAIR.md` | `75debbadbbc14c0028912eb83eb46c2a3fd7d3b75cb99c2dca677d72a802e6d2` |
| `jobs/reviews/J4682/guarded_apply.py` | `642b8f33122d974db3bc676695d79cf7993f07dfa75da42113dcfe1d21030acb` |
| `jobs/reviews/J4682/REGISTRY.json` | `19044489d7dafbbbf027962d17da3b8f64096d0031fa1b65a380ff7a5d5291f2` |
| `tests/test_j4682_flow_compatibility.py` | `f9ff7890866b72779d41c395c72f17fed1eb1490f3b3c28abcf09512cefa30ad` |

- **Changed files in PR #928 (`git diff --name-only origin/main...e800e122`):** 10 files (the 8 above plus `jobs/reviews/J4682/pinned/README.md` and `jobs/reviews/J4682/pinned/runner_013_b1ad0a55.py`). Zero changes to HOS 011 files, `J4639`, studio-core files, or any accounting/lock/attachment/duplicate logic.
- **Privacy audit (`origin/main...e800e122`):** Clean for a public repository. Automated scan across added lines found `emails: []`, `rfc1918_ips: []`, `user_paths: []`; manual inspection confirmed no personal names, account IDs, raw balances, tokens/secrets, or screenshots.
- **Studio-core check:** `python3 scripts/core_sync.py check` -> **PASS (`core OK (63 shared files)`).**
- **PR #928 GitHub CI checks at `e800e122`:** All 5 required checks green (`Tests`, `Voice speed/atempo`, `Studio core check`, `Desk guard/no-desk-close`, `No media in git`; 0 failing, 0 pending).

---

## 2. Verification of the J4863 Blocking Fix & All Four Hardening Notes

| Item from J4863 (HOS PR #933) | Status at `e800e122` | Independent Verification |
|---|---|---|
| **Blocking Defect: `STILL_EVIDENCE_JS` emitted `unknown_controls: ["image Image"]` on live Flow's checked Image radio** | **FIXED** | `STILL_EVIDENCE_JS` (`_mint_flow_v01_pass1.py:2551-2555`) defines `radioAliases = {'image Image': 'Image'}` via `Object.prototype.hasOwnProperty.call(...)` and removes `'Video'` from `knownRadios`. Verified live on CDP `:9222`: live Flow's checked Image radio (`innerText: "image\nImage"`) now produces **`unknown_controls: []`**. Verified negative cases in unit tests and offline headless Chrome: `videocam\nVideo` -> `["videocam Video"]`, `Video` -> `["Video"]`, `photo\nImage` -> `["photo Image"]`, disabled `image\nImage` -> `["DISABLED:Image"]`, all refused with `GuardError`. |
| **Hardening Note 1: duplicate checked `x1` collapsed via `unique(...)`** | **FIXED** | `outputs` (`_mint_flow_v01_pass1.py:2591`) no longer wraps in `unique(...)`. Verified by `test_duplicate_x1_radio_refuses` and offline headless Chrome (`outputs: ["x1", "x1"]`, refused). |
| **Hardening Note 2: `_open_settings_trigger_if_needed` ignored visibility** | **FIXED** | `_open_settings_trigger_if_needed` (`_mint_flow_v01_pass1.py:2301-2308`) filters both `button[aria-label="Select model family"]` and `button[aria-label="Settings trigger"]` by `visible(e)`. Verified in offline headless Chrome with a hidden `display:none` mounted settings panel: still clicks the visible Settings trigger and completes the two-step read cleanly. |
| **Hardening Note 3: `'Video'` listed in `knownRadios`** | **FIXED** | `'Video'` removed from `knownRadios`. Both `videocam\nVideo` and `Video` are rejected in `unknown_controls`. |
| **Hardening Note 4: missing `count() != 1` guard on `Image` radio in `select_image_16x9`** | **FIXED** | `select_image_16x9` (`_flow_still_v01.py:126-129`) uses `page.get_by_role("radio", name=re.compile(r"^(image )?Image$"))` and raises `RuntimeError("unknown or ambiguous Flow Image mode control")` unless `count() == 1`. Verified on live Flow Chrome Accessibility Tree (`Accessibility.queryAXTree(role="radio")`): live `<mat-icon aria-hidden="true">image</mat-icon>` gives AX name `"Image"`, uniquely matching `^(image )?Image$`. Verified in offline headless Chrome for both `aria-hidden="true"` icon markup (`AX name="Image"`) and visible icon text (`AX name="image Image"`), and confirmed count 0 and count 2 refuse before any click. |

- **J4682 runner-pin compatibility at `e800e122`:** Accounting AST parity between frozen `jobs/reviews/J4682/pinned/runner_013_b1ad0a55.py` and live `_mint_flow_v01_pass1.py` (`aa1a5116...`) still passes (`test_j4682_flow_compatibility.py`: 30 tests OK, 2 snapshot-gated skips), and `live_runner_sha256` binds any future plan/approval to the new live runner hash.

---

## 3. Confirmation That All Three Original J4815 Fixes Still Hold

| J4815 Defect (HOS PR #929) | Status at `e800e122` | Independent Verification |
|---|---|---|
| **1. Account overlay backdrop obstructs `Start generation`** | **HOLDS** | Two-step read (`_read_still_entitlement` -> close overlays & assert `{backdrops: 0, settings: 0}` -> `_open_settings_trigger_if_needed` -> assert `{backdrops: 0, settings: 1}` -> Settings-only `STILL_EVIDENCE_JS`), matching account SHA-256 digest across both steps, `ultra == True`, valid integer balance, `0 <= age <= 30.0 s` monotonic freshness, and synchronous `STILL_EVIDENCE_JS(raw)` precheck before `immutable_bytes`. Verified live on CDP `:9222` (`overlay_after_step1: {backdrops: 0, settings: 0}`, `overlay_after_step2_open: {backdrops: 0, settings: 1}`, `elementsFromPoint` at `Start generation` center has `anyBackdropInStack: false`, `anyOverlayPaneInStack: false`) and in offline headless Chrome (`precheck_ready: true`; open backdrop -> `Create obstructed`). |
| **2. Disabled `x1` radio accepted as evidence** | **HOLDS** | Disabled checked radios are excluded from `selected` and emitted as `DISABLED:<name>` in `unknown_controls`. Verified in `test_disabled_x1_radio_refuses` and offline headless Chrome (`outputs: []`, `unknown_controls: ["DISABLED:x1"]`). |
| **3. Unrecorded `Low / Medium / High` quality group** | **HOLDS** | `qualities` recorded in `STILL_EVIDENCE_JS` and `STILL_SETTINGS_JS`, `High` explicitly clicked in `select_image_16x9`, and `qualities == ["High"]` enforced in `_validate_still_raw`. Verified live on CDP `:9222` (`qualities: ["High"]`) and in offline headless Chrome (`Low -> High` configured; `High -> Low` drift before Create -> `{"ready": false, "reason": "live UI changed"}`). |

---

## 4. Independent Tests & Probes Actually Run (Clean Detached Worktree at `e800e122`)

1. **Required still-controls, 013 runner, guard-boundary, and J4682 compatibility suites:**
   - Command: `python3 -m unittest -v tests/test_flow_still_controls.py tests/test_hos013_pass1_runner.py tests/test_flow_guard_boundary.py tests/test_j4682_flow_compatibility.py`
   - Outcome: **PASS — Ran 116 tests (17 still controls + 55 runner + 14 boundary + 30 J4682) in 21.736s, OK (skipped=2 snapshot-gated real-ledger tests).**
2. **Full CI unittest discovery + HOS 013 retake3 suite:**
   - Command: `python3 -m unittest discover -s tests -p "test_*.py"`
   - Outcome: **PASS — Ran 473 tests in 43.330s, OK (skipped=2).**
   - Command: `python3 -m unittest 02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake3.py`
   - Outcome: **PASS — Ran 44 tests in 3.399s, OK (skipped=1 opt-in headless Chrome test).**
3. **Full local CI check suite (`check_all.sh`) + studio core check:**
   - Command: `00_Brand/Channel-Setup/tools/check_all.sh` (using a temporary untracked `07_Content-Ops/node_modules` symlink inside the isolated review worktree)
   - Outcome: **PASS — `ALL CHECKS PASS`** (durable desk handoffs 30/30, email ratchet 8/8, no media, status board 37 files + `BOARD.json`, ElevenLabs guard 11/11, `vo_check` 10/10, atempo check 9/9, contract tests 31/31, package-lint PASS).
   - Command: `python3 scripts/core_sync.py check` -> **PASS (`core OK (63 shared files)`).**
4. **Zero-Create read-only live Flow probe (CDP `:9222`, direct page WebSocket bound to existing `flow.google.com` tab):**
   - Tab cleanliness & zero spend: `tabs_before=5`, `tabs_after=5`, `create_clicks=0`, `credits_spent=0`, `overlay_final={backdrops: 0, settings: 0}`, restored to `https://flow.google.com/` in `finally:`.
   - Observed live pill: `"🍌 Nano Banana 2.1 crop_16_9 x2"` (`_pill_is_image_wide=False`; simulated `x1` -> `True`).
   - Step 1 (`_read_still_entitlement` logic): `host="flow.google.com"`, `ultra=True`, `account_verified=True` (SHA-256 matched `REQUIRED_ACCOUNT_SHA256`), `balance_valid_nonneg_int=True`, `overlay_after_step1={backdrops: 0, settings: 0}`.
   - Step 2 (`_open_settings_trigger_if_needed` + `STILL_EVIDENCE_JS(None)` + `STILL_SETTINGS_JS`):
     - `overlay_after_step2_open={backdrops: 0, settings: 1}`, `account_matches_step1=True`.
     - `models=["Nano Banana 2.1"]`, `aspects=["16:9"]`, `qualities=["High"]`, `outputs=["x2"]`, `prices=["Generating will use 0 credits"]`, **`unknown_controls=[]`**, `ultra=False` (expected in Settings-only step), `create_count=0` (prompt intentionally left empty).
     - `STILL_SETTINGS_JS` returned `{"aspects": ["16:9"], "outputs": ["x2"], "qualities": ["High"]}`.
     - Live Chrome Accessibility Tree (`Accessibility.queryAXTree(role="radio")`): `Image` (checked), `Video`, `Low`, `Medium`, `High` (checked), `x1`, `x2` (checked), `x3`, `x4`; `re.compile(r"^(image )?Image$")` matched uniquely (`["Image"]`).
     - Stacking hit-test at `Start generation` center (`document.elementsFromPoint(cx, cy)`): `anyBackdropInStack=False`, `anyOverlayPaneInStack=False`, top hit `<flow-generate-icon-button>` (the inner `<button>` has `pointer-events: none` solely because `disabled=True` while prompt is empty).
     - Validator check: unmodified live snapshot (`x2`, `create_count=0`) refused with `GuardError`; live snapshot with only `outputs=["x1"]` and `create_count=1` passed `_validate_still_raw(..., entitlement=entitlement)` cleanly (`ultra=True`, `unknown_controls=[]`, `account_verified=True`, `settings_snapshot_ultra=False`).
5. **Offline headless Chrome Playwright adversarial verification (system Chrome, all external network aborted, 0 Create clicks):**
   - Verified end-to-end `select_image_16x9` + two-step `_read_and_validate_live_still_evidence(page, open_overlay=True)` + synchronous `STILL_EVIDENCE_JS(raw)` precheck on BOTH live `aria-hidden="true"` `<mat-icon>` markup and visible icon text markup (`4:3 + x2 + Low` -> `16:9 + x1 + High`, `unknown_controls=[]`, `precheck_ready=True`, `create_clicks=0`).
   - Verified all negative/adversarial cases in real Chromium: `High -> Low` drift (`live UI changed`), Account backdrop over Create (`Create obstructed`), disabled `x1` (`DISABLED:x1`), `videocam\nVideo` checked (`videocam Video`), disabled `Image` (`DISABLED:Image`), unknown `photo\nImage` (`photo Image`), duplicate `x1` (`["x1", "x1"]`), hidden still-mounted Settings DOM (clicks visible trigger and passes), and ambiguous `Image` radio count=2 (refuses before click).

---

## 5. Limitations & Holds

- Live probe was strictly read-only on Flow: no prompt text entered, no project settings mutated on live Flow (`x2` left untouched), zero Create clicks, zero credits spent. The final `x1` + enabled-Create transition was verified in offline headless Chrome using the exact live Flow radio markup captured during the probe.
- **Advisory PASS only — no Chief PASS, no merge, no generation, no spend.** Parked for independent non-producer Chief decision (neither Codex nor Claude Code may approve or merge PR #928). `J4654` stays held; `J4639` and the four-still scope remain unchanged.
