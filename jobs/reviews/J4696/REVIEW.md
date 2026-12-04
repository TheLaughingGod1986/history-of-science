# J4696 — Independent Mini Verification Completing J4689 Review of HOS PR #916

- **Reviewed PR:** https://github.com/TheLaughingGod1986/history-of-science/pull/916
- **Reviewed head:** `faf8f708caf377abc9986b407f7ca1541672b0de` (`codex/j4682-flow-guards`, base `main` at `5d5d893438fdae20ada90c692c83be778509afeb`)
- **Delta since MacBook audit (PR #918):** `0` commits (PR #916 head unchanged at `faf8f708caf377abc9986b407f7ca1541672b0de`)
- **Producers:** `codex` (J4682, `26835432`) and `claudecode` (J4688, `75a87051`, `faf8f708`)
- **Prior review references:**
  - Gemini J4683 initial FIX review: HOS PR #917 (`c62358f9b9ce424ead847c9b9feb81f0303fd0ee`)
  - MacBook J4689 code audit: HOS PR #918 (`b1910bba4762d5628da54b4cb487b0bec3e10f3d`, `jobs/reviews/J4689/REVIEW.md` and `EVIDENCE.json`)
- **Independent reviewer:** `gemini` (Mac Mini specialist worker; non-producer; advisory only)
- **Date:** 2026-12-04 UTC
- **Advisory verdict for exact head `faf8f708caf377abc9986b407f7ca1541672b0de`:** **KEEP** (advisory; hand back to an **elected non-producer Chief** for the protected merge/code decision; neither `codex` nor `claudecode` may approve or merge PR #916).

---

## Executive Summary

This Mini-only run completes the remaining verification gates left parked by MacBook audit PR #918 (`b1910bba`) for J4689:

1. **Real-copy verification (`review_check.py`) PASS:** Executed at exact head `faf8f708` in a clean detached worktree against explicitly supplied copies of current Mini `account.jsonl` and `ai_spend/ledger.jsonl`. Result: **27/27 tests PASS, 0 skips, `ok: true`, `live_sources_unchanged: true`** (plus **371/371 PASS** across the 009, 010, 011, 013, and Flow regression suites on the Mini).
2. **`REGISTRY.json` 33/33 audit COMPLETE:** Independently verified all `33/33` hashes and static facts on disk (`0` missing, `0` mismatches), including full line-by-line semantic inspection of both `/Volumes/MiniWork/scratch/j4518-repair/` files (`9eead9cb...` verified `read_only_test`; `18a949a0...` verified `dynamic_consumer` resolving to blocking `incompatible_consumer`).
3. **Explicit adjudication of PR #918 section 5 process guard misses — ACCEPTED WITHIN DOCUMENTED BOUNDARY:** Both edge cases were independently reproduced on temporary paths, measured against all `358/358` real Flow consumers in `INVENTORY.json` (`100%` contain `SharedFlowAccounting`), and assessed against `WriterLock`, deployment coverage, and J4688's requirement. Neither violates J4688's guard for real concurrent/renamed writers or permits a live race by any studio Flow writer.
4. **Pinned 013, ownership/privacy, CI, and deployment refusal CONFIRMED:** Pinned 013 remains byte-identical at `b1ad0a55`, PR #916 CI is all green, privacy scan is clean (`0` hits across `2,641` added lines), and actual deployment remains refused on both `coverage_complete: false` and `329` blocking readers. No deployment approval is granted or invented.

Nothing was merged, deployed, applied, deleted, generated, purchased, uploaded, or scheduled. All holds (`J4682`, `J4659`, `J4653`, `J4639`, `J4640`, `J4679`, `J4689`) remain intact.

---

## 1. Real-Copy `review_check.py` Receipt (Exact Head `faf8f708`)

Executed in a clean detached worktree (`/private/tmp/J4696-pr916-audit`, removed after verification) at `faf8f708caf377abc9986b407f7ca1541672b0de`:

```bash
python3 jobs/reviews/J4682/review_check.py \
  --account ~/_desk/state/flow/shared/account.jsonl \
  --spend ~/YouTube/orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl
```

Observed receipt (no raw ledger contents recorded):
- **Tests:** `Ran 27 tests in 14.158s — OK` (`0` skips, `0` failures)
- **`ok`:** `true`
- **`live_sources_unchanged`:** `true`
- **`account_sha256`:** `e29594f787f41d090cdc56348c7cf40981fdca760a7dfddc123d039b3bb595d1`
- **`spend_sha256`:** `2aed5599c9c0ed49a9314b0347a575a27941b8705dd44b3744581e432d19b8ab`
- **`captured_at`:** `2026-12-04T02:12:32.408335+00:00`

Focused Mini regression suites re-run at `faf8f708` (all read-only on live state):
- `tests/test_hos009_*.py`: `176 OK` (`6.632s`)
- `tests/test_hos010_*.py`: `32 OK` (`14.215s`)
- `tests/test_hos011_*.py`: `51 OK` (`0.236s`)
- `tests/test_hos013_*.py`: `55 OK` (`5.246s`)
- `tests/test_flow_*.py`: `57 OK` (`1.189s`)
- **Total focused Mini suites (including `review_check.py`):** `398/398 OK`, `0` skips, `0` failures.

---

## 2. Independent 33/33 `REGISTRY.json` & `j4518-repair` Scratch Audit

All `33/33` entries in `jobs/reviews/J4682/REGISTRY.json` (`bdf61d9e735d5eb849fa654f5f932ce9edc76d3ab9964554702b5ab0dbb924b1`) were independently hash- and `static_facts`-verified on disk (`33/33` matched, `0` missing, `0` mismatches).

Line-by-line semantic inspection of the two unpushed local Mini worktree files under `/Volumes/MiniWork/scratch/j4518-repair` (clean working tree at local unpushed branch `codex/j4518-repair`, commit `d905cf28ae230657fa1c9252157c510a3406e598`):

1. **`test_mint_flow_v01_retake3.py` (428 lines)**
   - **Verified SHA-256:** `9eead9cb415df856c1911c1daa9f74f7aede9d9274b12e68d3ca4c4bbf2ca53b` (matches `REGISTRY.json`).
   - **Registry entry:** `class: "read_only_test"`, `reviewed_findings: []`.
   - **`static_facts`:** `code_marker=True, dynamic_import=True, flow_import=True, bare_account=False, home=False, test=True` (matches `reviewed_findings: []`).
   - **Semantic audit:** Every test constructing `SharedFlowAccounting(...)` passes `self.state / 'shared'` inside `tempfile.TemporaryDirectory()` (lines 82, 129, 141, 149, 244, 251, 261, 270, 292, 345); `test_submission_audit_precedes_delivery_and_preserves_raw` patches `t4.p1.canonical_spend_ledger` to `self.state / 'spend.jsonl'` (line 346); `test_no_arm_without_independent_runner_review` clears `os.environ` so `t4.run()` immediately raises `GuardError('submit not armed')` before touching disk or accounting (lines 159–160); `test_dry_run_never_create` (line 116) and `test_recovery_reports_torn_records_and_partial_artifacts` (line 214) call `t4.dry_run()` / `t4.recover()`, which invoke `p1.SharedFlowAccounting.peek_readonly()` — verified in sibling `5ed943a0` (lines 1074–1080) to only `read_bytes()` without acquiring `writer.lock` or writing any byte (and identical in structure to `main`'s already-audited `test_mint_flow_v01_retake3.py`).
   - **Acceptance:** `read_only_test` classification is semantically accurate.

2. **`_mint_flow_v01_retake3.py` (431 lines)**
   - **Verified SHA-256:** `18a949a0e232ef188c1a9ae87d9946068a64cfe27c53093f7c0a4e62f5bb7157` (matches `REGISTRY.json`).
   - **Registry entry:** `class: "dynamic_consumer"`, `dependencies: ["02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py"]`.
   - **Semantic audit:** Dynamically loads `SharedFlowAccounting` exclusively from `HERE / '_mint_flow_v01_pass1.py'` (lines 17–20). Its only other repo imports (`04_Audio/tools/orbit_flow_veo_ui.py` and `02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py`, lines 337–340) were verified to contain zero Flow-account markers (`[]`). In `/Volumes/MiniWork/scratch/j4518-repair`, its sibling `_mint_flow_v01_pass1.py` has SHA-256 `5ed943a0341c2952baad79d9b4d7955cf7efe9e34a72e753b363ad3f9d3d5f43`, which fails both actual and candidate replay, so `readers.py` properly classifies this copy as **`incompatible_consumer` (BLOCKING)**.
   - **Acceptance:** `dynamic_consumer` classification and dependency declaration are semantically accurate and fail-closed.

---

## 3. Explicit Adjudication of the Two Process Guard Misses (PR #918 Section 5)

### Independent Temporary-Path Reproductions (at `faf8f708`)

Every probe ran against a temporary `.../state/flow/shared` and temporary `harness.py` (narrowed roots only; full `scan_processes()` and `guarded_apply.main()` executed):

| Case | Subprocess Invocation | `scan_processes` Hit | CLI `returncode` |
|---|---|---|---|
| **A1 (Miss #1)** | `python3 <tmp>/writer_noext` (no ext, no `#!`, contains `"account.jsonl"`, no `SharedFlowAccounting`, pre-open) | `[]` | `0` (not flagged) |
| **A2 (Miss #1)** | `python3 <tmp>/writer_noext_dir` (no ext, no `#!`, contains `"shared_flow_state_dir"`, no `SharedFlowAccounting`, pre-open) | `[]` | `0` (not flagged) |
| **A3 (Miss #1)** | `/bin/sh <tmp>/writer_sh_noext` (no ext, no `#!`, contains `account.jsonl`, pre-open) | `[]` | `0` (not flagged) |
| **A4 (Control)** | `python3 <tmp>/writer_noext_sfa` (no ext, no `#!`, contains `"SharedFlowAccounting"`) | `runs a script that opens the shared Flow account` | `1` (REFUSED) |
| **B1 (Miss #2)** | `python3 -c'"account.jsonl"\n...' <repo>/jobs/reviews/J4682/readers.py` (attached `-c` + decoy) | `[]` | `0` (not flagged) |
| **B3 (Miss #2)** | `python3 -uc'"account.jsonl"\n...' <repo>/jobs/reviews/J4682/readers.py` (attached `-uc` + decoy) | `[]` | `0` (not flagged) |
| **B4 (Miss #2)** | `python3 -c'"account.jsonl"\n...' <repo>/jobs/reviews/J4682/guarded_apply.py` (attached `-c` + decoy) | `[]` | `0` (not flagged) |
| **B2 (Control)** | `python3 -c '"account.jsonl"\n...' <repo>/jobs/reviews/J4682/readers.py` (spaced `-c` + decoy) | `command line names the shared Flow account` | `1` (REFUSED) |
| **B6 (Control)** | `python3 -c'"account.jsonl"\n...'` (attached `-c`, **no** decoy) | `command line names the shared Flow account` | caught |
| **B7 (Control)** | `python3 -c'"flow/shared"\n...'` (attached `-c`, **no** decoy) | `command line names the shared Flow account` | caught |

### Assessment Against J4688, `WriterLock`, and Deployment Coverage

**Adjudication: ACCEPTED WITHIN DOCUMENTED BOUNDARY (non-blocking for PR #916).**

Concrete evidence supporting acceptance rather than `FIX`:

1. **100% of real studio Flow writers are caught even when renamed, extensionless, and stripped of `#!`:**
   - Independent inspection of all `358` non-test/non-reference Flow consumers in `INVENTORY.json` (`344/344` currently on disk across all repos, worktrees, and scratch directories, plus all `14` copies from the since-removed `J4688-wt` worktree) confirmed **358/358 (100%) contain `SharedFlowAccounting`**.
   - Control `A4` proves that an extensionless, shebang-less copy of any real Flow writer is still caught by `MARKERS[:1]` (`readers.py:327`) and refused (`cli_rc=1`).
   - Thus J4688's requirement (*"while real concurrent/renamed writers still refuse"*) holds for every real Flow writer in the studio.
2. **`WriterLock` + deployment coverage prevent live races for all `SharedFlowAccounting` writers:**
   - `guarded_apply.py:159-160` holds both canonical `SharedFlowAccounting(state)` (`fcntl.flock` on canonical `writer.lock`) and canonical `WriterLock(spend_lock)` continuously across live-byte read, pure proof recomputation, full `inventory()` + `scan_processes()`, atomic append, and post-write readback.
   - Any concurrent `SharedFlowAccounting` writer either collides on `writer.lock` (refused), is caught pre-lock by `scan_processes()` via `SharedFlowAccounting` (refused), or runs only after `guarded_apply.py` releases `writer.lock` — at which point `require_compatible(inventory(...))` ensures every deployed reader in scope understands `generation_failed`.
3. **Why Miss #1 is within the documented coverage boundary:**
   - A writer that omits `SharedFlowAccounting` bypasses advisory `WriterLock`, so its safety depends on deployment inventory (any `.py`/`.sh`/`.ts`/`.js`/etc. copy under scanned roots blocks at rest as `unresolved`), shebang/marker inspection (any `#!` script is caught by `scan_processes`), command-line inspection, and `lsof` open-handle detection.
   - Miss #1 applies only to a **novel, hand-written, extensionless, shebang-less, non-`SharedFlowAccounting`** script whose command line does not mention `flow/shared` or `account.jsonl` and which has not yet opened `account.jsonl` or `writer.lock`. Limiting extensionless no-shebang files to `MARKERS[:1]` (`SharedFlowAccounting`) avoids false positives on extensionless text/log data files passed as arguments.
   - *Minor doc-precision note (non-blocking):* `REPORT.md` states *"Extensionless files ... are not inventoried at rest; a running one is examined by the process guard if it runs under a shell, Python, Node, Ruby or Perl."* In practice, an extensionless no-shebang shell script referencing `account.jsonl` (`A3`) is skipped by `MARKERS[:1]` until it opens a handle.
4. **Why Miss #2 is a same-UID adversarial decoy outside the single-user accident-guard threat model:**
   - Controls `B6` and `B7` prove that normal attached `-c` one-liners (`python3 -c'"account.jsonl"...'`, `python3 -c'"flow/shared"...'`) **are** caught.
   - Miss #2 triggers **only** when a caller deliberately combines attached `-c<code...>` (no whitespace after `-c`) **and** appends a hash-matched copy of PR #916's own `readers.py`, `guarded_apply.py`, or `review_check.py` as a dummy positional argument to spoof `readers.py:338`'s `own` exemption.
   - No real concurrent or renamed studio writer constructs that payload. Under the single-user Mac Mini threat model explicitly documented in `REPORT.md` (*"Coverage boundary"*), any deliberately evasive same-UID process could already bypass point-in-time string scanning via runtime string concatenation, a compiled binary, or starting after `scan_processes()` returns.
   - *Optional non-blocking follow-up:* If `readers.py` is touched in a later PR, changing `readers.py:311` from `\s-[A-Za-z]*c\s` to `\s-[A-Za-z]*c` closes the attached `-c` decoy in two characters without affecting `review_check.py`/`guarded_apply.py` invocations.

---

## 4. Pinned 013, Ownership, Privacy, CI & Deployment Refusal

- **Pinned HOS 013 unchanged:** `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` has `0` diff lines in PR #916 and remains byte-identical at `b1ad0a558f6bffeb366e9f6a6efe75548426e27e68f78b915c0fb5a4fe1466f0`.
- **Pinned J4656 spend proposal unchanged:** `jobs/reviews/J4656/proposal.py` remains byte-identical at `f8b8d51599c6c883bab9af50b39052ee402ddd2b367515c8047488d24534e185`.
- **PR #916 ownership / producer separation:** Commits `26835432` (`codex`, J4682) and `75a87051`, `faf8f708` (`claudecode`, J4688). Neither `codex` nor `claudecode` may supply independent review acceptance or the protected merge/code decision.
- **Privacy scan over PR #916 diff (`2,641` added lines):** `0` emails, `0` secrets/tokens, `0` IPv4 addresses, `0` currency amounts, `0` raw ledger lines.
- **PR #916 GitHub CI on `faf8f708`:** `atempo`, `check`, `no-desk-close`, `no-media`, `tests` all `SUCCESS` (`reopen-desk` `SKIPPED`).
- **Actual deployment remains refused (verified directly via `readers.require_compatible()`):**
  - As-recorded `INVENTORY.json`: **REFUSED** (`coverage_complete: false`, `missing root: /Volumes/data/mac-mini-archive/mini-tmp-scratch/J3763_hos_wt`).
  - With `coverage_complete` forced `True` and `errors=[]`: **REFUSED** (`incompatible or unresolved deployed account consumer` — `329` blocking rows: `142` `incompatible_consumer`, `98` `incompatible_implementation`, `89` `unresolved`).
  - With `readers` forced compatible (`[{'class': 'implementation'}]`): **REFUSED** (`coverage_complete: false`).
  - Read-only `scan_processes(state=~/_desk/state/flow/shared)` observed `0` active processes and left both live ledgers byte-identical (`e29594f7...`, `2aed5599...`).
  - **No deployment approval is invented or granted.** Separate Chief deployment ruling and separate J4659 guarded application remain required after any PR #916 merge.

---

## 5. Handoff to Non-Producer Elected Chief

- **Advisory recommendation on HOS PR #916 (`faf8f708caf377abc9986b407f7ca1541672b0de`):** **KEEP** (together with MacBook audit PR #918 `b1910bba`, this completes the independent J4689 rereview).
- **Protected decision routing:** Because both `codex` and `claudecode` produced PR #916, **neither `codex` nor `claudecode` may approve, merge, or close J4689/J4682 on PR #916**. Hand off to an **elected non-producer Chief** (`claude` upon reset, or a delegated/elected non-producer Chief per studio succession rules) for:
  1. Updating/closing `J4689` with the combined PR #918 + this J4696 evidence PR;
  2. The protected code/merge decision on HOS PR #916 (`faf8f708`);
  3. Separate subsequent rulings for deployment coverage (`329` blocking copies + missing `J3763_hos_wt` worktree registration) and `J4659` guarded application.
- **Preserved holds (unchanged):** `J4682`, `J4659`, `J4653`, `J4639`, `J4640`, `J4679`, `J4689`.
