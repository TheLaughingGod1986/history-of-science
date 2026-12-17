# J6132 — Diagnostic Report: J6115 Pre-Attachment Account Verification Stop

Gemini covering (specialist worker; Codex elected Chief), 16 December 2026. Bounded read-only diagnostic of `J6115` (`HOS:011` `P3:08b` v07) pre-attachment stop at `preupload -> read_live_balance -> verify_account_list`.

## Verdict

- **Not a login, sign-out, or wrong-account problem.** Ben does **not** need to perform a login.
- **Root cause:** Deterministic interaction between caller scroll state (`attrib.snapshot(page)` leaving the Flow project gallery scrolled to the bottom) and Flow's auto-hiding project header (`flow-tile-view-header > header` switching to `visibility: hidden; opacity: 0`), combined with an asymmetric click-vs-extract assumption in `read_live_balance()` / `BALANCE_EVIDENCE_JS`.
- **Reproduced cleanly read-only** on the HOS 011 Flow project page (`flow.google.com/project/50cd9bba-...`) under `SharedFlowAccounting()` writer lock via `cdp_tabs.reuse_page`, producing the exact state (`host_ok=True`, `ultra=True`, `balances_count=1`, `accounts_count=0`) that passes `_mint_flow_v01_pass1.py:2278` and raises `GuardError("live Flow account is missing or ambiguous")` at `:2280 -> :202`.
- **Recovery verified read-only:** Resetting gallery scroll to `scrollTop = 0` immediately restores `flow-tile-view-header > header` to `visibility: visible; opacity: 1` and restores `accounts_count = 1` matching `REQUIRED_ACCOUNT_SHA256` (`81a01c9d...`).

## Scope & Invariants Preserved

- **Zero** production code or guard changes in this PR.
- **Zero** attachments, prompt edits, Create clicks, generations, retries, credit spend, NAS writes, account switches, logins, sign-outs, or attempt resets.
- Armed `J6115_EXEC_v03/still_driver.py` was **never** executed.
- `~/_desk/J6115/evidence/P3_08b.attempt.json` (sole file in evidence dir) and `~/_desk/logs/J6115-still-v07.log` remain byte-identical to `jobs/reviews/J6115_EXEC_v03/P3_08b.attempt.json` and `RUN_STOP.txt`.
- Shared accounting remains clean (`pending=false`, `liability=0`). Pinned shared base SHA-256 unchanged (`aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec`).
- `J6115` remains STOP-held; `J6116` and `J6117` remain dependent with no image to review; criterion 6 remains FIX-open. All film status, accepted/rejected art, holds, VO/source-window, uploads/schedule, and Ben watch are unchanged.
- Privacy: zero raw account strings, screenshots, balances, cookies, or private details recorded.

## Exact Causal Chain

1. **Caller leaves gallery scrolled down before `read_live_balance()`:**
   - `jobs/reviews/J6115_EXEC_v03/still_driver.py:157` (`preupload`):
     `before = attrib.snapshot(page); balance = base.read_live_balance(page)`
   - The identical pattern recurs at `still_driver.py:168-169`:
     `after = attrib.snapshot(page)` followed immediately by `base.read_live_balance(page)`.
   - `jobs/reviews/J6115_EXEC_v03/attrib.py:6-26` (`snapshot`) scrolls `.virtual-scroll-container` and scrollable ancestors downward across two passes (plus `page.mouse.wheel(0, 1500)`) and returns at the bottom of the gallery **without scrolling back to top**.
   - Notably, `still_driver.py:362` explicitly resets `scrollTop = 0` after `pre = attrib.snapshot(page)` (`:360`), whereas `preupload()` (`:157` and `:168-169`) has no scroll-top reset.

2. **Flow's project header auto-hides on downward scroll:**
   - On `flow.google.com/project/50cd9bba-...`, the top-right account trigger is `<div role="button" aria-label="Account details">` inside `<flow-header-user-icon>` inside `flow-tile-view-header > header`.
   - That `<div>` wraps `<a role="button" aria-label="Google Account: ...">` (`account_details_contains_google_account_anchor = true`), which is the **only** `[aria-label]` element on the page carrying the signed-in email address.
   - At `scrollTop = 0`, `flow-tile-view-header > header` has computed style `visibility: visible; opacity: 1`, so both nodes pass `visible(e)` (`r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'`).
   - When the gallery is scrolled down (simulating `attrib.snapshot(page)`), `flow-tile-view-header > header` switches to `visibility: hidden; opacity: 0`. Because CSS `visibility` inherits, both `<div aria-label="Account details">` and `<a aria-label="Google Account: ...">` compute `visibility: hidden` (`visible(e) == false`), even though their bounding rects remain non-zero (`56x56` and `40x40`).

