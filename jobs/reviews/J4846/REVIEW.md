# J4846: Independent Gemini Technical Re-Review of HOS PR #928 (J4806 Guarded Still Controls & J4845 Runner-Pin Integration)

- **Reviewer:** Gemini (`gemini`, specialist worker — advisory only; no Chief authority, no Chief PASS, no merge, no edits to candidate code, no generation, zero Create, zero credits, no live accounting writes)
- **Date:** 2026-12-05
- **Target PR:** History of Science PR #928 (`codex/j4806-free-still-controls` -> `main`, state `OPEN`)
- **Reviewed exact head SHA:** `d3649f9f74cb9c3ac178b7f1e4c59c3134a38b85` (verified unchanged before and after review)
- **Base SHA (`origin/main`):** `0a1e51cdb01feefbb815c5f6d1203b969eca6908`
- **Supersedes:** J4815 review at `17b277af6dbf00fea3d12b96bfa35a71fea386e5` (HOS PR #929)
- **Producers (excluded from approval):** Codex (`17b277af`), Claude Code (`cb6c4007`, `5a53f81c`, `52f9e6df`, `d15e1dc7`, `d3649f9f`)
- **Advisory Recommendation:** **FIX**
- **Decision Gate:** Linked independent non-producer Chief decision job queued immediately after this review (Claude on return, or a valid authorized non-producer delegate; neither Codex nor Claude Code may approve). `J4806` and `J4654` remain held until independent decision and merge of a repaired PR; `J4639` and original four-still scope stay unchanged.

---

## 1. Exact Reviewed File Hashes (`d3649f9f74cb9c3ac178b7f1e4c59c3134a38b85`)

| File | SHA-256 | Diff vs `0a1e51cd` |
|---|---|---|
| `02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py` | `5998099d2f1aa3b265c2eddc85a9c171e1de4f71ef179caa5b3355af099c941d` | +40 / -32 |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` | `5cae9118728235701fb0b6c0b6a86265a78f7e8af10f640b2742145a11695e73` | +137 / -27 |
| `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake3.py` | `9fd83b684f8d1901c5885084651634c5da75c3854256abcfcfc7f12f6f84c0b9` | +3 / -1 |
| `jobs/reviews/J4682/REGISTRY.json` | `19044489d7dafbbbf027962d17da3b8f64096d0031fa1b65a380ff7a5d5291f2` | +10 / -0 |
| `jobs/reviews/J4682/guarded_apply.py` | `642b8f33122d974db3bc676695d79cf7993f07dfa75da42113dcfe1d21030acb` | +51 / -4 |
| `jobs/reviews/J4682/pinned/README.md` | `8fab88d2298b60fb274da8c92520404e3073056e5ce7398ffaf325d5ab97d752` | +12 / -0 |
| `jobs/reviews/J4682/pinned/runner_013_b1ad0a55.py` | `b1ad0a558f6bffeb366e9f6a6efe75548426e27e68f78b915c0fb5a4fe1466f0` | +3267 / -0 (byte-identical to `origin/main` 013 runner) |
| `jobs/reviews/J4806/REPAIR.md` | `55024ce8ff846f6d04a11f94d79ca0d10a1f6119cedf4c0b71fa75a396c8a38b` | +49 / -0 |
| `tests/test_flow_still_controls.py` | `d1dead391579aed15509abb3aa973ff82a9ce025d96cb28257d04b31a07f2215` | +204 / -0 |
| `tests/test_j4682_flow_compatibility.py` | `f9ff7890866b72779d41c395c72f17fed1eb1490f3b3c28abcf09512cefa30ad` | +46 / -2 |

- **Privacy audit of PR #928 diff:** Clean for a public repository. Automated scan + manual diff inspection found zero real email addresses, zero private RFC1918 IPs, zero local home-directory paths, zero tokens/secrets, zero live credit balances, zero account names/IDs, and zero account screenshots. Synthetic test fixtures use `example.invalid` and `12345 AI credits`.
- **Studio-core files:** Unchanged (`python3 scripts/core_sync.py check` -> `core OK (63 shared files)`).

---

## 2. Blocking Defect Requiring Fix

### Blocking Defect 1 — Live Flow `Image` Mode Radio Contains Material Icon Text (`"image Image"`), Causing `STILL_EVIDENCE_JS` to Always Emit `unknown_controls: ["image Image"]` and Deadlock Live Stills

- **Location:** `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py:2545-2547` & `2584` (`STILL_EVIDENCE_JS`), validated at `_validate_still_raw:2703` (`unknown_controls=[]`).
- **Observed on live Flow (zero-Create read-only CDP `:9222` probe) and reproduced in offline headless Chrome:**
  - `STILL_EVIDENCE_JS` defines:
    ```js
    const knownRadios = new Set(['Image', 'Video', 'x1', 'x2', 'x3', 'x4', 'Low', 'Medium', 'High']);
    const checkedRadios = [...document.querySelectorAll('[role="radio"][aria-checked="true"]')]
      .filter(visible).map(e => (enabled(e) ? '' : 'DISABLED:') + text(e));
    ...
    unknown_controls: checkedRadios.filter(t => !knownRadios.has(t)),
    ```
  - On live Google Flow (`flow.google.com/project/...`), the checked Image mode radio renders a Material icon child (`<span>...image\nImage</span>`), so `text(e)` (`innerText` collapsed) evaluates to **`"image Image"`** (and the Video radio evaluates to **`"videocam Video"`**), NOT `"Image"` / `"Video"`.
  - Consequently, with Settings open on live Flow, `STILL_EVIDENCE_JS` **always** returns `unknown_controls: ["image Image"]`.
  - `_validate_still_raw` requires `unknown_controls == []`, so `read_live_still_evidence` and `guarded_still_create` will **deterministically refuse every live still run**, even after `select_image_16x9` configures `16:9`, `x1`, and `High` cleanly.
  - Why unit tests missed it: `tests/test_flow_still_controls.py` omitted the checked `Image` mode radio from `evidence()`'s synthetic controls list, and the Claude Code fix round ran no live Flow probe (`REPAIR.md`).
  - Confirmed in offline headless Chrome matching the live Flow `image\nImage` markup: `select_image_16x9` succeeded (`pill = "🍌 Nano Banana 2.1 crop_16_9 x1"`, `_pill_is_image_wide = True`, 0 Create clicks), then `read_live_still_evidence(page, open_overlay=True)` refused solely because `unknown_controls == ["image Image"]`.
- **Required repair direction:**
  1. In `STILL_EVIDENCE_JS`, recognize the live Material-icon-prefixed Image radio text (`'image Image'` as well as `'Image'`) in `knownRadios` (and avoid treating `'Video'` / `'videocam Video'` as a benign checked radio during still validation so wrong-mode checked radios fail closed). Keep disabled checked radios prefixed with `'DISABLED:'` so disabled `Image`/`x1`/`High` radios still refuse.
  2. Add a regression fixture in `tests/test_flow_still_controls.py` carrying the live `{"role": "radio", "text": "image\nImage", "ariaChecked": "true"}` control, plus negative cases for disabled `"image\nImage"` and unknown checked radios.
  3. Re-verify with a zero-Create read-only live Flow probe confirming `unknown_controls == []` (and only expected refusal on `x2` / empty prompt) before re-submitting for independent review.

---

## 3. Non-Blocking Hardening Notes (Recommended in Same Repair Pass)

1. **H1 — Duplicate checked `x1` radios collapse via `unique(...)` in `STILL_EVIDENCE_JS` (`_mint_flow_v01_pass1.py:2582`):** Offline headless Chrome confirmed that two visible enabled checked `x1` radios collapse to `outputs: ["x1"]` (whereas `qualities` omits `unique(...)` and refuses `["High", "High"]`, and `aspects` emits `"DUPLICATE"`). Drop `unique(...)` on `outputs` (and flag `modelButtons.length > 1`) for uniform duplicate-control refusal.
2. **H2 — `_open_settings_trigger_if_needed` omits visibility check (`_mint_flow_v01_pass1.py:2301`, carried from J4815 H4):** `document.querySelector('button[aria-label="Select model family"]')` works on live Angular CDK Flow today because closed overlays unmount from the DOM, but fails closed (`missing still settings popover`) if a hidden (`display:none`) settings element remains in the DOM (observed in offline Chrome before matching CDK unmount).
3. **H3 — `select_image_16x9` `Image` radio count guard (`_flow_still_v01.py:125`) & non-radio controls:** Checking `img_radio.count() != 1` before `.click()` matches the immediate fail-closed errors already added for `trigger`, `option`, `x1`, and `High`. Also note `unknown_controls` currently inspects `[role="radio"][aria-checked="true"]` only, not future `role="switch"` / `role="checkbox"` settings controls.
4. **H4 — `guarded_apply.accounting_surface` top-level statement check (`jobs/reviews/J4682/guarded_apply.py:49-58`):** `accounting_surface` skips non-def/non-assign top-level nodes (`else: continue`). Verified safe on current `LIVE_RUNNER` and `RUNNER` (both have only the module docstring `Expr` and `if __name__ == "__main__":`), but explicitly asserting no unexpected top-level statements exist would prevent future top-level `setattr`/`if` monkey-patching of accounting symbols.

---

## 4. Explicit Requirement-by-Requirement Verification

| Requirement | Assessment | Evidence |
|---|---|---|
| Original Defect 1: Account closed before Settings-only read, same account digest, bounded freshness | **PASS** | Live Flow probe verified Step 1 (`_read_still_entitlement`) reads `ULTRA=True`, verified studio account digest, and non-negative int balance, then closes Account to `{"backdrops": 0, "settings": 0}`; Step 2 opens Settings-only (`{"backdrops": 0, "settings": 1}`), reads the same verified studio account digest (`accounts_match_entitlement=[true]`), and leaves `Start generation` unobstructed by any `.cdk-overlay-backdrop`. Monotonic 30 s freshness (`STILL_ENTITLEMENT_MAX_AGE_S = 30.0`), stale/wrong-account/lingering-backdrop refusals, and synchronous precheck before `immutable_bytes` and before `mouse.click` all verified in unit tests and offline Chrome. |
| Original Defect 2: Disabled selected controls refuse | **PASS** | `STILL_EVIDENCE_JS` filters `enabled` on `selected` and tags disabled checked radios with `'DISABLED:'` into `unknown_controls`. Disabled `x1`, `High`, aspect, model, and Create all refuse (unit tests + offline Chrome). |
| Original Defect 3: High quality explicitly set/pinned; drift & unknown controls refuse | **FAIL (Blocking Defect 1)** | `select_image_16x9` explicitly selects `High` (`exact=True`, live count=1) and verifies `{"aspects": ["16:9"], "outputs": ["x1"], "qualities": ["High"]}`. `STILL_EVIDENCE_JS` pins `qualities=["High"]` and synchronously catches `High -> Low` drift (`reason: "live UI changed"`) and synthetic unknown radios (`"Turbo"`). **However, live Flow's own checked `Image` radio emits `"image Image"` into `unknown_controls`, causing 100% live refusal (Blocking Defect 1).** |
| `x1` and exact `16:9` | **PASS** | Fast path removed; `select_image_16x9` clicks `Image`, `16:9 Widescreen`, `x1`, `High`, verifies `STILL_SETTINGS_JS`, presses Escape, and verifies `_pill_is_image_wide` requiring `16:9|crop_16_9` and `\bx1\b` (rejects `crop_landscape` and `x2`; verified on live pill `"🍌 Nano Banana 2.1 crop_16_9 x2"` -> `False`, simulated `x1` -> `True`). |
| Duplicate / ambiguous / missing controls | **Partial PASS (H1)** | Duplicate `Aspect ratio: 16:9` -> `DUPLICATE` (refuses); malformed `Aspect ratio:` label -> `UNKNOWN` (refuses); duplicate `High` -> `["High", "High"]` (refuses); missing/duplicate `select_image_16x9` triggers/options/radios refuse. Duplicate checked `x1` collapses via `unique(...)` (H1). |
| Model, Ultra, zero price, paid / wrong-account / stale refusal | **PASS** | `Nano Banana 2.1`, `ULTRA=True`, `"Generating will use 0 credits"`, exact studio account digest, paid price (`5`/`20` credits), wrong account, account switch between steps, and stale (>30 s) entitlement all verified in unit tests and offline Chrome. |
| Synchronous Create obstruction & drift checks | **PASS** | `guarded_still_create` runs `STILL_EVIDENCE_JS(raw)` before `immutable_bytes` and again immediately before `mouse.click`. Offline Chrome verified `Create obstructed` on backdrop and `live UI changed` on quality drift (`0` Create clicks). |
| References / attachments, lock, pending-charge / duplicate / accounting, page reuse | **PASS (Intact)** | Unchanged in PR #928; all runner, boundary, retake3, HOS 011 hybrid, and `test_flow_page_reuse` tests pass. Live probe reused existing Flow tab (`tabs_before=5`, `tabs_after=5`). |
| J4682 runner-pin integration & existing approval binding | **PASS (Sound, with H4)** | See §5 below: no silent repin, no expansion of old authority, exact frozen byte pin preserved, live accounting parity enforced, plan/approval bound to `live_runner_sha256`, `REGISTRY.json` test hashes verified read-only, `J4639_RUNNER_APPROVAL_v02_PILOT.json` untouched. |

---

## 5. Explicit Audit of J4682 Runner-Pin Integration & Existing Approval Binding

1. **Frozen reviewed runner (`jobs/reviews/J4682/pinned/runner_013_b1ad0a55.py`):** Verified byte-for-byte identical to `origin/main:02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` (`b1ad0a558f6bffeb366e9f6a6efe75548426e27e68f78b915c0fb5a4fe1466f0`). `RUNNER_SHA` is unchanged; `modules()` refuses on any byte change to the frozen copy. `pinned/README.md` explicitly warns never to run the frozen copy as a Flow runner.
2. **Live accounting parity (`accounting_surface`):** Independently verified that `accounting_surface()` extracts all 23 reachable module-level accounting definitions (`FILM_ID`, `GENERATION_FAILED_EVIDENCE`, `GENERATION_FAILED_KEY`, `GuardError`, `HEADROOM_FLOOR`, `Path`, `SESSION_BLOCK_AMOUNT`, `SESSION_BLOCK_WHAT`, `SharedFlowAccounting`, `WriterLock`, `_negative_spend_names_charge`, `active_spend_repository`, `append_ledger`, `datetime`, `fcntl`, `json`, `now_iso`, `os`, `re`, `require_active_spend_destination`, `session_block_reversal_row`, `shared_flow_state_dir`, `timezone`) and proves AST equality between `LIVE_RUNNER` (`5cae9118...`) and frozen `RUNNER` (`b1ad0a55...`). Non-def top-level nodes are identical (`['Expr', 'If']`).
3. **Plan & approval binding:** `prepare()`, `pins()`, `check_approval()`, and `execute()` now also pin `live_runner_sha256`, so any subsequent change to the live 013 runner invalidates both plans and approvals fail-closed. No existing J4682 approval record existed or was modified.
4. **`REGISTRY.json` additions:** Confirmed both added entries match exact file SHA-256 hashes and `readers.static_facts()` confirms `test=True`, `bare_account=False`, `home=False` (`reviewed_findings: []`):
   - `9fd83b684f8d1901c5885084651634c5da75c3854256abcfcfc7f12f6f84c0b9` (`test_mint_flow_v01_retake3.py`, `read_only_test`)
   - `f9ff7890866b72779d41c395c72f17fed1eb1490f3b3c28abcf09512cefa30ad` (`test_j4682_flow_compatibility.py`, `read_only_test`)
   - All existing `REGISTRY.json` entries are preserved unchanged.
   - `readers.classify()` classifies both `_mint_flow_v01_pass1.py` and `pinned/runner_013_b1ad0a55.py` as compatible `implementation` via full replay; `test_flow_still_controls.py` and `_flow_still_v01.py` carry no shared-account markers.
5. **Existing runner approvals (`J4639_RUNNER_APPROVAL_v02_PILOT.json`):** Untouched in PR #928 (still pins commit `2cb6b720...` and 013 runner `5ed943a0...`). No silent repin or expansion of old authority. After any future repaired PR #928 merges, the Chief must still explicitly record independent runner authorization (`J4679` / explicit authorization) before `J4654` or pilot generation can reopen.

---

## 6. Actual Tests & Validations Run (Isolated Checkout at `d3649f9f`)

1. **Full CI unittest discovery:**
   - Command: `python3 -m unittest discover -s tests -p "test_*.py" -v`
   - Result: **PASS — Ran 467 tests in 40.601s, OK (skipped=2).** (The 2 skips are the opt-in real-ledger tests in `test_j4682_flow_compatibility.py`, executed without skips in #4 below.)
2. **Targeted Flow / retake / boundary / J4682 / HOS 011 / privacy suites:**
   - Command: `python3 -m unittest -v tests/test_flow_still_controls.py tests/test_flow_guard_boundary.py tests/test_hos013_pass1_runner.py tests/test_j4682_flow_compatibility.py tests/test_flow_generation_failed.py tests/test_flow_model_lineup.py tests/test_flow_page_reuse.py tests/test_flow_policy_refusal.py tests/test_hos011_hybrid.py tests/test_hos011_hybrid_v02.py tests/test_hos011_hybrid_batch.py tests/test_hos011_hybrid_recovery.py tests/test_no_private_network.py`
   - Result: **PASS — Ran 209 tests in 23.332s, OK (skipped=2).**
3. **HOS 013 retake3 suite:**
   - Command: `python3 -m unittest -v 02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake3.py`
   - Result: **PASS — Ran 44 tests in 3.426s, OK (skipped=1 opt-in headless Chrome test).**
4. **J4682 real-snapshot compatibility check (read-only temp copy, zero live writes):**
   - Command: `python3 jobs/reviews/J4682/review_check.py --account <shared account.jsonl> --spend <ai_spend ledger.jsonl>`
   - Result: **PASS — Ran 30 tests in 14.773s, OK (0 skipped); `ok: true`, `live_sources_unchanged: true`, `account_sha256: e29594f787f4...`, `spend_sha256: d912cafa8447...`.**
5. **Core sync, status board, and PR #928 CI checks:**
   - `python3 scripts/core_sync.py check` -> **PASS (`core OK (63 shared files)`).**
   - `python3 00_Brand/Channel-Setup/tools/status_board.py --check` -> **PASS (`37 status files and BOARD.json are in order`).**
   - `gh pr view 928` CI rollup at `d3649f9f74cb9c3ac178b7f1e4c59c3134a38b85` -> **5 SUCCESS (`no-desk-close`, `no-media`, `check`, `tests`, `atempo`), 1 SKIPPED (`reopen-desk`).**
6. **Zero-Create read-only live Flow probe (CDP `:9222`, `cdp_tabs.reuse_page`):**
   - Reused existing Flow tab (`tabs_before=5`, `tabs_after=5`); navigated into an existing project and returned to Flow home with overlays closed; 0 Create clicks, 0 prompt text entered, 0 control mutations, 0 credits, 0 screenshots/PII stored.
   - Confirmed pill `"🍌 Nano Banana 2.1 crop_16_9 x2"` -> `_pill_is_image_wide=False` (simulated `x1` -> `True`).
   - Confirmed Step 1 `_read_still_entitlement` succeeded (`ultra=True`, verified studio account digest, non-negative int balance, `overlay_state_after_step1={backdrops: 0, settings: 0}`).
   - Confirmed Step 2 `_open_settings_trigger_if_needed` succeeded (`overlay_state_after_open_settings={backdrops: 0, settings: 1}`), verified studio account digest matched Step 1, `models=["Nano Banana 2.1"]`, `aspects=["16:9"]`, `qualities=["High"]`, `prices=["Generating will use 0 credits"]`, `locator_counts={radio_Image: 1, radio_x1: 1, radio_High: 1, aspect_trigger: 1}`, and `Start generation` unobstructed by any `.cdk-overlay-backdrop`.
   - **Exposed Blocking Defect 1:** `unknown_controls: ["image Image"]` because live Flow's checked `Image` radio renders `"image\nImage"` (`text(e) === "image Image"`).
7. **Offline headless Chrome Playwright adversarial matrix (12 cases, all external network aborted, 0 Create clicks):**
   - Confirmed `select_image_16x9` converts `4:3 + x2 + Low` -> `16:9 + x1 + High` (`pill_ok=True`).
   - Reproduced Blocking Defect 1 (`unknown_controls: ["image Image"]` refusing two-step read even after valid selection).
   - Confirmed (with plain `"Image"` radio) two-step read passes (`precheck_ready=True`), `High -> Low` drift caught synchronously (`live UI changed`), disabled `x1` refused (`outputs: []`, `unknown_controls: ["DISABLED:x1"]`), duplicate `16:9` aspect refused (`DUPLICATE`), backdrop obstruction refused (`Create obstructed`), duplicate `High` refused (`["High", "High"]`), unknown radio `"Turbo"` refused, paid price (`5 credits`) refused, wrong account refused, and confirmed H1 (duplicate `x1` collapses to `["x1"]`). Total Create clicks: `0`.

---

## 7. Unresolved Limitations & Holds

- Live Flow probe was strictly read-only: no prompt text was entered (so `Start generation` remained disabled, `create_count=0`, `pointerEvents="none"` over host `FLOW-GENERATE-ICON-BUTTON` rather than any `.cdk-overlay-backdrop`), `select_image_16x9` was not run against live Flow (leaving `x2` untouched), and `Create` was never clicked.
- Full `check_all.sh` (Next.js `07_Content-Ops` lint/build) was not re-run inside the isolated worktree because PR #928 does not touch `07_Content-Ops` and PR #928 CI checks are green at `d3649f9f`.
- **Advisory verdict only (`FIX`), never Chief PASS.** No merge performed. `J4806` and `J4654` remain held; `J4639` and original four-still scope stay unchanged.
