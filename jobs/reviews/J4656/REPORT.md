# J4656 implementation handoff

Code only; no live account/spend write, generation, upload, purchase or hold change.
J4653 and HOS011 pilot remain held. Chief merge and independent non-producer review
are still required. This worker makes no PASS or final approval.

## Reversal

All three SharedFlowAccounting implementations (HOS 009 tranche2, 010 twelve plates,
013 pass1) accept generation_failed with exact pinned J2241 proof and only the
named HOS:008:P05:13_rods_spread:J2241:t1 unposted CHARGED 100. Replay applies the
same proof/state guards as the writer; unknown events still fail closed. The status
is GENERATION_FAILED, never POLICY_REFUSED or SESSION_BLOCKED. Repeated method calls
append nothing. Exporters skip the failed take; they do not correct old spend.
The reservation remains unchanged. With J2241 already released, liability is 100 -> 0;
an active reservation would retain its cap. No new production permission is created.

The evidence pins the J2241 report, J4653 audit, failure at 08:11Z, refund promise,
and observed 12690 -> 12690. This records no observed debit, not provider-confirmed
settlement of every unrelated discrepancy.

## Spend proposal

Read the local OWB tracked spend ledger, SHA-256 2aed5599c9c0ed49a9314b0347a575a27941b8705dd44b3744581e432d19b8ab.
Line 678 has exactly one flow:spend for this take, amount 100; line 677 is its
12690 pre-Create read. Matching negative corrections found: 0.
This is the local committed export, not a fresh Mini live-ledger read.

proposal.py is pure: propose one spend -100 with id flow:reversal:<charge>, retaining
the original positive record and original timestamps. Use the actual apply time on
the correction. It refuses missing/duplicate/wrong original rows and conflicting
reversal ids, and proposes nothing when an existing negative already names the take.
The guarded apply must repeat these checks under the existing spend writer lock.
No correction was appended in this job.

## Reader deployment and guarded apply gates

Repository search across the three local channel checkouts found exactly three
SharedFlowAccounting parser definitions, all in the changed HOS runners. Other
HOS runners import these implementations. Cross-reader tests replay every writer's
new event into every parser. Unknown event tests prove refusal.

This does not prove which copied runner revisions are deployed on the Mini. Before
any apply, inventory all active processes, checkouts and detached runner copies that
can touch the shared account; stop if any reader cannot replay the candidate event.
Verify merged source hashes and replay a copied proposed ledger through each active
reader. Do not bypass a failure caused by another event. No apply is allowed merely
because this PR merged. Keep the shared WriterLock for the fresh snapshot, exact
proof/state check, append and read-back. Preserve pre/post hashes and verify liability
falls by precisely 100 with no other changes. Under the destination spend lock,
re-read the real export and append the reviewed proposal only if still appropriate.
A retry after an account-only append must finish just the outstanding spend correction.
No history rewrites, duplicate negatives or other J4653 resolutions are authorized.

## Validation

181 isolated accounting/runner regression tests passed before the pure proposal was
added; the final focused generation-failed suite (5 tests) also passed, including
spend proposal duplicates/collisions. Temporary ledgers only; zero provider calls.
