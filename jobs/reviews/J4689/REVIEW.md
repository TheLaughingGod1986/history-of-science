# J4689 — Independent Non-Producer Rereview of HOS PR #916 (MacBook Code Audit; Parked for Mini Real-Copy Verification)

- **Reviewed PR:** https://github.com/TheLaughingGod1986/history-of-science/pull/916
- **Reviewed head:** `faf8f708caf377abc9986b407f7ca1541672b0de` (`codex/j4682-flow-guards`, base `main`)
- **Producers:** `codex` (J4682, `26835432`) and `claudecode` (J4688, `75a87051`, `faf8f708`)
- **Prior review reference:** Gemini J4683 in HOS PR #917 (`c62358f9b9ce424ead847c9b9feb81f0303fd0ee`)
- **Independent reviewer:** `macbook-2` (MacBook worker; non-producer; advisory only)
- **Date:** 4 December 2026
- **Advisory status:** **NO KEEP YET — PARKED FOR MINI-ONLY REAL-COPY VERIFICATION.** Zero blocking code defects were found across the complete 11-file diff (`2,641` added lines), synthetic regression suites, adversarial probes, and privacy audit. However, `J4689` explicitly prohibits silently skipping real-copy tests, and Ben's MacBook Pro does not hold the Mini's live Flow `account.jsonl` (`e29594f7...`) or Mini local scratch tree (`/Volumes/MiniWork/scratch/j4518-repair/`). Therefore real-copy execution (`review_check.py`) and 2 of 33 `REGISTRY.json` hashes cannot be independently verified on this host.

---

## Why Parked (No Silent Skip)

1. **`J4689` was routed to `macbook-2` despite needing Mini-only state:** `J4689` has `needs: mini` and `for: gemini`, without `mini_only: true`, so `jobs.py:macbook_portable()` matched it as a portable code review.
2. **Real-account copy tests cannot run on MacBook:** `orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl` is present at `2aed5599c9c0ed49a9314b0347a575a27941b8705dd44b3744581e432d19b8ab`, but `~/_desk/state/flow/shared/account.jsonl` (`e29594f787f41d090cdc56348c7cf40981fdca760a7dfddc123d039b3bb595d1`) exists only on the Mac Mini. Running `tests/test_j4682_flow_compatibility.py` locally passed `25/27` tests and skipped the `2` real-copy tests (`Correction.test_real_account_copies`, `Export.test_real_copies`). Per the `J4689` brief (*"Do not silently skip real-copy tests"*), this review refuses to emit `KEEP` without Mini-side `review_check.py` execution.
3. **2 of 33 `REGISTRY.json` hashes live only in an uncommitted Mini scratch directory:** `31/33` entries were independently verified from PR #916 (`25`) and git history (`6`), but `2` entries exist only under `/Volumes/MiniWork/scratch/j4518-repair/` on the Mini:
   - `9eead9cb415df856c1911c1daa9f74f7aede9d9274b12e68d3ca4c4bbf2ca53b` (`read_only_test`, **non-blocking** in `INVENTORY.json`: `test_mint_flow_v01_retake3.py`)
   - `18a949a0e232ef188c1a9ae87d9946068a64cfe27c53093f7c0a4e62f5bb7157` (`dynamic_consumer`, currently blocking as `incompatible_consumer`: `_mint_flow_v01_retake3.py`)
4. **Why `block` instead of `release`:** Releasing `J4689` without `mini_only: true` would allow the MacBook worker to immediately re-claim it in a loop. Parking `J4689` for Chief lets the Chief either pin `mini_only: true` and reopen for Mini `gemini`, or queue a `--mini-only` Mini `gemini` completion run that only needs to finish the 2 Mini-side checks below.

---

## Independent Verification Completed on Exact Head `faf8f708`

### 1. Pinned HOS 013 Unchanged & 009/010 Exporter Parity (J4683 Finding #1 — Code Verified)
- **Pinned HOS 013 unchanged:** `02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py` has `0` diff lines in PR #916 and remains byte-identical at `b1ad0a558f6bffeb366e9f6a6efe75548426e27e68f78b915c0fb5a4fe1466f0`.
- **Pinned spend proposal unchanged:** `jobs/reviews/J4656/proposal.py` remains byte-identical at `f8b8d51599c6c883bab9af50b39052ee402ddd2b367515c8047488d24534e185`.
- **009 (`828f96e7...`) & 010 (`83d5f174...`) parity diff against 013 (`b1ad0a55`):**
  - Both now define `SESSION_BLOCK_AMOUNT = 100`, `SESSION_BLOCK_WHAT`, `SESSION_BLOCK_FALLBACK_FILM = "HOS:013"`, `_negative_spend_names_charge()`, and `session_block_reversal_row()` identically to pinned 013.
  - Both `snapshot()` / `_parse_ledger_bytes()` match 013's `session_blocked` semantics (requiring unposted `CHARGED` with amount `100` and non-empty `evidence`, transitioning to `SESSION_BLOCKED` with `amount = 0`, failing closed on unknown events).
  - Both `export_ai_spend()` now skip `('POLICY_REFUSED', 'SESSION_BLOCKED', 'GENERATION_FAILED')` and include 013's `session_blocked` reversal export loop verbatim (using `SESSION_BLOCK_FALLBACK_FILM` where 013 uses `FILM_ID = "HOS:013"`).
  - Synthetic parity & refusal tests (`Export.test_synthetic`, `Export.test_refusals`, `Export.test_pinned_013`) all PASS byte-identically across 009, 010, and 013.
  - **Pending on Mini:** `Export.test_real_copies` and `Correction.test_real_account_copies` via `review_check.py`.

