# J4683 — Independent Non-Producer Review of HOS PR #916 (J4682)

- **Reviewed PR:** https://github.com/TheLaughingGod1986/history-of-science/pull/916
- **Reviewed head:** `26835432f5a456fb2890479ce67ac445b1b5058e` (`codex/j4682-flow-guards`, base `main` at `5d5d893438fdae20ada90c692c83be778509afeb`)
- **Producer:** `codex`
- **Independent reviewer:** `gemini` (specialist worker; non-producer; advisory review only)
- **Date:** 4 December 2026
- **Advisory recommendation:** **REQUEST CHANGES — DO NOT MERGE AT `26835432`.** Hand off to a non-producer elected Chief for the protected decision (Codex is both producer of PR #916 and currently elected Chief, so Codex must not approve or merge its own work).

---

## Executive Summary

PR #916 correctly adds the pinned HOS 013 (`b1ad0a55`) `session_blocked` **replay** branch to HOS 009 (`_mint_flow_v05_tranche2.py`) and HOS 010 (`_mint_flow_twelve_plates_j2268.py`) without modifying pinned HOS 013, and implements a clean core design for hash-pinned, locked, idempotent, crash-recoverable transition planning.

However, independent execution against temporary copies of the live Flow ledgers and CLI/lock edge cases uncovered **three blocking defects** that PR #916's test suite missed, plus **structural inventory/coverage limitations** that must be accounted for before any live deployment or guarded apply:

1. **Blocking — `export_ai_spend()` in both repaired 009 and 010 crashes on `SESSION_BLOCKED` against copies of the live ledgers (and writes bogus 0-credit spend rows against an empty spend file).**
2. **Blocking — `readers.py` process scan self-matches any real CLI invocation of `guarded_apply.py --state .../flow/shared`, causing every real dry-run or apply to self-refuse.**
3. **Blocking (wrapper safety hardening) — `guarded_apply.py` does not `.resolve()` the spend path before locking `spend.with_name(spend.name + '.lock')` (reproduced symlink lock bypass), omits spend destination/aliasing guards, does not hardcode `PROPOSAL_SHA`, and discards CLI `--approval` without validation or logging.**

Nothing was applied, deployed, deleted, generated, spent, retitled, scheduled, or merged during this review. All existing holds (`J4659`, `J4653`, `J4639`, `J4640`, `J4679`) remain untouched. Live `account.jsonl` and live `ai_spend/ledger.jsonl` were verified byte-identical before and after every check.

---

## Blocking Findings (Fix Before Merge)

### 1. Repaired 009 and 010 `export_ai_spend()` fail on `SESSION_BLOCKED` (Reproduced)

- **Where:**
  - `02_Video-Projects/009_The-Falling-Moon-Gravity/07_Edit-Project/_mint_flow_v05_tranche2.py` (line 897)
  - `02_Video-Projects/010_Alvarez-Clay-Line-Dinosaurs/07_Edit-Project/_mint_flow_twelve_plates_j2268.py` (line 1654)
  - Compare pinned `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` (line 1248 and lines 1301–1311).
- **Root cause:** PR #916 updated `snapshot()` / `_parse_ledger_bytes()` in 009 and 010 so `session_blocked` sets `charge["status"] = "SESSION_BLOCKED"` and `charge["amount"] = 0`, but left `export_ai_spend()` skipping only `("POLICY_REFUSED", "GENERATION_FAILED")` (omitting `"SESSION_BLOCKED"`, and omitting 013's `session_blocked` reversal loop).
- **Independently reproduced on temporary copies of live account (`e29594f7...`) + live spend (`2aed5599...`):**
  - Pinned `013` (`b1ad0a55`): `export_ai_spend()` succeeded (`added=0`).
  - Repaired `009` (`34015743`): `export_ai_spend()` **FAILED** with `GuardError: ai_spend receipt identity collision` (because `HOS:013:P05:08a_wallace_opens_origin:t1` is `SESSION_BLOCKED` with `amount=0`, colliding with the existing `amount=100` `flow:spend:...` row already offset by `flow:reversal:...` `-100` in `ledger.jsonl`).
  - Repaired `010` (`32c0ef6b`): `export_ai_spend()` **FAILED** with `GuardError: ai_spend receipt identity collision`.
  - Against a temporary copy of live account + empty spend file: `013` wrote `256` rows (skipping `HOS:013:P05:08a_wallace_opens_origin:t1`); both `009` and `010` wrote `258` rows, spuriously emitting `('flow:read:HOS:013:P05:08a_wallace_opens_origin:t1', None)` and `('flow:spend:HOS:013:P05:08a_wallace_opens_origin:t1', 0)`.
- **Why PR #916 tests missed it:** `readers.py:replay()` only invokes `obj.snapshot()`, and `tests/test_j4682_flow_compatibility.py` never runs `export_ai_spend()`.
- **Required fix:** Update `export_ai_spend()` in 009 and 010 to skip `"SESSION_BLOCKED"` alongside `"POLICY_REFUSED"` and `"GENERATION_FAILED"` (and match 013's `session_blocked` reversal export logic), plus add regression tests covering `export_ai_spend()` across 009, 010, and 013 on temporary copies of both real ledgers and empty/synthetic spend files.

### 2. `readers.py` process scan self-matches real `guarded_apply.py` CLI invocations (Reproduced)

- **Where:** `jobs/reviews/J4682/readers.py` lines 401–411.
- **Root cause:** `inventory()` runs `ps -axo pid=,comm=,args=` and flags every matching line containing `'_mint_flow_'`, `'hybrid_runner'`, `'old011runner'`, or `'flow/shared'` without excluding its own process (`os.getpid()`).
- **Independently reproduced:** Running `python3` with `--state /tmp/fake/flow/shared` in `argv` caused `readers.inventory(b"", b"", roots=[])` to return 2 `"possible Flow writer"` entries (itself / parent shell), which makes `require_compatible()` refuse every real CLI dry-run or apply against `/Users/benjaminoats/_desk/state/flow/shared`.
- **Why PR #916 tests missed it:** `tests/test_j4682_flow_compatibility.py` always injects a mocked `deployment` lambda into `guard.execute(...)` and never exercises `guarded_apply.py` via CLI or real `readers.inventory()` against a `.../flow/shared` path.
- **Required fix:** Filter out `os.getpid()` cleanly (and verify open file descriptors / exact executable rather than flagging the tool's own `--state` argument) and add a subprocess CLI dry-run test with a temporary `.../flow/shared` state path.

### 3. `guarded_apply.py` lock symlink-aliasing, destination checks, and non-binding `--approval` (Reproduced)

- **Symlink lock-path aliasing (`guarded_apply.py` line 255 — reproduced):** `WriterLock(spend.with_name(spend.name + '.lock'))` does not call `spend.resolve()` first. Both pinned `013` (`export_ai_spend` line 1237) and OWB `scripts/ai_spend.py` (lines 290–295) resolve aliases before locking so symlinks cannot bypass writer serialization. In an independent temp-copy test, holding `real_dir/ledger.jsonl.lock` blocked `execute(..., spend_real)` as expected, but passing a symlink `link_dir/ledger.jsonl -> real_dir/ledger.jsonl` **bypassed the live target lock** and created a separate `link_dir/ledger.jsonl.lock`.
- **Missing destination & aliasing checks:** `guarded_apply.py` does not check `spend.resolve() != account.path.resolve()` or `runner.require_active_spend_destination(spend)` (mitigated partly by `plan['spend_before']` hash-pinning, but still weaker than `013`'s destination guard).
- **Non-binding `--approval` CLI argument (`guarded_apply.py` lines 296–300):** CLI checks only `if args.apply and not args.approval:` (accepting whitespace `"   "` or any arbitrary string), never passes the reference into `execute()`, never includes it in the JSON receipt, and `execute(..., apply=True)` enforces no approval reference programmatically.
- **Unpinned `PROPOSAL_SHA` in wrapper source:** `RUNNER_SHA` is hardcoded in `guarded_apply.py` (line 186), whereas `PROPOSAL` (`jobs/reviews/J4656/proposal.py`) is checked only against `plan['proposal_sha256']`. Hardcoding `PROPOSAL_SHA = 'f8b8d51599c6c883bab9af50b39052ee402ddd2b367515c8047488d24534e185'` alongside `RUNNER_SHA` closes plan/code drift.

---

## Structural & Operational Limitations (Must Be Addressed Before Any Guarded Apply)

1. **Structural self-deadlock in `readers.py` / `require_compatible()` (`890` unresolved consumers):**
   - `readers.py` line 390 flags every file containing `b'SharedFlowAccounting'`, `b'account.jsonl'`, or `b'shared_flow_state_dir'` without a local `class SharedFlowAccounting` as `REFUSE('no unique local SharedFlowAccounting implementation')`, and `require_compatible()` fails if any row is not `OK`.
   - Independent breakdown of the `890` unresolved rows in `INVENTORY.json`:
     - `386` unit tests
     - `189` `02_Video-Projects` non-class runners/tools (11 unique relative paths: `008/.../J2598/runner.py`, `008/.../_mint_j2241_retakes.py`, `009/.../_mint_hos_009_thumbs_flow_v01.py`, `010/.../_mint_flow_r1_r6_plates_j2271.py`, `011/.../hybrid_runner_v01.py`, `011/.../hybrid_runner_v02.py`, `011/.../prepare_hybrid_v01.py`, `013/.../_mint_flow_v01_retake1.py`, `013/.../_mint_flow_v01_retake2.py`, `013/.../_mint_flow_v01_retake3.py`, `013/.../test_mint_flow_v01_retake3.py`)
     - `39` `jobs/reviews` files — **including J4682's own 3 files** (`guarded_apply.py`, `readers.py`, `test_j4682_flow_compatibility.py`)
     - `276` other scripts/tools across local roots and worktrees.
   - Because J4682's own files and static test files are lumped into the same failing bucket with no resolution path, `guarded_apply.py` cannot pass `require_compatible(inventory(...))` even after every incompatible copy and missing worktree is resolved. A separate reviewed deployment/apply design must distinguish and verify dynamic-loader targets (`hybrid_runner_v02.py` -> pinned 013; `J2598/runner.py` & `_mint_j2241_retakes.py` -> repaired 009; `_mint_flow_r1_r6_plates_j2271.py` -> repaired 010) from non-writer tests/review tools.
2. **Measured filesystem boundary (NOT proof of global absence or full dynamic-import resolution):**
   - `ROOTS` scans only `~/YouTube`, `~/_desk`, `/private/tmp`, `/Volumes/MiniWork`, plus `git worktree list --porcelain` of immediate `.git` subdirs under `~/YouTube` (verified: 43 HOS, 110 OWB, 29 WW2, 1 studio worktrees).
   - Explicitly NOT covered: unregistered copies on `/Volumes/data`, `~/Desktop`, `~/Downloads`, `/var/tmp`, `~/Library/LaunchAgents` (independently spot-checked here: 0 matching plists), excluded directory names (`.Trash`, `.cache`, `.git`, `.venv`, `__pycache__`, `node_modules`, `venv`), symlink targets (`followlinks=False`), extensionless shebang scripts, `.pyw`, `.zsh`, `.bash`, and scripts that construct paths or import modules dynamically without literal `SharedFlowAccounting` / `account.jsonl` / `shared_flow_state_dir` bytes.
   - Confirmed missing registered worktree: `/Volumes/data/mac-mini-archive/mini-tmp-scratch/J3763_hos_wt` (`locked initializing` in HOS `git worktree list`, absent on disk -> `coverage_complete=False`).
3. **Process scan boundary:** Substring matching on `ps -axo pid=,comm=,args=` cannot detect arbitrary renamed Python writers or inline `python3 -c` writers omitting those tokens. Independent `lsof` on live `account.jsonl` showed `0` open handles and non-self `ps` showed `0` matching processes at review time.
4. **AST `exec()` in `readers.py:reader()`:** Compiling and executing `ClassDef` nodes from arbitrary files under `/private/tmp` executes class-body statements and default argument expressions during `inventory()`. Low immediate risk on single-user Mini, but worth hardening before running against untrusted temp directories.
5. **Ephemeral real-copy test paths (`tests/test_j4682_flow_compatibility.py` lines 539–540):** Hardcodes `/private/tmp/j4682-account-copy.jsonl` and `/private/tmp/j4682-spend-copy.jsonl`. Both currently exist and match live hashes, so local tests ran all 9 cases, but they will vanish on reboot (silently skipping) or silently go stale if live ledgers later change.

---

## Independently Verified Passing Checks

- **Pinned HOS 013 unchanged:** `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` has 0 diff lines in PR #916 and remains byte-identical at `b1ad0a558f6bffeb366e9f6a6efe75548426e27e68f78b915c0fb5a4fe1466f0`.
- **Exact `session_blocked` replay parity (snapshot/parse only):** 009 (`34015743...`), 010 (`32c0ef6b...`), and pinned 013 (`b1ad0a55...`) produced identical replay results on:
  - Copy of live account (`e29594f7...`, 410 lines): `liability=100`, `pending=False` (`010 == 013` full dict; `009 == 013` on all shared core keys `reservations`, `charges`, `liability`, `pending`).
  - Copy of candidate account (`3b006532...`, 411 lines): `liability=0`, `pending=False`.
  - All 15 edge cases: valid `session_blocked`, cap return with occupied charge id, reuse of same id refused, unknown charge id, `PENDING`, `NOT_SUBMITTED`, after `POLICY_REFUSED`, already `posted`, duplicate `session_blocked`, `posted` after `session_blocked`, `policy_refused` after `session_blocked`, empty evidence, missing evidence, non-100 amount (`50`), and unknown event kind (`mystery`).
- **Transition plan & proof verification:** `TRANSITION_EXAMPLE.json` matched fresh `guard.prepare(actual, spend, at='2026-12-04T00:00:00+00:00', by='codex')` identically (`account_before=e29594f7...`, `account_after=3b006532...`, `spend_before=2aed5599...`, `spend_after=ea43c092...`).
- **Guarded wrapper core mechanics (temp copies):** Dry-run preserves bytes; exact before/after hash pinning; proof drift refuses; spend-only and unpinned-byte phases refuse; direct `writer.lock` and direct `spend.jsonl.lock` contention both refuse; simulated crash after account append recovers once on retry; completed-phase retry is idempotent.
- **Inventory & known-copy cross-check:** `INVENTORY.json` (991 rows: 5 OK both, 68 reject `session_blocked`, 28 reject `generation_failed`, 890 unresolved) matches `INCOMPATIBLE.md` (96 exact path matches). Known copies verified independently: `/private/tmp/J4550-stage` present, `/private/tmp/hos-j4638-prep` absent, `/private/tmp/old011runner.py` present at `0a30ce9a42d98ca5b750657d33054644479318209fa2c03de0dc6a0b6e154730`.
- **Test suites (re-run in detached worktree at `26835432`):**
  - `tests/test_j4682_flow_compatibility.py`: **9 OK** (including `test_real_account_copies`)
  - `tests/test_hos009_*.py`: **176 OK**
  - `tests/test_hos010_*.py`: **32 OK**
  - `tests/test_hos013_pass1_runner.py`: **55 OK**
  - `tests/test_flow_*.py`: **57 OK**
  - Full `tests/` discovery: **435 OK**
  - GitHub CI checks on PR #916 at `26835432`: `check`, `tests`, `atempo`, `no-media`, `no-desk-close` all `SUCCESS` (`reopen-desk` `SKIPPED`).
- **Privacy & live-ledger integrity:** Regex scan over all 1,613 added diff lines found `0` emails, `0` tokens/keys/passwords, `0` currency/payment figures, `0` IPs, `0` raw ledger lines, and `0` unexpected/sensitive paths in `INVENTORY.json`. Live account (`e29594f787f41d090cdc56348c7cf40981fdca760a7dfddc123d039b3bb595d1`) and live spend (`2aed5599c9c0ed49a9314b0347a575a27941b8705dd44b3744581e432d19b8ab`) remained byte-identical throughout.

---

## Next Step (Handoff)

- Hand to a **non-producer elected Chief** for the protected ruling on PR #916 (Codex produced PR #916 and must not approve its own work).
- Recommended path before any merge: rework PR #916 to fix Blocking Findings #1–#3 (009/010 `export_ai_spend` `SESSION_BLOCKED` handling + tests, `readers.py` self-PID exclusion + CLI test, `guarded_apply.py` resolved spend lock + destination/alias check + binding `--approval` + hardcoded `PROPOSAL_SHA`), followed by fresh non-producer review and non-producer Chief merge decision.
- A separate Chief deployment ruling (covering the 96 incompatible copies, missing `J3763_hos_wt` worktree registration, and dynamic-consumer resolution policy) and separate guarded-apply job remain required before any live write.
- Holds preserved unchanged: `J4659`, `J4653`, `J4639`, `J4640`, `J4679`.
