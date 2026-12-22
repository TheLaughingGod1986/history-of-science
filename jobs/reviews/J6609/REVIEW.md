# J6609 — HOS 137 cost-table correction

Codex covering; assembly correction for independent review, not a production PASS.

Base: HOS PR #1227, d0da755656dcb1c988624c94acd8b4fccb75a2fc.

Part 01 Cum D is corrected from 368 to 358: 26 Lite attempts at 5 credits plus 228 original Omni credits. The seven corrected Cum D cells now sum to 1296, matching the raw-board computation and existing JSON total.

The real CLI now parses the segment table and validates every numeric cell against independently recomputed raw-board values: 11 numeric columns across seven segments and the total (88 cells), including generated counts, non-generated counts, Lite counts/costs, Omni counts/duration distribution/costs, all seven published scenario costs, and each column total. Missing, duplicate, extra and malformed rows/cells fail with diagnostics. Markdown numbers elsewhere cannot satisfy these checks.

Regression coverage: 16 tests, using disposable film copies and the actual verifier CLI. Includes explicit 368-cell and 1306-total corruptions; all 88 numeric cells corrupted in turn; composite-value corruptions; missing/duplicate/extra rows; the previous active-cost, availability, scenario and zero-authorization checks.

Validation:
- Fresh seven-board pricing verifier: PASS.
- Pricing CLI regressions: 16 tests PASS.
- status_board --check: PASS (37 status files and BOARD.json).
- Film 137 package lint: PASS (existing captions warning).
- check_all.sh 137: FAIL solely at aggregate package-lint for the pre-existing film 011 schedule.past. All other sections PASS, including contract tests, script 91.8/100 and episode 9/9. No waiver or change to film 011.
- Full Python suite: sandbox run found two process-inspection denials in unrelated J4682 tests (ps unavailable), 550 tests / 3 skips. Rerun with process inspection: PASS, 550 tests, 3 skips (50.973s).

Raw boards, pricing JSON, picture plan, timings, source evidence, status and all scenario arithmetic beyond the single typo are unchanged. Generation remains unauthorized and spend cap remains zero. No new browser observation, generation, credit spend, YouTube action, pilot commission or rule change.

Next: independent exact-head review of the correction, then the Chief can reconsider the held pricing package. Original J6606 and J6232 holds remain in force.
