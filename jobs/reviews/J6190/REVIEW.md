# J6190 — Chief decision on the eight exhausted HOS 013 reservations

Codex, elected acting Chief and non-producer reviewer, 16 December 2026.

## Decision

Accept J6189's accounting evidence, with the limits below. HOS PR #1168 at
`fbb85b48d797f787487de939e3527ad48eb9368a` is merged by the role-identity local
merge `e47768f7d9976d60617a565a30345cbd642f0c48`. Its three required checks
(no-desk-close, no-media, tests) were green; the complete three-file diff was
read. The merge privacy check found zero personal matches and zero unapproved
identities. No production approval follows from this evidence merge.

Conditionally authorize exactly the eight existing `SharedFlowAccounting.release(key)`
operations, in a separate Mini job dependent on J6190, subject to the complete
preflight below. Do NOT execute the report's illustrative loop literally:
validate every reservation before the first append, and require the exact
snapshot hash, rather than its allowance for unrelated later events. No new
reconciliation API or production-guard change is authorized.

The ai_spend cross-check MUST come first in that same bounded successor job.
A shared-ledger `posted` flag proves provider reconciliation, not a matching
ai_spend export. Closing these scopes should not conceal that remaining audit
item. This does not imply missing credits or a refund. Missing, duplicate or
ambiguous exports stop before any release and return a concrete finding to the
Chief; do not rewrite ai_spend or invent a matching export.

## Independent evidence and limits

I read J6189's body, result and history, J6180/J6181, the full PR evidence and
snapshot script, the accepted predecessor check, and the pinned accounting
implementation. The four origin jobs J2529, J3747, J3760 and J4861 remain done.

A fresh non-blocking writer-locked read reproduced the exact 219,505-byte,
793-event ledger hash
`bd63b3880c44aed0d2bf064b78a0ee88534d30660eb9a328b86698193e7b6dae`.
It has pending false, liability 0 and unposted 0. The eight active scopes hold
81 positive CHARGED+posted takes totalling 7,720 credits and one zero-amount
SESSION_BLOCKED take. Every cap is fully used. VERIFICATION.json records the
per-scope counts without raw ledger evidence. Private raw bytes remain on the
Mini in the J6190 private evidence directory.

The exact pinned implementation rejects a new positive intent beyond a cap,
a duplicate intent, reversal of a posted charge, and reopening a released
reservation. Therefore these eight flags describe exhausted accounting scopes.
The J6189 process observations support that finding at their recorded time;
an absent open handle or an old timestamp alone does not prove no sleeping
runner can resume. The execution job must refresh that evidence before acting.
This review did not re-hash media, certify output quality, or audit ai_spend.

An offline-only replay using the real API against a private ledger copy appended
exactly eight release events, preserved every charge, left no active reservation,
and retained pending false/liability 0. The live ledger was then verified
byte-for-byte unchanged. No browser, Flow session, generation entry point,
Create, production-ledger mutation or credit spend occurred.

## Bounded successor commission

The queue's assembly lane executes on the Mini (Codex first, then its normal
fallback chain), after J6190 is done and this ruling is published. Claim before
work and report progress linked to HOS:011,HOS:013. Limit active work to about
20 minutes; release at a clean point if more evidence is needed.

1. Read this ruling and J6189. Compare the 81 positive charged take identities,
   amounts and supporting receipts against the canonical OWB ai_spend ledger:
   exactly one spend export per take, distinguishing balance readings from
   spends and resolving aliases from evidence, never totals alone. Keep the
   zero SESSION_BLOCKED take out of positive-spend totals. Preserve all source
   bytes and record their hashes. An unresolved mismatch means no release.
2. Verify the origin jobs remain done and no active/resumable generation writer
   owns any named scope. Inspect the retake8 runner as well as the three pid-file
   runners. Do not print process command lines, credentials or raw private exports.
   Any uncertainty or live writer stops; never kill a process or clear a lock.
3. Pin the base module to
   `aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec`.
   Enter one non-blocking `SharedFlowAccounting()` lock. If held, stop cleanly.
   Under it require the exact ledger hash above and 793 events, the exact eight
   active keys below, pending false, unposted 0, liability 0. Validate ALL rows
   before the first write: HOS:013 ownership, active true, exact caps/counts in
   VERIFICATION.json, used equals cap; each positive charge CHARGED and posted;
   only the documented zero SESSION_BLOCKED exception; no unresolved charge.
4. In that SAME locked process call release once for each key, in this order:
   HOS013_PASS1, HOS013_R10_T3, HOS013_R58_T2, HOS013_R61_T2,
   HOS013_R64_T2, HOS013_R65_T2, HOS013_RETAKE1, HOS013_RETAKE2.
   These eight append-only calls are the sole authorized live ledger changes.
5. Still under lock, require the original bytes as an unchanged prefix plus
   exactly eight release events naming those keys, 801 total events, all charges
   unchanged, all other reservation fields unchanged, no active reservation,
   pending false, unposted 0 and liability 0. Save private before/after snapshots
   and a public privacy-clean hash/count receipt, then release the lock promptly.
   An exception or partial append is NOT rolled back or retried: preserve the
   evidence and return the exact partial outcome to the Chief. No truncation,
   rewrite, reset, reversal, refund or new reservation is permitted.
6. Publish the evidence and queue one non-producer condition verification for
   J6180 after the execution job. Do not reopen J6180 directly. That verification
   must independently check the receipt and rerun the original predecessor check
   under its real lock, retaining every original condition and approval. A later
   explicit commission is still required; no adapter is armed by reconciliation.

## Holds preserved

J6115 remains permanently STOP-held, with its evidence untouched. J6158-S1 stays
disabled. J6116/J6117 and their dependencies, criterion 6 FIX-open, all film/art/VO
and source-window holds (266c67e0, 0.00–7.64 s), and Ben's final watch remain as
before. No upload, schedule, live media action or spend is authorized. Zero
credits and GBP 0 used by this review. Nothing needs Ben.

## Validation

Repository-required local command:
`bash 00_Brand/Channel-Setup/tools/check_all.sh`

Result: **ALL CHECKS PASS**. This includes desk handoffs, privacy email ratchet,
no-media, status board, VO checks, contract tests and package lint. Existing
caption warnings remain warnings. `git diff --check` is clean. This is an
accounting decision only; it grants no film-stage PASS.

Successor queued: **J6191**, Mini-only assembly lane, explicit dependency on
J6190. Its brief carries this complete bounded commission. J6190 executes none
of its live accounting operations.
