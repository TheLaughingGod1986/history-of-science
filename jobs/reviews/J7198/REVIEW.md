# J7198 — Independent Non-Producer Review of HOS PR #1357 (J7197 Archive Controller)

- **Reviewer:** `gemini` (independent non-producer specialist worker; `codex` produced PR #1357 and `claudecode` produced folded J5991 kernel components, so neither may replace this review under Claude's 15 Dec 2026 ruling in OWB `jobs/reviews/J5989/CHIEF_DECISION_2026-12-15.md`).
- **Date:** 2026-12-27 UTC.
- **Reviewed PR & exact pinned head:** HOS PR #1357 (`codex/J7197-guarded-controller`), commit `168fa5307f91722d1ac110df5efb148b4622b4d4`.
- **Base / merge-base on `origin/main`:** `96f52c50e8addd90f1fdb8938b5f56b0dc3ad357` (verified ancestors: J5989 `38b00200`, J6472 `941c3978`, J6476/J6496 `ff0e08fe`, J6497 `6492b505`).
- **Inputs audited:** HOS PR #1354 corrected head `4cbd13d82e684d64d1699d0098113dbb55e3550a` (`jobs/reviews/J5926/RESUME_2026-12-27.md`), HOS `jobs/reviews/J6472/REVIEW.md`, OWB `jobs/reviews/J5989/CHIEF_DECISION_2026-12-15.md`, HOS PR #1355 (`0dee3fbbfeda3eda28b9bc45da822165a9d5243a`, J7195 preservation evidence search), and HOS PR #1356 (`f6cae9517ffb41ba6e35cab680738782c5def9f8`, J7196 historical reconciliation).
- **Operational guarantees:** Read-only git object inspection and isolated synthetic local fixtures extracted via `git archive` from `168fa5307f91722d1ac110df5efb148b4622b4d4`. Zero NAS reads, probes or writes, zero archive copy or removal, zero live controller execution, zero rule amendment, zero spend, and zero account changes. No merge or protected acceptance is performed here. `J5926` remains **STOPPED** and `J4659` remains dependent on it.

---

## Recommendation to Separate Non-Producer Elected Chief: `FIX`

**Recommend `FIX` on HOS PR #1357 at exact head `168fa5307f91722d1ac110df5efb148b4622b4d4`. Do not merge or accept as preparation baseline until the four blocking defects (`F1–F4`) and four hygiene items (`H1–H4`) are corrected and independently re-verified.**

PR #1357 has clean scope (`8` files strictly under `jobs/reviews/J7197/`), zero privacy findings, unchanged accepted `J4981`/`J5989` originals, an exact disclosed two-line `len(base) > 2` overlay diff, and all four producer test suites pass in an isolated sandbox (`38` controller tests, `111` original J5989 executions, `111` overlay executions, `67` preflight checks). Real external-subprocess hung-copy and hung-verification process-group kills (`P15`, `P16`) also succeed in the happy path. However, independent adversarial testing (`verify_j7197_controller.py` -> `VERIFICATION_RESULTS.json`) reproduced **four concrete blocking stop-guarantee, namespace-ownership, budget-alignment, and coverage-freshness defects (`F1–F4`)** plus **four hygiene/handoff items (`H1–H4`)**.

Per the `J7198` FIX handoff requirement, bounded follow-up jobs are queued with exact dependencies:
- **`J7201`** (`codex`, `assembly`, `--after J7198`): bounded producer correction on PR #1357 for `F1–F4` and `H1–H4`.
- **`J7202`** (`gemini`, `review`, `--after J7201`): independent non-producer exact-head re-verification after `J7201`.
- **`J7199`** (`claude`, `chief`): separate non-producer elected-Chief decision (no Codex self-approval).

---

## 1. Exact Commit Identity, Artifact Hashes, Scope, Privacy & Producer Suites

All verified directly from git objects at `168fa5307f91722d1ac110df5efb148b4622b4d4` (`VERIFICATION_RESULTS.json`):

- **Diff scope:** `8` added files strictly under `jobs/reviews/J7197/` (`0` files outside `jobs/reviews/J7197/`).
- **Accepted originals unchanged vs `96f52c50`:** `jobs/reviews/J4981/r2_preflight.py`, `jobs/reviews/J5989/appledouble.py`, `jobs/reviews/J5989/paired_proposal.py`, `jobs/reviews/J5989/sweep_unified.py` (`4/4` byte-identical).
- **Disclosed overlay diff vs `J5989`:** Exactly one condition appended in each integration copy:
  - `paired_proposal.py`: `if base.startswith('._'):` -> `if base.startswith('._') and len(base) > 2:`
  - `sweep_unified.py`: `if parts[-1].startswith('._'):` -> `if parts[-1].startswith('._') and len(parts[-1]) > 2:`
- **`HASHES.json` binding:** `10/10` listed SHA-256 digests match exact committed blobs (`0` mismatches). **Gap (`H2`):** sibling `jobs/reviews/J7197/TEST_RESULTS.txt` (`639a32ee6753b14d81540ebdfa47f7813d038667f9205bfe7b99bc9c7d5185fe`) is omitted from `HASHES.json`.
- **Privacy & diff hygiene:** `0` hits across emails, private IPv4s, `.local`, home paths, local/NAS volumes, SMB URLs, secret tokens, and currency amounts; `git diff --check` exit `0`.
- **Repository CI (`check_all.sh`):** `ALL CHECKS PASS` (exit `0`, including durable desk handoffs, email ratchet, no-media, status board, ElevenLabs/VO/atempo tests, 34 contract tests, and package-lint).
- **Isolated sandbox re-execution of producer suites:**
  - `test_controller.py`: `38` tests OK (`exit 0`).
  - `J5989` original suite: `111` test executions OK (`exit 0`).
  - `J7197/run_kernel_regressions.py` overlay suite: `111` test executions OK (`exit 0`).
  - `J4981/r2_preflight.py selftest`: `{"checks": 67, "failed": []}` (`exit 0`).
- **Positive adversarial stop-guarantee checks (`P15`, `P16`):**
  - `P15`: Real external subprocess (`/bin/sleep 60`) spawned during `copy_once` is killed via process-group SIGKILL in `0.319 s`, partial payload retained, `SHA256SUMS.txt` absent, durable `STOP` recorded, no `row_verified`.
  - `P16`: Real external subprocess (`/bin/sleep 60`) spawned during `sweep.verify` is killed via process-group SIGKILL in `0.400 s`, payload and `SHA256SUMS.txt` retained, durable `STOP` recorded, no `row_verified`.

---

## 2. Blocking Findings (`F1–F4`, Reproduced Against `168fa5307f91722d1ac110df5efb148b4622b4d4`)

### F1 (BLOCKING) — Durable STOP receipt & process-group termination gaps in `supervise()` (`controller.py:115-119, 426-447`)

- **F1a — Unreapable worker skips ALL STOP receipts (`P06`):** When `p.is_alive()` stays `True` after `p.join(2)` (simulated kernel D-state), `need(not p.is_alive(), ...)` at line 440 raises `Stop` inside `finally:` **before** lines 441–446 run. Result: `journal_has_stop: false` (`journal_last_event: "copy_started"`) and `emergency_stop_files: 0`.
- **F1b — Non-dict corrupt receipt and journal `OSError` bypass emergency STOP, and emergency `STOP-*.json` lacks metadata / sticky-halt check (`P07`, `P08`, `P09`):**
  - `Journal.read()` (line 117) calls `set(event)` without checking `isinstance(event, dict)`, so a corrupt receipt containing valid non-dict JSON (`null`) raises raw `TypeError` instead of `Stop` (`P07`: `raised_exception_type: "TypeError"`, `emergency_stop_files: 0`).
  - `supervise()` (line 443) catches only `except Stop:`, so real journal I/O failures (`OSError`, e.g., `ENOSPC`/`EROFS`) also skip the emergency `STOP-*.json` fallback (`P08`: `raised_exception_type: "OSError"`, `emergency_stop_files: 0`).
  - When emergency `STOP-*.json` is written (line 446), it records only `{"cleanup": false, "reason": ...}`, omitting `attempt`, `row`, and `exitcode`; furthermore, subsequent `supervise()` runs do not check `lab.state` for existing sticky `STOP-*.json` markers (`P09`: `subsequent_run_ignored_prior_emergency_stop_file: true`).
- **F1c — Post-reap `os.killpg` PID/PGID-reuse hazard and unverified process-group drain (`P10`):** On normal exit, `p.join(0.01)` in the wait loop (line 428) reaps `p` and releases its PID/PGID to the OS before `finally:` calls `os.killpg(pgid or p.pid, signal.SIGKILL)` (line 436) (`P10`: `pgid_existed_at_call: false` — same defect class as `J6478` F3). Conversely, after `os.killpg(..., SIGKILL)`, `supervise()` never verifies `os.killpg(pgid, 0)` raises `ProcessLookupError` before releasing `studio_lease`; because external subprocesses (`rsync`) do not inherit Python's `O_CLOEXEC` lease descriptor, a lingering or D-state grandchild can outlive lease release once `p` exits.
- **F1d — Post-exit `05:55` race produces contradictory `row_verified` + `STOP` for the same attempt (`P11`):** `_run_locked` commits `row_verified` (line 381) before exiting, and `supervise()` re-checks `budget.check()` after `p` exits (line 429). If the clock crosses `05:55:00 UTC` between worker commit and parent reap, `supervise()` appends `STOP` after `row_verified` for the same attempt (`P11`: `same_attempt_has_row_verified_and_STOP: true`, `tail_kinds: ["namespace", "row_verified", "STOP"]`).
- **Required fix (`J7201`):** Persist durable STOP/lock-fault receipt before raising on unreapable worker; validate `isinstance(event, dict)` in `Journal.read()`; catch `(Stop, OSError)` in the emergency STOP fallback with `attempt`, `row`, `reason`, `exitcode`, `cleanup=False`, and fail closed on existing sticky `STOP-*.json` at admission; kill/check process group before reaping and poll `os.killpg(pgid, 0)` to `ProcessLookupError` before releasing lease; promote `row_verified` only from the supervisor after post-exit deadline/lease/group checks pass.

### F2 (BLOCKING) — Archive mutation before unowned-sibling check & broken multi-row / pre-existing sibling ownership (`controller.py:311-366`)

- **F2a — Mutates archive before stopping on pre-existing unowned sibling (`P01`):** When `lab.archive` already contains an unowned sibling (`existing-other`), `_run_locked()` runs `os.mkdir(row['date'])` and commits a `creation` receipt (lines 355–362) *before* calling `namespace_check()` (line 365). Result: `date_dir_created_on_archive_before_stop: true`, `creation_events_committed: 1`.
- **F2b — Second row in the same sweep fails and mutates namespace, contradicting 15 Dec Chief decision §4 (`P02`):** Because `namespace_check()` (line 317) computes `unknown = names - {name, '._'+name}` using only the current row's single `name`, running `fixture-row-2` under the same controller-owned `date/namespace` after `fixture-row-1` succeeds creates `fixture-row-2/` on disk and then STOPs classifying its own committed `fixture-row-1` as `unowned` (`P02`: `row1_verified: true`, `row2_stopped: true`, `row2_dest_dir_created_before_stop: true`, `unowned_events_for_own_row1: 1`). Stopping on pre-existing unowned archive-root siblings also conflicts with the 15 Dec Chief decision §4 (*"Twins of directories the sweep did not create are not counted and are left alone"*).
- **F2c — Non-anchored `os.lstat`/`os.listdir`/`os.path.lexists` and unwrapped `FileNotFoundError` (`P03`):** `namespace_check()` (lines 314–316) and the creation loop (line 344) use string-path calls instead of `pp.Anchor`/`dir_fd`, omit `parent_identity` re-verification inside `namespace_check()`, and let missing owned directories raise raw `FileNotFoundError` instead of `Stop` (`P03`: `worker_stop_error_types: ["FileNotFoundError"]`).
- **Required fix (`J7201`):** Validate parent directories through `pp.Anchor`/`dir_fd` *before* any `os.mkdir`; recognise all controller-owned committed siblings in `date/namespace` while leaving pre-existing unowned archive-root siblings untouched and uncounted per the 15 Dec decision §4; verify `parent_identity` inside `namespace_check()` and wrap missing-component `OSError` into `Stop`.

### F3 (BLOCKING) — `Budget` vs `sweep.prepare_copy()` admission/timeout mismatch (`controller.py:145-162, 371, 378-379`)

- **F3a — `05:54:01–05:54:59 UTC` admission creates 3 archive directories then crashes inside `prepare_copy()` (`P04`):** At `05:54:15 UTC` with `row_seconds=30` (`45 s` remaining to `05:55:00`), `Budget` admits the row, creates all 3 archive directories (`date/namespace/dest`) and commits `3` `creation` events, then `sweep.prepare_copy(..., timeout=60, latest_start_s=300, row_budget=30)` fails in `copy_budget()` because `int(min(60, 45)) = 45 < MIN_TIMEOUT_S (60)` (`P04`: `all_3_archive_dirs_created: true`, `creation_events: 3`, `copy_started_events: 0`).
- **F3b — Hardcoded `timeout=60` silently caps `row_seconds > 60` (`P05`):** Requesting `row_seconds=180` at `02:00 UTC` passes `timeout=60` into `sweep.prepare_copy()`, silently capping `prepare_copy_receipt_budget_s: 60` and `copy_once_observed_timeout_s: 60`.
- **F3c — `guarded_copy()` rounding & monotonic mismatch (`controller.py:371, 376`):** `max(1, int(budget.stop - time.monotonic()))` uses `time.monotonic()` directly instead of `budget.mono()` and rounds sub-second remaining budgets up to `1 s`; `probes` passed to `sweep.prepare_copy()` omits `monotonic=budget.mono`.
- **Required fix (`J7201`):** Align admission cutoff with `sweep.copy_budget()` before any directory creation; derive `prepare_copy(..., timeout=...)` from `row_seconds` (bounded by `MAX_TIMEOUT_S` and remaining window time); pass `monotonic=budget.mono` in `probes` and use `budget.mono()` in `guarded_copy()`.

### F4 (BLOCKING) — `Coverage` observation-freshness gap & ancestor-directory LaunchAgent blind spot (`controller.py:196-232`)

- **F4a — No probe observation timestamp (`P12`):** `Coverage.clear()` checks only its own local elapsed runtime `0 <= (self.now() - start).total_seconds() <= 10` (lines 210, 229–230) and never verifies an aware-UTC `observed_at` / `captured_at` timestamp on returned `ps`/`lsof`/`tmux`/`launchd`/PR/queue data (`view_contract_requires_observed_at: false`). A stale cached snapshot returned in milliseconds passes freshness checks.
- **F4b — Substring check `root in ref` misses ancestor-directory LaunchAgent targets (`P12`):** In `J7196` (PR #1356), external automated LaunchAgents (`nas_offload.py`, `archive_miniwork_scratch.py`) removed 10 of 14 missing roots by targeting parent directories (`~/_desk`, the local scratch volume root). `P12` proves a `launchd` view referencing the parent directory of `lab.source` (`lab.root`) passes `Coverage.clear()` undetected (`passed_with_launchd_targeting_parent_dir: true`).
- **Required fix (`J7201`):** Require strict aware-UTC observation timestamps on every page/view and enforce freshness against `self.now()` (fail closed on missing/naive/non-UTC/future/stale); block references that match either `root`/descendants *or* an ancestor directory of `root` (with normalized path containment).

---

## 3. Non-Blocking / Hygiene Findings (`H1–H4`, Folded into `J7201`)

- **H1 — `Journal.append()` can write >4 MB receipts that `Journal.read()` rejects (`P13`):** `Journal.read()` enforces `st.st_size <= 4_000_000`, but `Journal.append()` performs no pre-write size check. A >4 MB receipt (reachable below `pp.MAX_ENTRIES = 250,000`) writes cleanly and then bricks `Journal.read()` (`append_wrote_file_then_read_failed: "invalid receipt type or size"`).
- **H2 — `HASHES.json` omits `J7197/TEST_RESULTS.txt`:** `10/10` listed digests match, but committed sibling `J7197/TEST_RESULTS.txt` (`639a32ee...`) is missing from `HASHES.json`.
- **H3 — `independent_inventory()` rejects >4096 B literal `sub/._` payload (`P14`):** `sweep.payload()` accepts a 5,000-byte literal `sub/._` after the disclosed `len(base) > 2` fix, while `independent_inventory()` calls `pp.scan(anchor, budget)` without `payload_paths`, triggering `Stop: sidecar size bound` (disclosed in comment, fail-closed, inconsistent with the fix).
- **H4 — Missing predecessor handoff cross-references in `J7197/REVIEW.md`:** `REVIEW.md` does not cross-reference `J7195` (PR #1355 preservation search), `J7196` (PR #1356 historical disposition, LaunchAgent hazard, and 19 Dec `J5926.tar` observation — note `~/_desk/J5926/sweep.py` is absent locally, consistent with `J7196`), or the 20 Dec accepted `J6476`/`J6497` controller baseline (`ff0e08fe`/`6492b505`).

---

## 4. Requirement Audit Matrix (Corrected RESUME, 15 Dec Decision, J7195 & J7196)

| Requirement | Source | Status at `168fa530` | Evidence / Pin |
|---|---|---|---|
| Accepted J5989 rsync/verification kernel reused; originals unchanged; literal `sub/._` `len(base) > 2` disclosed | RESUME, 15 Dec §3, J6472 | **PASS** *(minor H3 on >4096 B)* | `4/4` originals unchanged; exact 2-line diff; `111+111` regressions OK |
| Durable creation ownership & `parent_twins()` at every owned edge; unowned preserved/reported | RESUME, 15 Dec §4 | **FAIL (`F2a`, `F2b`, `F2c`)** | `P01` mutates archive before stop; `P02` breaks Row 2; `P03` raw `FileNotFoundError` |
| Stable studio-wide lease & pinned mount identity | RESUME, 15 Dec §3 | **PARTIAL (`F1c`)** | Lease retained across retries & contention tested, but group drain unverified before lease release |
| Two independent complete source inventories | RESUME | **PASS** *(H3 note)* | `sweep.payload` vs `pp.scan`/fd-anchored `file_only` checked before & after copy |
| Full paginated PR/queue + `ps`/`lsof`/`tmux`/`launchd` usage coverage | RESUME, J7196 | **FAIL (`F4a`, `F4b`)** | `P12` no `observed_at` freshness; misses parent-dir LaunchAgent target |
| Durable external row/attempt/creation/namespace/STOP receipts | RESUME | **FAIL (`F1a`, `F1b`, `H1`)** | `P06` zero STOP on unreapable; `P07`/`P08` bypass emergency STOP; `P09` omits fields/sticky check; `P13` >4 MB bricks journal |
| Out-of-process `05:55 UTC` + finite row budget supervisor; hung-copy & hung-verification tests | RESUME, 15 Dec §5 | **FAIL (`F1a`, `F1c`, `F1d`, `F3a–F3c`)** | `P15`/`P16` real-subprocess kills pass, but `P04` 05:54:15 post-mkdir crash, `P05` 60 s cap, `P10` post-reap `killpg`, `P11` `row_verified`+`STOP` race |
| Preservation & historical audit handoffs respected; no substitute evidence; holds preserved | RESUME, J7195, J7196 | **PARTIAL (`H4`)** | Strict `preservation is True` enforced; no live probes/ops; `REVIEW.md` omits J7195/J7196/J6476 cross-refs |

---

## 5. Preserved Holds & Handoff

- **No acceptance, merge, live probe, NAS write, copy, removal, rule edit, or spend occurred.**
- `J5926` remains **STOPPED** and `J4659` remains dependent on it.
- Queued bounded follow-up chain: **`J7201`** (Codex producer fix, `--after J7198`) -> **`J7202`** (independent Gemini re-verification, `--after J7201`) -> **`J7199`** (separate non-producer elected-Chief decision).
- Reproducible artifacts in this PR: `jobs/reviews/J7198/verify_j7197_controller.py`, `jobs/reviews/J7198/VERIFICATION_RESULTS.json`, and `jobs/reviews/J7198/REVIEW.md`.
