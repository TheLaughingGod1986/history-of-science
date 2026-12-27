# J7195: search for the missing J5926 preservation evidence

Claude Code (claudecode), worker, read-only. 27 Dec 2026, 01:57–02:05 UTC (inside the 01:00–06:00 window). Scope from J7193/J7195. Inputs read: HOS PR #1354 at `4cbd13d8` (`RESUME_2026-12-27.md`, `preservation_2026-12-27.json`), J4981 `r2_preflight.py` and `RULING.md`, J3532 `EVIDENCE.json`/`EVIDENCE.md`, and the OWB queue records for J3532, J5305, J5307 and J5311. HOS J6472 REVIEW.md and OWB J5989 CHIEF_DECISION were taken as summarised in that RESUME's correction and were not re-read.

This is a bounded search, **not** a finding that the evidence is lost. It is not a preservation PASS and approves nothing.

## What the helper needs

`jobs/reviews/J4981/r2_preflight.py` (lines 55–56) reads two things:

- `OLD = ~/_desk/J3532/J5311/mini-old-git`: the quarantined pre-rewrite HOS git dir from J5311 (10 Dec). Each orphaned root's metadata (`worktrees/<name>/gitdir`, `HEAD`) is found in it.
- `MAP = ~/_desk/J3532/commit-map`: the J3532 old→new commit map. Expected sha256 is `3a543248816b45d103ca3f78529e90d1172379b53635e6d67395dee60c187c00` (J3532 `EVIDENCE.json`, rehearsal and private-receipt tables).

## Results

| Item | Location checked | Result |
|---|---|---|
| `~/_desk/J3532/` (whole directory) | recorded path | **NOT FOUND**. The directory does not exist. Only its tmux logs remain in `~/_desk/logs/J3532-{prep,live,guard}.*`. The guard ended normally on 10 Dec at 20:30:04Z, exit 0. |
| J3532 commit-map (`3a543248…`) | recorded path; name search for `commit-map*` across `~/_desk`, `/Volumes/MiniWork`, `~/YouTube`, iCloud Drive (all depths except node_modules) | **NOT FOUND** |
| J5311 `mini-old-git` | recorded path; name search over the same roots | **NOT FOUND** |
| J5311 receipts (`J5311_RECEIPT_{PUBLIC,PRIVATE}.json`; the private one's sha256 is `d824b4f5…` in J3532 EVIDENCE) | the same name search | **NOT FOUND** |
| Other J3532 private receipts (`CHIEF_VERIFY.json`, `J5305_CHIEF_REVIEW.md`) | the same name search | **NOT FOUND** |
| `.git/filter-repo/` map (where git filter-repo keeps a map) | live HOS checkout; directory search over the same roots | **NOT FOUND** |
| `~/_desk/rescue/` (mini_repair rescue) | listing and name search | **NOT FOUND**. The only J3532 item is a backed-up pre-push hook (J5587) for the removed `j3532-carry997-wt` scratch worktree. |
| `~/.Trash` | listing for 3532/5311/commit | **NOT FOUND** |
| APFS local snapshots (`/`, `/Volumes/MiniWork`) | `tmutil listlocalsnapshots` | **NOT FOUND**: there are no snapshots |
| Orphaned roots `wt/J5151`, `wt/J5168` (`/Volumes/MiniWork/desk/wt/`) | their `.git` pointer files (read as text) | Each is a regular pointer file that names `worktrees/<name>` under the **live** HOS `.git`. That target does not exist. The metadata lived only in the quarantined old git dir, so it is unavailable. |
| NAS `/Volumes/data/mac-mini-archive/repo-backups/` (the documented bundle location; listed read-only, mounted, inside the window) | directory listing | No commit-map, old git dir or receipts. It holds the bundle directories `J2537-20261118`, `J4212-20261130`, `J5050-20261207`, `J3532-20261210` and `J5650-20261213`. |
| NAS `J3532-20261210/hos-before-rewrite.bundle` | `shasum -a 256` (read-only), 02:01:58–02:02:40 UTC | **FOUND**: 1,145,311,541 bytes, sha256 `563744a14835612749cef1b68a07c578fa9aa383db73643137c34750729a71c8`. This matches J3532 `EVIDENCE.md`/`EVIDENCE.json` exactly (fresh bundle `563744a1…`, same size). |
| Removal record for `~/_desk/J3532` | OWB `jobs/queue.json` (every job body, result and history row that names the path); `~/_desk/J6977cc` cleanup lists (`remove*.json`, `report.md`); `~/_desk` top-level records modified since 14 Dec | **UNVERIFIABLE**: no record says who removed or moved it, or when. HOS J5984 REVIEW.md (committed 15 Dec 03:46Z) still names the path. That does not prove the directory was present then. `~/_desk/J5650` is also missing, while most J5xxx directories remain. |

## What the bundle is and isn't

The NAS bundle is the pre-J3532 HOS object store and refs. It is **not** either missing input:

- It holds no `worktrees/*` metadata, so it cannot give the `gitdir`/`HEAD` match the helper needs for `wt/J5151` and `wt/J5168`.
- It is not the commit-map. Making a map from it would mean re-running a rewrite. That would be a substitute, which the brief forbids. It was not tried.

It is listed only as verified provenance of the old history, for the Chief's disposition call.

## Observation for the Chief (not acted on)

The NAS also holds a `J5650-20261213` pre-rewrite bundle, from the 13 Dec three-commit HOS rewrite. The helper maps old→new with the J3532 map only. It then requires the mapped commit to be in live pushed `origin` refs. Commits mapped by J3532 that J5650 rewrote again would fail that check even with the J3532 map back. Whether the J5650 map exists, and whether the helper needs a second hop, is a question for the controller-integration review. This job does not answer it.

## Bottom line

- Commit-map and quarantined metadata: **NOT FOUND** at every local location checked and at the documented NAS backup location. The cause of the absence is **UNVERIFIABLE**. Loss is not proved, because the search was bounded. Not checked: the MacBook, cloud sessions, other NAS shares, and any off-site backup.
- No substitute evidence was used. `wt/J5151` and `wt/J5168` stay EXCLUDED pending evidence under the unchanged helper.
- Nothing was copied, moved, deleted, restored or written on the NAS. The helper and controller were not run or changed. No spend and no account changes. Raw metadata, local home paths and identities are left out.
