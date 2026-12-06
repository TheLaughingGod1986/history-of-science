# J4987 producer report (claudecode, 6 Dec 2026)

Follow-up to the J4985 Chief ruling. PR only; independent non-producer review required before merge.

1. **J2642 retired.** `jobs/reviews/J2642/reconcile_chained.py` removed from the tree, not repointed; its evidence files
   stay. `jobs/reviews/J2642/RETIRED.md` records the last commit (`67c5f19f`) and SHA-256 so the original bytes stay
   readable in git history.
2. **False J2598 registry entry removed.** `REGISTRY.json` key `9f9ed98a…61fa3` declared the repo-relative dependency
   `009/_mint_flow_v05_tranche2.py`, but the runner resolves that file under the absolute deleted worktree
   `/Users/benjaminoats/_desk/wt/hos-J2241`. The script itself is kept and is now `unresolved`.
3. **Regression tests** (`tests/test_j4682_flow_compatibility.py`, class `AbsoluteLoaderMismatch`, and the updated
   `test_consumers_with_a_missing_guard_stay_blocking`): the J2598 runner's real loader is absolute; with its old
   declared dependency present it is refused (`consumer not in the hash-pinned registry`, `require_compatible` raises);
   the old entry would have accepted it (why it had to go); every registered `dynamic_consumer` present in the repo at
   its pinned hash has no absolute loader root and names each declared dependency; J2642 is absent and was never
   registered. The new test file is registered as `read_only_test` (no findings), as J4984 did.
4. **J4983 amendment** proposed in `J4983_AMENDMENT.md` (PR 951 still unmerged, so it records the exact change).

Not changed: `readers.py`, `guarded_apply.py`, `review_check.py`, roots, SKIP, replay checks. No account, ledger, spend,
generation, YouTube or NAS write; no file moved; J4659 not touched.

## review_check.py (2026-12-06T12:21:01Z, real ledgers, read only)

    Ran 39 tests in 17.069s
    OK
    ok: true
    live_sources_unchanged: true

No skips. Account SHA-256 e29594f787f41d090cdc56348c7cf40981fdca760a7dfddc123d039b3bb595d1, spend SHA-256
01085fe75d161bd2c16e13b0875af60d09b9c4bb4c7aa0168dc42c3363d943fe (both identical to the J4985 run).
