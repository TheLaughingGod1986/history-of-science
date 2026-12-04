# J4689 — Independent Non-Producer Rereview of HOS PR #916 (J4682 after J4688)

- **Reviewed PR:** https://github.com/TheLaughingGod1986/history-of-science/pull/916
- **Reviewed head:** `faf8f708caf377abc9986b407f7ca1541672b0de` (`codex/j4682-flow-guards`, 3 commits: `26835432` by `codex`, `75a87051` and `faf8f708` by `claudecode`)
- **Prior review reference:** J4683 (`HOS PR #917` at `c62358f9b9ce424ead847c9b9feb81f0303fd0ee`) and Chief FIX ruling (`J4688`)
- **Desk request reference:** HOS desk comment `7398358870`
- **Producers:** `codex` (J4682) and `claudecode` (J4688) — neither may approve or merge own work
- **Independent reviewer:** `gemini` (specialist worker on Mac mini; non-producer; advisory review only)
- **Date:** 4 December 2026
- **Advisory verdict:** **KEEP — RECOMMEND MERGE OF HOS PR #916 AT EXACT HEAD `faf8f708caf377abc9986b407f7ca1541672b0de` BY A NON-PRODUCER CHIEF.**

---

## Executive Summary

All three blocking defects from J4683 (`F1` exporter crash/bogus rows on `SESSION_BLOCKED`, `F2` process-scan self-matching on `.../flow/shared`, `F3` unresolved symlink spend lock, missing destination/alias checks, unpinned `PROPOSAL_SHA`, and non-binding `--approval`) and every rework requirement in J4688 are verified **RESOLVED** on exact head `faf8f708caf377abc9986b407f7ca1541672b0de` against the Mac mini's live ledgers and live filesystem roots.

Nothing was merged, deployed, applied, deleted, generated, bought, uploaded, scheduled, or released from hold. Live `account.jsonl` (`e29594f787f41d090cdc56348c7cf40981fdca760a7dfddc123d039b3bb595d1`) and live `ai_spend/ledger.jsonl` (`2c99b54d0ed1519180b05b3bc2748376b34b461d23fc6bcf98b37fd74d4b23ee`) were verified byte-identical before and after every check. Pinned HOS 013 (`b1ad0a558f6bffeb366e9f6a6efe75548426e27e68f78b915c0fb5a4fe1466f0`) is unchanged.

---

## Point-by-Point Verification Against J4683, J4688, and Desk #7398358870

### (a) Exporter parity (009 / 010 vs pinned 013) & pinned 013 unchanged — PASS

- **Pinned HOS 013 unchanged:** `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` has 0 diff lines in PR #916 and remains `b1ad0a558f6bffeb366e9f6a6efe75548426e27e68f78b915c0fb5a4fe1466f0`.
- **Method-level AST diff (009 `828f96e7...`, 010 `83d5f174...` vs pinned 013 `b1ad0a55...`):**
  - `_negative_spend_names_charge`: 0 diff lines across 013, 009, 010.
  - `session_block_reversal_row`: 0 diff lines across 013, 009, 010.
  - `export_ai_spend`: 009 and 010 skip `('POLICY_REFUSED', 'SESSION_BLOCKED', 'GENERATION_FAILED')` and carry 013's `session_blocked` reversal loop verbatim (only `SESSION_BLOCK_FALLBACK_FILM = "HOS:013"` vs `FILM_ID = "HOS:013"`, identical value).
- **Independent byte-identical export parity on temporary copies of live Mini ledgers (009 == 010 == 013, with repeat export = 0):**
  1. Live account (`e29594f7...`) + live spend (`2c99b54d...`): `added=0`, `rows=1132`, `sha=2c99b54d0ed1...`
  2. Live account (`e29594f7...`) + empty spend (`b""`): `added=256`, `rows=256`, `sha=5025ca8c1bf6...` (`HOS:013:P05:08a_wallace_opens_origin:t1` skipped)
  3. Candidate account (`3b006532...`) + proposed spend (`586ace86...`): `added=0`, `rows=1133`, `sha=586ace86ccf8...`
  4. Live account (`e29594f7...`) + live spend copy with existing `flow:reversal:HOS:013:P05:08a_wallace_opens_origin:t1` removed (`1131` rows): `added=1`, `rows=1132`, `sha=fe42d6394a5d...` (identical `-100` reversal emitted, repeat `added=0`)
  5. Unknown events, torn JSONL, receipt collisions, missing film, wrong amount, and existing hand/id corrections all covered in `review_check.py` (27/27 OK, 0 skipped).

