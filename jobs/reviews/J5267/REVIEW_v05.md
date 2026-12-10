# J5267 v05: HOS 011 runner approval releasing pilot + remaining

Claude Code (`claudecode`, worker) wrote this on 9 December 2026. It is not a Chief merge. The PR author is `claudecode`, so the PR needs a Chief who is not gemini to merge it: gemini wrote the runner change in #1016, and the J5267 reopen ruling (claude) says not gemini.

## Inputs
- HOS PR #1016 (J5266, author gemini), head `b313162b`, merged by Chief claude as `3e1473dabd7225426cc9034d2e69c70608d02e28`. claudecode audited it at its head in J5267 (`jobs/reviews/J5267/REVIEW.md`, HOS #1017, merged as `95d939e6`). No defects were found.
- Pilot approval: `J5262_PILOT_APPROVAL_v01.json`. It records KEEP x4 for P1:01a `776aa258`, P1:01b `a702ed75`, P1:02b `f1fea78e` and P2:03a `c9730b3e`.
- References approval: `J5269_REFERENCES_APPROVAL_REMAINING_v01.json`. It approves 58 of the 63 remaining rows. P3:03a, P3:07a, P4:02a, P5:04b and P5:13a are excluded.

## The approval file
`02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5267_RUNNER_APPROVAL_v05_REMAINING.json`:
- `kind: runner`, `status: PASS`, `phases: [pilot, remaining]`, `generation_authorized: true`, `commit: 3e1473da...`.
- All 7 `DEPS` SHA-256s are listed. The script read each one with `git show 3e1473da:<path>` and checked it is byte-identical to origin/main `681173e3`. The later merges #1017, #1018 and #1019 did not touch any DEPS file.
- All 13 `plan_pins_sha256` are listed. Each one matches the scope pins and the files.
- `cdp_tabs_sha256` is `5baf88ea...` (unchanged since v04).
- Caps are unchanged: 58 / 828 / 886 credits, 1 take per row, at most 5 rows per batch, floor 0, £0 cash.

## Gate proof on this branch (before merge)
`~/_desk/J5267/scripts/gate_proof.py`. Before merge it is run with the `premerge` argument, so the new approval file's own bytes are checked against branch HEAD rather than origin/main. Everything else (DEPS at the pinned commit, ancestry, pilot and references) is checked against origin/main as in the runner.
- `approval(v05, 'runner')`: PASS
- `phase_allowed(v05, 'remaining')`: PASS. `phase_allowed(v05, 'pilot')`: PASS. A phase that was never released is rejected.
- `approval(J5262_PILOT_APPROVAL_v01.json, 'pilot')`: PASS
- `reference_approval(J5269, START_REFERENCES_REMAINING_v01.json, 58 rows)`: PASS
- `python3 -m unittest discover -s tests -p 'test_hos011_hybrid*.py'`: 84 tests OK
- `hybrid_runner_v02.py plan`: PASS (armed false, 0 Create clicks, 0 credits)
- `check_all.sh 02_Video-Projects/011_Surgery-Before-Anaesthesia`: ALL CHECKS PASS

After the merge, run the same script without `premerge` to prove the gates on origin/main itself.

## Still held
- A row can run only if the merged references approval covers it. The 5 J5269-excluded rows need a fresh 0-credit still and a new references approval first.
- Do not rerun the four delivered pilot rows.
- No reviewer has perceived moving picture or audio. That check stays with J4643 and Ben's finished-cut watch (J5262).
- Running the remaining phase spends Flow credits, within the 828 cap. It needs its own Chief-dispatched job and a clean shared ledger. This PR spends nothing.
