# J5771 part 1: J4682 posted-state test repair

Chief ruling on J5768 / PR #1063 (13 Dec 2026), proposal (b): change only `tests/test_j4682_flow_compatibility.py`.
Not production acceptance and not a gate waiver. Needs independent non-producer review and elected-Chief merge.

## What changed (test file only)

- New `target_state(account, spend, receipt=None)` accepts exactly two states of the J2241 target:
  - `unposted`: events for the key are exactly `intent, charged`, charge is `CHARGED 100, posted=False`, nothing pending.
  - `posted`: events are exactly `intent, charged, posted`, charge is `CHARGED 100, posted=True`, nothing pending, and the
    posting is tied to its committed receipt `jobs/reviews/J5249/APPLIED.json`: the receipt names J5249 / this key /
    `posted` / the posted target; the event evidence equals the receipt evidence; the ledger prefix up to (not including)
    the posted line hashes to the receipt's `account_before_sha256` and up to and including it to `account_after_sha256`;
    the evidence names J5249 and `flow:spend:<key>`; the spend ledger holds exactly one row with that id, that charge
    and amount 100.
  - Anything else raises `ValueError` and fails the test (no skip, no broad exception catch).
- `Correction.test_real_account_copies` and `Export.test_real_copies`: current-state reader replay, unknown-event refusal,
  export no-duplicate and input-immutability assertions now run whatever the target state. In the posted state they
  assert `guard.prepare` raises `ValueError` with exactly `needs exact unposted target CHARGED 100 and no pending charge`.
  In the unposted state the original apply / candidate path runs unchanged.
- Regression tests on synthetic ledgers: `test_target_state_valid_states` (unposted, posted, posted with later events,
  prepare's exact refusal) and `test_target_state_invalid_states_refuse` (duplicate posted event, receipt hash mismatch,
  event inserted before the posting, evidence mismatch, receipt for another job, no / duplicate / wrong-amount spend
  row, reversed instead of posted, pending charge, torn ledger). Each case was checked to fail for its intended reason.
- Unchanged: `readers.py`, `guarded_apply.py`, `review_check.py`, `REGISTRY.json`, SKIP handling, replay checks
  (`unchanged_sources.sha`; `git diff origin/main -- jobs/reviews/J4682` is empty). Synthetic apply/idempotence tests kept.
  No snapshot was fabricated or edited; no live ledger was written.

## Evidence (13 Dec 2026, base main b2446fec)

| Check | Result |
|---|---|
| Ordinary `python3 -m unittest tests.test_j4682_flow_compatibility` | exit 0, 42 tests, 2 skipped (real-copy tests skip without snapshots, as before) `compat_ordinary.log` |
| Unmodified production entry `review_check.py` on fresh 0444 copies of the current ledgers | exit 0, 42 tests, no skip, `ok: true`, `live_sources_unchanged: true` `review_check.log` |
| Snapshot hashes | account `f7b500d1…26aa`, spend `66c64e7d…f83a` (`snap.sha`); copies re-verified after the run |
| Live ledgers | same hashes before and after (`live_before.sha`, `live_after.sha`) |
| `check_all.sh` | exit 0, ALL CHECKS PASS `check_all.log` |

On the current ledger the posted line is entry 423 of 772; its prefix hashes match the J5249 receipt exactly
(before `b8edeb51…`, after `b50ed1ea…`). Ledger contents are not stored here.

Note for the reviewer: `REGISTRY.json` pins `read_only_test` sources by content. Neither main's copy of this test
(`48edcd30…`) nor this one (`573d8bc8…`) is registered (the registered copy is `37f53909…`). Registry content was left
alone as the ruling requires; whether to register the accepted version is a Chief call.
