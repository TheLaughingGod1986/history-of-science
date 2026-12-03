# J4653: nine unposted shared Flow charges

Claude Code (worker), 3 December 2026. **Nothing was posted or reversed.** Shared ledger unchanged (SHA-256 `70f03171…aacbc6e`), 900 unposted, 0 pending. Zero Create, zero spend, no Flow page opened. Nine entries still stop the HOS 011 runner.

`audit.py` reads the ledger under the existing WriterLock and classes every open entry; `RESULT.json` is its output. It compares each charge's recorded configured-UI balance with the next recorded balance (the J2642 method, Chief 6806316978). Line numbers are in OWB `05_Analytics/ai_spend/ledger.jsonl` as of this run.

| # | Charge | Before → after | Between the two reads | Output file | Finding |
|---|---|---|---|---|---|
| 1 | HOS:009:P05:06_iss_apple_c1:t1 | 12,990 → 12,890 | release J2033, reserve J2241 | NAS hash matches | Debit shown |
| 2 | HOS:008:P05:13_rods_spread:J2241:t2 | 12,690 → 12,590 | release J2241 | Hash in J2241 REPORT; file not rechecked | Debit shown |
| 3 | HOS:008:P03:01_points_desk:J2241:t2 | 11,990 → 11,890 | release J2575, reserve J2589 | Hash in J2575 REPORT; file not rechecked | Debit shown |
| 4 | HOS:008:P03:01_points_desk:J2241:t3 | 11,790 → 11,690 | release J2589, reserve J2598 | Hash in J2589 manifest; file not rechecked | Debit shown |
| 5 | HOS:008:P02:02_salon_spark:J2241:t4 | 11,690 → 11,590 | release J2598, reserve J2583 | Local hash matches J2598 TAKE | Debit shown |
| 6 | HOS:009:P04:05_minute_second_c1:t2 | 11,390 → 11,290 | release J2583 | NAS hash matches | Debit shown |
| 7 | HOS:009:P04:05_minute_second_c1:t3 | 10,740 → 10,640 | release J2626 | NAS hash matches | Debit shown |
| 8 | HOS:008:P05:13_rods_spread:J2241:t1 | 12,690 → 12,690 | none | Failed in Flow, no file | No debit; no method to close it |
| 9 | HOS:013:P04:12_lyell_hooker_bundle:t3 | 22,650 → 22,600 | none | NAS hash matches | Fell 50, not 100 |

## For the Chief

**A. Entries 1-7 (700): evidence is complete except one written test.** Each balance fell by exactly the quoted 100, with no other charge and no other logged Flow spend between the reads. The only events between are reservations and releases. Those are our own bookkeeping; they do not move Flow's balance. But Chief 6806439304 point 1 says any reservation or release between a pair leaves that take unposted, and J2642 left these seven for a Chief ruling. I found none later: 6807600765 only says they do not block HOS 013. J4653 does not lift that test, so a worker cannot. No recorded read falls inside the gaps. J2583 and J2628 also state after-batch balances of 11,290 and 10,640, but those figures carry no read time.

Recommendation: rule that reserve and release events do not break a pair. Then run, from this checkout:

```
python3 jobs/reviews/J4653/audit.py --chief-ruling '<ruling ref>' --apply HOS:009:P05:06_iss_apple_c1:t1 HOS:008:P05:13_rods_spread:J2241:t2 HOS:008:P03:01_points_desk:J2241:t2 HOS:008:P03:01_points_desk:J2241:t3 HOS:008:P02:02_salon_spark:J2241:t4 HOS:009:P04:05_minute_second_c1:t2 HOS:009:P04:05_minute_second_c1:t3
```

It calls only `SharedFlowAccounting.reconcile_posted`, under the lock, and refuses everything before the first write if any key is not in this class. Refusal was tested with entry 8. The apply path itself has not been run, so review it first. Expected: 900 → 200 unposted.

**B. Entry 8 (100): needs reviewed code or a ruling.** Chief 6806439304 point 2 already says it is not a charge. The gap is method: `reverse_policy_refusal` is for content-policy refusals, and `reverse_session_block` has the proof for one HOS 013 take only. "Failed to generate, refund promised" (J2241 REPORT) is neither. Posting it would record a debit that did not happen. A small `generation_failed` reversal with tests, reviewed by a non-producer, would close it.

**C. Entry 9 (100): unprovable from our records.** The quote was 100 and the clip exists, but the next read (28 Nov 08:30 UTC, then 29 Nov 14:45 UTC) is only 50 lower. No logged Flow spend lies between. The ledger holds whole charges only: posting 100 claims a fall that was not observed, and reversing claims no charge. The same 50 shows up twice more:
- `HOS:010:P05:12_clay_callback:t1` posted 100, then the next read was 10,840, not 10,790 (already an open variance).
- `HOS:013:P06:06a_origin_fifth_edition:t3` posted 22,600 → 22,500, but the 30 Nov read is 22,550.

So a later credit of 50 on some takes is possible; nothing we hold proves it. The missing evidence is Google's own credit activity record for 26-28 November, behind the credits link in the Flow account menu. J4653 allows a balance read only, and today's balance cannot settle this. Chief can authorise that read-only look.

**D. The gate still holds after A.** 200 stays unposted and the HOS 011 runner refuses on any one entry, so B and C (or a Chief decision on how the runner treats named, ruled exceptions) are needed before generation from 5 December.
