# J5485 repair, executed by J5650 (Sun 13 Dec 2026)

Claude Code (worker) on the Mac mini, inside the 08:00-10:00 London window, per the Chief ruling of 12 Dec (OWB `jobs/reviews/J5485/CHIEF_RULING_2026-12-12.md`) and Ben's OK of 12 Dec. Counts and hashes only; no address or fingerprint here. The commit map and per-commit receipts stay private on the Mini.

## Steps

1. **Writers paused** 08:05Z: Mini `com.hos.desk` and the Cursor HOS worker booted out. Start line posted on HOS #694 and OWB #1775.
2. **Backup**: fresh mirror (1,981 refs; 901 heads, 3 tags; main db6a3b12) bundled to the NAS as `repo-backups/J5650-20261213/hos-before-rewrite.bundle`, sha256 `60c13788aee61ec29556367beb3473208e29cb684f2ca49fbcdd5f5d894f1c49`, 1,151,926,935 bytes, local = NAS, bundle verify ok. Earlier bundles re-hashed unchanged: 18 Nov d88b84f2, 30 Nov ac66d8c7, 7 Dec 0c0a4342, 10 Dec 563744a1. Never published.
3. **Inventory**: 904 heads and tags; 32 contained e6eb2811 (main plus 31 branches, including the heads of PRs #1029, #1030, #1031, #1027 and #1028). Full object scan of every head and tag (3,551 commits, 20,993 blobs, 18,870 trees): the personal pattern appeared only in the three in-scope commits e6eb2811, 79b79383 and 47e7a3ee; 0 in ref names.
4. **Rebuild** (private clone): 54 commits mapped. Only the three in-scope commits had an identity field changed (personal address to the role identity). For all 54: tree equal, parent order kept (parents mapped), message byte-equal, author and committer dates and names equal, 0 pattern matches in the new objects. The earlier private rebuild 8a4e8bb3 was reused for e6eb2811. fsck clean. Every in-scope ref's tree unchanged. Commit map sha256 `6f234d5037c1427faa831a2feef3a547b610bc4a2b8bddd2b8a50fe2442768cb`.
5. **Push** 08:08:41Z: one atomic push of the 32 refs, each with `--force-with-lease=<ref>:<exact old sha>`; drift check 0; never --mirror, never refs/pull, nothing deleted. Live heads equal the rebuild. New main `369703272098acea57265c2f6bde4d57a8962c74` (was db6a3b12), tree `50c6b98f12536891bf72ed40b19ddffac66be53f` unchanged.
6. **Fresh-clone verify** 08:10Z: bare clone, 904 heads and tags, 3,551 commits, 20,993 blobs: 0 pattern matches, 0 ref-name hits, e6eb2811 not present, 0 refs containing it. PRs #1029, #1030 and #1031 still OPEN, heads c247899f, c2f09145, 970cc48f (the mapped commits).
7. **Writers (Mini)**: the shared HOS checkout, its worktrees and the board worktree moved by compare-and-swap update-ref: 50 local refs and detached worktree heads moved, 3 local-only commits re-parented the same way, 0 failures, local edits untouched. `git branch -a --contains e6eb2811` is empty. J5486 guard armed (`J5486-guard-active`). A 12-hour guard repoints any GitHub head that lands back on an old commit.

## Ref map (old -> new)

| Ref | Old | New |
|---|---|---|
| `claudecode/j5667-facts-reference-decisions` | 58fc2f92 | c8801700 |
| `claudecode/j5677-vo-review` | b3dff799 | c25e2b1b |
| `claudecode/j5711-start-stills` | 2cfacbd6 | 1fdf09d6 |
| `claudecode/j5717-anchor-starts` | 9d42e725 | df484659 |
| `codex/J3739-hos137-vo` | d6cd9c1e | c247899f |
| `codex/j4643-picture-review` | 8b5b7f80 | 56e93cc4 |
| `codex/j5550-voice-presets` | 79b79383 | d2751eb7 |
| `codex/j5661-scene-repair-scope` | d4bb1e3e | ac9dcddd |
| `codex/j5663-opening-decision` | 36642deb | 7b2b38e9 |
| `codex/j5675-final-lock` | f887e572 | cb41e9a0 |
| `codex/j5675-hos011-opening-lock` | abe06171 | 298a0da4 |
| `codex/j5676-hos011-vo` | 6f7224c3 | 33bf7875 |
| `codex/j5684-facts-v02` | 7ed5d944 | 5eec47f3 |
| `codex/j5702-corrective-opening` | 155017a9 | beeecba8 |
| `gemini/J5566-hos137-audio-review` | eb95baf2 | c2f09145 |
| `gemini/j2708-preview-db` | 25115edf | 64dfb660 |
| `gemini/j5624-hos-weekly-audit` | 263bdc86 | 970cc48f |
| `gemini/j5662-hos011-graphics-credits` | 9d3cb649 | af4f2815 |
| `gemini/j5674-hos011-opening-facts` | abed4137 | 7418ebfc |
| `gemini/j5681-hos011-opening-v05` | 2fa25526 | b0058c30 |
| `gemini/j5709-vo-endpoint` | 8307524c | 980440c6 |
| `j5668-scene-corrections-v01` | 9fe99035 | 24237997 |
| `j5672-hos011-opening-v03` | a0df785e | 16b3f40f |
| `j5678-retime-v01` | ad894c5e | 5cfd1f48 |
| `j5706-request-v02` | 7e21ac23 | 609ac872 |
| `j5712-bindings-v03` | f6866ed4 | 40fd3a19 |
| `j5718-corrected-starts` | 7f4a1079 | 456f740f |
| `j5729-recover-anchors` | 6aa068ca | 4abfcae6 |
| `j5730-sibling-starts` | 070cfe58 | d9ed73ff |
| `macbook/J5532` | b612b290 | d8273918 |
| `macbook/J5705` | 1f0d70a8 | 1d945a1f |
| `main` | db6a3b12 | 36970327 |

## Still open

- MacBook slot 1 and slot 2 HOS clones: move to the mapped commits and install and arm the J5486 guard (needs a MacBook run).
- Cloud: Claude re-clones before any HOS write (ruling).
- GitHub still serves the old commits by id and through `refs/pull` (PRs #1026, #1027, #1028 keep their old heads): added to `jobs/reviews/J3532/SUPPORT_REQUEST.md` for Ben to send.
