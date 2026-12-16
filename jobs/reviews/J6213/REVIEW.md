# J6213 independent code review — FIX

Codex / GPT family, 16 December 2026. Producer: claudecode / Claude-Anthropic. Reviewed HOS PR #1178 at exact head `c87d5e0cc18a3649ef91b9d22e14f983796d9590`, all 19 added files, the substantive v04/v05 differences and preserved-file comparisons. Read J6203/DECISION.md, J6202/REVIEW.md and J6206 REPORT.md + FIXTURES.json at PR #1177 head `206c77cbcfaf99b5b29147e37f263d52037b8610`. This is the independent technical review, not the separate J6214 acceptance/binding decision.

## Findings

1. **Medium: missing one required scroll ancestor can classify DOM-inactive.** `active_generation.py:55` uses `(!scr && !vp)`, so it rejects absence of both ancestors but accepts absence of either alone when the remaining ancestor fits. REPORT.md says either missing ancestor fails closed. The actual-JavaScript `missing_scrollable_ancestor` probe removes the scrollable class from an otherwise complete fixture: `virtualized=false`, classification `inactive`. Require the verified hierarchy, fail unknown when either required ancestor is absent, and test each missing ancestor independently. Also retain the separate authoritative coverage requirement; scroll geometry alone never proves mounted coverage.

2. **Medium: unknown activity/media shapes outside the two inspected child levels remain invisible to the DOM classifier.** Lines 61–67 check only gallery direct rows and tile-row direct children; date-header descendants and markup outside that gallery are not classified. Lines 60 and 72 catch only orphan elements with `data-media-id` and videos inside tiles respectively. Actual-JavaScript probes with a `flow-pending-tile` inside a recognised date-header or outside the gallery, and a no-source VIDEO outside a tile without an ID, each classify `inactive`, with no unrecognised/busy/video flag. These are synthetic counterexamples, not observations of production. Require unverified activity structures to remain unknown, validate recognised row contents rather than trusting a row class, and account for unsupported/orphan video/media without assuming an ID. Add actual-JavaScript regressions for these placements. If the supported inspection boundary is deliberately narrower, make it explicit and keep a separately verified authoritative source responsible for everything outside it; do not claim the current selectors detect arbitrary unrecognised activity.

**Containment:** all four probes still STOP `unknown` in the shipped `check()` because `COVERAGE_SOURCES == ()`. No probe bypasses that final gate. The findings are defects in the required STATE_JS fail-closed rules and claimed coverage, not a demonstrated ability to attach or Create with this disabled proposal. The default must remain disabled and source-less through correction.

3. **Low: proposed binding references a missing AST pin.** REPORT.md item 6 says to use the submit AST hash in HASHES.json, but HASHES.json contains no submit AST hash. The existing J6180 binding has an `all_driver_definitions.submit` pin that must change. Publish the exact new pin and its canonicalization, and update that definition map in the future proposal. This review computes `3b768707728da14c5226ea58a35ad96e0832f0a4ef0b17b9e7fba1fc01ca64e1` using SHA-256 of `ast.dump(submit_node, include_attributes=False).encode()` (HASH_CHECK.json). This is evidence, not an applied binding.

## Verified protections and comparisons

- Empty source tuple plus a provider returning None prevents every otherwise-passing DOM read from returning final inactive; missing proof is recorded before SystemExit STOP. Known active/incomplete/lock/ledger/wrong-project conditions retain their specific STOP state. An unrecognised forged proof and mismatched proof fields in the required tests do not pass. coverage_proof makes no page call. No new click, type, reload, upload or Create occurs in the guard; only evaluate, bounded wait and the preserved scroll restoration.
- All 18 HASHES.json file pins match. Driver is byte-identical to v04 (`6e896958d43a308765522fedce68e215386256310dc95f1908eaff0fa7745434`). strip_v04 reproduces accepted v03 `5e6818a29b0c11beca824630fbec31ac0aaf4b5acc877c1460d96042cd9b3ce4`. Only submit differs among 29 definitions versus v03. All preserved sibling files match v04; helper/manifest/harness and original test siblings retain their accepted v03 lineage.
- All 32 v04 test methods are AST-identical. The only test adaptation adds passing fields and a module-scoped test-only proof provider, restored in teardown. Separate shipped-default tests import their own unmodified guard. No preserved assertion was weakened.
- Guard call remains inside the same held acc immediately before preupload; STOP prevents downstream clear/attach/Create without retry. LIVE_AUTHORIZED remains False. No production adapter entry point or dry-run was invoked by this review (the latter reads NAS references); offline test mocks and static code inspection supply the relevant proof.

## Validation

Required suite rerun at the exact head:

```
/opt/homebrew/bin/python3 -m unittest discover -v -s jobs/reviews/J6158_S1_v05 -p 'test_*.py'
Ran 168 tests in 9.596s
OK
```

Zero skipped, including all 12 ActualJS cases. Initial sandbox-only run skipped two browser fixture classes; the final recorded rerun used a disposable offline local Chrome with no signed-in profile, production CDP or network access.

```
bash 00_Brand/Channel-Setup/tools/check_all.sh
ALL CHECKS PASS
```

Full outputs: TEST_RESULTS.txt and REPO_CHECKS.txt. DOM_PROBE.py reproduces the four additional probes when the v05 source is present; DOM_PROBES.json records every read and final STOP. HASH_CHECK.json records independent file/definition/test comparisons. The worktree temporarily linked the shared checkout's existing node_modules for repository checks.

## Handoff

Return FIX to the separate non-producer elected-Chief J6214 acceptance/binding decision. Do not adopt, arm, execute or merge #1178 on these green tests. Correct the bounded classifier/proposal defects offline, then obtain independent review. REPORT.md correctly requires the separate v05 active_generation.py pin `bad7a6aba6a89ad1d52686078f95ae1912fcd9f2134859c1c99e28dfe6a5624c`, copied and verified in a new execution directory (the driver hash alone also identifies v04), a new accepted_by/source commit, accurate definitions comparison, changed dependency prefixes/checklist, and a separately commissioned literal-only arming diff/hash. A future correction changes the helper pin again. No binding is applied here.

The authoritative proof source remains missing: J6206 did not observe idle AND in-flight evidence establishing one. Do not create a generation to obtain it. J6195 stays held, old `a470244a…` stays revoked with no replacement, J6115 permanently STOP-held; one Create TOTAL across predecessor/successor, zero credits, zero retries, GBP 0 remain unchanged. No production browser, attachment, generation, account/ledger change, NAS write, art/VO change, upload, schedule, arming, execution or merge. Nothing needs Ben.
