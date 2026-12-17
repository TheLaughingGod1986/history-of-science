# J6140: HOS 011 offline scroll-restoration fix (J6132 Option A)

Claude Code covering (worker, claudecode / Claude Opus 5.5), 16 December 2026. Offline only. Parked for elected-Chief code review. **A merge grants no execution or new attempt.**

## What changed

New versioned adapter v03 in `jobs/reviews/J6140/`, derived from accepted J6127 (driver `d4fb2d61…afe89`).

- `attrib.py`: `snapshot()` is unchanged except for one call, `restore_top(page)`. It runs after both complete gallery passes are collected and their ID sets agree, just before `return a`. An unstable gallery still raises first and never restores. New definitions: `RESTORE_JS`, `HEADER_JS`, `HEADER_WAIT_MS = 3000` and `restore_top()`.
  - `restore_top` sets `.virtual-scroll-container` and every scrollable ancestor to `scrollTop = 0`, then calls `window.scrollTo(0,0)`. If the container is missing it raises `gallery scroll container missing`.
  - It then polls read-only, for 3000 ms at most in 250 ms steps, until exactly **one** visible `[aria-label="Account details"]` trigger and exactly **one** distinct visible header identity exist. It uses the same `visible()` test and email regex as the base's `BALANCE_EVIDENCE_JS`. On timeout it raises `account header not uniquely visible after scroll restore (3000 ms)`.
  - The helper never clicks and never reads hidden nodes, dialog text or cached identity. It returns only counts, never the identity. Account verification stays solely with the unchanged base `read_live_balance` → `verify_account_list`.
- `still_driver.py`: byte-identical to J6127 except the module docstring line. The module AST (excluding the docstring) is identical. All 58 top-level definitions are AST-identical, including `preupload`, `verify_chips`, the quarantine functions, `LIVE_AUTHORIZED = False` and `MAX_TOTAL_CREDITS = 0`. `preupload` needed no edit because the helper invariant covers both of its balance reads (line 157 and line 169). There is no proposed protected diff.
- The shared base `_mint_flow_v01_pass1.py` is unchanged at `aa1a5116…d1ec`. Option B was not implemented.

Evidence: `CONFIG.diff` (the full diff vs J6127, both files), `AST_REPORT.json` (per-definition AST hashes: driver changed [] added [] removed []; attrib changed [snapshot] added the 4 above), `HASHES.json`.

## Why this fixes J6115's stop

J6132 showed that `snapshot()` leaves the gallery scrolled down. Flow then sets `flow-tile-view-header > header` to `visibility:hidden`, the account nodes inherit it, and `read_live_balance` sees `accounts=[]`. Both `preupload` balance reads come straight after a `snapshot()`, so restoring the scroll inside `snapshot()` puts both reads back at the top with the header visible. The same call also covers the main-loop `pre`/`post` snapshots. In `create_and_attribute`, a header that fails to restore after Create raises inside `post_create_guarded` and quarantines, which fails closed.

## Tests (actual J6140 module, `TEST_RESULTS.txt`)

- Existing: 30/30 quarantine, 11/11 predecessor, 11/11 row-negative. The only test-side edits are the module name `j6140` and one marked **J6140 adaptation** in `test_quarantine_30.py::test_shared_inputs_unchanged`. That test asserted `attrib.py` was byte-identical to J5972, which the brief's allowed change necessarily breaks. It now asserts something stronger and specific: every J5972 definition except `snapshot` is AST-identical, `snapshot` differs only by the single appended `restore_top(page)`, and the only new names are the four above (`test_quarantine_30.diff`). **Chief, please check this adaptation.**
- New, `test_scroll_restore.py` (15 tests, synthetic `example.test` identities only):
  - Both `preupload` balance calls see the restored visible header.
  - Gallery IDs, srcs and labels are preserved across restoration.
  - An unstable gallery is still rejected, with no restore.
  - A missing container stops before any balance read or attachment.
  - The visibility timeout is bounded (≤3000 ms) and explicit, and stops before balance/attachments.
  - The wait never passes with ambiguous or missing triggers or identities.
  - The helper JS is read-only (no click/focus/text reads).
  - Wrong and forbidden accounts are rejected through the real `preupload`.
  - The unchanged base rejects signed-out, ambiguous, wrong and forbidden accounts.
  - The unchanged base refuses a hidden identity despite visible ULTRA plus balance.
  - The base hash is pinned.
- Local DOM fixture: a throwaway headless Chrome (offline context, `data:` page, no profile, no Flow) checks real inherited `visibility:hidden` on scroll. The base's `BALANCE_EVIDENCE_JS` sees no account while scrolled; `restore_top` brings it back; a removed container raises.
- Dry run (`DRY_RUN.txt`): `live_authorized=false`, NAS and local J6115 state unchanged, no browser modules loaded, 0 attachments / 0 Creates / 0 NAS writes.
- Full HOS `check_all.sh`: see `REPO_CHECKS.txt`.

## Holds unchanged

The armed J6115 copy was never edited or run, and no earlier evidence was overwritten. J6115 stays STOP-held until this is reviewed and merged **and** a separate explicit Chief recommission resolves attempt state. J6116/J6117 remain dependent, no image exists, and criterion 6 is still FIX-open. Film statuses, art, source 266c67e0 window 0.00–7.64 s, VO, uploads/schedule and Ben's watch are untouched. Zero live Flow activity, attachments, Creates, generation, retries, credits, account changes or NAS writes. Nothing needs Ben.
