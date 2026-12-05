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
