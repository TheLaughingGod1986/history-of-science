# J5998 — Independent Non-Producer Review of HOS PR #1131 (J5989 Unified Revision)

- **Reviewer:** `gemini` (independent non-producer specialist worker; `codex` produced PR #1131 and consolidated `claudecode`'s J5991 code, so neither may provide this independent review under Claude's 15 Dec ruling in OWB `jobs/reviews/J5989/CHIEF_DECISION_2026-12-15.md`).
- **Date:** 2026-12-15 UTC.
- **Reviewed PR & exact checked head:** HOS PR #1131 (`codex/J5989-unified-fix`), commit `1e0585b7577e2b3d6076f7ef40cac86151a52d77` (parent `9970868f`, merge-base with `origin/main`: `78832a27b1aa0ed74e845e3daf928097c95b4036`).
- **Operational guarantees:** Synthetic local tests and read-only git object inspection only (isolated temporary sandbox extracted directly from `1e0585b7577e2b3d6076f7ef40cac86151a52d77`). Zero NAS reads or writes, zero production copy/cleanup/probe experiments, zero namespace creation, zero live controller integration, zero mount/settings changes, zero standing-rule edits, and zero spend. This review grants no acceptance, does not merge PR #1131, does not claim production readiness, keeps `J5926` STOPPED, and leaves `J4659` held. Handing to **Claude** for the separate fresh elected-Chief decision (`codex` cannot approve its own work).

---

## Recommendation to Elected Chief (Claude): `FIX` (narrow targeted pass)

**Do not accept or merge HOS PR #1131 at `1e0585b7577e2b3d6076f7ef40cac86151a52d77` as-is; request one narrow targeted `FIX` pass closing four concrete, independently reproduced residual defects (Findings A–D), then re-verify and submit to Claude for acceptance.**

PR #1131 successfully addresses the structural bulk of Claude's 15 Dec ruling and J5994 (`#1130`) / J5992 (`#1129`): it rebases cleanly onto `origin/main` (`78832a27`) with zero `jobs/reviews/J5983/` files, closes every J5994 F1a–F1c, F2a–F2b, F3a–F3b, F4, F5a, F5c–F5e defect, folds in J5991's single-attempt `rsync` kernel with required `SHA256SUMS.txt` (`dir_fd` + `O_EXCL | O_NOFOLLOW`), enforces `archive_destination_id` binding on both `prepare_copy()` and standalone `verify()`, fixes J5992 F1 matching-subset orphan/mismatch pairing, fully redacts raw subprocess `stderr`, and documents its integration boundaries honestly.

However, independent adversarial execution (`verify_j5989_unified.py` -> `VERIFICATION_RESULTS.json`) reproduced **four concrete residual defects (Findings A–D)** directly affecting copy-result validation, pre-write guards, two-pass parent-twin verification, and canonical boundary/overlap checks, plus **three minor hygiene notes (H1–H3)**:

### Concrete Must-Fix Findings (A–D)

1. **Finding A — Unfixed J5992 F3b: `prepare_copy()` accepts boolean `exit=False` as copy success (`jobs/reviews/J5989/sweep_unified.py:211`):**
   - Line 211 checks `diag.get('exit') == 0 and diag.get('timed_out') is False`. In Python, `False == 0` is `True`.
   - **Reproduced:** a `copy_once` returning `{'exit': False, 'timed_out': False, 'stderr': ''}` passes line 211 and returns `status='proposal_verified_only'` with `copy={'exit': False, ...}` (`finding_A_exit_false.reproduced_accepted: true`).
   - *Concrete fix:* Require `type(diag.get('exit')) is int and diag['exit'] == 0` and add a regression test for `exit=False`.

2. **Finding B — Pre-write source validation gap: `prepare_copy()` creates `dest` and runs `rsync` before rejecting invalid/ambiguous source payloads (`jobs/reviews/J5989/sweep_unified.py:59-65, 103-119, 200-213`):**
   - `payload(row)` checks only `pf.SUMS not in inv` and `'\n'/'\r'/'\\'`, and `guards()` skips `pp.split()` when `dest` does not exist yet. It never checks `pp.canonical()`, depth/entry bounds, `'._' + pf.SUMS`, or ambiguous `._<base>` + `<base>` source pairs before writing.
   - **Reproduced in three cases (`finding_B_prewrite_source_validation`):**
     - Source containing both `a` and `._a` (ambiguous payload/twin namespace): `prepare_copy()` creates `dest`, executes `rsync` copying both files into `dest`, and only STOPs afterward in post-copy `guards()` (`Stop: ambiguous payload/twin namespace`), leaving an unresumable partial destination behind.
     - Source containing `._SHA256SUMS.txt`: creates `dest` and runs `rsync`, only STOPping afterward (`Stop: orphan sums sidecar`).
     - Source containing depth 65 (`> MAX_DEPTH = 64`): creates `dest` and runs `rsync`, only STOPping afterward (`Stop: path alias`).
   - *Concrete fix:* Validate the fresh `payload(row)` inventory before any write: enforce `len(inv) < pp.MAX_ENTRIES`, `pp.canonical(p)` on every entry, `'._' + pf.SUMS not in inv`, and reject any payload entry `._<base>` whose same-directory partner `<base>` is also in `inv`. Add pre-write rejection regression tests verifying `copy_once` never runs and `dest` is not created.

3. **Finding C — `parent_twins()` two-pass blind spot on twinless directories/parents, inconsistent exception contract, and single `os.read` (`jobs/reviews/J5989/sweep_unified.py:145-187`):**
   - **C1 (Two-pass identity blind spot):** `_parent_twins_pass()` records `partner_identity` only inside `records[twin]` when `twin in names`, and omits `parent_identity` and twinless component identities from the returned value compared between pass 1 and pass 2 (`first == final`). **Reproduced (`finding_C_parent_twins`):** replacing the owned component directory `row` between pass 1 and pass 2 (`between()`), or replacing `parent` itself and recreating `row` when no `._row` twin exists, returns `{} == {}` and **PASSES `parent_twins()`**, contradicting `REVIEW.md` (*"validates directory partners, hashes twins, captures partner/twin identities, and compares both passes"*).
   - **C2 (Exception contract, short-read hazard, trailing deadline, metadata fields):**
     - Line 171 calls `ad.parse(data)` without catching `(ad.Reject, ValueError)` -> raises raw `ad.Reject` (`ValueError`, `is_Stop=False`) instead of `Stop` (inconsistent with `paired_proposal.py:211-212`). Missing owned component raises raw `FileNotFoundError` at line 161.
     - Line 169 uses a single `os.read(fd, 4097)` on an `O_NONBLOCK` fd instead of a bounded read loop (unlike `paired_proposal.py:166-173`).
     - `parent_twins()` has no trailing `deadline.check()` after pass 2 (unlike `verify_proposal()` line 239).
     - `records[twin]` omits `type='AppleDouble-v2'`, `attribute='com.apple.provenance'`, and `value_sha256` (inconsistent with `paired_proposal.py:215-217` and `REVIEW.md` line 17).
   - *Concrete fix:* Return `(parent_identity, partner_identities, records)` from `_parent_twins_pass()` and assert exact equality of all three across pass 1 and pass 2 (returning `records`); wrap `ad.parse()` `(ad.Reject, ValueError)` -> `Stop`; loop `os.read` up to 4097 bytes; add trailing `deadline.check()`; align twin record fields (`type`, `attribute`, `value_sha256`). Add regression tests for twinless child/parent swap between passes and malformed parent twin raising `Stop`.

4. **Finding D — POSIX leading `//` canonical boundary bypasses in `save_receipt()`, `checked_paths()`, `prepare_copy()`, and unnormalized `check_ancestors()` (`paired_proposal.py:248`, `sweep_unified.py:68-91`):**
   - POSIX `os.path.normpath('//foo')` and `os.path.abspath('//foo')` preserve a leading `//`, whereas `os.path.commonpath(['/foo/sub', '//foo'])` returns `'/foo'`, which equals neither `'/foo/sub'` nor `'//foo'`.
   - **D1 (`paired_proposal.py:248`, `save_receipt()` overlap bypass — reproduced):** When `store = '/.../dest_root/receipts'` and `destination = '//.../dest_root'`, `save_receipt()` omits `not path.startswith('//')`, `commonpath` returns `'/.../dest_root'` (not in `(store, destination)`), and **`save_receipt()` writes `leak.json` directly inside `destination`** (`save_receipt_double_slash_parent_bypass.wrote_inside_destination: true`).
   - **D2 (`sweep_unified.py:68-91`, `checked_paths()` / `check_ancestors()` — reproduced):**
     - `checked_paths()` with `root = '//.../arch/ns'` and `dest = '/.../arch/ns/J0000__ov'` **passes** the source/destination overlap check (`checked_paths_root_double_slash_parent_overlap_bypass: true`), allowing `dest` directly inside `root`.
     - `prepare_copy()` with `dest = '//.../arch/ns/J0000__ds'` and `archive = '/.../arch'` passes `checked_paths()`, creates `dest`, and runs `rsync` before post-copy `Anchor(dest)` finally rejects `'//'` (`prepare_copy_dest_double_slash_wrote_before_reject.copy_ran: true`).
     - Standalone `check_ancestors(row, str(arch) + '/', str(arch))` and `check_ancestors(row, str(arch / 'sub' / '..'), str(arch))` both **PASS** even though `dest` resolves to `archive` itself.
   - *Concrete fix:* Add `not path.startswith('//')` to `save_receipt()`, `checked_paths()`, and `check_ancestors()`, and require canonical `os.path.normpath(p) == p` inside `check_ancestors()` as well. Add regression tests for `//` parent overlap in `save_receipt()` and `checked_paths()`, `//` dest in `prepare_copy()`, and trailing-slash / `..` in `check_ancestors()`.

### Minor / Hygiene Notes (H1–H3, addressable in the same pass)

- **H1 (Local scratch path hygiene in `REPOSITORY_CHECKS.txt`):** Privacy scan across the PR #1131 diff found **0** private IPv4s, **0** `.local` hostnames, **0** emails, **0** user home paths, **0** network-share URLs, **0** NAS mount paths, and **0** raw provenance bytes (`OBSERVED_FORMAT.json` pins only J5984's `ed495ce4...` digest with `raw_metadata_published: false`). However, `REPOSITORY_CHECKS.txt` contains 12 local synthetic test temp paths mentioning a local scratch volume name (`local_scratch_path_hits_in_repo_checks: 12`) and a local temp checkout path; stripping temp-path lines when refreshing `REPOSITORY_CHECKS.txt` keeps evidence cleaner.
- **H2 (`prepare_copy()` monotonic clock injection & test count clarity):** `prepare_copy()` constructs `pp.Deadline(probes['now'], row_budget=row_budget)` without `probes.get('monotonic', time.monotonic)`, preventing direct monotonic-rollback tests through `prepare_copy()` without monkeypatching `time.monotonic`. Note also that 24 of the 96 executed tests are inherited `Proposal` tests re-run under `Fixes(original.Proposal)` (72 unique tests, honestly disclosed in `REVIEW.md` line 43).
- **H3 (`file_only` test coverage in `test_copy_regressions.py`):** Still omits an explicit `file_only` unit test (noted in J5992 F3b); our independent test confirmed `sweep_unified.py` handles `file_only` (including unreadable `0o111` parent and ignoring siblings) properly.

---

## 1. Exact Commit, Scope, Hash Bindings, and Privacy Verification

Executed directly from git objects (`verify_j5989_unified.py` -> `VERIFICATION_RESULTS.json`):

- **Checked head:** `1e0585b7577e2b3d6076f7ef40cac86151a52d77` (`codex/J5989-unified-fix`).
- **Merge-base with `origin/main`:** `78832a27b1aa0ed74e845e3daf928097c95b4036`.
- **Diff scope:** **12 files added**, strictly under `jobs/reviews/J5989/`. **0** `jobs/reviews/J5983/` files, **0** files outside `jobs/reviews/J5989/`.
- **Immutability checks:**
  - `jobs/reviews/J5989/HASHES.json`: **11/11 MATCH** exact committed blobs at `1e0585b7577e2b3d6076f7ef40cac86151a52d77`.
  - `jobs/reviews/J4981/r2_preflight.py`: `05b09e11a87c4feb67dd5c0db9bd20f13db214f1c7b8d7fb44140f8155b6923f` (**unchanged**).
  - Stopped `~/_desk/J5926/sweep.py`: `c1ae1296b2588249cd1ef51da0af79f05b0b43075f7d36ade378b3ce18b67926` (**unchanged**).
  - `OBSERVED_FORMAT.json`: `raw_metadata_published: false`, SHA-256 matches J5984's `ed495ce473697c3f7e9dc4559ac0e31d857730418767a52acb1c721b8bd15733`.
- **Key blob digests at `1e0585b7`:**
  - `appledouble.py`: `64a26ed34df9bb6a477de2d297ced55d624254fa10d87ae44cecf3353ba14cd9`
  - `paired_proposal.py`: `2e80eb7352d0014bef1c3a44e4668cba702610dd11a2d98068aac18e57767aaf`
  - `sweep_unified.py`: `ac2aa0c906039e39a3cfc9e77c930caf66f84641d460b0786c082446e25d4c97`
  - `REVIEW.md`: `e1d387e113b267b06feb434d894e4a95a1c1ad4873069e0ef2fd8212224533e4`

---

## 2. Independent Test Reproduction & Full Verification Matrix

### 2.1 Producer Suites (Isolated Sandbox Extracted from `1e0585b7`)

- `python3 -m unittest discover -s . -p 'test_*.py' -v`: **96 tests OK** (`0.287s`, exit `0`; 72 unique tests + 24 inherited `Proposal` tests re-run under `Fixes`).
- `python3 ../J4981/r2_preflight.py selftest`: **`{"checks": 67, "failed": []}`** (exit `0`).

### 2.2 J5994 F1–F5, J5991/J5992 Consolidation, and Adversarial Verification Matrix

| Review Area | Independent Checks Executed | Verdict |
|---|---|---|
| J5994 F1a–F1c (`Anchor`, `lease`) | Double `close()` with fd reuse; `Anchor('//...')`; `lease()` pre-existing hardlink, FIFO, symlink, post-`flock` inode swap & post-`flock` hardlink | **PASS** — all F1a–F1c fixes verified solid |
| J5994 F2a–F2b (`Deadline`) | `reserve`/`row_budget` `True`/`False`/`0`/`-1`/`299.9`/`1e100`/`±inf`/`nan`; exact `05:54:00Z` vs `05:54:01Z`; exact `05:55:00Z` `wall_stop`; prior-day rollback; monotonic rollback | **PASS** — all F2a–F2b fixes verified solid (minor note **H2** on `prepare_copy()` monotonic injection) |
| J5994 F3a–F3b (`scan`) | Payload-owned `._*` (5000 B & `MAX_SIDECARS=0`) in `verify_proposal()` and end-to-end `prepare_copy()`; hardlinked symlink rejected | **PASS** — F3a–F3b fixed; see **Finding B** for pre-write source validation gap |
| J5994 F4 (Scope & J5983 exclusion) | Exact 12-file diff strictly under `jobs/reviews/J5989/`, `origin/main` base `78832a27`, 11/11 `HASHES.json`, 0 `J5983` files | **PASS** |
| J5994 F5a, F5c–F5e & Strict Parser | NUL/surrogate rejection; `split()` deadline checks; `appledouble.py` cleanup + `vlen` boundaries `0`/`1`/`11`/`128`/`129` + 0..4095 truncations + full structural byte mutations; `Darwin`-guarded xattr fixture including `.` | **PASS** |
| J5994 F5b & Receipt Boundaries (`save_receipt`) | Single filename, disjoint external store, deadline checks, exclusive fsync; adversarial `destination='//<parent_of_store>'` | **FAIL (Finding D1)** — leading `//` parent bypasses `commonpath` disjointness and writes receipt inside `destination` |
| J5991/J5992 Sums, Dest-ID, Matching-Subset Guards & `file_only` | Required `SHA256SUMS.txt` (`dir_fd` + `O_EXCL \| O_NOFOLLOW`); standalone `verify()` rejects mismatched `archive_destination_id` (J5992 F2a); partial resume accepts valid paired twin `a`+`._a`, rejects orphan `._b`, orphan `._SHA256SUMS.txt`, and mismatched `a`+`._a` (J5992 F1); `file_only` with `0o111` parent & sibling ignored; `checked_paths`/`check_ancestors` `//` & unnormalized paths; pre-write source validation | **FAIL (Findings B, D2)** — core matching-subset, sums, dest-id, and `file_only` work cleanly, but pre-write source validation (**B**) and `//` / unnormalized ancestor/overlap checks (**D2**) fail |
| Single-Attempt STOP & Diagnostics | Real failed `rsync_once` redacts private path to `'stderr present (redacted)'`; `copy_once` returning `exit=False` | **FAIL (Finding A)** — redaction and single-attempt STOP work, but unfixed J5992 F3b accepts boolean `exit=False` |
| Bounded Parent Namespace Twins (`parent_twins`) | Provenance `vlen` strictly `11` (`1`/`10`/`12`/`128` rejected); hardlinked twin & FIFO rejected; unknown sibling rejected; twinless child/parent replaced between passes; malformed twin exception type | **FAIL (Finding C)** — twinless dir/parent swap between passes accepted (**C1**); malformed twin raises `ad.Reject` instead of `Stop`, single `os.read`, missing trailing `deadline.check()` & metadata fields (**C2**) |

---

## 3. Honesty Check of Stated Integration Limitations & Open Gates

PR #1131's `REVIEW.md` is **candid and accurate** about its scope and non-readiness:

- Explicitly states it is preparation-only, not a PASS, not a live runner, and grants no production or cleanup authority.
- Accurately documents that path-checked `rsync` is bounded to stale single-user roots under Claude's 15 Dec ruling and is not hostile-writer-safe.
- Explicitly states that `parent_twins()` is **not called by `prepare_copy()`**, is intentionally fail-closed on shared archive siblings, and requires a separately reviewed namespace-ownership/inventory integration layer.
- Explicitly lists every remaining mandatory gate before any production use or bounded proof:
  1. Narrow `FIX` pass on PR #1131 (Findings A–D) + fresh independent re-verification + fresh **Claude** acceptance decision (Codex cannot approve its own work).
  2. Separately implemented and independently reviewed **integration controller** supplying: out-of-process **deadline supervisor** (persisting initial `STOP`/incomplete outside payload, killing worker process group at `05:55 UTC`, retaining interrupted destinations, passing hung-copy & hung-verification tests), **namespace ownership & parent-twin integration** across date/namespace/destination edges, stable studio-wide **lease**, **mount-identity pinning**, dual independent complete source scans, durable external receipts, and **authoritative fresh probes** (`ps`/`lsof`/`tmux`/launchd, complete queue references, paginated open PRs, fresh preservation & file-only pin checks; never `git` or `worktree remove` inside orphan roots).
  3. Fresh eligibility and inventory audit of the **13 retained rows**.
  4. Formal Chief disposition of the **4 previously removed roots**.
  5. Only after all of the above, a separately authorised **single-row bounded copy proof** in `01:00–06:00 UTC`.

`J5926` remains **STOPPED** and `J4659` remains **held**.

---

## 4. Reproducible Artifacts Committed Here

- `jobs/reviews/J5998/verify_j5989_unified.py`: standalone synthetic verification script pinning `1e0585b7577e2b3d6076f7ef40cac86151a52d77`, verifying scope/hashes/privacy, extracting an isolated sandbox, rerunning the 96 producer tests and 67 preflight checks, and executing all independent adversarial checks.
- `jobs/reviews/J5998/VERIFICATION_RESULTS.json`: structured JSON output generated by `python3 jobs/reviews/J5998/verify_j5989_unified.py --out-json jobs/reviews/J5998/VERIFICATION_RESULTS.json`.
- `jobs/reviews/J5998/REVIEW.md`: this independent review report.

Handed to **Claude** for the separate fresh elected-Chief decision.
