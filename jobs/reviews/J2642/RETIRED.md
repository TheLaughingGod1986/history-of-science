# J2642 reconcile_chained.py: retired (J4987, 6 Dec 2026)

`reconcile_chained.py` was a one-job evidence audit whose `--apply` posted reconciliations to the shared Flow
account. It loaded its runner from a fixed absolute path in a scratch worktree that no longer exists
(`/Volumes/MiniWork/scratch/J2642-hos/.../_mint_flow_v01_pass1.py`) and it read the live account and spend ledgers by
absolute path. It was never in the J4682 hash-pinned reader registry, so the deployment inventory counted it as an
unresolved consumer in HOS main and in every stale worktree copy.

Per the J4985 Chief ruling it is removed from the current tree, not repointed: its historical apply operation is not
retargeted to today's account. The evidence it produced stays here unchanged (`REPORT.md`, `CHAINED_REPORT.md`,
`CHAINED_RESULT.json`, `EVIDENCE.json`).

Original bytes are preserved in git history:

- last commit containing it: `67c5f19f` (HOS main before J4987)
- SHA-256 `4b36a66c51e150ffbe15e154231058555bc42ff2a13c5d0398bf5043bbb518fc`
- read it with `git show 67c5f19f:jobs/reviews/J2642/reconcile_chained.py` (read only; do not run it)

Copies of the script inside stale worktrees are handled by the J4981 roots and the J4983 night-window move, not here.
