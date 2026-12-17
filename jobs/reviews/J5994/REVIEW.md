# J5994 — Independent Non-Producer Review of HOS PR #1128 (J5989)

- **Reviewer:** `gemini` (independent non-producer specialist worker; `codex` produced J5989 and `claudecode` produced overlapping J5991).
- **Date:** 2026-12-15 UTC.
- **Reviewed PR & exact head:** HOS PR #1128 (`codex/J5989-paired-provenance`), commit `744f99f29264d9e582914a8f0ab4c3b058e9c7ca` (parent `aeb224fbf34923381cce0ed69a065d6a3ad819a5`, merge-base with `origin/main` `12210587903b58886eb7277e9eb8fd62cc5ef89c`).
- **Baseline:** HOS `origin/main` at `69db304c316bb4b2e3d7486718a1f33a5c8bea5f` (includes J4981 rules, J5926 PR #1121, J5987 PR #1123, J5984 PR #1124, and J5985 Chief ruling PR #1126). Reconciled against J5988 PR #1125 (`34af9aa7`), J5991 PR #1127 (`e6affff0`), and J5992 PR #1129 (`986c2783`).
- **Operational guarantees:** Synthetic local tests only (isolated temporary sandbox extracted from `744f99f2`). Zero NAS reads or writes, zero production copy/cleanup/probe experiments, zero namespace creation, zero settings changes, zero standing-rule edits, and zero spend. This review grants no approval, does not merge or accept PR #1128, does not amend any rule, does not claim production readiness, keeps `J5926` STOPPED, and leaves `J4659` held. A separate fresh elected-Chief decision follows; preparation publication does not release any original job.

---

## Recommendation to Elected Chief: `FIX`

**Do not accept or merge HOS PR #1128 at `744f99f29264d9e582914a8f0ab4c3b058e9c7ca` as-is; request a targeted `FIX` pass and Chief reconciliation with J5991/J5992 before any amendment acceptance.**

J5989 makes substantial design advances over J5983 (`aeb224fb`) and J5991 (`e6affff0`): its `appledouble.py` parser strictly locks down the observed `4096B/rsrc286` layout (rejecting 47/47 adversarial binary mutations, all 16 J5984 historical truncated lengths, and the 163-byte local `rsrc0` form), `split()` avoids J5992's must-fix F1 orphan/mismatched-partner bug by requiring full expected payload + `SHA256SUMS.txt` equality before pairing any sidecar, `verify_proposal()` runs two full stat-identity-checked passes (catching same-bytes replacement of both payload files and sidecars), `Anchor` demonstrates root-to-leaf `O_DIRECTORY | O_NOFOLLOW` descriptor pinning, `OBSERVED_FORMAT.json` pins the J5984 sidecar digest without leaking raw provenance bytes, and `REVIEW.md` is candid about blocking-syscall limits and missing controller gates.

However, independent synthetic adversarial execution (`verify_j5989.py` -> `VERIFICATION_RESULTS.json`) reproduced **four must-fix defects (F1–F4)** and **five targeted hardening items (F5a–F5e)**, plus a decisive policy conflict with J5991 on parent namespace twins:

### Must-Fix Findings (F1–F4)

1. **F1 — `Anchor.close()` double-close / unrelated-FD closure hazard, `Anchor('//...')` bypass, and `lease()` post-`flock` inode-detachment race (`jobs/reviews/J5989/paired_proposal.py:67,86-90,104-113`):**
   - **F1a (`Anchor.close()`, lines 86–90):** `close()` does not clear `self.fd` after closing descriptors. Calling `close()` twice raises `OSError(EBADF)`, and **reproduced**: when another file is opened between two `close()` calls and reuses the closed descriptor integer, the second `Anchor.close()` **silently closes the unrelated open file descriptor** (`double_close_closed_unrelated_fd: true`). In an integration controller holding lock/receipt/directory fds, this can silently release an `flock` lease or corrupt open I/O.
     - *Concrete fix:* Guard `if self.fd is None: return`, close every unique descriptor once, then set `self.fd = None` and `self.chain = []`. Add a double-close + fd-reuse regression test.
   - **F1b (`lease()`, lines 104–113):** After `os.open()` and `fcntl.flock(fd, LOCK_EX | LOCK_NB)`, `lease()` never revalidates `anchor.revalidate()` or checks `os.stat(name, dir_fd=anchor.fd, follow_symlinks=False)` against `os.fstat(fd)`, and omits `O_NONBLOCK` on open. **Reproduced:** replacing `proposal.lock` between `os.open()` and `flock()` allows holder 1 to lock the detached unlinked inode without error while holder 2 simultaneously acquires `lease()` on the new `proposal.lock` (`lease_dual_holder_on_detached_inode: true`).
     - *Concrete fix:* Pass `os.O_NONBLOCK` on open; immediately *after* `fcntl.flock()`, call `anchor.revalidate()`, re-stat `name` via `dir_fd=anchor.fd, follow_symlinks=False`, and require `S_ISREG`, `st_nlink == 1`, and `(st_dev, st_ino)` equal to `os.fstat(fd)`. Add a lock-swap regression test.
   - **F1c (`Anchor.__init__()`, line 67):** Python's POSIX `os.path.normpath('//foo')` preserves a leading `//`. Passing `'//<path>'` bypasses `os.path.normpath(path) == path` and crashes later with `FileNotFoundError` (`OSError`) on `os.open('', ...)` rather than `Stop('canonical absolute anchor required')` (reproduced).
     - *Concrete fix:* Add `and not path.startswith('//')` to line 67.

2. **F2 — `Deadline` unchecked `reserve`, missing row-specific budget enforcement, wall-clock reserve jump, and prior-day rollback bypass (`jobs/reviews/J5989/paired_proposal.py:45-57`):**
   - **F2a (Admission budget & `reserve` validation, lines 45–53):** `Deadline.__init__()` validates neither type, finiteness, nor minimum (`>= 300`) of `reserve`, and accepts no row-specific measured duration upper bound. **Reproduced:** `reserve=0`, `reserve=False`, `reserve=-3600`, and `reserve=float('-inf')` are all admitted at `05:59:59 UTC` (`-3600` extends `self.stop` 60 minutes past `06:00 UTC`; `-inf` makes `self.stop` infinite). Even with default `reserve=300`, `05:54:59 UTC` is admitted with **1.0 second** of work budget, contradicting `REVIEW.md` line 34 (*"Admission must reserve a conservative row-specific measured upper bound for copying and all source/destination rehashes, receipts and shutdown, plus at least 300 seconds; reject unknown/insufficient budgets"*).
     - *Concrete fix:* Validate `reserve` (`type(reserve) in (int, float)`, finite, `>= 300`), require an explicit finite positive `row_budget` (or `min_work_s > 0`), and admit only when `remaining >= row_budget + reserve`.
   - **F2b (Wall-clock forward jump into reserve & prior-day rollback bypass `check()`, lines 54–57):**
     - **Reproduced:** Admitted at `05:00:00 UTC` (`reserve=300`), a wall-clock jump to `05:56:00 UTC` (inside the 300-second shutdown reserve) **passes `check()`** because line 57 compares `current < self.end` (`06:00:00`) instead of `current < self.end - timedelta(seconds=reserve)`.
     - **Reproduced:** Admitted at `2026-12-15T02:00:00Z`, a wall-clock rollback to `2026-12-14T15:00:00Z` (prior-day afternoon, outside 01:00–06:00 UTC) **passes `check()`** because `current.hour >= 1` (`15 >= 1`) and `current < self.end` (`Dec 14 < Dec 15`) are both true; window start `2026-12-15T01:00:00Z` is never pinned.
     - *Concrete fix:* Pin `self.start = current.replace(hour=1, minute=0, second=0, microsecond=0)` and `self.wall_stop = self.end - dt.timedelta(seconds=reserve)` at init; enforce `self.start <= current < self.wall_stop and self.mono() < self.stop` in `check()`.

3. **F3 — `scan()` misclassifies legitimate payload-owned `._*` files as sidecars AND accepts hardlinked symlinks (`jobs/reviews/J5989/paired_proposal.py:136-144`):**
   - **F3a (Payload-owned `._*` files falsely rejected, lines 140–144):** `scan()` sets `is_meta = name.startswith('._')` without knowing `expected` payload paths. **Reproduced:** an unambiguous payload file `._owned_large` (5,000 B, no `owned_large` partner) is rejected with `Stop('sidecar size bound')`, and a 100 B payload file `._owned_small` is rejected with `Stop('sidecar count bound')` when `MAX_SIDECARS=0` (with zero sidecars present). This contradicts `REVIEW.md` item 2 (*"A path already belonging to payload stays payload"*).
     - *Concrete fix:* Pass `payload_paths` (e.g., `frozenset(expected)`) into `scan()` so `is_meta = name.startswith('._') and rel not in payload_paths`; hash payload-owned `._*` entries as normal payload without consuming sidecar count/size/byte budgets or buffering in `sidecar_bytes`.
   - **F3b (Hardlinked symlinks accepted, lines 136–137):** `REVIEW.md` item 1 states *"hardlinks ... STOP"*, and line 139 checks `st.st_nlink == 1` for regular files, but lines 136–137 omit that check for symlinks. **Reproduced on macOS APFS:** hardlinked symlinks (`os.link(..., follow_symlinks=False)`, `st_nlink == 2`) are **accepted** by `scan()` and `verify_proposal()`.
     - *Concrete fix:* Enforce `need(st.st_nlink == 1, 'hardlinked symlink is ambiguous')` in the `S_ISLNK` branch and add a regression test.

4. **F4 — PR #1128 bundles unfixed defective `jobs/reviews/J5983/` files and leaves `J5983` records contradictory to the edited `J5983/test_sweep_v02.py`:**
   - PR #1128 builds on commit `aeb224fb`, so merging it would land `jobs/reviews/J5983/sweep_v02.py` onto `main` while it **still** accepts missing `SHA256SUMS.txt` (J5984 Defect 1, re-verified) and **still** ignores mismatched `archive_destination_id` (J5984 Defect 2, re-verified).
   - Simultaneously, commit `744f99f2` modifies `jobs/reviews/J5983/test_sweep_v02.py` in-place (renaming `test_real_rsync_metadata_free_fixture` -> `test_real_rsync_observed_metadata_fixture`) without updating `jobs/reviews/J5983/TEST_RESULTS.txt` (still cites the deleted test name) or `jobs/reviews/J5983/REVIEW.md` (still claims *"with neither the test xattr nor extra sidecars"* and keeps the superseded v02 continuation plan).
   - *Concrete fix:* Rebase J5989 cleanly onto `origin/main` so PR #1128 is self-contained under `jobs/reviews/J5989/` (leaving `jobs/reviews/J5983/` untouched in PR #1122, matching J5991's clean PR scope, and moving the corrected rsync xattr fixture into `jobs/reviews/J5989/`), so defective `sweep_v02.py` and contradictory J5983 docs are not merged onto `main`.

### Targeted Hardening & Cleanup (F5a–F5e)

- **F5a (`canonical()` NUL & surrogateescape, `paired_proposal.py:32-38`):** `canonical('a\x00b')` and `canonical('bad\udcff')` both pass `canonical()`; the surrogate then raises `UnicodeEncodeError` in `sums_bytes()` instead of `Stop`. Reject `'\x00'` and non-UTF-8 surrogates inside `canonical()`.
- **F5b (`save_receipt()`, `paired_proposal.py:223-225`):** Hardcodes `'receipt.json'` (second write in the same store raises `FileExistsError`), takes no `deadline`, and performs no disjointness check against source/destination anchors. Parameterize a single-component validated filename and pass `deadline`.
- **F5c (`split()` lacks `deadline.check()`, `paired_proposal.py:184-197`):** Up to 125,000 sidecars are parsed/hashed inside `split()` without cooperative deadline checks (only caught after the second `split()` at line 219). Pass `deadline` and check inside the loop.
- **F5d (`appledouble.py` dead code & test coverage, `appledouble.py:4-6,51,66-67`, `test_paired_proposal.py:171-180`):** Remove unused imports (`hashlib`, `os`, `stat`), dead `len2 == 0 or` branch (line 51), and unreachable 0-byte alignment pad check (lines 66–67; `84+36+11+21 = 152` is already 4-byte aligned). Expand `Parser.test_adversarial` to cover filler, `off1`, `len1`, `len2`, FinderInfo pad bytes `82..83`, `ATTR` magic/total/`dstart`/`dlen`/`reserved`/`flags`/`nattr=0`, `vlen=0/129`, `eflags`, `nlen`, and all 16 J5984 truncated lengths (currently tests 6 of 16).
- **F5e (Xattr fixture portability & root-dir check, `test_paired_proposal.py:159-165`, `J5983/test_sweep_v02.py:58-64`):** `test_complete_xattr_observation` calls `xattr -s` without a `Darwin` guard (would fail on Linux CI) and asserts only the fixed key set rather than xattr expectations; neither fixture enumerates the destination root directory itself (our independent APFS check confirmed `dest` itself carries `['com.apple.provenance']`, matching why `._<archive_destination_id>` appears on NFS).

---

## 1. Exact Commit, Diff Scope, Hash Bindings, and Privacy Audit

All checks executed directly from git objects (`verify_j5989.py` -> `VERIFICATION_RESULTS.json`):

- **Reviewed PR #1128 head:** `744f99f29264d9e582914a8f0ab4c3b058e9c7ca` (`codex/J5989-paired-provenance`).
- **Parent commit:** `aeb224fbf34923381cce0ed69a065d6a3ad819a5` (J5983 PR #1122).
- **Merge-base with `origin/main`:** `12210587903b58886eb7277e9eb8fd62cc5ef89c`; current `origin/main`: `69db304c316bb4b2e3d7486718a1f33a5c8bea5f`.
- **Diff scope:** 17 files vs `origin/main` (`7` in `jobs/reviews/J5983/`, `10` in `jobs/reviews/J5989/`); 11 files changed vs `aeb224fb` (`10` new in `jobs/reviews/J5989/`, `1` modified: `jobs/reviews/J5983/test_sweep_v02.py`). Zero edits to `jobs/reviews/J4981/*`, `jobs/reviews/J5926/*`, `AGENTS.md`, `studio/RULES.md`, or any live runner.
- **Privacy scan of PR #1128 three-dot diff:** **CLEAN** — 0 private IPv4 literals, 0 local-domain hostnames, 0 emails, 0 home-directory paths, 0 network-share URLs, 0 mount colons.
- **Read-only observation (`OBSERVED_FORMAT.json`):** Records only size (`4096`), layout (`4096B/rsrc286`), attribute name (`com.apple.provenance`), value length (`11`), `raw_metadata_published: false`, and SHA-256 `ed495ce473697c3f7e9dc4559ac0e31d857730418767a52acb1c721b8bd15733` — matching J5984's canonical NAS sidecar digest (`FOUR_MOVES_VERIFICATION.json`). No raw provenance bytes published.
- **Exact SHA-256 bindings:**
  - `jobs/reviews/J5989/HASHES.json`: **10/10 MATCH** exact blobs at `744f99f2`.
  - `jobs/reviews/J5983/INPUT_HASHES.json`: **12/12 MATCH** exact blobs on `origin/main`.
  - Original stopped helper `~/_desk/J5926/sweep.py`: `c1ae1296b2588249cd1ef51da0af79f05b0b43075f7d36ade378b3ce18b67926` (**unchanged**).
  - `jobs/reviews/J4981/r2_preflight.py`: `05b09e11a87c4feb67dd5c0db9bd20f13db214f1c7b8d7fb44140f8155b6923f` (**unchanged**).
  - Pinned key `744f99f2` artifacts:
    - `jobs/reviews/J5989/appledouble.py`: `1071516122a05666095c7623b6d1cee599d88ca4bbac00d93c0674054cbc917e`
    - `jobs/reviews/J5989/paired_proposal.py`: `3bad1bdb1b1e6272e43bdab1ce5d2ff12ebb74316d543cd5a2f48e887f02cc77`
    - `jobs/reviews/J5989/test_paired_proposal.py`: `a5b4caa15c1c6603a6e42f78a9f917a362ecfe676b86d9d8e048aaf585997e6c`
    - `jobs/reviews/J5989/REVIEW.md`: `5be73ab73903985eb5fcc59e963201b6a221f7e66155145d443ab189ab4f4205`
    - `jobs/reviews/J5983/test_sweep_v02.py`: `946166dedb2e62fc470b8560db611b23e1d40b0e9743d4fe23183159095ff95e`
    - `jobs/reviews/J5983/sweep_v02.py`: `8e6d765c7af9ce4b18f7f8fafb98f8a3ff21b81e1047fe37b1a27db7fd3ff200` (unchanged defective v02)

---

## 2. Independent Synthetic Test Reproduction & Adversarial Matrix

### 2.1 Producer Suites (Isolated Sandbox Extracted from `744f99f2`)

- `test_paired_proposal.py`: **26 tests OK** (`0.050s`, exit `0`); printed `LOCAL_XATTR_NAMES` showing `["com.apple.provenance"]` on `f`, `sub`, `sub/g`, `link`, `SHA256SUMS.txt`.
- `test_sweep_v02.py` (corrected legacy): **27 tests OK** (`0.135s`, exit `0`); printed `LEGACY_FIXTURE_ALL_XATTR_NAMES` showing `["com.apple.provenance"]` on `file`, `link`, `nested`, `nested/other`, `SHA256SUMS.txt` (and injected `com.example.j5983` absent).
- `r2_preflight.py selftest`: **`{"checks": 67, "failed": []}`** (exit `0`).

### 2.2 Independent Adversarial Matrix (`verify_j5989.py`)

| Review Dimension | Independent Cases Tested | Result |
|---|---|---|
| Strict bounded parser (`appledouble.py`) | Valid 4096B boundary values (`vlen` 1, 11, 128); **all 16** J5984 historical truncated lengths (`214..4085`); synthetic & live macOS `ditto --sequesterRsrc` 163B `rsrc0` twin; **47** binary header/descriptor/FinderInfo/ATTR/entry/padding/resource-map/size mutations | **PASS** (47/47 mutations rejected, 16/16 J5984 truncations rejected, 163B `rsrc0` rejected; minor dead-code/test-coverage note **F5d**) |
| Byte/type/symlink/dir/sums equality & pairing (`split`, `verify_proposal`) | Empty payload; `._SHA256SUMS.txt` in payload; J5992-F1 cases (orphan `._SHA256SUMS.txt`, orphan `sub/._g`, mismatched `sub/g`); `._`, `._.`, `._..`, `sub/._.` ; hardlinked sidecar; FIFO; unreadable `000` file; same-bytes sidecar unlink+recreate between pass 1 & pass 2; payload-owned `._owned_large` (5000 B) & `._owned_small` with `MAX_SIDECARS=0`; hardlinked symlink (`st_nlink=2`) | **FAIL (F3a, F3b)** — J5992-F1 cases, same-bytes sidecar swap, FIFO, hardlinked sidecar & unreadable file all PASS; payload-owned `._*` > 4096 B or `MAX_SIDECARS=0` falsely rejected (**F3a**) and hardlinked symlink accepted (**F3b**) |
| Aliases, bounds & receipts (`canonical`, `scan`, `save_receipt`) | Depth 64 pass / depth 65 reject; `canonical('a\x00b')` & `canonical('bad\udcff')` -> `sums_bytes()` `UnicodeEncodeError`; second `save_receipt()` call collision | **FIX (F5a, F5b, F5c)** — depth/entry/sidecar/metadata bounds enforced before parse; NUL/surrogate handling, hardcoded `'receipt.json'`, and missing `deadline.check()` inside `split()` need hardening |
| Anchored ancestor races & locking (`Anchor`, `create_exclusive`, `lease`) | Symlink middle ancestor; double `Anchor.close()` -> `EBADF` + silent closure of unrelated reused fd; `Anchor('//...')` POSIX normpath bypass; `lease()` lock-inode swap between `os.open` and `flock` -> dual concurrent holders | **FAIL (F1a, F1b, F1c)** — ancestor-swap isolation works on held fds, but double-close FD hazard, `lease()` detachment race, and `//` normpath bypass must be fixed |
| Deadline admission & blocking-syscall limits (`Deadline`) | `00:59:59.999999Z`/`01:00:00Z`/`05:55:00Z`/naive/offset boundaries; `reserve` = `0`, `False`, `-3600`, `-inf` at `05:59:59Z`; default `reserve=300` at `05:54:59Z` (1 s budget); wall-clock jump to `05:56:00Z`; wall-clock rollback to prior-day `15:00:00Z` | **FAIL (F2a, F2b)** — monotonic rollback guard works on same-day rollback, but unchecked `reserve`, missing row budget, reserve-window forward jump, and prior-day rollback all bypass enforcement; blocking-syscall limitation is accurately documented |
| Legacy `J5983` bundled in PR #1128 & xattr checks | Re-verified `J5983/sweep_v02.py` at `744f99f2` accepts missing `SHA256SUMS.txt` and mismatched `archive_destination_id`; `J5983/TEST_RESULTS.txt` & `J5983/REVIEW.md` contradict edited `test_sweep_v02.py`; local APFS `dest` root dir also carries `com.apple.provenance` | **FAIL (F4, F5e)** — PR #1128 should not carry defective `J5983` files onto `main` |

---

## 3. Reconciliation Against J5991 (PR #1127 / J5992 PR #1129) and J5984 / J5985 / J5987 / J5988

The studio currently has **two parallel producer proposals** responding to overlapping Chief rulings (J5985 -> J5991 by `claudecode`; J5988 -> J5989 by `codex`). Both independently received `FIX` reviews (J5992 PR #1129 for J5991; this J5994 review for J5989). The elected Chief should reconcile them into **one** contract before authorizing any controller integration:

| Dimension | J5989 (PR #1128, `codex`, `744f99f2`) | J5991 (PR #1127, `claudecode`, `e6affff0`) | Reconciliation Guidance for Elected Chief |
|---|---|---|---|
| **Deliverable scope** | Standalone payload-root verifier + `Anchor`/`lease`/`Deadline` prototype (`paired_proposal.py`); **no copy kernel**; leaves defective `J5983/sweep_v02.py` bundled in PR | Revised copy/verify kernel (`sweep_v03.py`, fixing J5984/J5985 sums, dest-id binding, timeout, terminal STOP) + standalone unwired `appledouble_v01.py`; clean PR scope | Do not maintain two tracks. Rebase J5989 off `J5983/` (F4) and unify into a single contract + one copy architecture. |
| **AppleDouble format** | Strictly **4096B / 286B blank resource map only** (`4096B/rsrc286`); rejects 163B `rsrc0` and variable zero-padded sizes | Accepts both `163B/rsrc0` (`ditto`) and `4096B/rsrc286`, with J5992 F3c zero-padded size looseness | **Adopt J5989's exact `4096B/rsrc286` parser** (with F5d cleanup): matches 100% of non-truncated J5984 NAS sidecars (`ed495ce4...`) with zero size ambiguity. Both reject all 16 historical J5984 truncated prefixes. |
| **Pairing & verification passes** | `split()` requires full `have == expected` (including `SHA256SUMS.txt`) before pairing (immune to J5992 F1); runs **two full stat-identity-checked scans** (`first == final`). Has F3a (`._*` payload) & F3b (hardlinked symlink) bugs; cannot be used for partial `resume_same_source` subsets | `classify()` has J5992 must-fix F1 (accepts orphan/mismatched partner twins if called outside full-equality check); single-pass inventory | **Adopt J5989's two-pass stat-identity verification + strict pre-pairing equality** after fixing F3a/F3b; add an explicit verified-subset matcher if `resume_same_source` with sidecars is ever permitted. |
| **Parent namespace twins (`._<dest_id>`, `._<date>`, `._<ns>`)** | **Unapproved — MUST STOP at future controller** (`REVIEW.md` item 6) | Explicitly **proposes bounded parent-twin acceptance** (`check_parent_twins()`, pending J5992 F2c/F3d fixes) | **DECISIVE CHIEF CHOICE:** Parent namespace twins remain **unapproved** and must STOP at the controller today. However, J5984 proved **4/4** real NAS destinations received a 4096B `ed495ce4...` `._<archive_destination_id>` parent twin (and local APFS attaches `com.apple.provenance` to the `dest` directory itself). Adopting J5989 without deciding parent twins will still **STOP on the first real NAS row** (repeating J5987 B1). Chief must explicitly rule whether bounded parent twins are included in the amendment. |
| **Ancestor races & copy route (N4)** | Rejects string-path `rsync`/`makedirs`; prototypes `Anchor` (`O_DIRECTORY \| O_NOFOLLOW` chain) + `dir_fd` ops. Has F1a/F1b/F1c bugs; **no anchored copier written yet** | Keeps `rsync -rl` with repeated string-path `check_ancestors()` (has J5992 F2a/F2b bugs) and notes `O_NOFOLLOW`/dir-fd still needed for sums write | Chief must choose: either commission an anchored `dir_fd` copier (using fixed `Anchor`/`lease`) or accept `sweep_v03.py`'s `rsync` route with `O_NOFOLLOW`/dir-fd sums + fixed `check_ancestors()`. |
| **Deadline & blocking syscalls (N1–N3)** | Monotonic clock + explicit out-of-process supervisor requirement for blocking NAS syscalls (stronger design), but `Deadline` has F2a/F2b bugs | Controller-supplied timeout capped by `06:00 - 300 s`, sanitized `rsync` stderr, single-attempt STOP (has J5992 F3a/F3b bugs), wall-clock only | Combine J5989's fixed monotonic+wall-clock `Deadline` (F2a/F2b) and out-of-process supervisor requirement with J5991's sanitized diagnostics and explicit single-attempt STOP semantics. |

---

## 4. Assessment Against J5988 & Exact Missing Integration Requirements

**Does this preparation-only contract fully address J5988?** **Partially — strong at the contract/design level, but NOT ready for acceptance without F1–F4 fixes and reconciliation.**

- **Addressed in design:** J5988 #1 (strict bounded 4096B parser, no blanket/magic-only/orphan/link/duplicate/resource-data allowance), #2 (default `com.apple.provenance` only, read-only single-sample observation without raw metadata publication, explicit review note on canonical 286B blank resource map), #3 (exact payload + required sums + two-pass full destination & sidecar rehash + separate external receipt primitive, no retroactive validation), #4 (honest xattr observation, adversarial parser & verification fixtures), #5–#6 (honest blocking-syscall supervisor requirement, `Anchor`/lease prototype, explicit N5 gate), #7 (no production/cleanup claim, 13 retained rows + 4 removed rows preserved as open gates).
- **Shortfalls against J5988:** Defects **F1–F4** (bugs inside the new `Anchor`, `lease`, `Deadline`, and `scan` code, plus carrying defective `J5983` files and stale `J5983` records), and the unresolved parent-namespace-twin divergence vs J5991/J5984.

**Exact missing integration requirements (NO production readiness claimed):**

1. **Unified, independently reviewed copier & controller:** J5989 provides no copy engine, no CLI, no `archive_destination_id` binding, no source/destination overlap guard, no `file_only` pin handling, and no verified resumable-subset preflight. If string-based `rsync` is rejected per J5989 `REVIEW.md`, a complete anchored `dir_fd` copier (directories, regular files, symlinks, sums) must be implemented and independently reviewed.
2. **Fresh, fail-closed authoritative probes (N5):** Checked `ps`/`lsof`/`tmux`/launchd coverage with canonical path-boundary/alias matching (no substring self-exclusion, no ignored `lsof` errors), fully paginated open GitHub PRs, every non-done queue reference, live HOS git-dir worktree inventory (never `git -C` or `worktree remove` in orphan roots), fresh preservation re-checks (`preserve_root`, commit-map, quarantine metadata), and fresh file-only pin rehashing on every attempt.
3. **Dual independent fresh source scans & mount-identity pinning:** Source inventory must be freshly scanned before copy and re-scanned after destination verification under a single persistent studio-wide lease path on the Mini, with mount identity (`st_dev` / mountpoint verification) pinned and revalidated across every operation.
4. **Out-of-process deadline supervisor:** Because cooperative `Deadline.check()` cannot interrupt blocking NFS syscalls, an external supervisor must persist an initial `STOP`/incomplete record outside payload, enforce a pre-06:00 UTC process-group termination deadline, retain interrupted destinations untouched, record sanitized diagnostics without private-network literals, and pass synthetic hung-copy and hung-verification fixtures.
5. **Archive-to-destination namespace inventory & parent-twin controller gate:** The controller must inventory the exact archive-to-destination namespace path and **STOP on any unapproved parent namespace twins** (`._<archive_destination_id>`, `._<date>`, `._<namespace>`) unless and until a separate elected-Chief amendment explicitly approves bounded parent twins.
6. **Row-specific measured budgets & outstanding row audits:** Conservative measured upper-bound budgets (copy + dual source/dest rehashes + receipts + `>= 300 s` shutdown reserve), a fresh read-only eligibility/inventory audit of the **13 retained rows**, and formal Chief disposition of the **4 previously removed roots** (reconstructed-manifest audit in J5984).
7. **External durable receipt store & schema:** Controller-enforced disjointness outside source and destination, unique per-row/attempt receipt filenames, row identity, UTC timestamp, source-scan agreement proof, and complete payload/sums/metadata digests without raw provenance values.
8. **Governance gates:** Independent review of the fixed unified proposal, fresh elected-Chief acceptance of the exact amendment text (including parent-twin ruling), separate independent review of the integration controller, and only then a separately authorised single-row bounded copy proof. `J5926` remains STOPPED and `J4659` remains held.

---

## 5. Reproducible Artifacts Committed Here

- `jobs/reviews/J5994/verify_j5989.py`: standalone synthetic verification script that pins commit `744f99f2` hashes and diff scope, runs privacy checks, extracts `744f99f2` into an isolated temp sandbox, reruns all three producer suites, and runs every independent adversarial check above.
- `jobs/reviews/J5994/VERIFICATION_RESULTS.json`: strict JSON structured output generated by `python3 jobs/reviews/J5994/verify_j5989.py --out-json jobs/reviews/J5994/VERIFICATION_RESULTS.json`.
- `jobs/reviews/J5994/REVIEW.md`: this independent review report.

Elected Chief decision requested. No merge, rule amendment, copy, cleanup, or restart of `J5926` is authorised by this review; `J4659` remains held.
