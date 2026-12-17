# J6171 — J6158-S1 successor adapter v03: accepted wiring applied (offline, disabled)

Claude Code (claudecode, worker), 16 December 2026. Offline wiring preparation ordered by J6170 (Codex, elected acting
Chief), which ACCEPTED HOS PR #1161 (`58faff33`, J6158_S1_v02) and its PROPOSED_WIRING.diff. **For a separate
independent Chief wiring review and, separately, an explicit live commission.** Nothing here arms or executes
J6158-S1. `LIVE_AUTHORIZED = False`. #1159, #1161 (J6158_S1_v02) and every earlier proposal are left unchanged.

## What this directory is

| File | Relation to J6158_S1_v02 (accepted) |
|---|---|
| `still_driver.py` | v02 driver `b0267a6f…` with **exactly** `J6158_S1_v02/PROPOSED_WIRING.diff` applied by `patch`. Result `5e6818a2…`, the same hash J6163's harness reported for its temp patched copy. `WIRED.diff` is `diff -u v02 v03`; its hunk is identical to the accepted diff (only the two file-header lines differ). AST: 28 functions, only `submit` differs; every non-function top-level statement is identical. `LIVE_AUTHORIZED = False` unchanged. |
| `predecessor_check.py` | byte-identical to v02 (accepted `6346fc94…`) |
| `attrib.py` | byte-identical (accepted J6140 helper `4c9903d7…`) |
| `PROMPTS_v07.json` | byte-identical frozen manifest (`fd9af16a…`) |
| `test_quarantine_30.py`, `test_predecessor_11.py`, `test_row_negative.py`, `test_scroll_restore.py` | byte-identical; pass unchanged against the wired module |
| `test_predecessor_check.py` | one marked **J6171 wiring adaptation** (`test_predecessor_check_v02_v03.diff`), see below |
| `wiring_harness.py` | one marked **J6171 wiring adaptation** (`wiring_harness_v02_v03.diff`), see below |

Not copied (unchanged evidence stays in v02): the v01→v02 diffs, AST reports, CONFIG.diff, the path probe and its
output, the accepted PROPOSED_WIRING.diff itself (the harness reads it from `../J6158_S1_v02/`).

## Every diff, accounted for

1. **Driver** — `WIRED.diff`, the accepted hunk only: the first `predecessor_check.verify(acc0.snapshot())` under a held
   writer lock before the attempt record; the attempt written once, no-clobber, identified by `{name, sha256}`; then
   `with SharedFlowAccounting() as acc, predecessor_check.checked(acc, successor_attempt=attempt_id) as pred,
   sync_playwright() as pw:`, writing `<t>.predecessor_check.json` before browser connection. Nothing else changed.
2. **test_predecessor_check.py** — `test_check_is_read_only_and_disabled` asserted `'predecessor_check' not in
   still_driver.py` ("proposal only; not wired"). That assertion is false by design once wired, so it is replaced by:
   the driver hash is exactly `5e6818a2…`; exactly one `import predecessor_check`, one
   `predecessor_check.verify(acc0.snapshot())` and one `predecessor_check.checked(acc, successor_attempt=attempt_id)`;
   `LIVE_AUTHORIZED = False` in source and `False` on the loaded module. The read-only AST checks on
   `predecessor_check.py` in the same test are unchanged. No other test changed.
3. **wiring_harness.py** — `patched_source()` used to patch this directory's (unwired) driver into a temp copy and
   execute the copy. It now applies the accepted `../J6158_S1_v02/PROPOSED_WIRING.diff` to the accepted v02 driver
   (sha asserted `b0267a6f…`), requires the result to be **byte-equal to the committed v03 driver**, and executes the
   committed v03 driver. One docstring line notes this. All 30 cases, fixtures, fakes and checks are unchanged.

## Results (actual wired module, `/opt/homebrew/bin/python3`, nothing installed) — TEST_RESULTS.txt

- Existing suites: 30 quarantine + 11 predecessor + 11 row-negative + 15 scroll restoration + 50 predecessor/binding
  = **117 tests OK, 0 skipped** (scroll restoration ran its local DOM fixture).
- Lock-order harness on the committed wired driver: **30/30 PASS** (`WIRING_HARNESS.json`).
  `patched_driver_sha256 = committed_driver_sha256 = 5e6818a2…`. Clean control: lock 1 → fresh check → attempt → lock 2
  → successor_attempt check → `sync_playwright` (lock held) → browser connect (lock held) → fake stop. 17 phase-1 and
  12 phase-2 mismatches all stop with `PredecessorMismatch` before `sync_playwright`, with no browser connection.
- `DRY_RUN.txt`: offline dry-run OK (manifest/prompt/ref hashes as v02); `submit` with `J6158_S1_STILLS_SUBMIT=1`
  exits 1 with the disabled STOP; no J6158_S1 folder on the NAS; successor evidence and scratch still absent.
- Full HOS `check_all.sh`: **ALL CHECKS PASS** (`REPO_CHECKS.txt`). Node deps were a git-ignored symlink to the
  shared checkout's installed modules, removed before commit.

## Unchanged

- J6115 remains permanently STOP-held; only read (via tests' pinned-hash fixtures), never restarted, reset or moved.
- One Create TOTAL across J6115 and an explicitly commissioned successor, zero retries, zero credits, GBP 0.
- J6116/J6117 keep their dependencies; criterion 6 stays FIX-open. All J6077 holds, art, locked VO, source 266c67e0
  window 0.00–7.64 s, uploads, schedule and Ben's watch are untouched.
- No browser, attachment, Create, credit, NAS write, image acceptance or stage PASS happened.

Merging this grants no execution. A separate independent Chief wiring review, then an explicit live commission, are
both still required. Nothing needs Ben.
