# J4806 guarded free-still adapter repair

Producer: Codex. Candidate only; independent J4807 review and merge required. J4654 stays held. No generation authority, image KEEP or video release.

The shared HOS 006 still helper always selects Image, the exact 16:9 Widescreen menu item and x1, then independently reads the dropdown label/value and selected output before closing Settings. A landscape pill no longer skips configuration. Missing, duplicate or changed controls refuse.

The HOS 013 still evidence reader (used by HOS 011 hybrid preparation) recognizes the current aspect dropdown. Unknown, disabled or conflicting dropdown values refuse. Opening the account panel through its dedicated trigger, followed by Settings, allows one fresh DOM snapshot containing verified account, Ultra, credit balance, model, aspect, output and live price. No previous account/entitlement snapshot is copied into it. The exact-schema validator and synchronous drift/obstruction check remain unchanged.

No attachment, reference hash, shared lock, pending-charge, duplicate, reservation or accounting logic changed. Neither file is a studio-core locked file, and neither exists at that path in Orbit; no core synchronization or matching code PR is needed.

Validation on 5 December 2026:

- Six new regression tests: current dropdown, wrong/conflicting aspect, x2, absent evidence, wrong account, paid price, fresh simultaneous evidence, explicit control selection and unknown-control refusal.
- Existing HOS 013 runner: 55 tests pass.
- Existing Flow guard boundary: 14 tests pass.
- Separate headless offline browser fixture, all network blocked: initial x2 changes to explicit x1 and exact 16:9; independent readback passes; Create count zero.
- Read-only live probe: Nano Banana 2.1, x2, exact 16:9, Ultra true, verified studio account and “Generating will use 0 credits” all observed together. Validator correctly refuses x2. No production controls were changed by this probe. Only Account/Settings/aspect-menu navigation was inspected; zero Create, zero generated assets, zero credits.
- Studio core check (63 files), email ratchet (8 tests), and whitespace check pass. Full check_all.sh: ALL CHECKS PASS using the existing installed dependencies through a local untracked node_modules symlink. Initial attempts lacked worktree dependencies / cache access; the final complete run passes.

Local account screenshots were not published. Account addresses, names, balances and browser identifiers are omitted from this report and fixtures. J4639 reference review, original four-frame scope, accounting and independent runner approval holds remain unchanged.

## Fix round after J4815 review (Claude Code, worker, 5 December 2026)

Candidate only; needs a fresh independent review (not Codex, not claudecode). J4654 stays held. Zero Create, zero live probe, zero credits in this round.

- Defect 1 (Account backdrop obstructs Create): the single Account+Settings snapshot is replaced by a two-step read. `_read_still_entitlement` opens Account only, reads account/Ultra/balance, closes it and proves zero backdrops; then Settings is read alone. Both reads must give the same account digest, the entitlement must be under 30 s old (monotonic clock), and both timestamps go in the evidence. `guarded_still_create` always uses the two-step read and reruns `STILL_EVIDENCE_JS` as a precheck before the immutable write. The obstruction check itself is unchanged.
- Defect 2 (disabled x1 accepted): `STILL_EVIDENCE_JS` drops checked controls that are disabled/aria-disabled, so a disabled x1 gives no output and refuses.
- Defect 3 (quality unrecorded): the Low/Medium/High group is recorded as `qualities` and pinned to exactly `['High']`. Any other control found in Settings goes in `unknown_controls`, which must be empty. Both fields are in the exact evidence schema and the HOS 013 retake3 still check. The HOS 006 settings helper selects High and its readback must be exactly 16:9, x1 and High.
- Review notes taken: duplicate aspect values refuse (H1); the landscape pill counts only if it shows exact 16:9 and x1 (H2).

Regressions (local, 5 December 2026):

- `tests/test_flow_still_controls.py` + `tests/test_flow_guard_boundary.py`: 25 pass. New tests cover the two-step read, stale, wrong-account and backdrop refusals, obstruction, disabled x1, quality drift, unknown controls and duplicate aspect.
- HOS 013 `test_mint_flow_v01_retake3.py`: 43 pass, 1 skipped (as before). Still fixtures now carry `qualities`/`unknown_controls`, and the overlay-refusal test adds Low-quality and unknown-control cases.
- Other Flow tests (generation_failed, model_lineup, page_reuse, policy_refusal): 43 pass.
- `check_all.sh`: ALL CHECKS PASS, with an untracked `07_Content-Ops/node_modules` symlink to the main checkout that was removed again before commit.

