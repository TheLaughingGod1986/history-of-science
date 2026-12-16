# J6132 — Proposed Correction and Test Plan (For Chief Scoping)

No production code or guard changes are included in J6132. This plan gives the currently elected Chief two clean, bounded options and the required verification matrix for a separate scoped code-review PR.

## Option A — Recommended Minimal Scope (Preserves Pinned Shared Base `aa1a5116...`)

Leave `_mint_flow_v01_pass1.py` (`aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec`) completely unchanged and fix the scroll-state leak in the driver / attribution helper:

1. **`attrib.py` (`snapshot(page)`):**
   - After completing the two downward virtual-scroll passes and verifying set stability, explicitly reset scroll containers and `window.scrollTo(0, 0)` back to top (matching `still_driver.py:362`) and wait briefly (e.g. up to 3 s poll) for `flow-tile-view-header > header` (or `[aria-label="Account details"]`) to report `visibility !== 'hidden'` before returning.
   - If the header fails to restore visibility, do **not** bypass or suppress anything — let the subsequent `read_live_balance()` fail closed as designed.
2. **`still_driver.py` (`preupload()`, lines 157 and 168–169):**
   - Either rely on the restored `attrib.snapshot(page)` invariant (verified by unit tests) or also explicitly call a small `scroll_to_top(page)` helper immediately before `base.read_live_balance(page)` at both line 157 (after `before = attrib.snapshot(page)`) and line 169 (after `after = attrib.snapshot(page)`), consistent with the existing line 362 reset after `pre = attrib.snapshot(page)`.
   - Keep every guard, `verify_account_list`, `read_live_balance`, `guarded_still_create`, `verify_chips`, attribution, duplicate rejection, and no-clobber quarantine unchanged.

**Trade-off:** Minimal blast radius; zero change to the pinned shared base hash `aa1a5116...`. Because `attrib.py` and `preupload()` are pinned/protected definitions under `J6112`/`J6127`, this still requires a separate Chief-scoped PR with full AST diff, config diff, and test suite execution before any separately commissioned execution attempt.

## Option B — Optional Studio-Wide Shared-Base Hardening (Separate PR Only If Chief Desires)

If the Chief wants Flow-wide protection across all films using `_mint_flow_v01_pass1.py` (in a separate shared-base PR, independent of HOS 011):

1. **Symmetric visibility check in `read_live_balance()` (`_mint_flow_v01_pass1.py:2262`):**
   - Check `visible(e)` on the `[aria-label="Account details"]` / `[aria-label*="Google Account"]` click target (matching `OPEN_ACCOUNT_ONLY_JS:2636`), or scroll to top / raise a distinct fail-closed `GuardError("live Flow account header is hidden (scrolled)")` rather than clicking a `visibility: hidden` element.
2. **Optional dialog-email cross-check in `BALANCE_EVIDENCE_JS` / `STILL_EVIDENCE_JS` (`:2221-2224`, `:2576-2579`):**
   - When `.cdk-overlay-container [role="dialog"][aria-label="Account settings"]` is visible, optionally read visible email text inside that dialog alongside the visible header `[aria-label]` email, while **strictly preserving** `len(unique(accounts)) == 1` and `verify_account_list` exact `REQUIRED_ACCOUNT_SHA256` verification.
   - Any disagreement between header and dialog yields `len(accounts) == 2` and immediately fails closed (`live Flow account is missing or ambiguous`). Never fall back to hidden/unmounted elements or loosen uniqueness.

**Trade-off:** Hardens all callers against scroll-hidden headers, but changes the pinned shared base SHA-256 (`aa1a5116...`), requiring coordinated hash updates and full shared-base test runs across dependent drivers. Option A can land cleanly first for HOS 011 without blocking on a shared-base hash migration.

## Required Test Plan (Before Any Scoped Fix PR Is Accepted)

All tests run offline against the actual adapted module (never importing an older module), with zero live Flow clicks/Creates/spend:

1. **Existing mandatory suites (must remain 100% green):**
   - 30-test quarantine suite (`test_quarantine_30.py`)
   - 11-test predecessor suite (`test_predecessor_11.py`)
   - 11-test row negative suite (`test_row_negative.py`)
   - Offline `dry-run` (0 attachments, 0 Creates, 0 NAS writes, `LIVE_AUTHORIZED=False` in review copy)
   - AST diff confirming every unrelated protected definition remains byte/AST-identical to accepted `J6009`/`J6127`.
2. **New targeted regression tests for J6132 root cause:**
   - **Scroll-reset call-order test (Option A):** Fake `page` tracking scroll state (`scrollTop > 0` makes `<header>` `visibility: hidden`; `scrollTop == 0` restores `visibility: visible`). Confirm `attrib.snapshot(page)` restores `scrollTop == 0` before returning, and both `preupload()` calls to `base.read_live_balance(page)` (pre-attachment line 157 and post-reload line 169) observe `scrollTop == 0` and visible header.
   - **Reproduction negative test:** With header remaining `visibility: hidden` (even if `Account settings` overlay opens with `ultra=True` and `balances=[1]`), confirm `base.read_live_balance(page)` still fails closed with `GuardError("live Flow account is missing or ambiguous")` — proving no guard was weakened.
   - **Wrong / forbidden / ambiguous account negative tests:**
     - Single email matching `FORBIDDEN_ACCOUNT_SHA256` -> `GuardError("Flow account is not the studio Ultra account")`.
     - Single unknown email -> `GuardError("Flow account is not the studio Ultra account")`.
     - Two distinct emails (e.g., header vs dialog mismatch if Option B is chosen) -> `GuardError("live Flow account is missing or ambiguous")`.
     - Signed-out DOM (`accounts=[]`, `ultra=False`, `balances=[]`) -> `GuardError("live Flow host or ULTRA entitlement is missing or changed")`.
3. **Repository checks:**
   - Full `00_Brand/Channel-Setup/tools/check_all.sh` PASS (including `email ratchet`, `no media`, `status board in sync`, contract tests, and package-lint).
4. **Separate recommission gate:**
   - Merging any code-fix PR grants **zero** live execution authority. Any renewed HOS 011 `P3:08b` v07 attempt requires a separate explicit Chief commission, fresh attempt-state resolution (preserving `J6115` evidence immutably under a new job-specific scratch/evidence path), independent different-family image review (`J6116`), and separate non-producer Chief acceptance (`J6117`).
