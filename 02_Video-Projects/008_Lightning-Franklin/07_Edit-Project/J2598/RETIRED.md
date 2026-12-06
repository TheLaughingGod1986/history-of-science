# J2598 runner.py: retired (J4994, 6 Dec 2026)

`runner.py` was the J2598 HOS 008 Flow take runner (one scoped J2241 Quality take). It loaded its shared-account
guard from a fixed absolute path in a worktree that no longer exists (`REPO=Path('/Users/benjaminoats/_desk/wt/hos-J2241')`,
then `REPO/'02_Video-Projects/009_The-Falling-Moon-Gravity/07_Edit-Project/_mint_flow_v05_tranche2.py'`), so it cannot
run today. J4987 removed its inaccurate `dynamic_consumer` registry entry; after that it was the only file on HOS main
that the J4981 deployment inventory counted as an unresolved consumer (post-J4988 inventory, 6 Dec 2026 13:22Z).

Per the J4981 follow-up (J4994) it is removed from the current tree, not repointed or registered, matching the J2642
retirement (`jobs/reviews/J2642/RETIRED.md`). The evidence it produced stays here unchanged (`CREATE.json`,
`REPORT.md`, `TAKE.json`).

Original bytes are preserved in git history:

- last commits containing it: `bf52001c` and `761c1d78` (HOS main before J4994; also `01e89df9`)
- SHA-256 `9f9ed98a394647ba149b7d2fe091b98ccfd55020d83914bfc1ef0fb18f161fa3`
- read it with `git show 761c1d78:02_Video-Projects/008_Lightning-Franklin/07_Edit-Project/J2598/runner.py` (read only; do not run it)

Its loader shape is kept as an inline, never-executed fixture in `tests/test_j4682_flow_compatibility.py`
(`J2598_FIXTURE`), so the `AbsoluteLoaderMismatch` regression coverage does not depend on this file. Copies of the
script outside HOS main (stale worktrees, `~/_desk/state/flow/hos008-j2241/j2598_t4.py`) are handled by the J4981
roots and the J4983 night-window move, not here.