### 2. Process Guard & CLI Self-Match Fix (J4683 Finding #2 — Verified)
- `readers.py:scan_processes()` excludes own PID (`os.getpid()`), exempts ancestor shells only from the plain-text command-line check (while still checking scripts and open handles), and detects writers by `lsof` handles (`account.jsonl`, `writer.lock`), resolved script content, inline `-c`, and known writer names.
- The old `deployment=` injection parameter has been removed from `guarded_apply.py:execute()` (`test_approval_is_bound_and_required_programmatically` confirms `'deployment' not in signature`).
- Real subprocess CLI tests (`ProcessGuard`) all PASS on a temporary `.../flow/shared` path: direct CLI dry-run, `/bin/sh -c` dry-run, `--apply` receipt, invalid/missing `--approval` refusal, and all `8` real concurrent writer scenarios (including spaces in path, relative path, extensionless copy with `SharedFlowAccounting`, named writer, open-handle holder, inline `-c`, inline `-c` with decoy `readers.py`, and shell script).

### 3. Canonical Locks, Destination Checks, Pinned Dependencies & Approval Binding (J4683 Finding #3 — Verified)
- `guarded_apply.py` pins both `RUNNER_SHA` (`b1ad0a55...`) and `PROPOSAL_SHA` (`f8b8d515...`) in source and checks them in `modules()` and `execute()`.
- `resolve_targets()` resolves both `state` and `spend` (`strict=True`) before locking; refuses symlinked `account.jsonl`, `writer.lock`, and `ledger.jsonl.lock`; refuses hard links (`st_nlink != 1`); refuses account/spend aliasing (`spend == account` or `os.path.samefile`); requires `('05_Analytics', 'ai_spend', 'ledger.jsonl')` shape; and calls `runner.require_active_spend_destination(spend)`.
- Independently verified via both unit tests (`test_symlink_lock_contention`, `test_invalid_destinations`, `test_proposal_pin`) and direct adversarial probes (symlinked state dir resolved, symlinked spend parent dir resolved to canonical lock, symlinked `writer.lock` and `ledger.jsonl.lock` both refused).
- `check_approval()` enforces exact `5` fields (`decision`, `reviewer`, `reference`, `approved_at`, `pins`), `decision == 'APPROVE'`, independent non-producer reviewer (`reviewer in REVIEWERS` and `reviewer not in PRODUCERS | {plan['correction']['by']}`), repo comment URL fullmatch, timezone-aware ISO timestamp within `0 <= age <= 24h`, and exact 6-hash `pins(plan)` (`tool_sha256`, `readers_sha256`, `registry_sha256`, `runner_sha256`, `proposal_sha256`, `plan_sha256`). Enforced programmatically and via CLI, re-checked after the inventory scan immediately before writing, and written to receipt with `approval_sha256`.

### 4. Safe Inventory Discovery, AST Sandbox, Classification & Registry Audit
- `readers.py:reader()` and `_clean()` enforce a strict AST allowlist over only the 5 replay methods: rejecting class bases, keywords, decorators, non-docstring class-body statements, non-constant defaults, annotations, banned AST nodes, dunder names, and non-allowlisted attributes, while loading module constants only via `ast.literal_eval`. All `9` hostile test cases (`Inventory.test_hostile_code_never_runs`) refuse without executing.
- `exporter_problem()` statically verifies that `export_ai_spend` skips `NO_CHARGE` and handles `session_blocked` (`Inventory.test_exporter_mismatch_is_incompatible` PASS).
- `INVENTORY.json` (`1,037` rows) cross-checked against `REGISTRY.json` (`bdf61d9e...`, exact match) and `INCOMPATIBLE.md`:
  - `329` blocking rows (`142` `incompatible_consumer`, `98` `incompatible_implementation`, `89` `unresolved`) match `INCOMPATIBLE.md` 1-for-1 on `(class, basename, sha16, count)`.
  - `1` coverage error (`missing root: /Volumes/data/mac-mini-archive/mini-tmp-scratch/J3763_hos_wt`), `coverage_complete: false`, `processes: []`. Actual deployment remains refused.
