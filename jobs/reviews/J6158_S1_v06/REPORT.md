# J6219: disabled v06 activity guard after the J6213 FIX (HOS 011 P3:08b)

Claude Code (claudecode, Claude/Anthropic family, model Claude Opus 5.5), 17 December 2026. This is the offline correction commissioned by [J6214/DECISION.md](../J6214/DECISION.md), built after reading [J6213/REVIEW.md](../J6213/REVIEW.md), DOM_PROBES.json and HASH_CHECK.json. **The v05 producer and this producer are the same family (Claude).** Independent review must therefore come from a different family, and acceptance must come from a non-producer elected Chief.

**OFFLINE ONLY. This is a proposal. It is not accepted, bound or armed.** I used no production browser and attached, generated or executed nothing. No credit was spent. There was no NAS read or write, and no dry run (the driver is byte-identical to v05, and its dry run reads NAS references). `LIVE_AUTHORIZED = False`. `COVERAGE_SOURCES = ()`. **Every otherwise-idle check still STOPs `unknown`**. J6195 stays held, `a470244a…` stays revoked with no replacement, J6115 stays permanently STOP-held, and PRs #1174 and #1178 stay unmerged.

## What changed (new directory `J6158_S1_v06`; v03 on main, v04 = PR #1174 and v05 = PR #1178 are untouched)

Only `active_generation.py` changed (`bad7a6ab…` → `0476ce44e87b91441950ad1e023b70fe5a34164a637320477460ed7fefaa2d3f`), plus test adaptations and new regressions. V05_V06.diff shows every changed line.

| J6213 finding | v06 change |
|---|---|
| 1. A missing scroll ancestor could still classify inactive (`!scr && !vp`) | The verified hierarchy needs **both** `.cdk-virtual-scrollable` and `cdk-virtual-scroll-viewport`, distinct, with the scrollable containing the viewport. Exactly one `.virtual-scroll-container` is allowed. Anything else sets `virtualized=true`, so **unknown**. |
| 2a. Content inside a date-header was not inspected | A date-header must have no element content (the J6206 observed shape). Any element inside it is unrecognised, so **unknown**. A row carrying both row classes is unrecognised. |
| 2b. Row contents were trusted by class | Each tile is validated against the only observed shape: `flow-grid-tile-container > flow-tile-container > flow-image-tile > img[data-media-id]`, with exactly one of each and nothing else. A failure goes into the new field `tile_unrecognised`, which classifies **unknown**. It is checked after active/incomplete, so the existing progress-bar and VIDEO negative tests keep their specific states. A tile that is not the direct child of a tile-row in the gallery is unrecognised, which covers tiles outside the gallery and nested tiles. |
| 2c. Markup outside the gallery was not inspected | Outside the gallery, any element whose tag, class or role matches `pending/progress/generat/queue/loading/spinner/busy/in-flight/processing` is unrecognised, so **unknown**. Progress bars and aria-busy keep their own **active** state. |
| 2d. A VIDEO with no ID outside a tile was not seen | Every VIDEO outside a tile is **orphan media**, with or without an ID. So is every `[data-media-id]` outside a tile. VIDEO readiness is now counted document-wide. |
| 2e. Overclaimed coverage | The new constant `INSPECTION_BOUNDARY` and the docstring state what STATE_JS sees and what it **cannot** see: unmounted virtual rows, shadow DOM, iframes, canvas, server-side or no-DOM queued work, and neutrally named markup outside the gallery. These selectors do **not** detect arbitrary unknown activity. Everything outside the boundary stays with a separately verified `COVERAGE_SOURCES` entry, and none exists. |
| 3. Missing submit AST pin | Published in HASHES.json, with its canonicalization and the full proposed definitions map (see below). |

The final gate is unchanged: no verified proof from a recognised source means **unknown**, with `missing` recorded before the SystemExit STOP. `still_driver.py` and every other sibling are byte-identical to v05 (and so to v04).

## Proof

- `/opt/homebrew/bin/python3 -m unittest discover -v -s jobs/reviews/J6158_S1_v06 -p 'test_*.py'`: **199 tests OK, 0 skipped** (TEST_RESULTS.txt). This covers all 168 v05 cases, none removed or weakened, plus 31 new ones:
  - 4 ShippedDefaultV06 cases
  - 15 new ActualJS regressions
  - the 12 v05 ActualJS cases run a second time through the inherited fixture
