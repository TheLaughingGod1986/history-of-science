# J5972 — exact oak correction and offline guarded driver preparation

Codex covering, 15 December 2026. Preparation only, pursuant to J5969. No still was made or renamed. Zero Flow attachments, zero live arming, zero Creates, zero credits, GBP 0. No audio or motion review claimed.

## Exact correction

`mkprompts_v08.py` pins the accepted J5968 v07 manifest (`df2e7061`) and replaces exactly once, reversibly, `autumn leaves on branches in the corners` with `autumn oak leaves on branches in the corners`. It performs that replacement in each of the stored prompt, brief and resolved prompt, recomputes their hashes, re-hashes all three NAS inputs and writes a new v08 preparation manifest beside the unchanged v07 evidence. Suffix `1c0ad477`, continuity lock `ca602071`, house lines and attachment metadata stay unchanged. The proposed future still remains v07; this preparation revision is v08.

- Manifest: `761b10503fc793e88ea06e4b0d8af5a12c9206a6eef864a6f198d660b8bb198a`
- Prompt: `b29dceaed24c8fb3d187e2cda9e01e0b814236246453050c58e2095fae46adb4`
- Brief: `cb401596b6303a48b63bacda391150892066ac7101bffdb9816ed7df91bc3394`
- Resolved prompt: `82b1c3d79c8be70c128093699fb31dae6e3d408599bae75a79f5cbeeb1401b78`

## Driver and fail-closed behavior

`still_driver.py` derives from J5953 at `257e360e` (source hash `780e5227`). `AST_LINEAGE.json` proves 15 original function/class definitions unchanged, including every durable-write helper, crash recovery, SharedFlowAccounting-adjacent staging and literal prompt return. The shared accounting/zero-credit guard implementation is pinned at `aa1a5116` before import. `MAX_TOTAL_CREDITS = 0`, floor zero and `none:J5972-zero-credit-still` reservation stay explicit.

`LIVE_AUTHORIZED = False` refuses submit before paths, browser imports or attachments, even with the submit environment set. A separate reviewed commission must authorise a future change; this job grants none.

The prepared execution path:

1. Re-hash manifest, re-derive continuity lock and verify literal resolved-prompt hash; re-hash the three inputs immediately before attaching. Ordered refs: accepted P4:08a `f622d648`, house finish `cdb8b421`, framing-only guide `e20b07f6`. Exact input hashes exclude the rejected/labelled/archive alternatives.
2. Hold SharedFlowAccounting over pre-upload and generation. Before any upload, persist the complete gallery snapshot. Warm each input once with no Create, verify accumulated chip identities, clear, reload, check balance unchanged and capture the post-upload library. Only then take immutable generation `pre_ids`.
3. Immediately before guarded Create, read the composer chips in visual left-to-right order. Fetch original-size chip media and require exact dimensions and decoded RGB identity against each local pinned input. Unknown, compressed differently, thumbnail-only, additional or reversed chips stop. Save chip JSON and screenshot. Re-read exact editor prompt. No metadata-based prompt reconstruction.
4. Re-read live balance and shared pending/liability; refuse pending debt or insufficient headroom. Preserve the durable no-clobber, file/full-sync and directory-chain-sync pre-Create receipt. Call the existing shared live account, entitlement, model, aspect, High quality, x1 and zero-price validator and trusted click guard.
5. Attribute exactly one new media ID against the post-upload snapshot. Require original-size re-encoded PNG hash to equal the saved PNG and exact detail-page prompt. Ambiguous/mismatched attribution quarantines the output and stops. Reject an output matching any staged prior PNG (including v06); no retry.

Offline review limitation: DOM selectors, original-size chip fetches and exact RGB preservation have not been exercised against Flow in this job. This is intentional, not live browser validation. A changed or lossy upload fails closed for independent review, never falls back to filename inference or approximate matching. No live commissioning is authorised by these tests.

## Verification

Use `/opt/homebrew/bin/python3` on this Mini (Pillow installed there; shell-default Python lacks it).

```
/opt/homebrew/bin/python3 jobs/reviews/J5972/test_offline.py
Ran 11 tests
OK

/opt/homebrew/bin/python3 jobs/reviews/J5972/still_driver.py dry-run
OFFLINE ONLY; live_authorized false; creates 0; attachments 0

/opt/homebrew/bin/python3 jobs/reviews/J5972/mkprompts_v08.py --nas-root '<film NAS>/04_Generated-Clips' --check
CHECK OK

PATH=/opt/homebrew/bin:$PATH npm_config_offline=true bash 00_Brand/Channel-Setup/tools/check_all.sh
ALL CHECKS PASS
```

Focused tests cover the reversible replacement, pinned manifest/refs, blocked arming, prompt drift, swapped/missing/duplicate/extra chips, changed local inputs, zero-credit controls versus nonzero price/wrong model/count, durable receipt-before-callback ordering, existing receipt refusal, crash recovery, injected sync failure, ambiguous/mismatched attribution, duplicate output, AST parity and an offline dry-run that cannot use live accounting. Fixtures mock Create callbacks; none invoke Flow. Full test output, dry-run and rebuild receipts are included. The first repo-wide attempt lacked worktree Node dependencies; the successful repeat used an ignored symlink to the existing checkout's installed node_modules, with network package fetching disabled. No dependency or lockfile changed.

## Review and holds

For an independent non-producer Chief review of this final manifest and executable driver. Producer codex must not review, approve, merge or commission its own preparation. Keep this draft open. A later single-attempt Create needs separate Chief authority and all live checks; all eight acceptance criteria in J5968 CHECKS_v07.md remain mandatory, particularly oak framing, knee pose, explicit octagonal capital and no guide leakage.

Preserved: J5968/v07 evidence; accepted P5:07b `5f9d1ba7`, P4:08a `f622d648`, P5:15a `a7c33f14`; status.json; all film-stage holds; J5717/J5729/J5924/J5668/J5669/J5678/J4643/J4644; Ben's watch; producer PRs #1113/#1116/#1118. No video, assembly, upload, scheduling or public-video change. Nothing requires Ben.
