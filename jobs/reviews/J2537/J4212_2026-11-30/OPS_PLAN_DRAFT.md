# J4212 draft: J3532 live-window operations (preparation only, not executed)

Status: DRAFT for elected-Chief review. Nothing here has been run against GitHub. No writer is frozen.

## Source heads recorded 30 Nov 12:41Z (fresh backup)
- refs: 1,596 (687 branches, 3 tags, 906 GitHub pull refs); refs sha256 9dc63a41f5ca6bba5d10c6f9a897f5005ff0c3c125f60020a93c3bf2420378a9
- main 83532f7b8c348620d43eec4c58b26beab1152c50; hos-desk (PR180) a2cf05484aa287ff9f1d3ebac2333f547f43b759
- Backup: NAS repo-backups/J4212-20261130/hos-before-rewrite.bundle, sha256 ac66d8c7...6da6bd (local = NAS). 18 Nov bundle d88b84f2... unchanged.

## Blocking before any allowlist is final
- 63 ordinary open PRs (#682-#842, 9 drafts) need Chief carry/close disposition (RETAINED_DISPOSITION stage 2 needs the ordinary list empty). Inventory: ~/_desk/jobs/J4212/open_prs_20261130.json.
- Allowlist = main + Chief-retained branches + hos-desk (authorized mapping, PR180 kept open, never merged/closed) + 3 tags. Every other branch is either carried and deleted by Chief disposition or left out on purpose, with the reason recorded.

## Window sequence (J3532, after Chief verification only)
1. Announce the day before (new notice needed; 1 Dec is not reachable).
2. Drain the HOS writers in this order, each confirmed idle, not killed in the middle of a job: Mini relay HOS dispatch (stop issuing HOS jobs), the Cursor HOS worker on the Mini (`agent worker --name history-of-science`), MacBook worker slots 1 and 2, and Claude/Codex cloud sessions (no open HOS branches pushed after the freeze time). Record each writer's last pushed sha.
3. Drift check: `git ls-remote` the source; it must equal the 12:41Z refs above (or a fresh backup and rehearsal taken that morning). Any difference: stop, back up again, rehearse again.
4. Rewrite a fresh mirror with the exact rehearsed driver (rehearse.py sha256 is in REHEARSAL_RESULT), then compare its ref-map with the rehearsal.
5. Push branch by branch from the allowlist only, each as `git push --force-with-lease=refs/heads/X:<recorded old sha> origin <new sha>:refs/heads/X`, tags the same way. Never `--mirror`, never `--all`, never refs/pull/*.
6. hos-desk: same lease push of its mapped head. PR180 stays open with its head updated; it is never merged or closed.
7. Verify: ls-remote equals the ref-map for every pushed ref; a fresh clone shows zero pattern matches on reachable objects; main tree is unchanged; PR180 is still open.
8. Machine refresh: Mini, MacBook slot 1, MacBook slot 2 and cloud sessions each make a FRESH clone (no pull or rebase onto the old history). The old checkouts are moved aside, never pushed. Stash/rescue checks: no local branch from before the rewrite is pushed again.
9. Unfreeze the writers. Send the GitHub Support request for pull refs and cached views (SUPPORT_REQUEST_DRAFT.md; Ben's account, not sent by a worker).

## Rollback
The NAS bundle J4212-20261130 restores every ref (lease push back to the recorded old shas). Only the Chief decides to roll back.
