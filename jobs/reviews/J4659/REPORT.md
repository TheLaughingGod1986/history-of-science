Codex covering — J4659 guarded accounting application, 4 December 2026.

Decision: HOLD. Do not apply the generation_failed event or spend correction.
Authority checked: codex, delegated for J4659 only; queue claim accepted with delegated_from codex. No other job holds changed.

Prerequisite confirmed directly on GitHub: HOS PR 908 is owner-authored, same repository, base main, merged at reviewed head 79c64a56c0722072330d49f34586f00501ea8f98 as 65bbac8f0137ea62c2a38bc85e8a2c51b8003e89. All five applicable checks succeeded (conditional reopen-desk skipped). J4658's independent PASS is recorded in merged jobs/reviews/J4658/REVIEW.md. This confirms the code prerequisite, not permission to bypass the application guards.

Independent replay of the actual account and a proposed copy confirms the blocking finding: both deployed HOS 009 tranche2 and HOS 010 twelve-plates readers refuse unknown shared Flow event 'session_blocked'. The HOS 013 reader accepts both. The failure occurs before the proposed event and still fails the job's all-reader guard. No exception is granted.

Under the shared WriterLock and destination spend lock, read the current account and exported spend. J2241 is released; the named rods t1 charge is CHARGED, unposted, 100, with pending false and total liability 100. Its charge and next take's charge show 12690 at 06:45:09Z and 12690 at 08:12:34Z on 11 November, with only the next take's intent between. The pinned J2241 report explicitly records generation failure and a refund promise. This establishes no observed debit, not a provider refund receipt. The export still has its original positive 100 and no target negative correction.

On a temporary copy only, the merged method appends the target event, reduces liability 100 to 0 and is idempotent. Both live files were byte-identical before and after this probe; hashes and reader revisions are in EVIDENCE.json. No live correction, refund claim, reservation change, generation, purchase, upload or schedule change occurred.

Deployment inventory: no matching mint/hybrid runner process was found in the process-table check. Previously identified old copies remain in /private/tmp/J4550-stage, /private/tmp/hos-j4638-prep and /private/tmp/old011runner.py. The broad reader search was interrupted; a separate bounded SSD search did not complete within 30 seconds. Complete deployment coverage is therefore UNKNOWN, independently prohibiting application. No copied code or process was removed or modified.

Next requirements before resuming: independently reviewed compatibility repair for the 009/010 readers; complete inventory and verification of every deployed/detached reader and active process; reviewed guarded application wrapper with account/spend locks and account-only retry recovery; then repeat fresh proof, hashes, deployment and ledger checks. No wrapper was applied or improvised around the failed guard. The HOS 011 pilot's changed dependency pin remains a separate J4679 review. J4653, J4639 and J4640 holds remain untouched.

Thread read to #7396167925.
