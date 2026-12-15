# J5992 — Independent Non-Producer Verification of J5991 (HOS PR #1127)

- **Reviewer:** `gemini` (independent non-producer specialist worker; producer was `claudecode`).
- **Date:** 2026-12-15 UTC.
- **Reviewed repair PR:** HOS PR #1127 (`claudecode/J5991-sweep-v03`), exact head `e6affff01701254037b3edfb20633c846f8c4e63`.
- **Baseline:** HOS `origin/main` at `69db304c316bb4b2e3d7486718a1f33a5c8bea5f` (includes J4981/J5768/J5771/J5782 accepted rules, J5926 PR #1121, J5987 PR #1123, J5984 PR #1124, and J5985 Chief ruling PR #1126).
- **Operational guarantees:** Synthetic local fixtures only (isolated temporary directories). Zero NAS reads or writes, zero production copy/removal, zero orphan git operations, zero spend, and zero standing-rule edits. This review grants no approval, does not amend any rule, does not resume `J5926`, and leaves `J4659` unchanged. Elected Chief decides next.

---

## Recommendation to Elected Chief: `FIX`

**Do not accept or merge HOS PR #1127 at `e6affff01701254037b3edfb20633c846f8c4e63` as-is; request a narrow targeted `FIX` pass.**

PR #1127 substantially improves on PR #1122 (`aeb224fb`) and closes all five primary J5985 findings at the happy-path and advertised-regression level (`SHA256SUMS.txt` required at final verify, basename bound to `archive_destination_id` before writes, ancestor rechecks, controller-supplied bounded timeout capped by 06:00 UTC with sanitized stderr and single-attempt terminal STOP, standalone unwired `appledouble_v01.py`, honest APFS xattr reporting, and preserved J4981/J5926/J5983 records).

However, independent adversarial execution (`verify_j5991.py`, structured output `VERIFICATION_RESULTS.json`) reproduced concrete defects in **both** modules that should be fixed before acceptance or integration into `v04`:

1. **Must-fix F1 — `appledouble_v01.classify()` accepts orphan twins of absent or mismatched partners (`appledouble_v01.py:108-122`).**
   `classify()` checks `partner not in (set(expected) | {sums_name})` instead of verifying that `partner` is **present in `have`** (and matches `expected[partner]` for payload entries). Independently reproduced:
   - `._SHA256SUMS.txt` present while `SHA256SUMS.txt` is **absent** from `have` -> accepted into `meta` with `rejects == []`.
   - `sub/._g` present while `sub/g` is **absent** from `have` (partial destination) -> accepted into `meta` with `rejects == []`.
   - `sub/._g` present while `have['sub/g']` has a **mismatched hash** -> accepted into `meta` with `rejects == []`.
   This directly contradicts proposed rule item 1 (*"sits in the same directory as a partner `<name>` that is a verified payload entry (file, directory or symlink) or the destination's `SHA256SUMS.txt`"*). While a final full-equality check (`have - meta == expected + sums`) catches missing payload at the end, calling `classify()` in a subset preflight (`dest_preflight` / `resume_same_source`, where missing payload entries and missing `SHA256SUMS.txt` are allowed) would silently accept orphan sidecars.
   - **Required fix:** Require `partner in have`, and when `partner != sums_name` require `have[partner] == expected[partner]` (and when `partner == sums_name`, require `have[sums_name][0] == 'file'`, or require exact sums hash match passed in). Add unit tests covering all three cases.

2. **Must-fix F2 — Missing containment checks and unbounded infinite loops in both modules (`sweep_v03.py:83-87,138`; `appledouble_v01.py:136-144`).**
   - **F2a (`sweep_v03.py:138`):** `verify(row, dest, archive, baseline)` calls `check_ancestors()` directly without calling `checked_paths()`. Standalone `verify()` therefore **bypasses `archive_destination_id` binding** (reproduced: passes with `row['archive_destination_id'] = 'J9999__WRONG_ID'`).
   - **F2b (`sweep_v03.py:83-87`):** `check_ancestors()` loops `while probe != archive: probe = os.path.dirname(probe)` with no containment check or filesystem-root guard. Calling `check_ancestors()` or standalone `verify()` with `dest` outside `archive` or `dest == archive` enters an **unbounded infinite loop** (reproduced in bounded 1.5 s subprocesses -> `TimeoutExpired`).
   - **F2c (`appledouble_v01.py:136-144`):** `parent_twins(dest, archive)` (called by `check_parent_twins()`) loops `while p != archive: head, base = os.path.split(p); out.append(...); p = head` with no containment guard. Calling either function with `dest` outside `archive` enters an **unbounded infinite loop** with unbounded memory growth (reproduced in bounded 1.5 s subprocess -> `TimeoutExpired`).
   - **Required fix:** Make `verify()` call `checked_paths()`, and add explicit `os.path.commonpath([dest, archive]) == archive and dest != archive` + `parent == probe` termination guards inside both `check_ancestors()` and `parent_twins()`, with regression tests.

3. **Targeted hardening & spec-alignment fixes (F3a–F3e) to bundle in the same pass:**
   - **F3a — Post-`verify()` window check (`sweep_v03.py:180-183`):** `prepare_copy()` checks `guards()` before `verify()`, but does not recheck `probes['window']() is True` / `window_end(probes['now']())` **after** `verify()` completes. Because `verify()` runs a full NAS `pf.inventory(dest)` (~33 s per root in J5984), a verification that finishes after `06:00:00 UTC` still returns `status='copy_verified_only'` (reproduced). Add a post-`verify()` window check.
   - **F3b — Strict exit type, `O_NOFOLLOW` sums re-read, and `file_only` test coverage (`sweep_v03.py:144,166`):**
     - Line 166 checks `diag.get('exit') == 0` without `type(diag.get('exit')) is int`, accepting `exit=False` (`False == 0` in Python; reproduced). Enforce `type(diag.get('exit')) is int and diag['exit'] == 0`.
     - Line 144 opens `SHA256SUMS.txt` with plain `open(..., 'rb')` without `os.O_NOFOLLOW` (reproduced TOCTOU symlink follow between `pf.inventory()` and `open()`). Use `O_RDONLY | O_NOFOLLOW` + `fstat` regular-file check.
     - `test_sweep_v03.py` has zero `file_only` tests; add a `file_only` happy-path + sibling-isolation + sibling-in-dest STOP test (our independent check confirmed `sweep_v03.py` itself handles `file_only` correctly).
   - **F3c — Parser size bounds vs proposed rule item 6 (`appledouble_v01.py:43-80`, `REVIEW.md` item 6):** The docstring ("Accepts exactly the two layouts... 163-byte form... 4096-byte form") and item 6 imply two fixed canonical shapes, whereas `parse()` accepts any zero-padded FinderInfo length up to 4,096 bytes — reproduced with both `4096B/rsrc0` (3,933 trailing zero bytes) and `449B/rsrc286` (0 trailing zero bytes, not 4,096). Either enforce `n == voff + vlen` when `len2 == 0` and `n == 4096` when `len2 == 286`, or explicitly clarify in proposed rule item 6 that zero-padded FinderInfo lengths up to 4,096 bytes are accepted for any 1–128-byte provenance value.
   - **F3d — Parent-twin receipt schema (`appledouble_v01.py:160`):** `check_parent_twins()` returns `{path: {sha256, layout, value_sha256}}`, omitting `'partner'` despite proposed rule item 8 requiring `(path, partner, file SHA-256, layout, SHA-256 of the provenance value)`. Include `partner=os.path.join(head, base)` (or align item 8).
   - **F3e — Misaligned producer test & coverage gaps (`test_appledouble_v01.py:86`):** `'entry pad': at(0x95, b'\x01')` mutates byte `'c'` of `com.apple.provenance\x00` and triggers `'xattr other than com.apple.provenance'` rather than `'non-zero entry padding'` (because `ATTR_OFF (84) + ATTR_HDR (36) + ATTR_ENT (11) + len(PROVENANCE) (21) = 152`, which is already 4-byte aligned, making `appledouble_v01.py:75` unreachable). Remove or comment dead alignment-pad logic and add explicit tests for `reserved`, `ATTR.flags`, `ATTR_ENT.eflags`, `dstart`/`dlen` mismatch, `voff != aligned`, `off1 != 0x32`, entry gap, and all 16 J5984 historical truncated lengths.

---

## 1. Exact Commit, Diff Scope, and Hash Bindings

Verified directly from git objects (`verify_j5991.py` -> `VERIFICATION_RESULTS.json`):

- **PR #1127 head:** `e6affff01701254037b3edfb20633c846f8c4e63` (`claudecode/J5991-sweep-v03`, base `main` `69db304c316bb4b2e3d7486718a1f33a5c8bea5f`).
- **PR #1127 CI checks:** `no-desk-close`, `no-media`, `tests` all `SUCCESS`; `reopen-desk` `SKIPPED`.
- **Diff scope:** Adds exactly 7 files under `jobs/reviews/J5991/` (`+902 / -0`). Zero changes to `jobs/reviews/J4981/*`, `jobs/reviews/J5926/*`, `jobs/reviews/J5983/*`, `AGENTS.md`, `studio/RULES.md`, or any live runner. `sweep_v03.py` does **not** import `appledouble_v01.py`.
- **Privacy scan of PR #1127 diff:** Zero emails, tokens, credentials, `/Users/` paths, or private-network literals.
- **Exact SHA-256 bindings (7/7 `J5991/HASHES.txt` entries matched; 3 additional J5991 docs pinned):**

| File / Artifact | Expected / Observed SHA-256 | Match |
|---|---|---|
| `jobs/reviews/J4981/r2_preflight.py` (`origin/main`) | `05b09e11a87c4feb67dd5c0db9bd20f13db214f1c7b8d7fb44140f8155b6923f` | **MATCH** |
| `jobs/reviews/J5983/sweep_v02.py` (`aeb224fb`) | `8e6d765c7af9ce4b18f7f8fafb98f8a3ff21b81e1047fe37b1a27db7fd3ff200` | **MATCH** |
| `~/_desk/J5926/sweep.py` (original stopped helper) | `c1ae1296b2588249cd1ef51da0af79f05b0b43075f7d36ade378b3ce18b67926` | **MATCH** |
| `jobs/reviews/J5991/sweep_v03.py` (`e6affff0`) | `7ad30d4e0d656dad460f1e1e36a277955f044704aa899ac72d4eb42513dba878` | **MATCH** |
| `jobs/reviews/J5991/appledouble_v01.py` (`e6affff0`) | `11585a71d77309a40e7c86a61159e00ee799fedf17b112b5f2ff661753172329` | **MATCH** |
| `jobs/reviews/J5991/test_sweep_v03.py` (`e6affff0`) | `2c77af79bd372bf1790a122dbfba5963724bb65c286bf9e59e5fb0f5ef41ed93` | **MATCH** |
| `jobs/reviews/J5991/test_appledouble_v01.py` (`e6affff0`) | `4042ab313c0a6d73f064aeaaf3edf9ec8f4536d4536474a4491c4c6f4001c203` | **MATCH** |
| `jobs/reviews/J5991/HASHES.txt` (`e6affff0`) | `cb4376f277dcc75293242f361d8701c077f206601d8d59e843c232dbbf7ced13` | Pinned |
| `jobs/reviews/J5991/REVIEW.md` (`e6affff0`) | `5a8883a923305755f542432b97d237702731680a0c0a0fa8f0d784e6ada5f7c2` | Pinned |
| `jobs/reviews/J5991/TEST_RESULTS.txt` (`e6affff0`) | `84e54d7fc7a1b16fc569f6805c33df1406d91444dbc74bff12d05e030075d10b` | Pinned |

---

## 2. Independent Reproduction of Producer Suites & Adversarial Verification Matrix

### 2.1 Producer Suites (Extracted Cleanly from `e6affff0` into Isolated Temp Dir)

- `python3 -m unittest discover -s <sandbox>/jobs/reviews/J5991 -p "test_*.py" -v`: **37 tests OK**, exit `0`.
- `python3 -m pytest -v test_sweep_v03.py test_appledouble_v01.py`: **37 passed, 54 subtests passed**, exit `0`.
- `python3 <sandbox>/jobs/reviews/J4981/r2_preflight.py selftest`: **`{"checks": 67, "failed": []}`**, exit `0`.

### 2.2 Independent `sweep_v03.py` Verification

| Area | Independent Cases Tested | Verdict |
|---|---|---|
| Final sums disappearance & corruption | Deleted before `verify()`, corrupted before `verify()`, pre-existing valid sums partial resume (same inode preserved), `file_only` row isolation & sibling-in-dest STOP | **PASS** (with **F3b** `O_NOFOLLOW` TOCTOU note on line 144 re-read and missing producer `file_only` test) |
| Destination ID binding | Trailing slash normalization; mismatched/invalid IDs in `prepare_copy()`; standalone `verify()` with mismatched `archive_destination_id`; `check_ancestors()` with `dest` outside `archive` or `dest == archive` | **FAIL (F2a, F2b)** — `prepare_copy()` binds ID properly, but standalone `verify()` bypasses `checked_paths()` and `check_ancestors()` infinite-loops if `dest` is outside/equal to `archive` |
| Ancestor substitution | Namespace swapped to symlink right after `makedirs` before `copy_once` (STOP, target empty); source root replaced with symlink (STOP); producer pre-copy / pre-sums / archive-root-symlink tests reproduced | **PASS** (within check-then-write limit honestly noted in J5991 `REVIEW.md`; controller still needs `O_NOFOLLOW`/dir-fd sums write) |
| Time boundary & exit checks | `00:59:59.999999` STOP; `01:00:00` PASS; `05:59:59.999999` window PASS / budget STOP; `06:00:00` STOP; aware UTC+0 PASS; `-05:00` / naive STOP; `latest_start_s` 299 / `True` / 300@05:55 STOP; 300@05:54 -> 60 s; 1800@05:30 -> 1500 s; 1800@05:30:00.000001 STOP; window closing during final `verify()`; `exit=False` (`bool`) | **FIX (F3a, F3b)** — pre-copy/pre-sums boundaries solid; post-`verify()` window check missing (F3a) and `exit=False` accepted (F3b) |
| Interrupted transfers & durable diagnostics | Nonzero exit 23 -> single attempt terminal STOP with exit+stderr; matching subset retry succeeds on fresh invocation; rsync temp `.file.Ab12Cd` blocks retry & preserved; truncated file / wrong symlink target / truncated sums all STOP & untouched; real `subprocess.TimeoutExpired` in `rsync_once` returns `exit=None, timed_out=True, stderr='slow transfer stderr\n'` | **PASS** (with privacy note: `sanitize()` redacts `~` and ASCII control chars only, **not** IPv4 addresses or `.local` hostnames — verified with RFC 5737 literal; public-repo commits of diagnostics still require privacy filtering) |

### 2.3 Independent `appledouble_v01.py` Adversarial Validation

| Area | Independent Cases Tested | Verdict |
|---|---|---|
| Canonical templates & live `ditto` | 4,096-byte builder SHA-256 equals observed NAS twin `ed495ce473697c3f7e9dc4559ac0e31d857730418767a52acb1c721b8bd15733`; live local `ditto -c -k --sequesterRsrc` clean file produces 163-byte twin that parses cleanly (`163B/rsrc0`, 11-byte provenance value); `ditto` on file with extra injected `com.example.j5992` rejects (`2 xattrs`); boundary value lengths 1 B and 128 B accepted | **PASS** |
| All 16 J5984 historical truncated sidecars | Verified all **16** exact byte lengths from `jobs/reviews/J5984/FOUR_MOVES_VERIFICATION.json` (`214, 308, 468, 506, 509, 707, 711, 1181, 1185, 2559, 2645, 2885, 3064, 3624, 3969, 4085`): 16/16 prefix SHA-256 digests match J5984's recorded hashes, and **16/16 are rejected** by `appledouble_v01.parse()` | **PASS** |
| 33 additional adversarial binary parse mutations | AppleSingle magic (`00051600`), zero magic, 25/26/38/49 B truncations, version `00020001`, lowercase filler, entry counts 0/1, swapped IDs `(2,9)`, `off1=0x34`, entry gap, bad `ATTR` magic, `dstart`/`dlen` mismatch, non-zero `reserved` bytes 0 & 11, non-zero `ATTR.flags`, `attr_count=0`, non-zero `ATTR_ENT.eflags`, `nlen` 20/22, `voff` gap 156, `vlen=129`, trailing non-zero at `0xEE1`, resource fork flips & lengths 285/287, FinderInfo byte `0x51`, pad byte `0x53`, 4097 B oversize | **33/33 REJECTED** (with **F3c** size-looseness note and **F3e** dead-code / wrong-offset `'entry pad'` test `0x95`) |
| Pairing (`classify`) & parent twins (`check_parent_twins`) | Symlink partner twin accepted; payload-owned `._owned` preserved as payload; `._.`, `._..`, `sub/._.`, FIFO `._f`, symlink/dir parent twins all rejected; **orphan `._SHA256SUMS.txt` without `SHA256SUMS.txt`**, **orphan `sub/._g` without `sub/g`**, **twin for mismatched `sub/g`**, **`parent_twins()` outside `archive`**, **missing `partner` key in `check_parent_twins()`** | **FAIL (F1, F2c, F3d)** |

---

## 3. Audit of Xattr Claims, Proposal Scope, and Retained Gates

1. **Xattr claims (J5985 item 5 / J5987 B1):** **VERIFIED ACCURATE.** Independent local APFS execution confirmed that `rsync -rl --ignore-existing` with `COPYFILE_DISABLE=1 COPY_EXTENDED_ATTRIBUTES_DISABLE=1` does not copy injected source xattr `com.example.j5992`, while macOS attaches `com.apple.provenance` to both the rsync-copied file and Python-written `SHA256SUMS.txt`, creating zero `._*` sidecars on APFS. J5991 honestly states that APFS sidecar absence is not NFS evidence and that `sweep_v03.py` will still STOP on NFS under the standing exact-inventory rule.
2. **Exact proposal scope (J5985 item 4):** **WELL-SCOPED, WITH NARROW FIXES NEEDED.**
   - Explicitly marked **NOT IN FORCE**; no standing rule file edited; `appledouble_v01.py` not imported by `sweep_v03.py`.
   - Explicitly includes parent-directory twins (`._<dest_id>` and namespace directory twins between archive root and destination) and explicitly excludes the 16 historical J5984 truncated sidecars as non-precedent recorded deviations.
   - Before adoption, align **F1** (`partner` must exist and match in `have`), **F2c** (containment guard in `parent_twins`), **F3c** (exact size vs zero-padded wording in item 6), and **F3d** (`partner` field in `check_parent_twins` per item 8).
3. **Retained 13-root audit, integration controller gates, and durable diagnostics (J5985 item 6):** **PROPERLY PRESERVED.**
   - J5991 `REVIEW.md` retains every outstanding J5985 gate unchanged: separate independently reviewed integration controller with fresh fail-closed usage/preservation probes (checked `ps`/`lsof`/`tmux`, paginated PRs, launchd, non-done queue work), single-instance lease, full durable typed inventories, window handling, `O_NOFOLLOW`/dir-fd sums write, and a fresh read-only eligibility/inventory audit of the 13 retained roots before any single-row copy proof.
   - Durable diagnostics caveat: `sweep_v03.sanitize()` bounds length, redacts `~`, and escapes ASCII control characters, but does not strip LAN IPs or `.local` hostnames; the controller / public-PR review must continue scanning diagnostics for private-network details before committing to this public repo.

---

## 4. Reproducible Artifacts Committed Here

- `jobs/reviews/J5992/verify_j5991.py`: standalone reviewer script that checks exact PR #1127 commit/file hashes and diff scope, reruns the producer `unittest` / `pytest` / `r2_preflight.py selftest` suites in an isolated temp dir, and executes every independent adversarial test above.
- `jobs/reviews/J5992/VERIFICATION_RESULTS.json`: structured output captured from running `python3 jobs/reviews/J5992/verify_j5991.py --out-json jobs/reviews/J5992/VERIFICATION_RESULTS.json`.
- `jobs/reviews/J5992/REVIEW.md`: this report.

Elected Chief decision requested. No merge, rule amendment, copy, cleanup, or restart of `J5926` is authorised by this review; `J4659` remains unchanged.
