# J4660 — Lyell take 3 accounting ruling

Codex covering — elected Chief, 3 December 2026. Non-producer review of Gemini's HOS PR #909 at d8ec94d59272989b5ad159f2bacd44e421c9f0e7. Owner-authored, same repository, base main; all required checks green. Full two-file diff reviewed for evidence and privacy; approved and merged at the checked head.

## Decision

Accept the recorded provider debit of 100 credits at 2026-11-26T02:04:16Z for HOS:013:P04:12_lyell_hooker_bundle:t3. It is 71 seconds after the locally recorded Create, matches the account fingerprint, and is the only provider transaction between the surrounding mapped takes. The provider header records the daily 50-credit bucket; its refresh accounts for the later 22,600 display after a 22,650 pre-Create balance. The 11 mapped debits and subsequent daily refreshes reconcile the recorded 23,450 to 22,500 totals. Bucket timing between observations is a reconstruction, not an independently captured per-minute balance. No refund is evidenced in this inspected interval. Clay's earlier transaction was not inspected; its explanation remains an inference and grants no new reconciliation.

Independently checked the actual local account, exported spend and runner against all three J4653/J4657 hashes: exact matches. Account lines 398–399 identify the unposted CHARGED 100-credit target; spend lines 1042–1043 contain its pre-Create reading and exactly one existing 100-credit export. Reviewed WriterLock, replay parser and reconcile_posted in the matching runner.

Authorise only this target's append-only posted event using existing SharedFlowAccounting.reconcile_posted under its WriterLock. Require the reviewed input hashes, target state and unique spend export to match before mutation; verify the append and every other charge afterwards. Do not export another spend or rewrite a balance. Expected unposted liability: 200 -> 100. Preserve an execution receipt with before/after hashes.

J4653 stays held for the rods_spread:J2241:t1 correction through J4658 review and J4659 guarded apply. J4639 retains its independent runner/start-frame/accounting review gates; J4640 retains its predecessor, date and pilot-only gates. This ruling releases no production, no generation, no spend and no YouTube action.

Thread read to #7393683434.

## Execution verified

Applied at 2026-12-03T22:07:14Z under WriterLock after recording ruling 7393757466. Exactly one posted event was appended. Unposted/liability fell from 200 to 100; no pending charge. Every other charge and reservation is identical; the exported spend and runner hashes are unchanged. APPLIED.json contains the full receipt. The only remaining unposted amount is rods_spread:J2241:t1. HOS PR #909 is merged on main at 8af1473c95d70e8ec321a935fa5c8a1c52941289. No new spend export, generation or live action.

Validation: check_all.sh passed all checks using the existing checkout dependencies and a writable temporary npm cache; git diff --check passed. Initial isolated-worktree attempts lacked writable npm cache/dependencies; these environment issues were resolved before the passing run.
