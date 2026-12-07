# J5050 evidence: PR561 re-pin and fresh rehearsal before the Thu 10 Dec window (7 Dec 2026), for elected-Chief review

Preparation only. Nothing was rewritten live, force-pushed, mirror-pushed or frozen, and no bundle was pushed or deleted. Only counts, hashes and paths are recorded here.

## 1. PR561 re-pin (Chief ruling 2 on J4212)
- New pin: `jobs/reviews/J2537/RETAINED_PR_561_TREE_44cbd78a.json`, head 44cbd78a59c5805cf67b23e022753b2ede5dec62 (review/013-pass1-sheets, matching the branch head on GitHub at 09:43Z).
- The old pin `RETAINED_PR_561_TREE.json` (3a47bd83, 58 files) is kept as history, unedited. The new pin points back to it under `supersedes_pin`.
- 69 pinned files (diff_base 6aac5589..44cbd78a): 2 changed vs the old pin (receipts/013/pass1_sheets/INDEX.json, INDEX.md), 11 added (contact sheets, batches 12-14), 0 removed. That matches the brief exactly.
- Method: the same as the original pin. I rebuilt the 3a47bd83 whole-tree inventory hash (0f0cb4f7) from `git ls-tree -r -z --full-tree` and it matched before I wrote the new one. New inventory: 8,775 entries, sha256 in the file.

## 2. Fresh private rehearsal on the current heads: REHEARSAL_RESULT.json, exit 0, `passed: true`
- Source: a fresh `--mirror` clone of GitHub at 09:44Z (1,800 refs: 804 branches, 3 tags, 993 pull refs; refs sha256 d659ad00). main 798f3341, hos-desk a725d38e.
- Driver: `rehearse.py` (sha256 1f69f620). It is J4212's 768cf634 with only the paths changed and the PR561 pin pointed at the new file. It ran on a private `--no-local` copy with no remote and was never pushed.
- Matches before: 9,607 occurrences across 3,218 commits and 1,157 blobs (10 distinct). **After: 0.** Ref-name hits: 0 before and 0 after.
- Ref set unchanged (1,800). Commits mapped 3,571, changed 3,571, dropped 0. Commit-map sha256 6a316de4, ref-map sha256 0b2b9b7c (both maps are in this folder).
- `git fsck --full`: clean. main tree 2df538ea is unchanged (rewritten main be677813).
- Pinned inputs: **211/211 preserved.** PR551 138/138 (head matches pin), PR561 69/69 at 44cbd78a (head matches pin), PR651 4/4 (head matches pin). The earlier exit 5 is gone.
- hos-desk (PR180): 4,163 files, same paths, 322 blobs change under the filter. PR180 stays open.

## 3. Final allowlist (J4212 ruling 3): ALLOWLIST_CHECK.json
- The 37 PRs in the brief are exactly the PRs open at 09:46Z: none closed, and **none opened after 7 Dec** (nothing to list separately).
- Every allowlisted PR's head commit equals its branch in the rehearsed mirror, so all 37 are covered by the rehearsal (0 matches left anywhere).
- PR180 is protected: it stays open and is never merged or closed.

## 4. NAS backups: BACKUP.json
- 18 Nov bundle (repo-backups/J2537-20261118): sha256 d88b84f2…, unchanged.
- 30 Nov bundle (repo-backups/J4212-20261130): sha256 ac66d8c7…, unchanged.
- 284 of the current 1,800 refs are not identical in the 30 Nov bundle, so I made a fresh one: **repo-backups/J5050-20261207/hos-before-rewrite.bundle**, sha256 0c0a4342…ced3d, 1,145,120,966 bytes, the same locally and on the NAS, and `git bundle verify` passes. It is never pushed and never deleted.

## Drift note for the window
These heads are as of 7 Dec 09:44Z. At execution the ops plan's ls-remote drift check still applies: any ref that moves before Thu 10 Dec 08:00 needs the quick re-rehearsal (about 2 min on the Mini) and a fresh bundle before any push.

## Open for the elected Chief
Accept this evidence (window condition 1 on J3532). Conditions 2 to 4 (the day-before notice on Wed 9 Dec, J3012 timing, no running HOS job) are the Chief's and are not touched here.
