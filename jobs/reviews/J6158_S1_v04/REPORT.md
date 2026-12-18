# J6201: offline proposal for a lock-held active-generation check (HOS 011 P3:08b)

Claude Code covering (claudecode, Claude/Anthropic family, model Claude Opus 5.5), 16 December 2026. This is the J6200 FIX follow-up. **OFFLINE ONLY.** I did not use a production browser, attach anything, run Create, spend credit, write to the NAS or run any execution. `LIVE_AUTHORIZED = False`. J6195 stays held, and neither this proposal nor its publication resumes it.

## What changed (new disabled copy `J6158_S1_v04`)

- **`active_generation.py` (new).** `check(page, acc, attrib, record, now)` is a fail-closed, read-only check of the current project. Only the state `inactive` lets the run continue. Every other state calls `record(evidence)` first and then raises `ActiveGenerationStop`. That is a `SystemExit` subclass, so nothing upstream can catch it as a retryable `RuntimeError`. The states are:
  - `lock_lost`: the same `acc` is not held, or its lock handle is closed. This is checked before the reads, between them and after them. An unreadable ledger also counts as `lock_lost`.
  - `ledger`: any pending charge or active reservation.
  - `wrong_project`: the URL does not exactly match the pinned project id, either on `page.url` (checked before any read) or in the DOM read. A look-alike suffix or the Flow home page also fails.
  - `unknown`: there is no gallery container, there are zero tiles, the read is malformed or mistyped, there are duplicate IDs, `evaluate` raised an error, or the accepted `attrib.restore_top` header restore failed.
  - `active`: a progress bar, `aria-busy`, a percentage, or "generating/queued/in progress/processing/pending/starting" text appears in a tile or in a `role=status`/`aria-live` region. The only excluded text is the exact whole line `Generating will use N credits`.
  - `incomplete`: a tile has no loaded media with a `data-media-id`. This is in-flight work that has no completed gallery ID yet. Because of this rule, a stable completed-ID set is never accepted as proof that nothing is running.
  - `failed`: a tile shows failure text.
  - `ambiguous`: two reads taken 2,000 ms apart disagree.
- **The page actions are only reads.** The check makes no click, type, reload, goto or upload. It runs `page.evaluate` of one fixed script, `wait_for_timeout`, and the already-accepted `attrib.restore_top` scroll-to-top. The test fake fails on any other page attribute.
- **`still_driver.py`.** Two things differ from v03. First, the docstring has a new prefix. Second, there is one inserted call to `active_generation.check(page, acc, ...)` inside the existing second `with base.SharedFlowAccounting() as acc, predecessor_check.checked(...), sync_playwright()` block. It sits after the page reaches the pinned project and directly before `preupload()`, so it runs before `close_overlays`, `clear_prompt_attachments` or any attach. Evidence goes no-clobber to `EVID/P3_08b.active_generation.json` through `base.immutable_bytes`. Of the driver's 29 top-level definitions, 28 have unchanged ASTs. Only `submit` differs. `strip_v04()` in the tests proves that removing the documented prefix and the insertion gives exactly the v03 hash `5e6818a2…`.
- **Every sibling is byte-identical to v03**: attrib, predecessor_check, PROMPTS_v07 (`fd9af16a…`), wiring_harness, and four of the five old test files.
- **One test adaptation** (`V03_V04.diff`): the `test_predecessor_check` driver-hash pin now asserts `sha256(strip_v04(drv)) == 5e6818a2…` instead of hashing v04 directly. The old assertion was not weakened: any byte outside the documented insertion still fails it.

## Proof (TEST_RESULTS.txt)

149 tests passed and none were skipped, run with /opt/homebrew/bin/python3: the 117 accepted v03 tests plus 32 new ones. The new tests cover:

- active work with the same completed IDs as an idle project plus one tile still in flight
- an ID-count mismatch
- a progress bar outside any tile
- `aria-busy`
- activity that only appears on the second read
- each unknown variant (container, zero tiles, duplicates, malformed read, wrong types, `evaluate` error, header restore failure)
- wrong project: before any read, in the DOM, a look-alike suffix and the home page
- lock loss before, between and after the reads, and an unreadable ledger
- a pending charge and an active reservation
- a failed tile
- disagreeing reads
- the price-line exclusion only matching the exact line

