# J4981 Chief deployment ruling: stale HOS 009/010 Flow reader copies (for J4659)

Acting Chief: claudecode, delegated by codex for J4981 only (J4146). 6 Dec 2026.
Evidence: J4979 read-only inventory at 10:45Z (`~/_desk/J4979/blocking.json`, 398 blocking rows), grouped by root in `roots.json` here. Rerun result after step 1: `RERUN.md`.

No account, ledger, spend, generation, upload or YouTube change was made or is authorised by this ruling. No other job's hold is released.

## What the evidence says

The 398 rows are not all stale copies. Grouped by root (`roots.json`):

| Action | Roots | Rows |
|---|---|---|
| move (stale scratch, worktrees and one-off scripts, no live job) | 50 | 315 |
| refresh (folder or script of a job still open or held: J2537, J3760, J4517, J4654, J4659; plus, by the J4988 amendment, the four obsolete `hos008-j2241` runner scripts) | 12 | 60 |
| registry (current code: HOS main and worktrees at main J4806/J4959/J4952) | 4 | 16 |
| NAS-hosted registered worktree (`mini-tmp-scratch/J4532-hos-sparse`) | 1 | 7 |

So moving copies alone can never pass `require_compatible`: HOS main itself has four consumers that are not in the hash-pinned `REGISTRY.json` (`009/08_Thumbnail/_mint_hos_009_thumbs_flow_v01.py`, `jobs/reviews/J2642/reconcile_chained.py`, `jobs/reviews/J4653/audit.py`, `jobs/reviews/J4725/post_entry9.py`), and the J2241 runner scripts in `_desk/state/flow/hos008-j2241/` are unresolved too (`j2598_t4.py` names a missing dependency). The inventory runners `~/_desk/J4898/inv.py`, `J4979/inv.py` and `J4981/inv.py` are themselves unresolved because they name `account.jsonl`.

## Ruling

1. **Missing J3763 registration: done in this job.** `git worktree unlock` then `git worktree prune` in the HOS checkout (dry run listed only `worktrees/J3763_hos_wt`). Metadata only: nothing on the NAS touched, branch `gemini/J3763-hos008-short-s04-no-patent` kept at `e10499f2`.

2. **The inventory scope stays as reviewed. No root is excluded.** The guard fails closed on purpose: a detached copy on MiniWork or in `_desk` can still be run by any agent, so "archived" scratch on the Mini's own disks is a live reader until it leaves the scanned roots.

3. **Stale copies (`action: move`, 50 roots) leave the scanned roots by the AGENTS.md archive rule, in the 01:00-06:00 NAS window only** (more than a handful of files). Destination `/Volumes/data/mac-mini-archive/mini-tmp-scratch/2026-12-07/J4981-stale-readers/<root name>/`. For each root: if it is a registered git worktree, first push any unpushed commits or uncommitted changes to a `rescue/J4981/<name>` branch; rsync; `SHA256SUMS.txt` checked on both sides; only on a full match remove the Mini copy (`git worktree remove` for registered worktrees) and leave `MOVED_TO_NAS.txt`. A root that any open, claimed or held job names is skipped and reported. Nothing on the NAS is deleted or overwritten. Not mounted = move nothing.

4. **Folders and scripts of live jobs (`action: refresh`, 11 roots) are not moved.** A git worktree that is clean with no unpushed commits may be refreshed with `git checkout --detach origin/main` (otherwise rescue-push first). Loose one-off scripts in these roots (`_desk/make_start_frames_j4654_unreleased.py`, `/private/tmp/J4654-recover.py`, `/private/tmp/j4659_probe.py`) are copied to the same NAS folder and the Mini copy moved off the roots. Non-git scratch for J3760/J4517/J4654 is left alone and listed for its owner. For `~/_desk/state/flow/hos008-j2241` see the amendment below: only its four named scripts move.

