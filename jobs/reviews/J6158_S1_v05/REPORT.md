# J6207: disabled v05 activity guard after the J6203 FIX (HOS 011 P3:08b)

Claude Code (claudecode, Claude/Anthropic family, model Claude Opus 5.5), 16 December 2026. This is the offline correction that J6203 asked for, built after reading [J6203/DECISION.md](../J6203/DECISION.md), [J6202/REVIEW.md](../J6202/REVIEW.md) and the J6206 read-only observation (HOS PR #1177, head 206c77cb, `jobs/reviews/J6206/REPORT.md` and `FIXTURES.json`).

**OFFLINE ONLY.** I used no production browser. Nothing was armed, run, attached or created, no credit was spent and nothing was written to the NAS. `LIVE_AUTHORIZED = False`. J6195 stays held. The old armed hash `a470244a…` stays revoked (J6180/REVOCATION.json). This proposal grants no replacement authority.

## Result: a fail-closed proposal, because the missing condition is still missing

J6206 found no authoritative whole-project activity or completeness signal:

- the gallery is virtualized, with 33 of 84 tiles mounted at the top
- there is no count or sentinel attribute
- the filter pills carry no counts
- the RPCs are opaque, positional `batchexecute` calls
- in-flight markup and every VIDEO state are **NOT OBSERVED**

The brief therefore applies: *"retain a disabled fail-closed proposal and report the missing condition; do not invent a passing heuristic."* So v05 ships with `COVERAGE_SOURCES = ()`, and `coverage_proof()` returns `None` without touching the page. **As shipped, every live check STOPs `unknown`**, even on a fully idle page. The evidence file records `missing`:

> verified whole-project activity/completeness proof: J6206 observed no authoritative source (virtualized gallery 33 of 84 mounted, no count/sentinel, in-flight and VIDEO states NOT OBSERVED)

v05 is therefore **not executable in practice**. Making it pass needs a new proof source. That needs live read-only evidence of both an idle and an in-flight state, an independent review, and a separate Chief decision. Until then, any run that reaches the check costs one STOP and no Create.

## What changed (new directory `J6158_S1_v05`; v03, v04, J6158_S1_EXEC and J6115 untouched)

Only `active_generation.py` changed. Its sha256 went from `9a867d4a…` to `bad7a6ab…`, and V04_V05.diff shows every changed line. The check runs in this order:

1. **v04 checks, all kept:** lock before, between and after the reads; ledger; wrong project; unknown, active, incomplete, failed and ambiguous.
2. **New per-read fields**, set by the real `STATE_JS`. The read is malformed, and so `unknown`, if any field is missing or has the wrong type.
   - `virtualized`: true unless the `.cdk-virtual-scrollable` ancestor and the viewport both show their whole content (scrollHeight ≤ clientHeight+1). It also fails closed when either ancestor is missing. Result: **unknown**.
   - `all_media_pressed`: must be exactly one `All media` button with `aria-pressed="true"`. Otherwise the view is a subset. Result: **unknown**.
   - `orphan_media`: any `[data-media-id]` outside a `flow-grid-tile-container`. Result: **unknown**.
   - `unrecognised`: any gallery child that is not the J6206 row structure (`div.virtual-item-container.date-header` or `.tile-row`), or any tile-row child that is not `flow-grid-tile-container`. Result: **unknown**.
   - `video_unready`: a VIDEO counts as complete only if `readyState >= 2`, it has no `error`, `currentSrc` is non-empty, and its duration is finite and above 0. Otherwise the result is **incomplete**. A tile with more than one `[data-media-id]` is also incomplete.
3. **New final gate.** Suppose both reads are DOM-inactive and agree. The check then asks for `coverage_proof(page, reads)`. To pass, the proof's `source` must be in `COVERAGE_SOURCES`, it must have `verified is True` and `active == 0`, and both `total` and `ids` must equal the second read exactly. If the proof is missing, is wrong, or its provider throws an error, the check STOPs **unknown**, with `missing` and the evidence recorded first.

`still_driver.py` is **byte-identical to v04** (`6e896958…`). The call placement is still the same `acc`, after `open_flow_page`, directly before `preupload`. Only `submit` differs from v03 among its 29 definitions, and the existing `strip_v04` test still reproduces v03 `5e6818a2…`. Every other sibling is byte-identical to v03 and v04 (HASHES.json).

**One test adaptation** (V04_V05.diff, test_active_generation.py):

- `read()` gains the five new fields at their passing values.
- A module-scoped, test-only proof source is installed in `setUpModule` and removed in `tearDownModule`, so the preserved v04 cases still exercise every v04 state, including the `inactive` path.

No v04 assertion was removed or weakened. The new file tests the shipped default without that fixture.

## Proof

- `/opt/homebrew/bin/python3 -m unittest discover -v -s jobs/reviews/J6158_S1_v05 -p 'test_*.py'`: **168 passed, 0 skipped**. That is the 149 preserved v04 cases plus 19 new ones (TEST_RESULTS.txt).
- **New ShippedDefault cases (7)**, run with no fixture:
  - no recognised source
  - an idle, stable page STOPs unknown with `missing` and two reads
  - a forged proof from an unrecognised source still gives unknown
  - a proof with a mismatched total, ids, active or verified value, or a bool total, is rejected
  - a provider error gives unknown
  - each new field classifies fail-closed
  - a missing new field gives malformed, so unknown
- **New ActualJS cases (12).** These run the real `STATE_JS` in a throwaway headless Chrome: offline context, `set_content` pages, no profile, no network and no Flow. The page shapes are taken from the J6206 sanitized fixtures.
  - **Controls:**
    - **idle:** the DOM classifier says `inactive`, but `check` STOPs `unknown`
    - **active:** a progress bar gives `active`
  - **Virtualized/unmounted:** a 940 px viewport over a 6,849 px gallery where every mounted tile is complete and no busy marker shows. The result is `virtualized=true`, so unknown.
  - **Unrecognised markup:** a `<flow-pending-tile>` in a row, an unknown row type, an orphan media id, and a subset filter. Each gives unknown.
  - **Media:**
    - VIDEO with readyState 0 (preload none): incomplete
    - VIDEO with a decode error: incomplete
    - VIDEO with no source: incomplete
    - IMG that has not loaded: incomplete
    - the J6202 DOM_PROBE shape is no longer inactive
- **Dry run:** `still_driver.py dry-run` exits 0. The prompt is `fbd3900b…` and `live_authorized` is false (DRY_RUN.txt).
- **Repository checks:** `check_all.sh`: **ALL CHECKS PASS** (REPO_CHECKS.txt). The worktree borrowed the shared checkout's `07_Content-Ops/node_modules` for that run only.

## Comparison with accepted v03

| File | v05 vs v03 |
|---|---|
| attrib.py, predecessor_check.py, PROMPTS_v07.json, wiring_harness.py, test_predecessor_11.py, test_quarantine_30.py, test_row_negative.py, test_scroll_restore.py | byte-identical |
| still_driver.py | v03 plus the documented v04 docstring prefix and the single `active_generation.check` insertion. Only `submit` changed. `strip_v04` reproduces `5e6818a2…`. |
| test_predecessor_check.py | the v04 adaptation, unchanged in v05: the driver pin is checked through `strip_v04` |
| active_generation.py, test_active_generation.py, test_coverage_v05.py | new since v03 |

## Proposed J6180 binding changes (for the future Chief decision; NOT applied, no rebind, no armed hash)

1. `source_directory` changes from `jobs/reviews/J6158_S1_v03` to `jobs/reviews/J6158_S1_v05`. `source_commit` becomes the merge commit of this PR, once accepted.
2. `accepted_by` names the future acceptance decision, not J6170/J6171.
3. Pin the driver at `6e896958d43a308765522fedce68e215386256310dc95f1908eaff0fa7745434`. It is identical to v04, so **the driver hash alone does not identify v05**, and the next item is mandatory.
4. Add a pin for `active_generation.py` at `bad7a6aba6a89ad1d52686078f95ae1912fcd9f2134859c1c99e28dfe6a5624c`. **Never** pin v04's `9a867d4a…`. This helper must be copied into the new execution directory and hash-verified there before arming, because the driver imports it by name from its own directory.
5. Replace every `v03`-prefixed dependency key. attrib `4c9903d7…`, predecessor_check `6346fc94…`, PROMPTS `fd9af16a…`, and every base, flow and cdp_tabs pin stay unchanged.
6. Replace `all_definitions_unchanged` with `definitions_changed_vs_v03: ["submit"]`, plus the submit AST hash in HASHES.json.
7. Use a **new execution directory**, not `J6158_S1_EXEC`, which is preserved J6195 evidence. The arm-only diff is the single `LIVE_AUTHORIZED` literal. Compute its hash only at a separately commissioned arming step. Leave `a470244a…` revoked.
8. Replace the live-checklist row "No unidentified active generation before attachments" with: "`active_generation.check` returned `inactive` under the held `acc`, with its evidence file present, **and** a coverage proof from a source in `COVERAGE_SOURCES`". With the current empty set, that row cannot be satisfied. That is the honest state.
9. **Precondition for any eligibility:** a future job must add a proof source to `COVERAGE_SOURCES` from live read-only evidence of idle **and** in-flight states, with no generation started to obtain it. Then it needs a different-family review and a Chief decision. Evidence observed earlier never replaces the fresh same-lock checks at execution.

## Preserved and held

These are unchanged:

- J6158_S1_v03, v04 (PR #1174, unmerged), J6158_S1_EXEC, and J6115, which is permanently STOP-held
- every pin, the prompt and the references
- the predecessor, attribution and quarantine protections
- the ceiling of one Create in total, with zero credits, zero retries and GBP 0
- all art, VO, source-window, upload, schedule and final-watch holds

Nothing needs Ben.

## Next

1. An independent code review by a different model family (not Claude; Codex/GPT preferred, Gemini acceptable).
2. A separate acceptance and binding decision by the elected Chief, who must not be the producer.
