# J4212 evidence: refreshed J3532 preparation (30 Nov 2026), for elected-Chief review

This is preparation only. Nothing was rewritten live, force-pushed, pushed to the desk or frozen. No writers were drained and no notice was sent. The tables below record only counts, hashes and paths.

## Backup (step 2)
- New NAS folder: repo-backups/J4212-20261130. Bundle sha256 ac66d8c7…6da6bd, the same locally and on the NAS, and `git bundle verify` passes.
- 1,596 refs: 687 branches, 3 tags, 906 pull refs. main 83532f7b, hos-desk (PR180) a2cf0548. Refs sha256 9dc63a41.
- The 18 Nov bundle was re-hashed and is unchanged (d88b84f2). It was not pushed or modified.

## Fresh private rehearsal (step 3): REHEARSAL_RESULT.json
- Driver rehearse.py (sha256 768cf634), run on a private `--no-local` mirror of the fresh backup. It was never pushed and has no remote.
- Pattern matches before: 9,177 occurrences across 2,972 commits and 1,157 blobs (10 distinct addresses). After: 0. Ref-name hits: 0.
- Ref set is unchanged (1,596). Commits mapped 3,300, changed 3,300, dropped 0. Commit-map sha256 f047835e, ref-map sha256 2f822b32.
- fsck --full: clean. main tree 23f4a8e6 is unchanged; rewritten main is 8071dae5.
- Pinned review inputs: PR551 138/138 and PR651 4/4 are unchanged. **PR561: the script flagged 2 of 58 as changed, so `passed=false` (exit 5).** The cause is source drift, not the filter. Branch review/013-pass1-sheets fast-forwarded 3 commits after its pin 3a47bd83 (contact sheets for batches 12-14). Those commits updated INDEX.json and INDEX.md. The rewritten blobs equal the current source blobs (no pattern in them). The pinned commit maps to 38c799c9 with all 58/58 pins preserved. **Chief: accept the drift, or re-pin PR561 at 44cbd78a.**
- hos-desk (PR180): 4,149 files, the same paths; 322 blobs change under the filter. PR180 stays open.

## Open PRs (step 1): OPEN_PR_FACTS.json
- 63 ordinary open PRs (#658-#842) plus protected PR180. All 63 have unique commits that are not in main. None is merged or patch-equivalent.
- In all 63, the PR diffs and commit messages contain **0** pattern matches. The filter changes only their commit identities, so their content survives the rewrite unchanged on the rewritten branches.
- Each still needs a Chief disposition (carry/merge/close/keep). Escalated; a worker made no decisions.

## Ops (step 4)
- OPS_PLAN_DRAFT.md covers: the recorded source heads, the writer drain order, the ls-remote drift check, and per-ref allowlisted `--force-with-lease` pushes (never --mirror/--all/refs/pull). It includes the hos-desk mapping that keeps PR180 open, fresh copies for the Mini, both MacBook slots and cloud sessions, and rollback from the NAS bundle.
- The final allowlist waits on the PR dispositions above.
- SUPPORT_REQUEST_DRAFT.md now records the 30 Nov counts. It has not been sent.

## Window
1 Dec 08:00-10:00 cannot be reached: the PR dispositions and the PR561 ruling are open, and the Chief has not accepted this evidence. Proposed: **Tue 8 Dec 2026 08:00-10:00 London/UTC**, with a new notice on 7 Dec. That is after J3012's earliest date of 5 Dec; recheck J3012 before execution.