No studio-core locked file changed, so no Orbit sync is needed. No account details are in the fixtures or this report.

## J4845 integration repair (claudecode, 5 Dec 2026)

CI run 47511747611 failed because main's J4682 correction tool pins the live 013 runner at b1ad0a55 and this PR changes it (new hash 5cae9118). Nothing in the accounting code changed: only STILL_EVIDENCE_JS, the still-evidence read and guarded_still_create, plus new still helpers.

- The reviewed runner is frozen unchanged at `jobs/reviews/J4682/pinned/runner_013_b1ad0a55.py`; `RUNNER_SHA` is still b1ad0a55 and still refuses on any byte change.
- New fail-closed check: the live runner's accounting code (by AST, with every module-level name it reaches) must equal the frozen copy's, or `modules()` refuses.
- Plans and approval pins now also carry `live_runner_sha256`; a later live-runner edit invalidates the plan and approval.
- Tests: frozen-copy change refuses; three live accounting edits refuse; a non-accounting edit is allowed but breaks the plan/approval binding. The inventory test now expects the hash of the live dependency it actually resolved.
- REGISTRY.json: added the new content hashes of test_j4682_flow_compatibility.py and test_mint_flow_v01_retake3.py as read_only_test (same findings as their earlier versions). Old entries kept. The reviewer should confirm.
- No approval record existed; none was changed. No live accounting write, no Create, no credits.

## J4863 fix: live Image mode radio (claudecode, 5 Dec 2026)

J4863 (HOS PR 933) found that live Flow's checked Image radio reads `image Image` (Material icon ligature + label), so `unknown_controls` was never empty and every live still run refused. The old tests missed it because the shared DOM harness answered `[]` for the checked-radio query.

- `STILL_EVIDENCE_JS`: only the exact `image Image` text is aliased to `Image`. `Video` is no longer on the still whitelist, so a checked `Video` / `videocam Video` refuses, as do `image Images`, `photo Image` and any other unknown radio. Disabled radios still read `DISABLED:<name>` and refuse.
- J4863 note 1: `outputs` no longer goes through `unique()`, so two checked `x1` radios read `['x1','x1']` and refuse.
- J4863 note 2: `_open_settings_trigger_if_needed` only counts visible model-family and Settings-trigger buttons, so a hidden but still-mounted panel no longer looks open.
- J4863 note 4: `select_image_16x9` finds the mode radio by role with the name `^(image )?Image$` and refuses unless exactly one matches.
- Tests: `tests/test_flow_still_controls.py` now has a local copy of the harness that answers the checked-radio query, uses the live shape (`image\nImage` checked, `videocam\nVideo` unchecked) in every fixture, and adds: live Image recognised (plus plain `Image`), Video/unknown mode refuses (5 shapes), disabled Image refuses, live Image + x2 default still refuses, duplicate x1 refuses, Image radio count 0/2 refuses before any click, and the name pattern accepts or rejects the right strings. Against the old head, 9 of 17 fail. With the fix, all 17 pass.
- Suites: still controls + 013 runner + guard boundary + J4682 compatibility: 116 pass (2 skipped). HOS 011 hybrid ×4 + page reuse + no-private-network + retake3: 105 pass (1 skipped). `core_sync.py check` core OK (63). `status_board.py --check` OK. The accounting code is unchanged, so the J4682 frozen-copy parity check still passes. The live runner hash changes, so any plan or approval pinned to the old hash is invalid, which is the intended behaviour.
- Zero-Create live probe (raw CDP websocket to the existing Flow tab: opened a project, clicked only the Settings trigger, ran the patched `STILL_EVIDENCE_JS(null)`, went back to the Flow home page): the live radios were `image Image`(checked), `videocam Video`, Low/Medium/`High`(checked), x1/`x2`(checked)/x3/x4. Evidence read `models ["Nano Banana 2.1"]`, `aspects ["16:9"]`, `qualities ["High"]`, `outputs ["x2"]`, `prices ["Generating will use 0 credits"]`, **`unknown_controls []`**. The x2 default still refuses as it should. `ultra` reads false in this Settings-only read, which is expected: Ultra comes from the separate Account step. No prompt was typed and no setting was changed. Create clicks 0, credits 0. Account text was redacted from the saved output.