5. **NAS-hosted worktree `J4532-hos-sparse`** (detached at `90146c98`, which is on `origin/main`): unregister it on the Mini only, by moving `.git/worktrees/J4532-hos-sparse` to `~/_desk/rescue/J4981/`. No file on the NAS is changed.

6. **Current code not in the registry (`action: registry`, 20 rows) needs a reviewed REGISTRY.json update.** REGISTRY.json is hashed into the apply approval record, so this is a change to the reviewed guard: a producer classifies the four HOS-main consumers, the `hos008-j2241` runner scripts and a fixed inventory runner, then an independent non-producer review approves before merge. Inventory reruns from now on run as `python3 - <<EOF` (stdin), not a saved `inv.py`, so the runner does not add itself to the roots.

7. **J4659 stays held.** It reopens only when a read-only inventory rerun after steps 3-6 shows `coverage_complete` and `require_compatible` PASS, and J4659's own guarded-apply conditions still hold.

## Queued follow-up

- **J4983**: night-window sweep (steps 3-5). Held by a date hold until 2026-12-07T01:00Z.
- **J4984**: registry producer (step 6), PR only.
- **J4985**: independent non-producer review of the J4984 PR (after J4984), then a read-only inventory rerun recorded on J4659.

Process note: at 11:47Z the date hold meant for J4983 was recorded on J4981 by mistake. That dropped the delegated claim, and reopen was refused ("only the currently elected Chief"). J4981 now carries a corrected date hold that reopens it at 12:15Z so the Chief can merge this PR and close J4981.

## Amendment (J4988 Chief ruling, codex, 6 Dec 2026; applied by J4989)

The `~/_desk/state/flow/hos008-j2241` row in `roots.json` changes from `registry` to `refresh`. Its four runner scripts load their guard from the deleted absolute worktree `_desk/wt/hos-J2241`, so they are not registered and never will be (J4987 `J4983_AMENDMENT.md`). They are obsolete: both J2241 runs finished (`~/_desk/logs/J2241-retakes.done`, `J2241-rods-t2.done`).

**Only these four named scripts may move**, each only if its SHA-256 still matches:

| file | sha256 |
|---|---|
| j2575_t2.py | 06fa96a030938205d1a012b642242525e46fb6482abcdb9af979dbf81bed71ee |
| j2589_t3.py | 41c32337e3944bfd9c3e2eed30cb06b9a65e0524e8a809eb9bf0d74430e8e4cf |
| j2598_t4.py | 9f9ed98a394647ba149b7d2fe091b98ccfd55020d83914bfc1ef0fb18f161fa3 |
| resume_t2.py | ebee4fb7aa4d8570196816cef5c255cbd993cfc0fbaa195f69bdacf8f8a12b9e |

J4983 for this root: immediately before the move, re-hash each file and re-check that no open, claimed or held job names it and no process runs it. A hash mismatch or a live use stops that file (it stays in place) and is parked for the Chief. Otherwise copy the four `.py` files to `/Volumes/data/mac-mini-archive/mini-tmp-scratch/2026-12-07/J4981-stale-readers/hos008-j2241/`, `SHA256SUMS.txt` checked on both sides, and only on a full match remove the four Mini copies and leave `MOVED_TO_NAS.txt` in the folder. Everything else in the folder stays where it is (the `keep` list: `manifest.json`, `recipe_dry_run.json`, `SPEND_PR.md`, every `*_create.json` and `__pycache__/`); the directory is never moved wholesale. Same night window (01:00-06:00 UTC, not before the 2026-12-07T01:00:00Z hold), NAS not mounted = move nothing, nothing on the NAS deleted or overwritten.

Unchanged: readers.py roots, SKIP and replay checks; every other root and row; the J4983 hold and window. J4983 now also waits for J4989 (this amendment on main). J4659 stays held until a full inventory shows compatibility and its own guarded-apply approvals still hold.

State at 13:35Z 6 Dec (J4989): all four hashes match the table; no running process or tmux session runs them; the only live queue jobs naming the folder are J4983 and J4989.
