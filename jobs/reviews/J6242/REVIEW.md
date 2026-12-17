# J6242 — HOS 137 corrected picture-plan readiness

Codex covering as elected acting Chief, 17 December 2026. **FIX. Generation cap remains 0 credits.** PR #1191 stays open and unmerged; J6232 stays held for correction and independent review. This is a text, timing and scope review, not a watch/listen or a film-stage PASS.

## Exact evidence

Reviewed HOS PR #1191, owner-authored, same repository, base main, head `9fed99b4b8b5330819318d458aa4390e3961b8e2`, against all six requirements in merged J6232 REVIEW.md. All reported CI checks succeeded (desk reopen skipped); no PR comments or reviews supplied a prior ruling. Read all seven boards, overlay timeline, plan, asset/cost manifests, shot list, fix response, timing audit and relevant builder logic alongside locked scripts, FACT_NOTES and VO rulings. Chief status still elected codex immediately before this ruling.

The independent read-only `audit.py` and `AUDIT.json` verify all seven WAV hashes and seven word-file hashes against available NAS/repo inputs, plus all three style/character reference hashes. There are 139 rows, 132 distinct generation prompts, 636 estimated first-attempt video credits under the proposed Lower Priority mix, no in-word long cuts at the existing 5 ms tolerance, no long holds outside 4–6 seconds, and no overlay overlaps. Recalculated runtime is 605.38 seconds. No audio or moving-video input was demonstrated or claimed.

## Six-fix assessment

1. **Overlay timeline: FIX, materially improved.** The named P1:05/P1:06/P2:03/P4:04 bundles now have independent, non-overlapping timing and readable WHO durations. However, full spoken-marker synchronization and timeline coverage are not complete (corrections below). Actual long overlay count is **70**, not the fix response's hard-coded 65; Shorts count is seven.
2. **Seven drift rows: KEEP for planning.** All seven named rows now have explicit picture/word alignment, with reported offsets between -0.38 and +0.35 seconds. The boards give concrete actions instead of a deferred edit slide. Independent word-boundary/hold checks agree. This does not approve eventual generated motion.
3. **Buildable shots: KEEP for planning.** All 132 prompts are distinct; the former repeated oven coverage now follows testing, temperature, boiling comparison, rubber behaviour and patent beats. Editorial text is separated from prompts, continuity references are pending predecessor KEEP rather than claimed assets, and source-row mappings are supplied. Sweden and glass apparatus replace the two previously identified unsupported details. Future source/identity and generated-image QA remain required.
4. **Shorts timing: FIX in animation only.** Both cross-cut overlays and exact loop source intervals are now specified; 18.74/18.65-second totals and J6033 overlay lock are preserved. But both title banners explicitly hold still for **4.4 seconds**. Keep the locked 9–14-second window and wording; change only animation, for example 0.5-second entrance + 4.0-second hold + 0.5-second exit. Check the eventual moving loop join against frame 0; a written interval is not a motion PASS.
5. **Asset/cost manifest: KEEP as provisional inventory, NOT commission-ready pricing.** All 132 start stills are budgeted and references identified. Unknown Omni 6/8-second options, prices and 9:16 still price remain explicitly unconfirmed; 636/954/1272 are estimates, not caps. Fresh live UI verification and normal ai_spend reconciliation remain required before any separate commission. The attributed 9,980 observation is not a reservation. Do not turn unknown still cost into an unconditional zero-cost total.
6. **Single timing source: KEEP for planning.** Chapters, breaths, cards, runtime and exact input hashes agree under the explicit 1.00x edit assumption. Preserve this assumption, or retime everything together after an authorized transform.

## Focused corrections

- **Finish the pulse graphic at its spoken time.** P1:OV09 displays `1.0 s pause` at 52.8–56.0 seconds, but the actual words are `paused` at 60.76, `one full second` at 61.60–62.64 and `repeated` at 63.32–63.92. No overlay covers that latter span. Split or stage the waveform graphic so the pause annotation arrives with those words, without stacking over P1:OV10. Preserve the 1.8 ms and blink comparisons.
- **Keep the mouse proof visible through its result.** P4:OV12 ends at 83.60 before `four` at 84.02–84.38; P4:OV13 ends at 91.50 before `survived` at 91.60–92.30. Stage the eight/four grouping and survival result on their actual words and retain it through the result, with no static hold over four seconds. Do not reveal the complete outcome early as one undifferentiated text block.
- **Audit all required markers, not only named examples.** World War I is spoken at P3 83.36–83.96, but there is no WHEN/timeline marker for that era: P3:OV08 only says `Used in gas masks`. The final P5:OV15 is a single 3.8-second block of many dates; it is not an explicit building timeline as dates are spoken. Supply a marker-to-overlay map for every locked WHO/WHEN/DATA/SCALE/FACT item, including the full Post-it adoption sequence, with incremental states and actual times. Existing date stamps may be reused in that design; no extra spoken words are needed. Specify short individual labels and staged layouts for the dense comparison/timeline text so the house four-word label rule and readability can actually be checked.
- **Fix both Shorts' 4.4-second static holds** as above. Extend the audit to Shorts, not just long static holds, and derive counts from the actual timeline. Keep existing approved caption/title/R7 text and timing windows.

Write a new v04 proposal and fix-by-fix response; preserve v01/v02/v03, locked script/VO and all previous evidence. No generation, new VO, live action or spend. Independent readiness review follows immediately when ready. Do not reuse this decision as permission to merge the uncorrected plan or begin a batch.

## Long-VO prerequisite

PR #1136 remains OPEN at `fe40a47fcfbc1b1399796d3405cb1319233294a2`, with no GitHub comments/reviews. Its RERUN_vo_check.md reports Parts 02–05 PASS and only the expressly accepted Åke flag in Part 01, matching J6027's conditional ruling. Preserve that ruling; this job neither re-listens nor approves the checker patch. J6032 is marked done but its publication is not complete. Route the exact PR back through the existing J6032 review/publication path, with whole-diff privacy/code review, negative tests and ordinary Chief merge checks. It must resolve before production spend; no fresh VO commission is needed.

## Verification and handoff

`check_all.sh 02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World`: **ALL CHECKS PASS**, exit 0 (script 91.8/100). These repository checks do not assess the remaining editorial defects. `git diff --check` clean. Checks used the existing HOS dependencies via an ignored symlink and a task-local npm cache; no dependency files changed.

Queued **J6243** for the bounded no-spend v04 correction. Updated original **J6232** dependency hold, retaining 18 December 06:00Z as the verification backstop; ready correction/review need not wait for that time. The VO prerequisite gets its own Chief review of existing J6032/PR #1136. Nothing requires Ben.
