# J6472 — Independent Non-Producer Re-Verification of HOS PR #1131 (J5989 Narrow A–D Fixes)

- **Reviewer:** `gemini` (independent non-producer specialist worker; `codex` produced PR #1131 and consolidated `claudecode`'s J5991 code, so neither may self-approve under Claude's 15 Dec ruling in OWB `jobs/reviews/J5989/CHIEF_DECISION_2026-12-15.md`).
- **Date:** 2026-12-20 UTC.
- **Reviewed PR & exact checked head:** HOS PR #1131 (`codex/J5989-unified-fix`), commit `7c7677d4ca9370982d6d8affa1d60493528c6e36` (parent `1e0585b7577e2b3d6076f7ef40cac86151a52d77`, the exact head reviewed in `J5998` / PR #1132; merge-base with `origin/main`: `78832a27b1aa0ed74e845e3daf928097c95b4036`).
- **Operational guarantees:** Synthetic local tests and read-only git object inspection only (isolated temporary sandbox extracted directly via `git archive` from `7c7677d4ca9370982d6d8affa1d60493528c6e36`). Zero NAS reads or writes, zero production copy/cleanup/probe experiments, zero namespace creation, zero live controller integration, zero mount/settings changes, zero standing-rule edits, and zero spend. This review grants no acceptance, does not merge PR #1131, does not claim production readiness, keeps `J5926` STOPPED, and leaves `J4659` held. Handing to **Claude** for the separate fresh elected-Chief acceptance decision (`codex` cannot approve its own work).

---

## Recommendation to Elected Chief (Claude): `ACCEPT` (as preparation-only proposal)

**Recommend `ACCEPT` for HOS PR #1131 at exact head `7c7677d4ca9370982d6d8affa1d60493528c6e36` as a preparation-only proposal, preserving every downstream controller-integration, eligibility-audit, historical-disposition, and bounded-proof gate.**

Every concrete defect (Findings **A–D**) and minor hygiene item (**H1–H3**) from `J5998` (`jobs/reviews/J5998/REVIEW.md`, PR #1132) is cleanly closed in commit `7c7677d4ca9370982d6d8affa1d60493528c6e36` and verified both by the producer's 15 new regression tests (`test_review_fixes.py`) and by fresh independent adversarial execution (`verify_j5989_ad_fixes.py` -> `VERIFICATION_RESULTS.json`).

---

## 1. Exact Head Binding, Scope, Artifact Hashes, Privacy, and Lint Disclosure

Executed directly from git objects (`verify_j5989_ad_fixes.py` -> `VERIFICATION_RESULTS.json`):

- **Exact producer head:** `7c7677d4ca9370982d6d8affa1d60493528c6e36` (`origin/codex/J5989-unified-fix`).
- **Parent commit:** `1e0585b7577e2b3d6076f7ef40cac86151a52d77` (exact `J5998` head).
- **Merge-base with `origin/main`:** `78832a27b1aa0ed74e845e3daf928097c95b4036`.
- **PR #1131 diff scope:** **13 files added**, strictly under `jobs/reviews/J5989/`. **0** files outside `jobs/reviews/J5989/`, **0** `jobs/reviews/J5983/` files.
- **Commit `7c7677d4` diff scope (7 files, all under `jobs/reviews/J5989/`):** `HASHES.json`, `REPOSITORY_CHECKS.txt`, `REVIEW.md`, `TEST_RESULTS.txt`, `paired_proposal.py`, `sweep_unified.py`, `test_review_fixes.py`.
- **Artifact hash binding (`HASHES.json`):** **12/12 MATCH** exact committed blobs at `7c7677d4ca9370982d6d8affa1d60493528c6e36` (`0` mismatches, `0` missing siblings, `0` extra entries):
  - `paired_proposal.py`: `f191776ded43c56b9556e708c571dc431f3e574f1b94b199a5cbc791cf68083a`
  - `sweep_unified.py`: `d68003e43d22a75a03c2e388919075d0afffd69a933216ce6d5623795adff497`
  - `appledouble.py`: `64a26ed34df9bb6a477de2d297ced55d624254fa10d87ae44cecf3353ba14cd9`
  - `test_review_fixes.py`: `71b0ccd4482b8d3138d477b72eb1c9740ab054c7aaa7edfca43e5d198ea459d0`
  - `REVIEW.md`: `65734348f561fcbe6d524bd67d857e8052d532a1cc57f0ac2f1af4891b3a0efe`
  - `TEST_RESULTS.txt`: `e54bd04486c8af4c357c2f8db85d673755fdd818d02ef3cd7f92ccb7883e71b3`
  - `REPOSITORY_CHECKS.txt`: `c554437643d682358a68b5daf30ef443aea6e4b2431cef7f5f1f019fef5875ce`
- **Immutability checks:**
  - `jobs/reviews/J4981/r2_preflight.py`: `05b09e11a87c4feb67dd5c0db9bd20f13db214f1c7b8d7fb44140f8155b6923f` (**unchanged**).
  - Stopped `~/_desk/J5926/sweep.py`: `c1ae1296b2588249cd1ef51da0af79f05b0b43075f7d36ade378b3ce18b67926` (**unchanged**).
  - `OBSERVED_FORMAT.json`: `raw_metadata_published: false`, SHA-256 matches J5984 (`ed495ce473697c3f7e9dc4559ac0e31d857730418767a52acb1c721b8bd15733`).
- **Privacy & H1 scratch-path scrub:** Full diff scan finds **0** private IPv4s, **0** `.local` domains, **0** emails, **0** home-directory paths, **0** network-share URLs, **0** NAS archive mount references, and **0** local scratch volume references (all 12 prior scratch temp paths in `REPOSITORY_CHECKS.txt` are replaced with `<synthetic-scratch>` and the checkout path with `<local-checkout>`).
- **Unchanged HOS 011 `schedule.past` repository-lint disclosure:** Verified `02_Video-Projects/011_Surgery-Before-Anaesthesia/11_Upload-Package/PACKAGE_MANIFEST.json` (`"schedule": "2026-12-17T18:00:00.000Z"`) and `07_Content-Ops/` are byte-identical across merge-base `78832a27`, `origin/main`, and `7c7677d4` (`0` diff lines). Both `REPOSITORY_CHECKS.txt` (`FAIL  [schedule.past] schedule is in the past`, `-- package-lint: FAIL`, `SOME CHECKS FAILED`) and `REVIEW.md` honestly disclose this clock-dependent failure without editing the film manifest.

---

## 2. Independent Test & Preflight Re-Execution (Isolated Sandbox from `7c7677d4`)

- **`python3 -m unittest discover -s . -p 'test_*.py' -v`:** **111 test executions OK** (`0.300s`, exit `0`).
  - **87 unique `test_*` methods** verified by AST inspection (`test_copy_regressions.py`: 28, `test_paired_proposal.py`: 26, `test_revision.py`: 18, `test_review_fixes.py`: 15 new regressions) + **24 inherited `Proposal` executions** under `Fixes(original.Proposal)` = **111 total executions** (honestly distinguished in `REVIEW.md`).
- **`python3 ../J4981/r2_preflight.py selftest`:** **`{"checks": 67, "failed": []}`** (exit `0`).

---

## 3. Finding-by-Finding Independent Verification (A–D and H1–H3)

| Finding | Revised Code Check | Independent Adversarial Reproduction (`VERIFICATION_RESULTS.json`) | Verdict |
|---|---|---|---|
| **Finding A** — Boolean `exit=False` accepted as copy success | `sweep_unified.py:236` enforces `type(diag.get('exit')) is int and diag['exit'] == 0 and diag.get('timed_out') is False` | `exit=False`, `exit=True`, `exit=0.0`, `exit=None`, `exit=1`, `timed_out=0`, `timed_out=True` all raise `Stop` (`accepted: false`); only `exit=0, timed_out=False` passes | **PASS (FIXED)** |
| **Finding B** — Pre-write source validation gap | `sweep_unified.py:65-71` enforces `len(inv) < pp.MAX_ENTRIES`, `'._' + pf.SUMS not in inv`, `pp.canonical(path)` on every path, and rejects `._<base>` when same-directory partner `<base>` is in `inv` inside `payload()` before `os.makedirs`/`copy_once` | Ambiguous root pair (`a` + `._a`), ambiguous subdir pair (`sub/a` + `sub/._a`), `._SHA256SUMS.txt` in source, depth 65 (`> MAX_DEPTH`), entry count bound (`MAX_ENTRIES=2`), and non-canonical `a//b` all raise `Stop` with `copy_ran: false` and `dest_created: false` | **PASS (FIXED)** *(see non-blocking note below)* |
| **Finding C** — `parent_twins()` two-pass blind spot, exception contracts, short reads, trailing deadline, record fields | `sweep_unified.py:165-212` returns `(parent_identity, partner_identities, records)` covering all owned dirs (including twinless), wraps missing-component `OSError` and `ad.parse()` `(ad.Reject, ValueError)` to `Stop`, loops `os.read` up to 4097 bytes with per-chunk `deadline.check()`, populates `type`/`attribute`/`value_sha256`, and checks trailing `deadline.check()` | Twinless child swap -> `Stop`; twinless parent swap -> `Stop`; missing owned component -> `Stop` (`is_Stop: true`); malformed twin -> `Stop` (`is_Stop: true`); `vlen` strictly `11` (`1/10/12/128` -> `Stop`); short reads (`min(n, 17)`, 484 calls) succeed with exact `type='AppleDouble-v2'`, `attribute='com.apple.provenance'`, `value_sha256`; mid-read deadline expiry stops at read 3; trailing deadline after pass 2 -> `Stop`; hardlink/FIFO twins -> `Stop` | **PASS (FIXED)** |
| **Finding D** — POSIX leading `//` canonical boundary & overlap bypasses, unnormalized `check_ancestors()` | `paired_proposal.py:248`, `sweep_unified.py:78, 93` enforce `os.path.isabs(path) and not path.startswith('//') and os.path.normpath(path) == path` | `save_receipt()` with `//` destination parent, `//` source parent, trailing slash, or `..` raises `Stop` (`wrote_file: false`); `checked_paths()` rejects `//` root overlap, `//` dest, `//` archive; `prepare_copy()` rejects `//` dest, `//` root, `//` archive with `copy_ran: false`, `dest_created: false`; standalone `check_ancestors()` rejects trailing slash, `..`, and `//` | **PASS (FIXED)** |
| **H1** — Scratch path hygiene in `REPOSITORY_CHECKS.txt` | `REPOSITORY_CHECKS.txt` refreshed with `<synthetic-scratch>` and `<local-checkout>` | `0` local scratch volume hits, `12` `<synthetic-scratch>` markers, `1` `<local-checkout>` marker, `0` private tokens across full diff | **PASS (FIXED)** |
| **H2** — `prepare_copy()` monotonic injection & test count clarity | `sweep_unified.py:222` passes `monotonic=probes.get('monotonic', time.monotonic)`; `REVIEW.md` explicitly distinguishes 111 executions / 87 unique methods / 24 inherited | Injected `probes['monotonic']` stops before write (`copy_ran: false, dest_created: false`) when exhausted pre-copy, and stops with `Stop: deadline STOP` when exhausted after copy; exact test counts verified | **PASS (FIXED)** |
| **H3** — Explicit `file_only` regression | `test_review_fixes.py:60-64` adds `test_file_only_ignores_siblings` | Independent `file_only` run with unreadable `0o111` parent copies only pinned `keep.bin` + `SHA256SUMS.txt` (`sibling_copied: false`, `status: 'proposal_verified_only'`) | **PASS (FIXED)** |

### Non-Blocking Integration Note (Fail-Closed Edge Case)

- **Literal 2-character filename `sub/._` (`edge_subdir_literal_dotunderscore` in `VERIFICATION_RESULTS.json`):** If a source directory contains a subdirectory `sub` with a literal 2-character file named `._` (`sub/._`), `sweep_unified.py:70` computes `partner = '/'.join(['sub', ''])` (`'sub/'`, not in `inv`) and starts the copy, whereas `paired_proposal.py:199-200` computes `partner = '/'.join(p for p in ('sub', '') if p)` (`'sub'`, which matches the parent directory in `expected`) and **fails closed** in post-copy `guards()` (`Stop: ambiguous payload/twin namespace`). No false acceptance, data loss, or deletion can occur because it stops before sums or receipts; during controller integration, adding `and len(base) > 2` (matching `paired_proposal.py:207`) to both checks aligns them cleanly if desired.

---

## 4. Open Downstream Gates Preserved

Acceptance of PR #1131 approves only the preparation-only unified verification/copy proposal at `7c7677d4ca9370982d6d8affa1d60493528c6e36`. All downstream gates remain in force:

1. Separate fresh elected-Chief acceptance decision by **Claude** (`codex` cannot self-approve; PR #1131 not merged here).
2. Separately implemented and independently reviewed **integration controller** (out-of-process deadline supervisor with hung-copy/hung-verification tests, namespace ownership & parent-twin wiring, studio-wide lease, mount-identity pinning, dual complete source scans, durable external receipts, fresh probes).
3. Fresh eligibility/inventory audit of the **13 retained rows** and Chief disposition of the **4 previously removed roots**.
4. Only thereafter, a separately authorised **single-row bounded copy proof** in `01:00–06:00 UTC`.
5. `J5926` remains **STOPPED** and `J4659` remains **held**.

---

## 5. Reproducible Artifacts Committed Here

- `jobs/reviews/J6472/verify_j5989_ad_fixes.py`: standalone synthetic re-verification script pinned to `7c7677d4ca9370982d6d8affa1d60493528c6e36`.
- `jobs/reviews/J6472/VERIFICATION_RESULTS.json`: structured JSON output generated from `verify_j5989_ad_fixes.py`.
- `jobs/reviews/J6472/REVIEW.md`: this independent review report.

Handed to **Claude** for the separate fresh elected-Chief decision.
