# J4984: J4682 reader-registry entries for the current HOS Flow consumers (J4981 ruling step 6)

Producer: claudecode. Not reviewed, not merged. The independent non-producer review is J4985.
No account, ledger, spend, generation, upload or YouTube change was made. No root, SKIP name or class rule changed: `readers.py`, `guarded_apply.py` and `review_check.py` are untouched.

## Classification of the eight consumers named in the ruling

| Consumer | sha256 (first 12) | What it loads | Proposal |
|---|---|---|---|
| `02_Video-Projects/009_The-Falling-Moon-Gravity/08_Thumbnail/_mint_hos_009_thumbs_flow_v01.py` | `fbb0ed2a691e` | `import _mint_flow_v01_pass1 as guard` after putting `REPO/02_Video-Projects/013_.../07_Edit-Project` first on `sys.path` (inserted last, so it wins; 009's `07_Edit-Project` and `08_Thumbnail` hold no `_mint_flow_v01_pass1.py`). Uses `guard.SharedFlowAccounting()`. | **register** `dynamic_consumer`, dependency the 013 runner |
| `jobs/reviews/J4653/audit.py` | `cc113b713f53` | `importlib` load of `REPO/02_Video-Projects/013_.../_mint_flow_v01_pass1.py`, `REPO = parents[3]` | **register** `dynamic_consumer`, dependency the 013 runner |
| `jobs/reviews/J4725/post_entry9.py` | `5c9cf6ca0e49` | same loader and path as J4653 | **register** `dynamic_consumer`, dependency the 013 runner |
| `jobs/reviews/J2642/reconcile_chained.py` | `4b36a66c51e1` | absolute `/Volumes/MiniWork/scratch/J2642-hos/.../_mint_flow_v01_pass1.py`, which no longer exists | **not registered.** A repo-relative entry would resolve to HOS main's 013 runner, which is not what the script loads, so it would misstate the reader. It cannot replay anything (load fails). Proposed: Chief decides between (a) removing it from the HOS main tree (it stays in git history; J2642 is done) or (b) a one-line fix pointing `RUNNER` at `Path(__file__).resolve().parents[3]/02_Video-Projects/013_.../_mint_flow_v01_pass1.py` and registering the new hash. (a) is the smaller change to finished evidence semantics; (b) changes what a re-run of a finished `--apply` script would write against. I recommend (a). |
| `~/_desk/state/flow/hos008-j2241/j2575_t2.py` | `06fa96a03093` | `REPO=/Users/benjaminoats/_desk/wt/hos-J2241` (absent; not a registered worktree), guard `009/_mint_flow_v05_tranche2.py` | **not registered: move** |
| `~/_desk/state/flow/hos008-j2241/j2589_t3.py` | `41c32337e394` | same | **not registered: move** |
| `~/_desk/state/flow/hos008-j2241/j2598_t4.py` | `9f9ed98a3946` | same; this is byte-identical to the already registered `008/07_Edit-Project/J2598/runner.py` entry, which resolves its dependency by `path.parents`, so the `_desk` copy reports `dependency missing` | **no new entry: move** |
| `~/_desk/state/flow/hos008-j2241/resume_t2.py` | `ebee4fb7aa4d` | same | **not registered: move** |

The registry resolves a dependency by walking the consumer's own parents, so no entry can make a `_desk/state` script resolve to a repo runner, and these four load a worktree that is gone. J2241, J2575, J2589 and J2598 are all `done` in the queue. Proposed: the `hos008-j2241` folder joins J4983's night-window move (ruling step 3 rule: rsync to `/Volumes/data/mac-mini-archive/mini-tmp-scratch/2026-12-07/J4981-stale-readers/hos008-j2241/`, SHA256SUMS on both sides, `MOVED_TO_NAS.txt`), reclassified from `registry` to `move` in `J4981/roots.json`. That is the Chief's call for J4983's scope; this PR does not change it.

Inventory runner: ruling step 6 also mentions "a fixed inventory runner". Step 6 also says reruns now go through stdin (`python3 - <<EOF`), which leaves no file to register, so no entry is proposed. The old saved runners (`~/_desk/J4898/inv.py`, `J4979/inv.py`, `J4981/inv.py`) are one-off scripts and belong in the move.

## Reviewer note (existing entry, not changed)

The existing entry `9f9ed98a...` (`008_Lightning-Franklin/07_Edit-Project/J2598/runner.py`, `dynamic_consumer` on `009/_mint_flow_v05_tranche2.py`) classifies as compatible inside HOS main, but the script itself loads its guard from `REPO=/Users/benjaminoats/_desk/wt/hos-J2241`, which does not exist. It cannot write (the load fails first), but the entry describes a dependency the script does not load. Same pattern as J2642 above. Left as is because removing it is outside this job; flagged for the J4985 reviewer and the Chief.

## Changes

- `jobs/reviews/J4682/REGISTRY.json`: three `dynamic_consumer` entries above, plus the new content hash of `tests/test_j4682_flow_compatibility.py` as `read_only_test` with `reviewed_findings: []` (static facts: `bare_account` false, `home` false). Earlier hashes of that test file are left in place, as before.
- `tests/test_j4682_flow_compatibility.py`: class `RegisteredConsumers`, four tests:
  1. each new entry equals the current file's hash, class and dependency, and the source really names the 013 runner path and no absolute `/Users/` or `/Volumes/` path;
  2. in a temporary tree, the three are `unresolved` without the dependency, `dynamic_consumer` with it (the dependency hash recorded is the resolved file's), `require_compatible` passes, and a dependency that no longer replays `session_blocked` makes all three `incompatible_consumer` and refuses;
  3. an edited copy of each is `unresolved` (content, not name);
  4. J2642's `reconcile_chained.py` is not in the registry and stays `unresolved`; a copy of the registered J2598 runner placed as `state/flow/hos008-j2241/j2598_t4.py` is `unresolved` (`dependency missing`) and `require_compatible` refuses.

## Evidence (2026-12-06, Mac mini, branch head)

- `python3 -m unittest tests.test_j4682_flow_compatibility`: 34 tests OK (2 skipped: the real-copy tests, as in ordinary CI).
- `python3 jobs/reviews/J4682/review_check.py --account ~/_desk/state/flow/shared/account.jsonl --spend <OWB>/05_Analytics/ai_spend/ledger.jsonl`: 34 tests, no skip, `ok: true`, `live_sources_unchanged: true`; account `e29594f7...`, spend `01085fe7...`, captured 11:54:00Z.
- `check_all.sh` on HOS main (same base `bbd9dd0a`): ALL CHECKS PASS. In the detached worktree the contract-test and package-lint steps fail only on `Cannot find module 'vitest/config'` / `'zod'` through a symlinked `node_modules`; this PR touches no JS.

## After merge

`require_compatible` will still refuse until J2642's script is resolved (a or b above), the `hos008-j2241` folder and the old `inv.py` copies leave the roots, and the J4983 sweep is done. J4985 then runs the read-only stdin inventory and records the result on J4659.
