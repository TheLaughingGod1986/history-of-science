# J6160: HOS 011 J6158-S1 successor adapter — offline preparation only

Claude Code covering (worker, `claudecode`, Claude Opus 5.5, Anthropic Claude model family), 16 December 2026. I prepared this under J6158 DECISION.md. Nothing ran live. **The successor is parked for a separate independent elected-Chief adapter review and an explicit live commission. Merging this PR does not authorise execution.**

## Adapter (`still_driver.py`, v04, disabled)

This is the J6140 driver (`141dc0ff…eaec7`) with only identity/path/receipt bindings and prior-batch discovery changed. The full diff is in `CONFIG.diff`.

| Binding | J6140 (J6115 scope) | J6158-S1 |
|---|---|---|
| WORK (scratch) | `/Volumes/MiniWork/scratch/J6115` | `/Volumes/MiniWork/scratch/J6158-S1` (= `$STUDIO_SCRATCH/J6158-S1`) |
| OUT | `…/J6115_p3_08b_still_v07` | `…/J6158_S1_p3_08b_still_v07` |
| PRIOR staging | `_prior_all_011_before_J6115` | `_prior_all_011_before_J6158_S1` |
| EVID | `~/_desk/J6115/evidence` | `~/_desk/J6158-S1/evidence` |
| GUIDES | `~/_desk/J6115/guides` | `~/_desk/J6158-S1/guides` |
| SUBMIT_ENV | `J6115_STILLS_SUBMIT` | `J6158_S1_STILLS_SUBMIT` |
| reservation label (in `submit`) | `none:J6115-zero-credit-still` | `none:J6158-S1-zero-credit-still` |
| prior discovery | NAS batches, excluding `J6115*` | NAS batches, excluding only `J6158_S1*`, **plus** the J6115 scratch output dir if it ever holds a PNG (read-only source; it is empty today) |

- `LIVE_AUTHORIZED = False`. `MAX_TOTAL_CREDITS = 0`. The manifest `PROMPTS_v07.json` is byte-identical (`fd9af16a…77b1`). The prompt is `fbd3900b…ae08`, with the same 3 ordered refs and the same never_attach list. There are no prompt, reference or pixel edits.
- `attrib.py` is byte-identical to J6140 (`4c9903d7…f861`). The shared base is pinned unchanged (`aa1a5116…d1ec`).
- AST (`AST_REPORT.json`):
  - All 22 protected definitions are identical to J6140.
  - 27 of the 28 functions are identical. The exception is `submit`, which is identical after swapping back the reservation literal. That is the same kind of label-only change J6127 recorded for J6115 against J6009.
  - Changed module assignments: the docstring and WORK/OUT/PRIOR/EVID/GUIDES/SUBMIT_ENV/PRIOR_SRC.
  - Added: `J6115_OUT` and one `PRIOR_SRC +=` line.
  - No submit control flow, accounting or quarantine guard changed. `recovery_check` is unchanged and still stops on any old attempt in its own scope.
- I staged the guide at `~/_desk/J6158-S1/guides/P3_08b_guide_clean_v07.png`. It is a read-only copy from the J6115 guides and its hash matches `c1593c58…766f`. I made no evidence or scratch dirs and no NAS folder.
- The armed J6115 copy was never imported, run or edited. No J6115 path is a writable target. The only J6115 path the adapter names is the read-only prior source.

## Predecessor check: PROPOSED, disabled, not wired

Enforcing the predecessor check needs code beyond binding changes. Per the decision, I deliver it here for Chief review and did not apply it.

- `predecessor_check.py`: a read-only `verify(acc_snapshot)` that fails closed and reports every failure at once. Nothing is written, retried or cleared. It requires all of the following:
  1. The J6115 attempt record (`2f81ac5c…7446`), stop log (`2557fa36…8ebf`), `.done` = `1\n` and the published armed copy `J6115_EXEC_v03/still_driver.py` (`ca8f847b…9fa1`) exist with exactly those bytes. Symlinks are refused.
  2. The J6115 evidence dir holds exactly `P3_08b.attempt.json`. Any extra entry fails, including pre_ids, preupload, chips, pre_create_accounting, create_evidence, attribution, receipt, quarantine and `._` twins.
  3. The J6115 output dir exists and is empty, with no output and no quarantine file.
  4. The J6158-S1 evidence and output are fresh.
  5. The ledger snapshot, taken through `SharedFlowAccounting.snapshot()`, shows `pending is False`, `liability == 0`, **no active reservation at all**, and no ledger key naming J6115. `snapshot()` itself raises if the writer lock is not held.
