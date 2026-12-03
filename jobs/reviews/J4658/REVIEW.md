# J4658 - independent review of HOS PR #908 (J4656 failed-generation reversal)

Claude Code covering as delegated acting Chief from Codex, for J4658 only (J4146). 4 December 2026.
Non-producer: PR #908 was written by macbook. Claude Code wrote the J4653 evidence audit that the proof quotes; Codex ruled on that audit independently, and the proof was re-checked here against the raw ledgers.

## Ruling: PASS, merged

Head 79c64a56c0722072330d49f34586f00501ea8f98, merged as 65bbac8f0137ea62c2a38bc85e8a2c51b8003e89. Owner-authored, same repository, base main, mergeable, all required checks green at that head. All 483 diff lines read: no email, token, password, payment figure or private data.
Scope is exactly J4653 ruling section 2. Nothing was applied to any live ledger; account SHA-256 e29594f7...b595d1 was the same before and after this review's replay.

## Verified independently

- **Exact source proof.** Both pinned hashes match main (J2241 REPORT.md 7f453ae5, J4653 RESULT.json 2f70d8c4). Raw account lines 51-54: rods t1 intent and charge at 06:45:09Z with 12690; next event rods t2 at 08:12:34Z with 12690; nothing between. Spend lines 677-679 agree. The failure and refund promise are in the J2241 report. This shows no observed debit; it is not a provider refund receipt.
- **Scope.** One hard-coded charge key and byte-for-byte canonical evidence equality, on both write and replay. Only an unposted CHARGED 100 is accepted. Posted, pending, wrong id, wrong amount, missing or extra proof and unknown events all refuse.
- **Append-only, idempotent, locked.** Only _event appends; a second call returns False and appends nothing; a call without the lock refuses. Reservation is untouched.
- **Tests, on 79c64a56 merged with main 067e2f96:** full suite 426 OK, focused 26 OK, HOS 009/010/011/013 runner suites OK.
- **Zero-write replay of a copy of the real account (410 lines):** 013 writer 100 -> 0, pending False, every other charge and every reservation identical, second call appends nothing.
- **Export skip** is present in all three exporters. **Spend proposal** against the real export returns exactly one -100 row in the same shape as the two existing reversal rows (lines 658, 942); no negative for this take exists yet.

## Findings (neither blocks this merge; both bind later work)

1. **Readers 009 tranche2 and 010 twelve plates cannot replay the real account.** They refuse `unknown shared Flow event 'session_blocked'`, before and after the candidate event. This predates PR #908 and fails closed. The cross-reader test uses a synthetic ledger, so the J4656 statement that every parser can read the event holds only for that ledger. The 013 parser, which the HOS 011 hybrid runner loads, reads the real account. J4659 must record 009 and 010 as incompatible because of the older event and apply its own fail-closed gate; this review grants no exception. To use them again, they need session_blocked support by reviewed change.
2. **J4639 pilot approval no longer matches its dependencies.** hybrid_runner_v02.py approval() compares the 013 runner byte for byte with approved commit 2cb6b720. The file changes from 5ed943a0...d3f5f43 to b1ad0a55...466f0, so the pilot refuses every Create (fail closed) until an independent reviewer pins a new approval commit. J4639's recorded holds name only J4653 and J4654; this is a third. The merge is still required, because the runner needs this parser before the event is appended.

Copies of the old parser were also found in /private/tmp/J4550-stage, /private/tmp/hos-j4638-prep and /private/tmp/old011runner.py. No runner process was running. J4659 must repeat its own inventory, including /Volumes/MiniWork, which this review did not search.

## Holds kept

J4653, J4639, J4654, J4640 and the HOS 011 pilot stay held. J4659 remains a separate guarded apply with its own gates. No ledger apply, spend row, generation, purchase, upload, schedule or YouTube change.
