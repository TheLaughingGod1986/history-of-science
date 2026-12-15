# J5984 — Independent Non-Producer Verification of PR #1122 (J5983) and Four Prior J5926 NAS Moves

- **Reviewer:** `gemini` (non-producer specialist worker; no protected approval granted — elected Chief decides next).
- **Date / window:** 2026-12-15, 03:35–03:45 UTC (inside the approved 01:00–06:00 UTC NAS window).
- **Reviewed repair PR:** HOS PR #1122 (`codex/J5983-sweep-repair`), exact head `aeb224fbf34923381cce0ed69a065d6a3ad819a5`.
- **Baseline:** HOS `origin/main` at `12210587903b58886eb7277e9eb8fd62cc5ef89c` (includes J4981/J5768/J5771/J5782 accepted rules and PR #1121 / J5926 stopped-sweep evidence).
- **Operational guarantees:** Read-only NAS verification only. Zero NAS writes, deletes, overwrites, or sanitisation. Zero copies, restarts, or local removals. Zero spend. `J5926` and `J4659` remain held.

---

## Executive Recommendation

1. **HOS PR #1122 (`aeb224fbf34923381cce0ed69a065d6a3ad819a5`): `FIX` (two narrow kernel defects before merge/integration, plus one critical empirical NFS advisory for the Chief).**
   - The core design is disciplined and closes J5926's silent AppleDouble bypass and unguarded retries.
   - Two concrete code/operational defects should be fixed in `sweep_v02.py` before acceptance:
     - **Defect 1 (must-fix bug):** `verify()` treats `SHA256SUMS.txt` as optional (`if pf.SUMS in have:`), so the final post-write `verify(row, dest, baseline)` call at `prepare_copy()` line 126 does **not** require `SHA256SUMS.txt` to exist on disk. Independently reproduced (`INDEPENDENT_TEST_RUN.txt`).
     - **Defect 2 (must-fix operational/binding gap):** `rsync_once()` hardcodes `timeout=1200` (20 min) and discards `stdout`/`stderr` (whereas real J5926 NFS copies took ~66 min across 4 parallel lanes and timed out single-lane at ~95/430 MB; a mid-file timeout kill risks stranding a `.tmp` file that permanently STOPs `-v02`), and `checked_paths()` does not enforce `os.path.basename(dest) == row['archive_destination_id']` when present.
   - **Critical NFS advisory on the proposed `-v02` amendment:** `/Volumes/data` is mounted over **NFS**, and macOS's NFS kernel client generated identical 4,096-byte `com.apple.provenance`-only AppleDouble (`00051607`) sidecars even for `os.makedirs()` and Python `open('SHA256SUMS.txt', 'wb')` — neither of which uses `rsync`. Therefore, `rsync -rl` + `COPYFILE_DISABLE=1` is not proven to prevent NFS `._*` sidecars (local APFS tests cannot reproduce NFS AppleDouble creation). While `sweep_v02.py` safely fails closed (`Stop`), the Chief should anticipate that a bounded `-v02` pilot on NFS may still STOP on kernel-generated `._*` files.

2. **Four prior moved destinations (`J5154/wt`, `J5158/hos`, `J5183_wt`, `J5267-hos`):**
   - **Payload integrity: VERIFIED (4/4 complete match).** All 4 `SHA256SUMS.txt` files match the worker-recorded hashes; all 44,683 regular payload files match `SHA256SUMS.txt` byte-for-byte; all 51,917 reconstructed source entries (quarantined pre-rewrite git trees + 13 Dec `r2_preservation_evidence.json` cache entries + `.git` pointers, including all 9 symlinks) match the NAS 100% with 0 scan errors, 0 missing entries, 0 hash/target mismatches, and 0 non-AppleDouble unexpected entries.
   - **Strict J4981/J5782 rule compliance: NON-COMPLIANT.** All 4 destinations contain unexpected macOS AppleDouble `._*` entries (51,921 total across the 4 destinations; 100% enumerated in `unexpected_*.tsv.gz`, zero hidden). Every single one is a verified `00051607` `com.apple.provenance`-only AppleDouble twin (51,905 canonical 4,096 B + 16 exact byte-prefixes of the same template; 51,917 payload twins + 4 `._SHA256SUMS.txt` twins; 0 orphans, 0 fake magic, 0 non-`._*`).
   - **Handling recommendation:** Preserve all 4 NAS destinations and local `MOVED_TO_NAS.txt` markers untouched; keep all 4 excluded from copying/local cleanup; elected Chief decides whether to formally record them as archive-verified with documented AppleDouble deviation under the stated limitations below.

---

## 1. Independent Audit of PR #1122 (`codex/J5983-sweep-repair` @ `aeb224fb`)

### 1.1 Exact Head, Immutability, and Independent Test Reproduction

Checked in an isolated temporary directory directly from `git show aeb224fbf34923381cce0ed69a065d6a3ad819a5:<path>` (`INDEPENDENT_TEST_RUN.txt`):

- **Diff scope:** Adds 7 files under `jobs/reviews/J5983/` only (`+544` lines, `0` deletions). Does not modify `jobs/reviews/J4981/*`, `jobs/reviews/J5926/*`, `readers.py`, or any production runner.
- **`INPUT_HASHES.json`:** 12/12 file hashes verified against `origin/main` (`12210587...`), 0 mismatches.
- **Original helper preservation:** `~/_desk/J5926/sweep.py` SHA-256 verified unchanged (`c1ae1296b2588249cd1ef51da0af79f05b0b43075f7d36ade378b3ce18b67926`).
- **Independent test execution:**
  - `python3 -m unittest discover -s jobs/reviews/J5983 -p "test_*.py" -v`: **27/27 tests PASS** (0.131 s, exit 0).
  - `python3 jobs/reviews/J4981/r2_preflight.py selftest`: **67/67 checks PASS**, `failed: []` (exit 0).
  - Host `rsync`: `openrsync: protocol version 29 | rsync version 2.6.9 compatible`.
- **Preparation-only boundary:** `sweep_v02.py` has no live CLI (`__main__` exits with proposal-only notice), no local removal code, no marker writer, no git commands, and no default-true environment probes.

### 1.2 Review Against J4981/J5782 Accepted Rules and J5926 Findings

| Requirement | Assessment of `aeb224fb` | Notes |
|---|---|---|
| Strict retry preflights; no retry after `STOP` | **PASS** | Every attempt calls `guards()` (path ancestor/overlap checks, `window() is True`, `mounted() is True`, `usage == []`, `preservation == []`, pinned `payload(row) == baseline`, `pf.dest_preflight`, second `payload(row) == current`). Only `copy_once` returning `False` retries (bounded `1 <= attempts <= 3`, rejects `bool`). `Stop`, `OSError`, and `KeyboardInterrupt` are terminal. |
| AppleDouble / unexpected sidecars | **PASS (fail-closed)** | Zero `._*` exemption. Both valid-magic (`00051607`) and fake-magic sidecars STOP before copy and during copy. |
| Symlink target equality | **PASS** | Symlinks verified by `sha256(os.fsencode(readlink(path)))` in exact typed inventory (`have == expected`), never following referents. `SHA256SUMS.txt` stays legacy regular-files-only while `REVIEW.md` mandates durable external persistence of the full typed inventory. |
| File-only rows & reserved/ambiguous names | **PASS** | Preserves siblings, re-checks pins via `pf.source_payload`, rejects source `SHA256SUMS.txt` and `\n`/`\r`/`\` names. |
| Post-write `SHA256SUMS.txt` presence enforcement | **FAIL (Defect 1)** | `verify()` makes `pf.SUMS in have` optional, so final `verify()` at line 126 passes even if `SHA256SUMS.txt` is absent. |
| `rsync_once` timeout, diagnostics, and destination-id binding | **FIX (Defect 2)** | Hardcoded `timeout=1200` is too short for ~420 MB / 11k-file NFS transfers; `stdout`/`stderr` discarded; `dest` basename not checked against `row['archive_destination_id']`. |
| Proposed `-v02` destination amendment | **SAFE DESIGN; NFS CAVEAT** | Preserves all existing `J5296-stale-readers-r2` directories untouched, applies only to the 13 retained rows, forbids automatic `-v03` rollover, proposes no silent sidecar exemption. However, see empirical NFS finding below. |

### 1.3 Concrete Defects Supporting `FIX` on PR #1122

1. **Defect 1 (must-fix bug — `sweep_v02.py` lines 92–95 and 126):**
   In `verify(row, dest, baseline)`:
   ```python
   if pf.SUMS in have:
       require(have[pf.SUMS] == ('file', pf.sha256(sums)), 'sums mismatch')
       expected[pf.SUMS] = ('file', pf.sha256(sums))
   require(have == expected, 'destination inventory differs (including sidecars/link targets)')
   ```
   `prepare_copy()` calls `verify()` twice: once before writing `SHA256SUMS.txt` (line 117, where `SHA256SUMS.txt` may legitimately be absent on a fresh copy) and once after `open(sums_path, 'xb')` (line 126). Because `verify()` does not require `pf.SUMS in have`, the final verification at line 126 can succeed and return `status='copy_verified_only'` with a `sums_sha256` even when `SHA256SUMS.txt` is missing from `dest`.
   - **Required fix:** Add `require_sums=False` to `verify()`, assert `require(not require_sums or pf.SUMS in have, 'missing SHA256SUMS.txt')`, pass `require_sums=True` at line 126, and add a unit test verifying that missing `SHA256SUMS.txt` on final verification raises `Stop`.

2. **Defect 2 (must-fix operational & binding guards — `sweep_v02.py` lines 39–47 and 68–80):**
   - `rsync_once()` hardcodes `timeout=1200` (20 minutes) and drops `result.stdout`/`result.stderr`. In J5926, real NAS transfers of ~420 MB / ~11,200 files took ~66 minutes across 4 parallel lanes, and the single-lane foreground transfer of `J5133/wt` reached only ~95/430 MB before timing out. Killing `rsync` mid-file via `TimeoutExpired` can leave an orphan temp file on the NAS, permanently forcing `STOP` on the `-v02` destination (with no automatic `-v03` rollover). Make timeout configurable (or controller-managed) and preserve/return non-zero `rsync` return code and stderr diagnostics.
   - `checked_paths()` validates archive containment and source/destination non-overlap, but does not verify `os.path.basename(dest) == row['archive_destination_id']` when `archive_destination_id` is present in `row`. Enforcing that invariant in the kernel prevents caller misrouting into the wrong destination slot.

3. **Empirical NFS Advisory for the Proposed `-v02` Amendment (for Chief decision, not a code bug in `sweep_v02.py`):**
   - `/Volumes/data` is mounted via **NFS** (not SMB).
   - Read-only inspection of the J5926 NAS directories proves macOS created identical 4,096-byte `00051607` AppleDouble sidecars containing `com.apple.provenance` (11 bytes) and an empty resource fork for:
     - every payload file, directory, and symlink copied by `rsync`,
     - `._SHA256SUMS.txt` (created by Python `open(..., 'wb')`, not `rsync`), and
     - `._<archive_destination_id>` in the parent directory (created by Python `os.makedirs()`, not `rsync`).
   - Because macOS attaches `com.apple.provenance` at the kernel/VFS layer on NFS mounts (whereas `test_sweep_v02.py` ran on local APFS, which stores xattrs natively without `._*` files), `rsync -rl` + `COPYFILE_DISABLE=1` + `open('SHA256SUMS.txt', 'xb')` is **still expected to trigger NFS `._*` generation** in a real NAS run.
   - `sweep_v02.py` handles this safely by failing closed (`Stop`). However, if Step 4's single-row `-v02` pilot hits `STOP` on `._*`, the Chief will need either a verified non-NFS/OS-level metadata suppression mechanism or an explicit, separately reviewed narrow rule amendment specifically scoping verified `00051607` `com.apple.provenance`-only twin sidecars (never a blanket `._*` bypass).

---

## 2. Independent Read-Only Verification of the Four Prior Moved Destinations

Performed read-only between `2026-12-15T03:39:34Z` and `03:41:48Z` (134.1 s total across all 4 destinations, inside the 01:00–06:00 UTC window). Full structured evidence: `FOUR_MOVES_VERIFICATION.json`. Complete, unhidden unexpected-entry enumerations: `unexpected_*.tsv.gz`.

### 2.1 Method

For each of `J5154/wt`, `J5158/hos`, `J5183_wt`, and `J5267-hos`:
1. Verified `/Volumes/data` mount, real-directory ancestors of each NAS destination, and local post-move directory contents (`MOVED_TO_NAS.txt` present, `.git` pointer absent, no residual payload).
2. Reconstructed the expected pre-move source inventory independently (without touching live HOS `.git` or running git in any worktree):
   - All tracked regular files, tracked symlinks (exact target bytes & SHA-256), and tracked parent directories from the quarantined pre-rewrite git object store (`~/_desk/J3532/J5311/mini-old-git`, read-only `ls-tree -r -z` + `cat-file --batch`, `GIT_OPTIONAL_LOCKS=0`).
   - All untracked cache entries (files, directories, and symlinks with exact SHA-256s) from the 13 Dec read-only preservation snapshot (`jobs/reviews/J4981/r2_preservation_evidence.json`).
   - Expected `.git` pointer bytes (`gitdir: /Users/benjaminoats/YouTube/History Of Science/.git/worktrees/<old_metadata>\n`).
3. Performed an exhaustive read-only NAS walk (`os.listdir` + `os.lstat`, no pruning, no symlink following, every OSError recorded), computing SHA-256 for every regular file and `sha256(os.fsencode(os.readlink(p)))` for every symlink.
4. Bound each NAS `SHA256SUMS.txt` SHA-256 to `jobs/reviews/J5926/state_lane{1..4}.json`, checked every `SHA256SUMS.txt` entry against the NAS, compared the entire reconstructed source inventory against the NAS, re-derived `SHA256SUMS.txt` byte-for-byte from the NAS payload, and enumerated every unexpected NAS entry with its type, byte size, 4-byte magic, SHA-256, and twin classification.

### 2.2 Per-Destination Results

| Root (`state_lane`) | `SHA256SUMS.txt` SHA-256 matches worker | `SHA256SUMS.txt` files matched on NAS | Reconstructed source matched on NAS (files / dirs / symlinks) | Payload bytes matched worker | Re-derived sums exact match | Scan errors | Unexpected NAS entries (all `._*` AppleDouble twins) | Enumeration `.tsv.gz` SHA-256 (prefix) |
|---|---|---|---|---|---|---|---|---|
| `~/_desk/J5154/wt` (`lane1`) | **YES** (`045585b0...`) | **11,124 / 11,124** | **12,918 / 12,918** (11,124 / 1,792 / 2) | **YES** (420,473,527) | **YES** | 0 | **12,919** (12,918 payload + 1 sums; 0 orphan/fake/other) | `91a6d87c...` (`unexpected_J5154__home-desk-J5154-wt__652ca5dfc7.tsv.gz`) |
| `~/_desk/J5158/hos` (`lane2`) | **YES** (`8394e025...`) | **11,154 / 11,154** | **12,956 / 12,956** (11,154 / 1,800 / 2) | **YES** (421,854,399) | **YES** | 0 | **12,957** (12,956 payload + 1 sums; 0 orphan/fake/other) | `4715f9e7...` (`unexpected_J5158__home-desk-J5158-hos__0595106d01.tsv.gz`) |
| `~/_desk/J5183_wt` (`lane4`) | **YES** (`574a28e2...`) | **11,175 / 11,175** | **12,988 / 12,988** (11,175 / 1,810 / 3) | **YES** (422,085,497) | **YES** | 0 | **12,989** (12,988 payload + 1 sums; 0 orphan/fake/other) | `ee088a75...` (`unexpected_J5183__home-desk-J5183-wt__41920d9dda.tsv.gz`) |
| `~/_desk/J5267-hos` (`lane3`) | **YES** (`2319c82d...`) | **11,230 / 11,230** | **13,055 / 13,055** (11,230 / 1,823 / 2) | **YES** (423,139,059) | **YES** | 0 | **13,056** (13,055 payload + 1 sums; 0 orphan/fake/other) | `1d2c1231...` (`unexpected_J5267__home-desk-J5267-hos__456384b476.tsv.gz`) |

*(Full 64-hex SHA-256 digests for all `SHA256SUMS.txt`, `.git` pointers, `.tsv` and `.tsv.gz` files are in `FOUR_MOVES_VERIFICATION.json`.)*

### 2.3 Symlink Target Verification (9 / 9 Matched)

| Root | Symlink path | Source provenance | NAS target | Target-byte SHA-256 match |
|---|---|---|---|---|
| All 4 roots | `_archive/_archive_orbit/001_Will-We-Ever-Meet-Aliens/07_Edit-Project/capcut_draft_link` | Quarantined git (`120000`) | `/Users/ben/Movies/CapCut/User Data/Projects/com.lveditor.draft/Orbit - 001 Will We Ever Meet Aliens` | **YES** (`d8d7863d...`, 4/4) |
| All 4 roots | `_archive/_archive_orbit/01_Orbit-Character/06_Animation-Exports/animation-index.csv` | Quarantined git (`120000`) | `_Library-Docs/animation-index.csv` | **YES** (`23794746...`, 4/4) |
| `~/_desk/J5183_wt` | `07_Content-Ops/node_modules` | 13 Dec `r2_preservation_evidence.json` | `/Users/benjaminoats/YouTube/History Of Science/07_Content-Ops/node_modules` | **YES** (`669f569d...`) |

### 2.4 `.git` Pointer & Local Post-Move State (4 / 4 Verified)

- On all 4 NAS destinations, `.git` is a regular file included in `SHA256SUMS.txt` whose bytes exactly equal `gitdir: /Users/benjaminoats/YouTube/History Of Science/.git/worktrees/<old_metadata>\n` (`wt2`, `hos1`, `J5183_wt`, `J5267-hos`).
- On the Mini, each of `~/_desk/J5154/wt`, `~/_desk/J5158/hos`, `~/_desk/J5183_wt`, and `~/_desk/J5267-hos` contains only `MOVED_TO_NAS.txt` pointing to the matching NAS destination; local `.git` pointers and payloads are absent.

### 2.5 Exhaustive Analysis of All 51,921 Unexpected NAS Entries (Zero Hidden)

Every unexpected entry across all 4 NAS destinations is enumerated in `unexpected_*.tsv.gz` (51,921 rows total, matching the worker's `nas_appledouble_ignored` counts `12,919 + 12,957 + 12,989 + 13,056` identically):

- **By twin classification:**
  - `appledouble_twin_in_payload`: **51,917** (exact 1:1 twin for every payload file, directory, and symlink).
  - `appledouble_twin_is_sums`: **4** (`._SHA256SUMS.txt`, 1 per destination).
  - `appledouble_orphan_no_twin`: **0**.
  - `dot_underscore_non_magic_or_non_file`: **0**.
  - `other_unexpected` (any non-`._*` file, dir, symlink, or special file): **0**.
- **By binary content:**
  - **51,905 / 51,921** are byte-for-byte identical 4,096-byte macOS AppleDouble v2 (`00051607`) files (SHA-256 `ed495ce473697c3f7e9dc4559ac0e31d857730418767a52acb1c721b8bd15733`) containing an ATTR header at byte offset 84 with `com.apple.provenance` (11 bytes) only and a standard blank 286-byte resource fork.
  - **16 / 51,921** (6 in `J5154/wt`, 5 in `J5158/hos`, 4 in `J5183_wt`, 1 in `J5267-hos`; sizes 214–4,085 bytes; every path and SHA-256 listed explicitly in `FOUR_MOVES_VERIFICATION.json`) are **exact byte-for-byte prefixes** of that same canonical 4,096-byte template (all carrying `00051607` + `com.apple.provenance` only; all 16 of their twin payload files match 100%).
  - In the parent directory `.../2026-12-15/J5296-stale-readers-r2/`, all 4 destination directories also have `._<archive_destination_id>` sidecars matching the exact same 4,096-byte canonical template (`ed495ce4...`).

### 2.6 Explicit Limitations

1. **Deleted local sources cannot be re-scanned:** Because J5926 already deleted the four local directories prior to stop, live pre-move local inventories at 01:17–02:47 UTC on 15 Dec cannot be independently collected. Source reconstruction therefore rests on (a) the immutable quarantined pre-rewrite git object store (proving 100% of tracked files, dirs, and tracked symlinks), (b) the 13 Dec read-only `r2_preservation_evidence.json` snapshot (proving all 78 cache entries including `07_Content-Ops/node_modules`, and 0 untracked local work on 13 Dec), and (c) exact corroboration with the 15 Dec `SHA256SUMS.txt` and `state_lane{1..4}.json` counts (`sums_not_in_expected: []`, `expected_files_not_in_sums: []`).
2. **Transient 13–15 Dec untracked changes:** While exact 1:1 agreement between the 13 Dec reconstruction and 15 Dec `SHA256SUMS.txt` strongly indicates nothing changed in those four stale directories between 13 Dec and 15 Dec, a hypothetical untracked file both created after 13 Dec and deleted before the 15 Dec move cannot be disproven from deleted local directories.
3. **Non-payload filesystem metadata:** File modes, timestamps, ownership, and any pre-move source xattrs are not recorded in `SHA256SUMS.txt` or `r2_preservation_evidence.json` and cannot be independently verified.
4. **Strict rule non-compliance remains:** Under the unamended J4981/J5782 exact-inventory rule, all 4 NAS destinations still fail `r2_preflight.dest_preflight()` (`STOP`) because of the 51,921 unexpected `._*` AppleDouble entries. This verification proves payload completeness and zero non-AppleDouble surprises; it does not grant a rule waiver or cleanup PASS.

---

## 3. Chief Next Steps (No Protected Action Taken Here)

- **Elected Chief decides** on:
  1. Requesting a narrow `FIX` pass on PR #1122 (`aeb224fb`) for Defect 1 (`verify(..., require_sums=True)` on final pass + test) and Defect 2 (configurable `rsync_once` timeout + stderr diagnostics + `archive_destination_id` binding), before merging PR #1122.
  2. How to handle macOS NFS `com.apple.provenance` AppleDouble sidecars for the remaining 13 retained roots (either run a bounded single-row pilot into `-v02` expecting empirical `STOP` evidence, investigate non-NFS/OS suppression, or draft a separately reviewed narrow amendment).
  3. Whether to record the 4 prior moved destinations (`J5154/wt`, `J5158/hos`, `J5183_wt`, `J5267-hos`) as archive-verified-with-documented-AppleDouble-deviation while keeping them untouched on the NAS and excluded from further copying/cleanup.
- **`J5926` and `J4659` remain held.**