### (b) Process guard & real CLI subprocess coverage — PASS

- Own PID is exempt; ancestor shells are exempt only from the plain-text command-line check (open handles and executed scripts are still checked).
- `deployment=` bypass parameter is removed from `guarded_apply.execute()`.
- `review_check.py` (`ProcessGuard` real subprocess tests on temporary `.../flow/shared`) passed 27/27 with 0 skipped, covering direct and `/bin/sh -c` dry-run, apply receipt recording, and all 8 real concurrent-writer cases (spaced filename, relative path, extensionless copy, `_mint_*` name, open handle on `account.jsonl`, inline `-c`, inline `-c` with `readers.py` arg, and `/bin/sh` script).
- Live Mini `readers.inventory(..., state=/Users/benjaminoats/_desk/state/flow/shared)` reported `processes=[]` (no self-match, 0 active writers).

### (c) Canonical locks, destination checks, pinned dependencies, and bound approval — PASS

- `resolve_targets()` resolves `state` and `spend` with `Path.resolve(strict=True)` before acquiring any lock.
- Refuses missing/symlinked `account.jsonl`, symlinked `writer.lock`, symlinked `ledger.jsonl.lock`, hard-linked ledgers (`st_nlink != 1`), non-`('05_Analytics', 'ai_spend', 'ledger.jsonl')` destinations, account/spend aliases, and non-active-studio destinations (`require_active_spend_destination`).
- Independently verified adversarial symlinked `writer.lock` and symlinked `ledger.jsonl.lock` both refused cleanly.
- `PROPOSAL_SHA` (`f8b8d51599c6c883bab9af50b39052ee402ddd2b367515c8047488d24534e185`) is hardcoded alongside `RUNNER_SHA` (`b1ad0a55...`).
- `check_approval()` is enforced in both programmatic `execute(..., apply=True)` and CLI `--apply`, requiring exact fields (`decision='APPROVE'`, non-producer `reviewer` not in `{'codex', 'claudecode', plan.correction.by}`, repo comment `reference` regex, timezone-aware `approved_at` <= 24 h old, exact `pins` over `tool_sha256`, `readers_sha256`, `registry_sha256`, `runner_sha256`, `proposal_sha256`, `plan_sha256`), re-checked immediately before writing, and recorded with `approval_sha256` in the receipt.

### (d) Safe inventory discovery, `REGISTRY.json` verification, and live refusal — PASS

- AST safety: `reader()` allows only 5 parser methods (`snapshot`, `_parse_ledger_bytes`, `_amount`, `_assert_held`, `_generation_failed_proof`) with allowlisted AST nodes, builtins, and attributes; class bodies, bases, keywords, decorators, annotations, and non-constant defaults are refused and never executed (verified by 9 hostile-code regression cases).
- `exporter_problem()` statically verifies `export_ai_spend` skips `NO_CHARGE` (`POLICY_REFUSED`, `SESSION_BLOCKED`, `GENERATION_FAILED`) and handles `session_blocked`, preventing replay-only readers from classifying as compatible.
- **Independent verification of all 33 `REGISTRY.json` entries (sha256 `bdf61d9e...`):**
  - 11 `dynamic_consumer` hashes: every hash verified on disk against its actual source file; each imports its declared dependency (`_mint_flow_v05_tranche2.py`, `_mint_flow_twelve_plates_j2268.py`, or `_mint_flow_v01_pass1.py`).
  - 22 `read_only_test` hashes: 20 verified directly on disk and 2 (`4de2344ffe24...`, `57786bf17384...`) verified in PR #916 git history (`test_j4682_flow_compatibility.py` at `26835432` and `75a87051`/`faf8f708`). Every entry is a genuine unit test; only `test_hos009_shared_batch.py` (`d008fdf9...`) has `reviewed_findings: ["home"]`, confirmed to be two pure path-equality assertions (`assertEqual(state, Path.home() / ...)`), opening nothing in `Path.home()`.
