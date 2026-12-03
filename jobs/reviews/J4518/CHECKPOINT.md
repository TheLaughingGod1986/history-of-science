# J4518 partial repair checkpoint — NOT runner approval

Codex covering, 3 December 2026. Producer: Codex. This is unfinished work based on reviewed commit 81ea79845ff9b027f343b7d8aea0c8b779ddc22a, not a request for PASS. Continue J4518 before returning a finished exact commit to the independent J4516 reviewer. J4516 and J4517 are unchanged; PR 888 remains unmerged and unapproved. No Create, generation, spend, media changes, board changes or prompt changes occurred.

Implemented in this checkpoint:

- B3: explicit actual worker argument for submission; maker attribution in intents, receipts and spend; still PASS cross-checks the canonical frame path, minted receipt hash, board, row, take and maker, with Claude/Claude Code treated as one reviewer family. Codex can independently review a different maker's still.
- B4: complete pre-intent checks before reserving; deterministic failures before entry to mouse.click append a not-submitted resolution and retain the occupied local intent. Release only a reservation newly created by that failed attempt. Existing still-review reservations persist. A click timeout retains shared PENDING and local intent, without retry.
- B5: verify the existing mounted archive parent, then create the new archive directory, then verify that directory. Never create a missing mount stub.
- B6: pin both missing transitive dependencies; convert Git ancestry/show failures to GuardError; force Quality in the model environment around adapter calls and restore the previous environment in finally.
- B7: read-only recovery inventory tolerates torn/unreadable JSON and includes raw download, both armed screenshots and archive receipts with hashes. It never repairs or removes an intent.
- B1/N3 partial: validated settings evidence opens the overlay before the Frames probe; redundant evidence reads removed. Existing strict resolution/Frames checks have not been weakened.
- N2 partial: confirmed CHARGED spend exports in finally even when post-submit processing raises. Existing clicked record remains durable. Full anomaly receipt/raw preservation work remains.
- N4: reject naive cutoff timestamps with GuardError.

Validation: 23 guard tests PASS; 55 base runner tests PASS; check_all.sh ALL CHECKS PASS; git diff --check PASS. New tests use the actual SharedFlowAccounting ledger and temporary Git repository for ancestry and all six dependency drift checks. Video-guard tests cover confirmed, deterministic pre-click and uncertain-click paths, preserving the intended reservation across review. These are NOT full adapter integration tests, and do not satisfy B8. No real still, audio or moving-video review was performed.

Read-only Flow probe on existing port 9222 tab: host flow.google.com, document complete, 50 buttons, zero Slate editors, no exposed Video/Frames/Ingredients/model controls. No page navigation, settings changes or Create. An initial host filter looked only for labs.google and missed this tab; the corrected probe found it but not an editor. Obtain a real read-only project/settings DOM snapshot before changing B1 selectors or removing the 720p control check.

Remaining work before independent review:

1. B1: verify actual Quality settings DOM; explicitly configure Video/Frames in the adapter despite its Agent-settings fast path; reconcile actual resolution controls with evidence, retaining strict 1280x720 delivery checks.
2. B2: full unique asset-name selection without truncated stems or newest/first-item fallbacks; live Start-slot identity against approved t4 pixels/asset; pin and validate mint-jar reference bytes; exactly one verified style chip before Create. Current shared adapter is still unsafe here.
3. B8: offline end-to-end tests through the real still and video adapters, not replacements of make_still/generate_clip. Cover prompt transport, attachment failures, model environment/restoration, duplicate guard, setup sequencing, balance mismatch, technical failure and accounting export.
4. N1: clean/fresh still editor, preserve distinct pre-Create diagnostics and avoid treating a screenshot as an uncertain submission.
5. N2: preserve original downloaded bytes and a durable anomaly receipt before validation raises; review shared strip_audio behavior.
6. Re-run tests/check_all, privacy-review diff, update PR 888's head codex/j4515-row63-t4 with the FINISHED repair only, then return exact commit/evidence to J4516 for independent non-producer review. Never complete J4516 or release J4517 from this repair job.

The remaining adapter/DOM/integration work exceeds a single short continuation, so this clean local checkpoint is released under the unattended run-budget rule. No checkpoint push was attempted. Continue from branch codex/j4518-repair at /Volumes/MiniWork/scratch/j4518-repair; do not restart from the old PR head and lose these fixes.

Operational checks: all three required pulls completed; WW2 has no AGENTS.md in its checkout (studio/RULES.md read). Session tool inspection demonstrated neither audio nor moving-video perception. Under-20GB scratch offload ran; nothing old enough was eligible. Full repository checks initially lacked dependencies; reusing the main checkout's node_modules after verifying identical package-lock.json yielded ALL CHECKS PASS. Raw test logs contain offline fixtures only.

Thread read to #7365273462.