3. **Asymmetric click vs extraction inside `read_live_balance()`:**
   - `_mint_flow_v01_pass1.py:2256`: First `BALANCE_EVIDENCE_JS` (`:2215-2233`) filters `[aria-label]` nodes through `visible(e)`. Because the `<header>` is `visibility: hidden`, it returns `host="flow.google.com"`, `accounts=[]`, `balances=[]`, `ultra=False`.
   - `_mint_flow_v01_pass1.py:2258-2276`: Because `balances` is empty, `read_live_balance` executes:
     `document.querySelector('[aria-label="Account details"], [aria-label*="Account details" i], [aria-label*="Google Account" i]')`
     **without checking `visible(e)`**, and calls `e.click()` on the hidden `<div aria-label="Account details">`.
   - That programmatic click **opens** the Account settings overlay in `.cdk-overlay-container` (`<div role="dialog" aria-label="Account settings">`), which is mounted outside `<header>` and IS visible (`visibility: visible`).
   - The second `BALANCE_EVIDENCE_JS` call (`:2276`, after 600 ms) therefore reads:
     - `host == "flow.google.com"` (PASS `:2278`)
     - `ultra == True` from `document.body.innerText` inside the visible dialog (PASS `:2278`)
     - `balances == [<positive int>]` (`balances_count == 1`) from `document.body.innerText` inside the visible dialog
     - **`accounts == []`** because:
       1. `<a aria-label="Google Account: ...">` in `<header>` is still `visibility: hidden` (excluded by `visible(e)`), and
       2. Inside the visible `.cdk-overlay-container [role="dialog"][aria-label="Account settings"]`, the signed-in email appears in a visible `<span>` text node (`has_aria_label=false`, matching `REQUIRED_ACCOUNT_SHA256`), whereas the dialog's `aria-label` is `"Account settings"` (neither matches `/Google Account|Account details/i` nor contains an email).
   - `_mint_flow_v01_pass1.py:2280` then calls `verify_account_list([])` -> `:202` raises `GuardError("live Flow account is missing or ambiguous")`, matching `J6115_EXEC_v03/RUN_STOP.txt` verbatim.

## Extractor Assumptions vs Observed Live UI

| Check / Code Location | Extractor Assumption | Observed at Top (`scrollTop=0`) | Observed Scrolled Down (post-`attrib.snapshot`) |
|---|---|---|---|
| `BALANCE_EVIDENCE_JS` (`_mint_flow_v01_pass1.py:2221-2224`), `CREATE_EVIDENCE_JS` (`:2349-2352`), `STILL_EVIDENCE_JS` (`:2576-2579`) | Signed-in account email appears in a `visible(e)` `[aria-label]` matching `/Google Account\|Account details/i` | **Holds** (`accounts_count=1`, matches `REQUIRED_ACCOUNT_SHA256`, `matches_forbidden=false`) | **Breaks**: `flow-tile-view-header > header` sets `visibility: hidden; opacity: 0`; inherited `visibility: hidden` excludes `<a aria-label="Google Account: ...">` -> `accounts_count=0` |
| `read_live_balance()` click (`_mint_flow_v01_pass1.py:2262`) | Clicking first `[aria-label*="Account details"\|"Google Account"]` opens overlay showing balance + ULTRA + account | Opens `.cdk-overlay-container [role="dialog"][aria-label="Account settings"]`; `ultra=True`, `balances_count=1`, `accounts_count=1` | **Clicks hidden node** (`querySelector` lacks `visible(e)`); dialog opens with `ultra=True`, `balances_count=1`, visible `<span>` email matching `REQUIRED_ACCOUNT_SHA256`, but `aria-label` is `"Account settings"` (no email) -> `accounts_count=0` |
| `OPEN_ACCOUNT_ONLY_JS` (`_mint_flow_v01_pass1.py:2633-2639`) | `[aria-label="Account details"]` is visible and unique (`nodes.length === 1`) | **Holds on project page** (`open_account_only_visible_count=1`; note `0` on Flow home `/`) | **Fails closed** (`open_account_only_visible_count=0` -> `_read_still_entitlement` would raise `"live still account panel unavailable"`) |
| Initial project load (`still_driver.py:358`) | Header account nodes visible within 6000 ms after `domcontentloaded` | At `t=0ms` & `500ms`: `accounts_count=0`; by `t=1000ms` & `6000ms`: `accounts_count=1` (`matches_required=true`) | N/A |
| Signed-in session state | Active studio Ultra session | `signin_buttons_visible=0`, `ultra=True`, `balances_count=1` (positive int), email matches `REQUIRED_ACCOUNT_SHA256` | Same session; visible email inside open `Account settings` dialog still matches `REQUIRED_ACCOUNT_SHA256` |

## What Remains Unknown (Stated Explicitly)

1. `J6115-still-v07.log` (`RUN_STOP.txt`) recorded only the Python traceback; `read_live_balance()` did not serialize `evidence` prior to raising. Therefore, the DOM state at the exact timestamp `2026-12-16T08:12:28Z` was not directly captured during J6115. However, the live read-only reproduction ~40 minutes later on the exact same Flow project page (`50cd9bba-...`) reproduces the exact control flow, passing `:2278` (`host` + `ultra`) and raising `:2280 -> :202` (`live Flow account is missing or ambiguous`).
2. We did not investigate Flow's historical frontend releases to determine whether `<header>` scroll-hiding was newly introduced or whether earlier successful project runs had fewer gallery tiles and did not cross the scroll-hide threshold.

## Proposed Next Step

See [`CORRECTION_AND_TEST_PLAN.md`](./CORRECTION_AND_TEST_PLAN.md) for the scoped correction options (Option A minimal scroll-reset preserving the pinned shared base vs Option B optional shared-base hardening) and required regression test matrix. Parked for the currently elected Chief; any code/guard change requires a separate Chief-scoped review & test PR, and any renewed generation attempt requires a separate explicit Chief commission after that.