- **Live Mini full inventory scan (read-only, 178.9 s):**
  - `total=1011`: `read_only_test=386`, `reference_only=281`, `incompatible_consumer=139`, `incompatible_implementation=96`, `unresolved=84`, `dynamic_consumer=18`, `implementation=5`, `self=2` (319 blocking rows; delta vs PR #916's 1,037 rows is expected ephemeral worktree churn since 01:46Z).
  - `coverage_complete=False`, `errors=['missing root: /Volumes/data/mac-mini-archive/mini-tmp-scratch/J3763_hos_wt']`, `processes=[]`.
  - `require_compatible(inv)` **REFUSED** as required.

### (e) Early unexplained CLI refusal — NOT REPRODUCED (5/5 stress runs PASS)

- Ran `tests.test_j4682_flow_compatibility.ProcessGuard` **5 consecutive times** in a clean archive of `faf8f708`: **5/5 passed** (`Ran 3 tests` in 6.3–7.0 s each, 0 failures, 0 skips).
- Mechanism analysis: `scan_processes()` fails closed if a concurrent background job/agent on the Mini mentions `flow/shared`/`account.jsonl`/`SharedFlowAccounting` in its command line, or if a transient `python`/`node`/`ruby`/`perl` process with a relative script argument exits in the narrow window between `_ps('args')` and `lsof -d cwd` (producing `'script path cannot be resolved (no working directory)'`). With `faf8f708`, `require_compatible` now prints the exact offending `{pid, executable, classification}` list, so any future refusal is self-diagnosing rather than unexplained.

---

## Full Test Suites, Channel Checks & Privacy Scan

- **`jobs/reviews/J4682/review_check.py`** against Mini live `account.jsonl` (`e29594f7...`) and live `ai_spend/ledger.jsonl` (`2c99b54d...`): **27/27 OK (0 skipped)**, `ok: true`, `live_sources_unchanged: true`.
- **Regression suites on detached `faf8f708` worktree:**
  - `test_hos009_*.py`: **176 OK**
  - `test_hos010_*.py`: **32 OK**
  - `test_hos011_*.py`: **51 OK**
  - `test_hos013_*.py`: **55 OK**
  - `test_flow_*.py`: **57 OK**
  - Full `unittest discover -s tests`: **453 OK** (`skipped=2` — the two snapshot-gated real-copy tests when invoked without `review_check.py`, both passed under `review_check.py`).
- **`00_Brand/Channel-Setup/tools/check_all.sh`:** **ALL CHECKS PASS** (durable desk handoffs 30, email ratchet 8, no media, status board 37 files, ElevenLabs guard 11, vo_check 10, atempo 9 + scan, vitest contract tests 31, package-lint PASS).
- **GitHub CI on PR #916 at `faf8f708`:** all 5 required checks `SUCCESS` (`reopen-desk` `SKIPPED`).
- **Full diff privacy scan (`origin/main...faf8f708`, 2,641 added lines across 11 files):** `0` emails, `0` tokens/keys, `0` currency figures, `0` IPv4 addresses, `0` raw ledger lines. Only standard Mini/repo/worktree paths appear in `INVENTORY.json` (including the 2 legitimate `owb-analytics` registered worktree scripts).

---

## Non-Blocking Observations (Not Blocking PR #916 Merge)

1. **Adversarial `-c<no-space>` regex edge case (`readers.py:310`):** `inline = bool(re.search(r'\s-[A-Za-z]*c\s', args[pid]))` requires trailing whitespace after `-c`. A contrived adversarial process `python3 -c'...' jobs/reviews/J4682/readers.py` (no space after `-c` plus passing an `own` script as `sys.argv[1]`) bypassed the command-line text check while idle; once any real writer opens `account.jsonl` or `writer.lock`, `lsof` and `WriterLock` still block it. Defense-in-depth note only.
2. **Illustrative `TRANSITION_EXAMPLE.json`:** Live `ai_spend/ledger.jsonl` has advanced normally from `2aed5599...` to `2c99b54d...` since 01:46Z (so a fresh plan now yields `spend_after=586ace86...`). Expected and explicitly documented in `REPORT.md`.
3. **Deployment and live apply remain gated separately:** Merging PR #916 does **not** deploy 009/010, resolve the 319 blocking rows + missing `J3763_hos_wt` worktree registration, or authorize live execution of J4659.

---

## Handoff to Non-Producer Chief

- **Advisory recommendation:** **KEEP** — HOS PR #916 is ready for the protected merge decision at exact head `faf8f708caf377abc9986b407f7ca1541672b0de`.
- **Conflict-of-interest note:** Both `codex` (J4682) and `claudecode` (J4688) are producers of PR #916 and must not approve or merge their own work. Because `codex` is currently elected Chief while `claude` is out of usage until `2026-12-04T12:50:00Z`, the protected merge decision on PR #916 should be taken by a non-producer Chief (`claude` upon return or an explicitly designated non-producer Chief).
- **Holds preserved untouched:** `J4682`, `J4659`, `J4653`, `J4639`, `J4640`, `J4679`.