- The only test adaptation adds the new field `tile_unrecognised=[]` to the passing read fixtures in test_active_generation.py and test_coverage_v05.py.
- **ActualJS regressions** run the real STATE_JS in a disposable offline headless Chrome (set_content, no profile, no network, no Flow). Each asserts that the DOM classification is not `inactive`, and that the shipped check STOPs:
  - each of the 4 J6213 DOM_PROBE counterexamples: missing scrollable ancestor, pending tile inside a date-header, pending tile outside the gallery, VIDEO with no ID outside a tile
  - missing viewport ancestor
  - viewport and scrollable in the wrong order
  - a neutral span in a date-header
  - an activity class outside the gallery
  - a VIDEO with no ID inside a plain wrapper outside the gallery
  - a tile outside the gallery
  - a nested tile
  - an extra pending element inside an otherwise valid tile
  - a row with both row classes
  - two galleries
  - the idle control: DOM-inactive, but the check STOPs unknown
- `bash 00_Brand/Channel-Setup/tools/check_all.sh`: **ALL CHECKS PASS** (REPO_CHECKS.txt). For that run only, the worktree linked the shared checkout's `07_Content-Ops/node_modules`.

## Repaired proposal metadata (for a future binding decision; NOT applied)

Pin canonicalization: SHA-256 of `ast.dump(node, include_attributes=False).encode()` for each top-level function or class in `still_driver.py`. Applied to J6158_S1_v03, it reproduces **every** value in J6180 BINDING `all_driver_definitions` (checked in code before writing HASHES.json).

1. `source_directory`: `jobs/reviews/J6158_S1_v06`. `source_commit`: the merge commit of this PR, only after acceptance.
2. `accepted_by`: the future non-producer Chief acceptance job, not J6170/J6171/J6214.
3. Pin the driver at `6e896958d43a308765522fedce68e215386256310dc95f1908eaff0fa7745434`. It is identical to v04 and v05, so it does **not** identify v06 on its own.
4. Pin the helper at `active_generation.py` = `0476ce44e87b91441950ad1e023b70fe5a34164a637320477460ed7fefaa2d3f`. **Never** pin v04 `9a867d4a…` or v05 `bad7a6ab…`. The helper must be copied into the new execution directory and hash-verified there.
5. Re-key the four `jobs/reviews/J6158_S1_v03/…` dependency entries to `…_v06/…` with the HASHES.json values. attrib `4c9903d7…`, predecessor_check `6346fc94…` and PROMPTS `fd9af16a…` are unchanged. Add the helper entry. The 02_*/04_* and OWB `cdp_tabs.py` pins are unchanged.
6. Replace `all_definitions_unchanged` with `definitions_changed_vs_v03: ["submit"]`. Set `all_driver_definitions.submit` from v03 `396b7bc055bd91a4a99ed1abdf8b091e889a031030b9959a8463ed06133b00cf` to **`3b768707728da14c5226ea58a35ad96e0832f0a4ef0b17b9e7fba1fc01ca64e1`**. This matches J6213's independent computation. The full 29-entry proposed map is `proposed_all_driver_definitions` in HASHES.json, and the other 28 entries are unchanged.
7. A **new** execution directory. Not J6158_S1_EXEC, which is preserved J6195 evidence. Arming is a separately commissioned literal-only diff and hash. No armed hash is proposed here.
8. Checklist row "No unidentified active generation before attachments" becomes: "`active_generation.check` returned `inactive` under the held `acc`, with its evidence file present, **and** a proof from a source in `COVERAGE_SOURCES`, within the documented `INSPECTION_BOUNDARY`." With the current empty source set, this row cannot be satisfied.
9. Precondition for any eligibility (J6214 item 4): a separately commissioned, bounded read-only observation with a concrete candidate source or a naturally occurring in-flight opportunity, with no generation started to get it. Then an independent review and a Chief decision before any source is enabled.

## Preserved and held

These are all unchanged:

- v03, v04 (#1174), v05 (#1178), J6158_S1_EXEC, J6115
- every pin, the prompt and the references
- the ceiling of one Create in total, with zero credits, zero retries and GBP 0
- all art, VO, NAS, upload, schedule and final-watch holds

Nothing needs Ben.

## Next (queued by this worker; it grants nothing)

1. A different-family (not Claude) independent code review of this PR at its exact head.
2. A separate acceptance/binding decision by a non-producer elected Chief, after that review.
