# J2537: migration disposition of retained review PRs

18 November 2026, Codex, elected acting HOS Chief. This decision supersedes only the **keep open** portions of the earlier rulings below, for the repository migration. It authorizes closing these three PRs unmerged after this record is merged. It does not authorize merging their contents, deleting their branches, changing production pins, accepting pictures or integrating billing code.

| PR | Earlier ruling | Migration disposition |
|---|---|---|
| [551](https://github.com/TheLaughingGod1986/history-of-science/pull/551) | desk6808560760; J2652 awaits independent review of ad52a2dc | Close unmerged; retain codex/J2498-timing-rough and exact source tree. Pending review remains pending and can use the closed PR's Files tab and existing branch URLs. |
| [561](https://github.com/TheLaughingGod1986/history-of-science/pull/561) | desk6822483718; review-only sheets, never merge | Close unmerged; retain review/013-pass1-sheets. All images, index hashes and branch URLs stay available; no KEEP ruling is inferred. |
| [651](https://github.com/TheLaughingGod1986/history-of-science/pull/651) | J3059 comment6984410397: exact d047b064 offline only | Close unmerged; retain codex/J3050-billing-proposal. Offline acceptance and every production hold remain unchanged. Future integration requires its own scoped PR and independent review. |

The three RETAINED_PR_*_TREE.json records pin each full source tree by Git tree OID and SHA-256 of its complete NUL-delimited git ls-tree inventory. They also record each added/modified file in the PR's merge-base diff with its Git blob OID and SHA-256. Deleted paths remain recoverable from the recorded diff base and head. This is a preservation inventory, not a copy of these unreviewed files onto main.

Closing a PR does not delete its source branch or prevent a reviewer opening its files/comments. These heads and branch names must be checked immediately before closure; if any changed, refresh the inventory first. Never close, merge or push the protected desk PR180.

## Rehearsal and cutover prerequisites

Stage 2 is complete only after this record merges and the ordinary open-PR list is empty. Recheck the list at the actual cutover, since new work may arrive. Stage 3 must capture all old refs, including these three source branches, in the full NAS bundle and verify that bundle before rewriting any mirror. Keep the bundle private, never push it, never delete it. Record bundle checksum and ref inventory in the rehearsal evidence.

The eventual rewrite must preserve branch names and produce an old-to-new commit map. Compare every non-address-bearing blob on these retained heads byte for byte; enumerate every altered blob, including any changed hash-pinned input. If a changed blob is still an active production input, resolve and re-pin with its owning job before cutover, never silently. Until then the production branches and all existing pins remain untouched. Review URLs referring to a branch keep the same branch name; commit-specific URLs need the recorded old-to-new mapping after cutover. Old PR/cached commit visibility needs GitHub Support; closure alone does not remove it.

No history is rewritten by this record. A successful rehearsal, day-before notice to Ben, HOS writer hold, verified NAS backup and machine refresh/checks remain mandatory for the live window. OWB history waits for the later separately scoped stage after the studio move. No money, generation, film approval or YouTube change.

## Validation

All three complete tree inventories and all 200 changed-file SHA-256 values match their recorded source commits. Required `check_all.sh`: **ALL CHECKS PASS**. `git diff --check`: clean. No personal addresses were copied into these records.

## J4215 batch 1 — 30 November 2026

Codex, elected acting Chief (relay rechecked before the merge). Preparation only.
J3532 remains held, the 1 December window is cancelled, and no rewrite, writer
freeze, force-push, Support submission, generation or production advancement is authorized.
The older closure authority above covers only its three named PRs, not this inventory.

Fresh inventory: **64 ordinary open PRs plus protected PR180**, all owner-authored,
none from a fork. Exact heads, branch names, API-reported bases, draft flags and
creation order are in [INVENTORY.json](J4215_2026-11-30/INVENTORY.json).
The review integration baseline was `83532f7b`; PR658 was tested against that
current main, rather than relying only on its old CI. The oldest four ordinary
PRs were reviewed in this batch.

| PR and exact head | Decision and preservation | Next action |
|---|---|---|
| [658](https://github.com/TheLaughingGod1986/history-of-science/pull/658) `7780d72740804437cd4625100bc90b3efc152d54` | **MERGED** at `a43a14de6edc591f90a1764600332e4fc17e94e0`, 30 Nov 13:10:37Z. Preserve the dated 19 Nov read-only listing report. Saved snapshot independently confirms 69 rows, 40 public and 6 scheduled. This accepts an historical audit record, not a fresh Studio read or a new film PASS. Source branch retained. | Complete. |
| [659](https://github.com/TheLaughingGod1986/history-of-science/pull/659) `903396221ab9bf4a2326ba9505c727b362df4184` | **RETAIN OPEN / FIX before merge or closure.** All 30 changed files are absent from current main; this is useful unique topic research, not disposable duplication. Contains both 120/121 baseline drafts, which overlap the two reviews below. Preserve branch and exact input pins. | Carry the two topic drafts together with their review refinements in a normal reviewed change after the specific fixes below. Do not merge the baseline over either refined topic, and do not close until preservation is verified. |
| [660](https://github.com/TheLaughingGod1986/history-of-science/pull/660) `904015903bab8e61b92f2847bc6b4dd269cc6d02` | **RETAIN OPEN / FIX.** Keep all 17 changed files. The review counts Vision, third-eyelid and eye-evolution videos as strictly on-topic crying neighbours; its zero-off-topic assertion is unsupported by its own titles. The 96/100 GO is not accepted by this migration review. | Correct the neighbour classification and count using crying-specific evidence; retain broad eye videos as adjacent references only unless their relevance is demonstrated. Reconcile draft and review before carrying. |
| [661](https://github.com/TheLaughingGod1986/history-of-science/pull/661) `f5296dc24e11780d11963b8c9027fed8cf9dfa4c` | **RETAIN OPEN / FIX.** Keep all 17 changed files. The review labels cat history, vertical pupils and cat-related disease videos strictly on-topic purring neighbours. Its own table lists more directly relevant purring candidates, which should be assessed instead. The 96.5/100 GO is not accepted by this migration review. | Correct the neighbour evidence, preserve the improved title/Short-hook drafts, and reconcile against PR659. No facts lock or production approval follows from retaining the drafts. |
| [844](https://github.com/TheLaughingGod1986/history-of-science/pull/844) `abc684c2a714fa7cfc6114c3ea1f33bc85253f85` | **RETURN TO J4212 / AMEND BEFORE MERGE**, excluded from J4215's closure prerequisite. Snapshot findings only accepted. | Keep original PR561 pin `3a47bd8322cf890de98d8eaf765e102472498f98` and all 58 mapped inputs. Separately inventory current `44cbd78a` (two index updates and eleven new contact sheets), proving every current byte and mode survives filtering. No picture KEEP. Refresh backup/rehearsal/per-ref plan after dispositions; no live cleanup permission. |

For both topic reviews, current `studio/RULES.md` also requires measured search
volume, competition, the recent upload-volume lane check, and English-market
qualification where available before a new topic lock. The supplied autocomplete,
view counts and subjective scores are not those measurements. Preserve the dated
19 Nov evidence, but do not treat it as satisfying the 30 Nov gate. Update the
proposed 22–27-second Shorts recipes to the current 16–19-second rule before any
production use. Scientific claims remain UNVERIFIED; this batch changes no spoken
line or WIP/film stage. These are concrete PR fixes under this same job, not a new
production task or a request for Ben.

### Preservation and verification

[REVIEW_PINS.json](J4215_2026-11-30/REVIEW_PINS.json) records complete tree OIDs,
SHA-256 of NUL-delimited tree inventories, diff bases, and mode/blob/byte-count/
SHA-256 for all 73 added or modified files across the five pinned PRs. This
preserves exact review identities without copying unapproved code or film files
to main. Existing PR551/561/651 inventories and original pins are unchanged.
Retain source branches; a changed head requires a new inventory before any action.
These git pins do not replace the required private verified NAS backup.

PR658 current-main integration: `check_all.sh` **ALL CHECKS PASS**;
private-network tests **5 tests, OK**; staged diff whitespace clean; all applicable
GitHub checks successful (desk reopen intentionally skipped). No current Studio
state was inferred from its historical report. No secrets or account/private
network details were added to this evidence.

After PR658 merged: **63 ordinary PRs remain open, 62 excluding PR844**;
three have explicit retain/fix decisions above and **59 others still need their
first disposition review**. Next chronological unreviewed PR is **667**, followed
by 668–671 (offline billing proposals/reviews; preserve their production holds).
J4215 is **not complete**. Resume this job with the same inventory and refresh
heads before action. Any new evidence PR, including this batch's own record,
needs an explicit disposition and must be counted in the final fresh inventory.
Do not substitute a blanket merge or close sweep.

## J4215 batch 2 — 30 November 2026

Codex, elected acting Chief. Reviewed the next chronological group, PR667–671,
against main `99a571b2`. All five remain owner-authored, same repository, base
`main`; their exact heads and complete tree/diff-file pins are in
[J4215 batch 2 pins](J4215_2026-11-30/BATCH2_REVIEW_PINS.json).
No proposal code is integrated, no production state changes, and J3149's
existing decision remains in force. This is preservation, not a fresh billing
or music-production approval.

| PR | Exact head | Supported disposition |
|---|---|---|
| 667 | `c0c1848f89d99bcc656d1aa862428b605bd678c9` | Close unmerged **after this record lands**. Earlier offline proposal, superseded by PR669's repair but still required to reproduce J3145 findings. Retain `cursor/J3141-score-guard`, the full exact tree and original review inputs; do not merge its implementation. |
| 668 | `8ee5ae73b2fce1300ea009422577f8e877b7d36c` | Carry all four J3142/J3145 review/probe files byte-for-byte in this record's PR, then close as preserved by that carry. Both FIX findings remain historical evidence against their stated exact inputs, not against a substituted newer proposal. Retain `gemini/j3142-review`. |
| 669 | `11ed0c86d925dca5cbbbd1a2abef71326f1b6b7a` | Close unmerged **after this record lands**. J3149 explicitly prohibits merge/deployment of this offline proposal; preservation on `macbook/J3147` keeps the accepted offline repair and all seven files available for later separately scoped integration. Existing no-account-call/no-spend holds remain. |
| 670 | `aada28a66e9b378d37bb24bdedfa321005e43410` | Carry both J3148 review/probe files byte-for-byte, then close as preserved by that carry. Its PASS covers only the pinned offline repair. Retain `macbook/J3148` and PR669's input pin. |
| 671 | `c1455b66964bdf282bc27975d04bd3029c989256` | Carry J3149 DECISION.md byte-for-byte, then close as preserved by that carry. The decision accepts offline repair only; production, tariff/capacity evidence and independent integration review remain required. Retain `codex/j3149-decision`. |

The carried files were absent from current main. Their original modes and SHA-256
values are verified against the pins; no finding or spoken line is rewritten.
Nineteen changed files across five complete source trees are pinned. Keep source
branches and include all these refs and historical review inputs in J4212's
verified private backup and eventual old-to-new map. Original PR561 pins and
all 58 mapped inputs stay unchanged; PR844 remains returned to J4212 for its
separate current-head inventory amendment.

Fresh offline verification of PR669's exact extraction: **22 unit tests OK** and
**12 independent J3148 adversarial suites OK**. Fixtures are temporary, network
imports and account access are prohibited by the suite, and production tools
were read as historical test inputs only. This confirms reproducibility, not
current tariff/capacity or a production PASS.

Before these closures there are **63 ordinary open PRs**, **62 excluding PR844**.
After all five supported closures the expected counts are **58** and **57**
respectively: three prior topic FIX dispositions and **54 not yet reviewed**.
Next unreviewed PR is **673**, then 674 and the wrong-base review PRs 678/679.
The carry/evidence PR itself must be reviewed and merged before closures and
counted while open. J4215 stays incomplete; no live cleanup is authorized.

Batch 2 validation: `check_all.sh` **ALL CHECKS PASS**; private-network tests
**5 tests, OK**; carried Python probes parse; exact carried bytes/modes and
all source pins verified; staged whitespace clean. No secrets, account addresses
or private-network details added.

### Batch 2 publication status

The validated branch is committed locally as `codex/j4215-batch2`. Automatic
approval review rejected its push because it considered the review/provenance
payload sensitive and did not establish destination/payload authorization.
No retry or indirect publication was attempted. No carry PR was opened, and
PR667–671 remain open: the preservation-before-closure condition is not met.
Actual remaining count is **63 ordinary open, 62 excluding PR844**; five now
have conditional dispositions, three remain FIX, and 54 await first review.
An authorized publisher must independently inspect the entire diff and resolve
the publication restriction before pushing. Then review/merge the carry and
verify exact heads before any of the five closures. The source branches remain
untouched. Resume this same job; do not create another sweep.

## J4215 batch 3 — 30 November 2026

Codex, elected acting Chief. Preparation only; J3532 stays held and the
1 December window remains cancelled. Reviewed the next chronological group,
PR673, PR674, PR678 and PR679, against main `2ddfaa29`.
All four are owner-authored and same-repository. Exact heads, API bases,
complete tree identities and changed-file byte/mode pins are recorded in
`J4215_2026-11-30/BATCH3_REVIEW_PINS.json`.

Live reconciliation: PR848 merged batch 2 at `2ddfaa29`; PR667–671 were
closed unmerged on 30 November at 22:05Z. Their conditional preservation
dispositions are now fulfilled. PR844 was merged separately at `e5658bcf`
on 30 November 14:46Z, with the original `abc684c2` head. This batch does not
endorse that merge as satisfying the requested amendment: its evidence still
offers accepting drift or re-pinning. J4212 must instead keep original PR561
`3a47bd8322cf890de98d8eaf765e102472498f98` and all 58 mapped inputs, and
separately inventory current `44cbd78a`, preserving every byte and mode.
No picture KEEP or live cleanup follows from the existing evidence merge.

| PR and exact head | Supported disposition after this carry lands | Preservation and limits |
|---|---|---|
| 673 `d61972b256968051607783a36372524190db9ac2` | Close unmerged after carrying all three J3151 review/reproducer files byte-for-byte. | Preserve `codex/J3151-review` and the exact reviewed integration `f21ab5b9a4f0a2143fb4cb91b1c82822185b1783`. Historical FIX remains valid against that input. No new integration approval. |
| 674 `6f342cbc391cea224d933b0bd5015e88e37f1a37` | Close unmerged after carrying J3152 DECISION.md and REPAIR_SCOPE.txt byte-for-byte. | Preserve its source branch and full pinned tree including the old HOS009 status file. Do not apply the historical status update over current main: its handoff to J3154 is past; the decision and repair scope preserve that history without reverting the board. |
| 678 `e93bf01ed9d371528b297a892ce841826393d57e` | Close unmerged after carrying all six J3158 review/probe files byte-for-byte. | Its base is `macbook/J3154`, not `main`. Carry evidence only; retain `codex/J3158` and reviewed input `c2dc9859c1c0242362fa7d611a7dc9de6dca5b12`. No proposal code is carried. |
| 679 `aa75d7aac172a3f5c69686a97f4d61109315c2df` | Close unmerged after carrying all eight J3163 review/probe files byte-for-byte. | Its base is `macbook/J3154`, not `main`. Retain its source branch and tested input `faa8f75731a91d50b9ce999a4b80c4fa4562fce9`. Historical advisory PASS concerns only that offline repair; it is not current deployment, tariff, activation or music approval. |

Nineteen evidence files are carried unchanged; the twentieth changed file
(the historical status record) remains pinned on its original branch. All
source branches and commit-specific review inputs must remain in J4212's
verified private backup and old-to-new mapping. This overrides only the
historical requests to leave these evidence PRs unmerged: it does not merge
any implementation, reopen an allowance, change film status or waive a gate.
The source probes and findings were read; their reported test results are
historical, not newly rerun acceptance tests.

Fresh inventory before this carry: **56 ordinary open PRs plus PR180**,
recorded in `J4215_2026-11-30/BATCH3_INVENTORY.json`. After the four supported
closures the expected count is **52 ordinary PRs**: three prior topic FIX
dispositions and 49 awaiting first review. The next chronological unreviewed
PR is **682**, followed by 683–685. Count any new evidence PR separately
while open. This job is not complete; resume J4215, not a duplicate sweep.
PR180 is untouched.

Batch 3 validation: required `check_all.sh` **ALL CHECKS PASS**; channel
structure check passed; tracked-file private-network scan clean; staged
whitespace clean. All nineteen carried file bytes and modes match their
original inputs; Python probes parse. No secrets, account addresses or
private network details were added. No film or production-tool file changes.
