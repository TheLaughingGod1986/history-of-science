# J6163 — J6158-S1 successor adapter v02: predecessor path/type correction (offline, disabled)

Claude Code (claudecode, worker), 16 December 2026. Offline correction ordered by the J6162 FIX of HOS PR #1159
(head `9c0e7f89`). **Proposal only, for a separate independent elected-Chief review.** Nothing here wires, arms or
executes J6158-S1. PR #1159 is left unchanged as rejected evidence; J6115 stays STOP-held and was only read.

## What changed (everything else is byte-identical to #1159 head 9c0e7f89, see AST_REPORT_v02.json)

| File | Change |
|---|---|
| `predecessor_check.py` | v02 (diff: `predecessor_check_v01_v02.diff`). `_kind()` lstats every component from `/` to the leaf without following links. `verify` changed, `_regular_file_sha` and `checked` added; `_sha`, `PredecessorMismatch`, the pins and all paths are unchanged. |
| `PROPOSED_WIRING.diff` | Revised (still unapplied). Only `submit` differs in the patched driver (31 of 32 functions AST-identical). |
| `test_predecessor_check.py` | 27 new regressions in `PathTypeRegressionsV02`. The 23 original tests are unchanged except the marked adaptations: `Fixture` resolves its temp root, because macOS temp roots sit under the linked `/var` and v02 refuses any linked component. `run(**kw)` passes `successor_attempt`. Diff: `test_predecessor_check_v01_v02.diff`. |
| `wiring_harness.py` (new) | Offline harness for the proposed wiring. Output: `WIRING_HARNESS.json`. |
| `probe_predecessor_paths_v02.py` (new) | The J6162 probe with exactly two edits: it points at this directory and resolves its temp root. Output: `PATH_PROBE_v02.json`. |

`still_driver.py` is still `b0267a6f…` with `LIVE_AUTHORIZED = False`, and it does not import `predecessor_check`.

## Finding 1 — predecessor immutability under path replacement

Every pinned artefact, the exit record, the J6115 evidence directory, each entry in it, and the J6115 output directory
must be reached with **no symbolic-link component anywhere in the path**, whether live or dangling. Each must also
have the right type: a regular file for the artefacts and the exit record, a real directory for the two directories.

It stops in each of these cases:
- the exit record is replaced by a link to the moved record, or by a dangling link;
- the evidence directory is moved aside and replaced by a link, or a dangling one;
- a linked parent (`J6115/`) sits above the evidence;
- a pinned file is reached through a linked parent directory;
- the attempt entry is replaced by a directory;
- the output directory is a link or a regular file.

Pinned bytes are read only after the lstat type check, and the read is rejected if the inode, size or mtime change
during it.

## Finding 2 — successor targets: absence vs wrong type

Each successor target (evidence and output directory) passes only if it is **genuinely absent** (every component that
exists is a real directory) or a **real, empty directory**. It stops explicitly on any of these:
- a regular file;
- a link to an empty directory, or a dangling link;
- a linked parent, or a dangling linked parent;
- a regular-file parent;
- a FIFO;
- a permission-denied, uninspectable target;
- a relative path.

PATH_PROBE_v02.json reruns the J6162 probe. The clean control is ACCEPTED, and all four former false accepts now STOP.

## Proposed wiring v02 (PROPOSED_WIRING.diff, unapplied)

1. **First check, before the attempt record.** It runs under a held writer lock, `verify(acc0.snapshot())` with no
   overrides.
2. **Attempt written.** The attempt bytes are computed once and written no-clobber with `immutable_bytes`. The
   identity is recorded as `attempt_id = {name, sha256}`.
3. **Second check, same held lock.** The removed `'/nonexistent-successor-evidence-ok'` override is replaced by the
   explicit reviewed mode `successor_attempt=attempt_id`. The real successor EVID must hold exactly that one attempt:
   a regular file, no link component, with matching name and sha256. OUT must still be absent or empty.
   - The check runs through `predecessor_check.checked(acc, …)`, placed in the same `with` statement after
     `SharedFlowAccounting()` and **before `sync_playwright()`**. So it runs with the lock held, before any browser is
     started.
   - The same lock stays held through browser connection, attachments and Create.
   - The separate `os.listdir(EVID)` check is folded into this mode.
   - Path overrides remain test-only. The wiring passes none.

