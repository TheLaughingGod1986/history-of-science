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
