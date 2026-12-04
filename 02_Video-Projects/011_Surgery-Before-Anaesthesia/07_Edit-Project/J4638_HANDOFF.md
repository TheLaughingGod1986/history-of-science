# J4638 v02 hybrid preparation — independent review required

Codex covering, 3 December 2026. Preparation complete for review, not a production PASS. No generation, accounting mutation, credits, upload, scheduling or motion/audio review occurred. PR 904's v01 remains unapproved; this v02 supersedes that proposal and the incomplete v02 checkpoint.

The source remains PR 788 at 9f04a61a638ea4779b221908a26b715692e1bc8d. Its plan, five boards and prompt audit were ported onto current HOS main without copying the old Quality runner or overwriting current status. PASS1_J3736, PRICE_REVIEW and the old builder are source provenance, never execution authority. J4636 and J2659 remain binding: 93 v03 boundaries, 26 completed free rows and hashes, 67 clean dedicated prompts including the 4.52-second P5:16b, locked narration; 38 Lite/29 Omni, 886 total / 58 pilot / 828 remaining, first submitted take only, zero credit floor, no paid stills or money.

## Current implementation

Use hybrid_runner_v02.py, prepare_hybrid_v01.py and HYBRID_SCOPE_v01_J4638.json. v01 stays as review history. v02 preserves the v01 local state directory, shared charge namespace and prior attempts. The scope is still generation_authorized=false. There is no producer-issued approval or operational release.

J4639 items 1–4: account-menu balance read then reopen settings; original DOM evidence retained for final drift comparison; empty menu balance may use the freshly verified reading, conflicting readings refuse. Omni requires one visible Length slider with offset 5, minimum 0, maximum at least 5 and a displayed 8 seconds; Lite requires its selected 8s chip. Both require a selected 720p control, never a closed settings-pill label or inferred default. The post-cutover UI has not been seen: missing controls stop for Chief, without relaxing the guard.

Items 5–6: the shared WriterLock encloses the actual batch and accounting. A reservation refusal writes no local attempt. Intent and settings records are immutable; any exception before invoking mouse.click resolves an existing pending charge as NOT_SUBMITTED and releases the unused reservation. An exception during/after invoking mouse.click leaves it PENDING. No output or timeout proves no-click. No-click proof is appended separately; original intents are never removed or edited. A crash between durable events stays held for independent reconciliation.

A no-click retry requires a separately merged independent approval of the exact intent and proof hashes. It receives a new deterministic suffix derived from that approval, while preserving every old file and charge. Only zero-amount NOT_SUBMITTED entries with an inactive reservation and no prior output qualify. Submitted/ambiguous attempts still count once toward row and phase/total budgets; verified no-click records consume no credits. Reusing an approval or approving the old no-click again cannot bypass the row's actual submitted attempt.

Outputs receive immutable PENDING_REVIEW receipts before a balance read/settlement. A delayed charge retains the receipt and shared liability. A download timeout records HARVEST_REQUIRED with the existing charge and expected output path. Never invoke submit to retrieve it. Download only that existing generation using a Create-free provider download; after independent verification of identity and bytes, invoke recover. The recover command does not import Playwright or the Flow generation adapter. It needs a separately merged recovery approval with the exact output hash and charge-specific provider debit evidence. It writes missing receipts, appends only the proven posting, releases the reservation and exports spend idempotently. It cannot promote PENDING into CHARGED, clear an unrelated liability or generate an output. Downloading a missing output is an explicit operator step, not an automatic browser recovery or regeneration.

Item 7: adapter_output_sha256 names the hash after the adapter has stripped audio; raw_download_sha256=null and its explanation make the unavailable raw bytes explicit. The silent-output SHA-256 is separate. Items 8–9: phase-specific release and separately pinned reference approval; tests drive run_batch's actual callback using fake Flow/Playwright and real temporary SharedFlowAccounting. All actual generated or recovered assets stay PENDING_REVIEW.

## Approval schema and release

Every approval is a file merged on origin/main, status PASS, an independent reviewer (claude, claudecode, gemini or grok) and evidence ref. This producer must not issue its own approval.

- Runner: kind runner, exact 40-character commit, generation_authorized=true, phases exactly ["pilot"] initially, cdp_tabs_sha256. Review pins v02, preparation, scope/plan/boards/ruling, shared accounting, Flow adapter and helper dependencies. All pinned repository bytes must match the reviewed commit, which must be an ancestor of origin/main. Merge with a merge commit, or explicitly review the resulting main commit after a squash.
- References: kind references, references_sha256 and rows covering the batch. The manifest maps each row to {path: film-media-relative start frame, sha256: exact hash}. Missing/changed starts, house references or Explorer identity bytes stop before opening Flow. Independent visual review is required; pixels/hash identity does not establish style. Free still preparation remains separate and cannot run before the cutover.
- Pilot: kind pilot, exactly all four pilot rows, each status KEEP, sha256, motion_input=true, used_window_reviewed=true. Remaining also needs a later runner approval whose phases is ["pilot","remaining"]. No bulk release follows from a pilot-only approval.
- No-click retry: kind no_click_retry, row_id, prior_tag (e.g. P1_01a), intent_sha256, proof_sha256. Pass --retry-pass for that row only. It grants no paid retake or ambiguous-click release.
- Recovery: kind recovery, row_id, charge, output_sha256, optional attempt_tag for a reviewed no-click retry, provider_debit {charge, credits, ref}. Pass recover --rows <one row> --recovery-pass <merged approval>. The output must already exist at the original expected download path; never copy an unrelated generation into it.

Submission additionally requires HOS011_HYBRID_SUBMIT=1, cutover 5 December 00:00 UTC, 1–5 explicit rows in one phase, --runner-pass, --references and --references-pass (plus --pilot-pass for remainder). Live account digest, selected model, price, 720p/8s/16:9/x1, balance minus all liabilities, exact prompt and attached start pixels are checked immediately before trusted Create. Pending/unposted shared charges refuse. No automatic paid retries, still creation, upscales, Lower Priority or Vertex. The optional zero-price route is not enabled. Use detached execution for any authorised batch exceeding the unattended limit; never start a duplicate.

## Verification and next step

Mini Homebrew Python, no live browser or generation:

    /opt/homebrew/bin/python3 -m unittest discover -s tests -p 'test_hos011_hybrid*.py'
    Ran 51 tests — OK

Includes plan/provenance/timing drift, live model/price/settings ambiguity, zero floor, caps, cutover, pending and duplicate submissions, no-click/ambiguous click, reservation refusal, reviewed retry, phase/reference approvals, delayed settlement, timeout/harvest recovery, hash semantics and idempotent posting/export with actual temporary accounting. Channel check_all.sh 011: ALL CHECKS PASS, script 91.1/100. The isolated worktree uses existing installed dependencies; no dependency versions changed. Initial sandbox-cache and missing worktree dependency failures were resolved by the existing npm cache and node_modules, then all checks reran successfully.

J4639 must independently review the final exact commit and operational dry run with zero Create. It must also verify the separately reviewed four start frames and settlement of every shared unposted charge before closing: those holds are not cleared by these tests. The actual post-cutover settings and selected 720p controls remain unverified. Then J4640 may run only the four-row pilot, within the ruling and date gates. No film stage or generated picture is approved here; Ben's finished-cut watch remains required.