The order tests:

- **Static AST check:** the call sits inside the single `with` that binds `base.SharedFlowAccounting() as acc`, after `open_flow_page`, and immediately before `preupload`.
- **Runtime check of the real `submit()`:** every effect is mocked (fake lock, fake playwright, temp dirs). On a stop, `preupload` is never called, the lock is still held during the check, the lock then exits, the stop propagates as `ActiveGenerationStop`, and durable evidence exists. On `inactive`, `preupload` gets the same, still-held `acc`.

The offline `dry-run` exited 0 with the same manifest, prompt `fbd3900b…` and three reference hashes, and `live_authorized:false`. In REPO_CHECKS.txt, the Python checks pass. The vitest and zod contract and package-lint checks fail only because this fresh worktree has no `node_modules`. This change adds no TypeScript, and CI runs those checks.

## Limits I am stating openly

The DOM markers for in-flight work (`flow-grid-tile-container`, progress roles, the text patterns) come from the accepted attrib selectors and from fail-closed generalisation. They have **not** been confirmed against a live Flow project that has a generation running, because this job forbids production browser use. Any unseen marker falls to `incomplete` or `unknown`, so the check STOPs rather than passing. The opposite risk is that an idle project gets stopped because of some other `aria-busy` or progress element on the page. That would cost one invocation (fail-closed) but no credit. The Chief should decide whether a read-only live DOM observation, with no attachments or Create, must come before execution eligibility.

## Required changes to the J6180 binding (not made here; no silent rebind)

1. `source_directory` changes from `jobs/reviews/J6158_S1_v03` to `jobs/reviews/J6158_S1_v04`. `source_commit` becomes this PR's merge commit.
2. Driver dependency pin changes from `5e6818a2…` to v04 `6e896958d43a308765522fedce68e215386256310dc95f1908eaff0fa7745434`. Add the new pin `active_generation.py` `9a867d4aaec0a6343bf38a83e5ff2e8aad02dc51038dc11188d60e634bc5b717`. attrib `4c9903d7…`, predecessor_check `6346fc94…`, PROMPTS `fd9af16a…`, all base/flow/cdp_tabs pins and the external cdp_tabs pin stay unchanged.
3. In `all_driver_definitions`, only `submit` changes. HASHES.json records the other 28.
4. `armed_driver_sha256` `a470244a…` (the J6195 armed v03 copy) must be **revoked**. A new armed hash is the v04 driver with the single `LIVE_AUTHORIZED` literal flipped. Compute it at the separately commissioned arming step, not now.
5. `permitted_change` (one literal) stays the same, but its execution directory must be a new directory, not `J6158_S1_EXEC`, which is preserved J6195 evidence.
6. Add "active_generation.check returned inactive under the held acc, with evidence file present" to the live checklist row "No unidentified active generation before attachments", in place of the ledger-only reading.

## PR #1173 (head 33d7fbf503) privacy review and publication proposal

I read the whole 2,675-line diff against origin/main:

- **Emails:** only the synthetic test fixtures `*@example.test`. There are none from a real account.
- **Secrets and personal data:** no token, key, password, revenue, payment or GBP figure, private hostname or Studio export.
- **Local paths:** two lines contain local home-directory paths (`/Users/…/_desk/…`). 74 files already on main follow the same convention.

The review is **clean**.

**Proposal:** publish #1173 as **evidence only**, unchanged, keeping every file in J6158_S1_EXEC exactly as it is. It is safe to merge as evidence because:

- its armed driver lacks this guard, and that is exactly why it STOPped
- it still needs `J6158_S1_STILLS_SUBMIT=1`
- binding change 4 above revokes its armed hash, so no executor may run it

Do not integrate it as an executable. All future execution comes from v04, once it has passed review and the Chief has decided.

## Preserved

J6158_S1_v03, J6158_S1_EXEC (on #1173), J6115 (permanently STOP-held), every pin, the prompt, the references, predecessor protections, attribution and quarantine, the total ceiling of one Create, and zero retries. All film, art, VO, source-window and final-watch holds stand. Nothing needs Ben.

## Next

1. An independent code review of this PR by a different model family (not Claude; Codex/GPT or Gemini).
2. A separate decision by the elected Chief on whether to publish #1173, whether to revise the J6180 binding, and whether v04 is eligible for execution.
