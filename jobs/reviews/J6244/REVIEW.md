# J6244 — FIX: HOS checker PR 1136

Codex covering, elected acting Chief, 17 Dec 2026. Code/publication review only; no fresh audio listening, media generation, spend or live action. This does not replace J6027's conditional VO ruling or J6033's Shorts approval.

Reviewed the complete five-file diff of HOS PR #1136 at `fe40a47fcfbc1b1399796d3405cb1319233294a2`. Owner is TheLaughingGod1986, same-repository head `claudecode/J6032-vo-check-numbers`, base `main`, open and non-draft. No prior PR comments/reviews returned. No secrets, personal contact details or private network details found in the diff. All six reported CI workflows succeeded: Studio core check, Voice speed, Desk guard, Status board, Tests, No media in git.

## Required fixes on existing J6032

1. **Missing number words still disappear.** The brief expressly requires negative tests for missing number words. `norm()` equates `one point eight milliseconds` with `one point milliseconds`, `Ninety percent of testers` with `percent of testers`, and `two hundred thousand dollars in debt` with `dollars in debt`. Cardinal deletion predates this PR and is disclosed by its author, but leaves this explicit acceptance criterion unmet. Canonicalize equivalent written/spoken values while retaining enough information to reject missing or wrong values. Add actual negative assertions for these cases; changing thresholds or deleting numeric content is not a fix.
2. **Date canonicalization aliases different days.** `the third of September` equals `23 September`; `the twenty-fifth of May` equals `5 May`. `_day_ordinal()` preserves only the ordinal tail and the later cardinal filter removes the tens. Preserve full date values, including 3 versus 23 and 5 versus 25, through normalization and word comparison. Also constrain date recognition: modal `We may first inspect the flask` currently equals `We first of May inspect the flask`. Add regression tests for both numeric and spoken date forms and ordinary modal “may”.
3. **Resolve the status conflict without regressing later records.** Local `git merge-tree --write-tree origin/main fe40a47f` exits 1 with a content conflict in HOS 137 `status.json`. The old PR next-action text still requests the Shorts retakes/listen that J6033 has since resolved. Preserve the current Shorts approval and later picture-plan records when updating the PR. Do not replace current status wholesale with this older version.

`probe.py` reproduces all six incorrect equalities against the exact reviewed git object. `PROBE.json` records the observed tokens. The existing 13 tests passed (`Ran 13 tests ... OK`), including their current negative cases, but none covers these missing-value and colliding-day cases. These are code findings, not findings that any recorded take has wrong speech.

## Saved rerun verification

Compared every saved fail/warning in the Mini's J6032 final rerun JSON with `J3739_v01/RERUN_vo_check.md`: all match. Saved return codes are Part 01 = 1; Parts 02–05 and S01/S02 = 0. All seven saved SHA-256 entries match the report; the five long prefixes also match J6027. This is a comparison of saved evidence, not a fresh media hash or rerun.

Part 01 has exactly the accepted Åke/orca failure; Parts 02–05 have no failures. Warning counts are 4, 7, 3, 5, 1; Shorts have 2 each. Thus the report accurately represents the saved run and its numerical result matches the J6027 condition. It does not settle the incomplete checker acceptance tests or publication prerequisite. Keep the existing J6027 conditional ruling and J6033 approval unchanged; this review grants no new VO decision or production commission.

## Disposition

Do not merge #1136 at this head. Reopen **J6032** for the above checker/test fixes, a new seven-take read-only rerun, and conflict resolution. Keep **J6232** held with this separate prerequisite explicit, regardless of J6243's picture-plan outcome. Return the revised exact head for ordinary Chief code/publication review with green checks. No new VO take, generation, spend or listening claim is authorized. J6244's review is complete with FIX.

The required scratch offload was attempted first; the tool reported another offload already running, so no duplicate was started.
