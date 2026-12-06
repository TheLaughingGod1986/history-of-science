# J4987: proposed J4983 amendment for the four obsolete hos008-j2241 scripts

Producer proposal only (claudecode, 6 Dec 2026). No file was moved in this job. Needs independent review and the
Chief's decision before J4983 runs it.

## State checked at 2026-12-06 ~12:20 UTC

- J4981 ruling PR 951 is **still open, not merged**. So this records the exact amendment to apply to its
  `jobs/reviews/J4981/roots.json` once it merges (or to fold into PR 951 before merge, if the Chief prefers).
- `~/_desk/state/flow/hos008-j2241/` holds 19 entries: 4 obsolete runner scripts, `manifest.json`,
  `recipe_dry_run.json`, `SPEND_PR.md`, nine `*_create.json` create-evidence files and `__pycache__/`. All last
  written 11 Nov 2026. No media is in this folder (the takes live under the hos-008-lightning checkout).
- Active references: no open, claimed or held queue job names any of the four scripts. The only open jobs that
  name the folder are J4981 (the ruling itself) and J4987 (this job). No running process or tmux session runs any of
  them; `~/_desk/logs/J2241-retakes.done` and `J2241-rods-t2.done` exist (both J2241 runs finished).
- Scripts and SHA-256 (all four load the guard from the deleted absolute worktree `/Users/benjaminoats/_desk/wt/hos-J2241`):

| file | sha256 |
|---|---|
| j2575_t2.py | 06fa96a030938205d1a012b642242525e46fb6482abcdb9af979dbf81bed71ee |
| j2589_t3.py | 41c32337e3944bfd9c3e2eed30cb06b9a65e0524e8a809eb9bf0d74430e8e4cf |
| j2598_t4.py | 9f9ed98a394647ba149b7d2fe091b98ccfd55020d83914bfc1ef0fb18f161fa3 |
| resume_t2.py | ebee4fb7aa4d8570196816cef5c255cbd993cfc0fbaa195f69bdacf8f8a12b9e |

`j2598_t4.py` is byte-identical to `02_Video-Projects/008_Lightning-Franklin/07_Edit-Project/J2598/runner.py`, whose
false registry entry J4987 removes. None of the four is registered, and none should be: their loader is an absolute
path to a worktree that no longer exists.

## Exact amendment to PR 951 `roots.json`

Replace the existing row (index 41, `"action": "registry"`):

```json
{"root": "~/_desk/state/flow/hos008-j2241", "action": "registry", "rows": 4, "classes": {"unresolved": 4},
 "files": ["~/_desk/state/flow/hos008-j2241/j2575_t2.py", "~/_desk/state/flow/hos008-j2241/j2589_t3.py",
           "~/_desk/state/flow/hos008-j2241/j2598_t4.py", "~/_desk/state/flow/hos008-j2241/resume_t2.py"]}
```

with the same `root`, `rows`, `classes` and `files`, and `"action": "refresh"` plus a `"keep"` list, so that J4983's
existing "refresh" rule (copy the loose one-off scripts to the NAS folder and move them off the roots; leave other
scratch and list it) applies to exactly these four files and nothing else:

```json
{"root": "~/_desk/state/flow/hos008-j2241", "action": "refresh", "rows": 4, "classes": {"unresolved": 4},
 "files": ["~/_desk/state/flow/hos008-j2241/j2575_t2.py", "~/_desk/state/flow/hos008-j2241/j2589_t3.py",
           "~/_desk/state/flow/hos008-j2241/j2598_t4.py", "~/_desk/state/flow/hos008-j2241/resume_t2.py"],
 "keep": ["manifest.json", "recipe_dry_run.json", "SPEND_PR.md", "*_create.json", "__pycache__/"]}
```

And add to the J4983 brief (one sentence): "For `~/_desk/state/flow/hos008-j2241` move only the four listed `.py`
files to `.../2026-12-07/J4981-stale-readers/hos008-j2241/` with SHA256SUMS.txt both sides and leave
MOVED_TO_NAS.txt; keep the manifest, dry-run recipe, SPEND_PR.md and every create-evidence file in place; re-check
that no open, claimed or held job names any of the four files immediately before the move."

Unchanged: J4983's 2026-12-07 01:00 UTC condition and 01:00-06:00 move window, the NAS-not-mounted = move nothing
rule, never delete or overwrite on the NAS, no change to readers.py roots or SKIP, and J4659 stays held.
