# J4518 continuation checkpoint — unfinished, no runner approval

Codex covering, 3 December 2026. Continue from this branch; do not restart from PR 888. This continuation adds code and evidence to checkpoint 94a9f233. J4518 remains unfinished. No request for independent PASS yet; J4516 remains incomplete and J4517 stays locked. No generation, Create, spend, board/prompt/media changes, merge or public publication.

New in this continuation:

- B1: read-only probe of an existing project in the same 9222 Flow tab established actual Quality controls (DOM_PROBE.json). Opened/closed settings only; selected controls were not changed. Quality has no resolution radio: the Settings trigger pill explicitly carries Video / 720p / 8s. FRAMES_JS now requires exactly that pill evidence while retaining selected Frames and Start/empty-End checks and the strict 1280x720 delivery check. Actual current project is Ingredients/9:16/no Start and correctly refuses. configure_veo_settings no longer returns from the model-only Agent drawer for Frames calls. Prompt bytes are read from the actual contenteditable role=textbox or legacy Slate; ambiguity still refuses.
- N2: opt-in preserve_download is forwarded through real generate_clip to _generate_clip_once. This runner enables it, preserving original download bytes before separate audio stripping. Added immutable submitted and downloaded audit records with actual maker, raw hash when available, delivery_validated=false and keep=false. A confirmed charge is exported before download/balance/technical validation; uncertain clicks do not produce a confirmed audit. Recovery includes archived phase records. These audit records are never a delivered-media receipt or approval.
- B8 partial: new offline test executes real generate_clip -> _generate_clip_once -> submit_create -> guard -> passive-download orchestration with browser-facing leaves stubbed. It verifies exact transported prompt, Frames configuration request, one guard, raw preservation and refusal on occupied output. Another test executes real configure_veo_settings orchestration to prove Frames cannot return via Agent drawer. Actual shared accounting test checks PENDING refusal, confirmed export once, immutable phase records and raw hashes.

Validation: 26 take-4 guard tests PASS; 55 base-runner tests PASS; 52 shared Flow tests PASS; check_all.sh ALL CHECKS PASS; git diff --check PASS. GUARD_TESTS.txt, BASE_TESTS.txt, ADAPTER_TESTS.txt and CHECK_ALL.txt contain current logs. An initial base-test discovery pattern found zero tests; corrected to tests/test_hos013_pass1_runner.py and ran all 55. No real audio or moving-video perception demonstrated.

Remaining before returning a FINISHED exact commit to independent J4516 review:

1. B2: pin mint-jar reference bytes and validate image; unique full-name asset selection with no truncated/newest/first-item fallback; actual Start-slot and exactly one style-chip identity evidence against approved input. Existing unsafe shared attachment adapter remains a blocker; do not generate.
2. N1: clean still editor and distinct nonblocking pre-Create diagnostics; existing screenshot handling remains to repair.
3. B8: full run(still) and run(video) adapter integration fixtures, including attachment mismatch, environment restoration, post-balance/technical failure, accounting/audit export on those actual run paths. Current new test stubs attach/configure leaves, so does not prove image identity or actual settings selection. No substitute for media review.
4. Review N2 complete failure paths (download interruption and post-processing anomalies), rerun checks, privacy-review full finished diff, update PR 888 head only after finished; return exact commit/evidence to independent review. Do not mark J4516 done or release J4517.

A full attachment/adapter repair and meaningful integration fixtures exceed the remaining bounded-work unit. Released at a clean checkpoint under the unattended run-budget rule. No checkpoint push attempted. Local branch codex/j4518-repair at /Volumes/MiniWork/scratch/j4518-repair. Required under-20GB nas_offload.py --apply found nothing old enough to move (1,383 MB internal free); no bulk files created. MiniWork also has about 1.8 GiB free; continue code-only and avoid media builds here until space is reclaimed safely.

Thread read to #7365273462.

---

Previous checkpoint details follow for provenance:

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