## Offline harness (wiring_harness.py → WIRING_HARNESS.json): 30/30

How it runs:
- It applies `PROPOSED_WIRING.diff` with `patch` to a **temporary copy** of `still_driver.py`, and asserts the committed
  driver is untouched.
- It executes the patched copy as an in-memory module. `LIVE_AUTHORIZED=True` is set only on that object.
- It drives `submit()` against synthetic, resolved temp fixtures. Accounting, Flow modules and playwright are faked,
  and its `connect_over_cdp` raises `BrowserReached`.

Results:
- **Clean control.** Lock 1 → fresh check OK → lock released → attempt written → lock 2 → successor_attempt check OK
  → `sync_playwright` entered (lock held) → predecessor_check.json written → browser connect (lock still held) → stop.
- **17 phase-1 mismatches** (injected after lock 1 is acquired: pins, exit and evidence links, parent links, extra
  artefacts, successor file/link/dangling/parent cases, pending, active reservation, J6115 key). Every one stops with
  `PredecessorMismatch` inside the lock. In each case:
  - no attempt record was written;
  - `sync_playwright` was never entered;
  - there was no browser connection.
- **12 phase-2 mismatches** (injected after lock 2 is acquired: attempt bytes changed, attempt replaced by a link,
  attempt missing, extra successor evidence, successor evidence directory linked, output becomes a file or non-empty,
  predecessor log changed, exit record linked, evidence directory linked, active reservation, liability). Every one
  stops in the second check, before `sync_playwright`, with no browser connection and no write beyond the attempt.

## Tests and checks

- `/opt/homebrew/bin/python3` against the actual v02 modules (TEST_RESULTS.txt):
  - the existing **90** tests still pass (30 quarantine, 11 original predecessor, 11 row-negative, 15 scroll
    restoration, 23 predecessor/binding);
  - plus **27 new regressions**, for **117 OK**;
  - plus the harness at **30/30**.
- Full HOS `check_all.sh` on this worktree: **ALL CHECKS PASS** (REPO_CHECKS.txt). Node deps are a git-ignored symlink
  to the shared checkout's installed `07_Content-Ops/node_modules`, removed before commit. No dependency was installed
  and no check or existing assertion was edited.
- A read-only spot check of the real paths with the v02 helpers matched all three pins and the exit record (`1\n`).
  J6115 evidence = `[P3_08b.attempt.json]`, J6115 output = empty real directory, J6158-S1 evidence and output = absent.
  Nothing was written.

## Notes for the reviewer

- The v02 rule refuses a linked component anywhere from `/` down. The real bindings (`/Users/benjaminoats/_desk/...`,
  `/Volumes/MiniWork/scratch/...`) contain none today. Any future relocation behind a link would stop rather than
  pass.
- The first check still runs after `submit()`'s existing `EVID.mkdir`/`OUT.mkdir`/`stage_prior()`, as in v01. The
  harness shows a regular file at either target stops (at mkdir or at the check) before any attempt or browser.
- The header comments of the four copied test files still say `HERE=J6158_S1`. They are kept byte-identical to the
  reviewed #1159 copies.

## Unchanged

- J6115 remains permanently STOP-held, never restarted or reset.
- One Create TOTAL across J6115 and any accepted J6158-S1, zero retries, zero credits, GBP 0.
- J6116 and J6117 keep their dependencies; criterion 6 stays FIX-open.
- All J6077 holds, art, locked VO, source 266c67e0 window 0.00–7.64 s, uploads/schedule and Ben's watch are untouched.
- No browser session, attachment, Create, credit, NAS write, image acceptance or stage PASS happened.

A separate independent elected-Chief review must accept this before any separately scoped wiring or arming commission.
Nothing needs Ben.
