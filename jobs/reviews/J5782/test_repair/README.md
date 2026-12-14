# J5782 part 3: J4682 real-copy test parity (correction to J5771 / PR #1065)

Elected Chief codex ruling on J5771 (13 Dec 2026): CHANGES REQUIRED, item 3. Producer: claudecode. Not production
acceptance and not a gate waiver. Needs independent non-producer review (not codex, not claudecode), then an
elected-Chief decision and merge.

## What changed (test file `tests/test_j4682_flow_compatibility.py` only)

- `export_all(case, account, spend, repeat=True)`: the body of `Export.run_all`, moved to module level unchanged so
  both test classes can use it. `Export.run_all` now delegates to it.
- `current_state_checks(case, a, s, receipt=None)`: one helper that runs all four J5771 checks whatever the valid
  target state is:
  1. current-state replay: each of the three `READERS` replays the current ledger as `OK` (explicit per-reader loop);
  2. unknown-event refusal: each reader returns `REFUSE` for the ledger plus an unknown event, and the export refuses it;
  3. current-state export no-duplicate: exporting the current ledger into the current spend ledger adds 0 rows, and
     a repeat adds 0, in 009, 010 and pinned 013 (which must agree);
  4. immutability: both snapshot files are byte-identical afterwards.
  Then the state-specific proof. `posted`: proven by the receipt-bound `target_state`, and `guard.prepare` must refuse
  with exactly `needs exact unposted target CHARGED 100 and no pending charge`. `unposted`: the prepared candidate
  replays `OK` in every reader and exports with no duplicate. Any other state raises `ValueError` and fails the test.
- `Correction.test_real_account_copies` and `Export.test_real_copies` both call the helper. Before this, Correction had
  no current-state export no-duplicate check and Export had no per-reader current-state replay loop. Correction still
  runs the synthetic apply and idempotence path when the copy is unposted. Export still checks a fresh export (no
  spend ledger, and an empty one).
- New `Correction.test_current_state_checks_in_both_valid_states`: runs the helper on synthetic snapshot files in both
  valid states (unposted, and posted with a receipt built like `post_entry8.py`'s). The synthetic events carry
  timestamps, as real ones do, and the spend ledger is the one the exporters write, so all four checks run in full in
  both states.
- Kept: `target_state`, the receipt-bound posted proof, the 11 invalid-state cases, all synthetic apply/idempotence and
  refusal tests. No broad exception treated as success, no fabricated snapshot, no skip in production.
- Unchanged: `readers.py`, `guarded_apply.py`, `review_check.py`, `REGISTRY.json` (`unchanged_sources.sha` equals the
  J5771 record; `git diff origin/main...HEAD -- jobs/reviews/J4682` is empty). No production code changed.

## Evidence (13 Dec 2026, run on this branch's test commit `ea86d4c8`)

| Check | Result |
|---|---|
| Ordinary `python3 -m unittest tests.test_j4682_flow_compatibility` | exit 0, 43 tests, 2 skipped (the real-copy tests skip without snapshots, as before) `compat_ordinary.txt` |
| Unmodified `review_check.py` on fresh 0444 copies of the current ledgers | exit 0, 43 tests, no skip, `ok: true`, `live_sources_unchanged: true` `review_check.txt` |
| Snapshot hashes | account `f7b500d1…26aa`, spend `de140fa7…a7` (`snap.sha`); copies re-verified after the run |
| Live ledgers | same hashes before and after (`live_before.sha`, `live_after.sha`) |
| `check_all.sh` | exit 0, ALL CHECKS PASS `check_all.txt` (worktree with `node_modules` symlinked from the main checkout) |

The spend ledger has changed since J5771 (`66c64e7d…` then, `de140fa7…` now); the account ledger has not. The real
copy is in the `posted` state, so the real-copy tests ran the posted branch. Ledger contents are not stored here.

## Flag for a separate decision (not done here)

`REGISTRY.json` pins `read_only_test` sources by content. This test file now hashes to `f32fa48c…b716`; neither it nor
main's copy (`48edcd30…`) is registered (the registered copy is `37f53909…`). Registering it would change the J4682
inventory's read-only-test set; that is a separate, independent decision and was not done in this correction.