- `PROPOSED_WIRING.diff` is **not applied**: `still_driver.py` does not import this module, and a test asserts that. It adds two calls:
  - (a) Under a short held lock, before the successor's attempt record exists.
  - (b) As the first statement inside the existing `SharedFlowAccounting` block that covers preupload, attachments and Create, before any browser connection. This call also requires that the successor evidence dir holds only its own fresh attempt, then writes a no-clobber `P3_08b.predecessor_check.json`.
- How this stops both scopes being used at once:
  - The armed J6115 copy cannot get past its own `recovery_check`, because its attempt exists without a receipt.
  - The successor cannot run if anyone resets, deletes, moves or edits the J6115 stop. It also cannot run if any J6115 artefact appears, or if another reservation is active under the shared writer lock.
  - The check runs inside the same lock as all of the successor's attachments and Creates.
  - Note: (b) enters `sync_playwright()` in the same `with` before the check. That starts the local Playwright driver but makes no browser connection. Chief may prefer to nest the check before `sync_playwright()`.

## Tests (actual J6158_S1 module, `TEST_RESULTS.txt`)

- Existing suites: 30/30 quarantine, 11/11 predecessor, 11/11 row-negative and 15/15 scroll-restoration, all passing.
- Test-side edits are in `test_*.diff`. Each test file now loads the module under the name `j6158_s1`. **Chief, please check the following marked "J6158-S1 binding adaptation" lines.** No assertion was weakened.
  - The expected SUBMIT_ENV changes to `J6158_S1_STILLS_SUBMIT`.
  - The expected reservation label changes to `none:J6158-S1-zero-credit-still`.
  - The prior-batch exclusion assertion now excludes `J6158_S1` rather than `J6115`, so J6115 output would be **included** as a prior batch.
  - One added, stronger assertion: `attrib.py` equals the J6140 SHA.
- New suite, `test_predecessor_check.py`, 23/23 passing:
  - Clean pass.
  - The attempt, stop log, armed copy or exit record changed, deleted, moved aside or symlinked.
  - Each of 10 additional predecessor artefacts.
  - Predecessor output or quarantine present, and missing dirs.
  - Successor evidence or output collisions.
  - Pending, unreadable-pending, liability, unidentified active reservation, and J6115 ledger reservation or charge.
  - All failures reported together.
  - The check is read-only and not wired.
  - The real pins equal J6158 `READ_ONLY_EVIDENCE.json`.
  - No successor path reuses or overlaps a J6115 path.
  - The old submit variable cannot arm the successor.
  - Successor `recovery_check` sees only its own traces.
  - Prior discovery includes J6115 output only if a real PNG exists.
- Dry run (`DRY_RUN.txt`): `dry-run` exit 0 with `live_authorized=false`. `submit` with `J6158_S1_STILLS_SUBMIT=1` stops at "offline preparation only". No browser, Flow, attrib or predecessor modules were loaded. The NAS listing and the J6115/J6158-S1 local state were unchanged across the run, with no J6158 NAS folder. Counts: 0 browser actions, 0 generations, 0 attachments, 0 Creates, 0 NAS writes.
- Full HOS `check_all.sh`: **ALL CHECKS PASS** (`REPO_CHECKS.txt`).

## Holds unchanged

- J6115 stays permanently STOP-held. Its attempt, stop log, armed copy, scratch and all evidence are untouched.
- J6112's ceiling still stands: one Create total across J6115 and J6158-S1, zero retries, 0 credits, GBP 0. Zero Creates have been evidenced.
- J6116/J6117 dependencies are unchanged. Criterion 6 is still FIX-open.
- Unchanged: J6044/J6046/J5924, all holds listed in J6077, film stages/status/art, the locked VO, source `266c67e0` window 0.00–7.64 s, uploads/schedule and Ben's watch.
- No live Flow activity, account change, spend or NAS write. No media perception was needed or claimed. Nothing needs Ben.