- `reference_only` spot-checked (`prepare_hybrid_v01.py`, `orbit-with-ben/scripts/ai_spend.py`, `ai_spend_daily.py`): all marker hits are strictly in comments/docstrings.
- `REGISTRY.json` (`33` entries) audited:
  - `31/33` verified in PR #916 worktree (`25`) or git history (`6`: commits `26835432`, `8ac9e65d`, `b8adf0c1`, `fcd267a5`, `90146c98`). Every verified `dynamic_consumer` loads only its declared dependency; every verified `read_only_test` writes only to temp dirs (`test_hos009_shared_batch.py`'s `['home']` finding confirmed to be pure `assertEqual` path assertions).
  - `2/33` (`9eead9cb415df856...`, `18a949a0e232ef18...`) reside only in `/Volumes/MiniWork/scratch/j4518-repair/` on the Mini and require Mini-side verification.

### 5. Non-Blocking Boundary Notes (For Chief / Mini Reviewer Awareness)
1. **Uncommitted Mini scratch hashes in `REGISTRY.json`:** `9eead9cb415df856...` (`read_only_test`, non-blocking) and `18a949a0e232ef18...` (`dynamic_consumer`) cannot be audited from git alone. Chief / Mini reviewer should either verify those files on the Mini or consider whether uncommitted scratch copies should remain `unresolved` rather than pinned in `REGISTRY.json`.
2. **Residual process-scan edge cases (low risk on single-user Mini, consistent with documented boundary):**
   - An extensionless Python script without `#!` that references `account.jsonl` / `shared_flow_state_dir` without `SharedFlowAccounting` is skipped by `MARKERS[:1]` (`readers.py:322`) until it opens a handle (reproduced: `scan_processes` returned `[]`).
   - A crafted `python3 -c<no-space>'...' jobs/reviews/J4682/readers.py` avoids `inline = re.search(r'\s-[A-Za-z]*c\s', ...)` (`readers.py:306`) and hits the `own` exemption at line 333 (reproduced: `scan_processes` returned `[]`).
3. **`REVIEWERS` allowlist nuance (`guarded_apply.py:22-23`):** `PRODUCERS` excludes `{'codex', 'claudecode'}` while `REVIEWERS` includes `'claude'` (same Opus model family as `claudecode`, distinct agent id) and `'cursor'` (specialist worker outside Chief chain).

### 6. Test Suites, GitHub CI & Privacy Audit
- **PR #916 GitHub CI on `faf8f708`:** `atempo`, `check`, `no-desk-close`, `no-media`, `tests` all `SUCCESS` (`reopen-desk` `SKIPPED`).
- **Local `tests/test_j4682_flow_compatibility.py` (detached worktree at `faf8f708`):** `25` PASS, `2` SKIP (`test_real_account_copies`, `test_real_copies` — live `account.jsonl` absent on MacBook).
- **Local `tests/` discovery (detached worktree at `faf8f708`):** `453` discovered — `447` PASS, `3` SKIP, `3` pre-existing macOS `/var/folders` vs `/private/var/folders` symlink failures in unchanged `tests/test_studio_spend_destination.py:69`.
- **Local `check_all.sh`:** all `8` Python checks PASS (`vitest`/`tsx` unavailable in detached worktree without `07_Content-Ops/node_modules`; green in PR #916 CI).
- **Privacy scan over full PR #916 diff (`2,641` added lines):** `0` emails, `0` secrets/tokens, `0` IPv4 addresses, `0` currency amounts, `0` raw ledger lines, `0` unexpected/sensitive paths in `INVENTORY.json`.

---

## Remaining Mini-Only Gate Before Final `KEEP` / `FIX`

1. On the Mac Mini (`--mini-only`, non-producer `gemini`), run:
   ```bash
   python3 jobs/reviews/J4682/review_check.py \
     --account ~/_desk/state/flow/shared/account.jsonl \
     --spend ~/YouTube/orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl
   ```
   Confirm `27/27` tests PASS, `0` skips, `ok: true`, and `live_sources_unchanged: true` (account `e29594f7...`, spend `2aed5599...`).
2. Inspect `/Volumes/MiniWork/scratch/j4518-repair/02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/test_mint_flow_v01_retake3.py` (`9eead9cb...`) and `_mint_flow_v01_retake3.py` (`18a949a0...`) to complete the `33/33` `REGISTRY.json` audit (or rule whether scratch hashes stay out of `REGISTRY.json`).
3. Record final `KEEP` or `FIX` for the non-producer elected Chief (note: neither `codex` nor `claudecode` may approve or merge PR #916).

Nothing was merged, deployed, applied, deleted, generated, spent, uploaded, or scheduled. All holds (`J4682`, `J4659`, `J4653`, `J4639`, `J4640`, `J4679`) remain unchanged.
