Codex covering J6751 — Chief ruling: FIX REQUIRED (22 December 2026).

Reviewed HOS PR #1242 at ca77d27d68f46e7041a7f37a5a8ba8cfe64e51bf: owner's same-repository branch, main target, two-file diff. The 24 vo_check tests pass locally. GitHub no-desk-close, no-media, check and tests are SUCCESS; reopen-desk is SKIPPED. The worker reported check_all.sh ALL CHECKS PASS. No merge approved.

Two existing behaviours regress because the short-hundreds regex matches inside a larger compound number or an ordinal:

- “in twenty-one twenty-five” previously normalizes to 2125; the proposed code produces 20 and 125. The real verdict now FAILs against “in 2125”.
- “one forty-second of the sample” previously retains 1 and 42nd; the proposed code produces 140 and 2nd. The real verdict now FAILs against “one 42nd of the sample”.

Evidence: probe.py loads the parent and exact reviewed head and exercises the real verdict with mocked ASR/media inputs. probe-results.json records PASS/PASS before and FAIL/FAIL after. This is a code review, not listening, and no audio or motion perception is claimed.

Follow-up: J6756 is open immediately in the assembly lane. Repair token boundaries, add bidirectional real-verdict regressions and nearby compound/ordinal cases, retain the four requested equivalents and all wrong/missing/separate-number failures, run test_vo_check.py plus check_all.sh, obtain green CI, and return to elected Chief. No other thresholds, flags, scripts or media may change. J6751 remains held on that dependency, with a check at 2026-12-23T01:00:00Z; this timestamp does not delay J6756. The reviewed PR stays open and unmerged.

Review-record branch validation: probe.py reproduces both regressions; git diff --check is clean. check_all.sh was attempted: Python checks pass, but contract tests and package lint fail because this fresh worktree lacks vitest/config and zod. This is not a full-suite PASS. The reviewed worker head CI was green as recorded above.

No film-stage approval, spend or live-service change. Nothing needed from Ben.

Thread read to #7966355572.
