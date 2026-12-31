# J7515 continuation

Worktree `/Volumes/MiniWork/scratch/J7515-hos`, branch `codex/J7515-v08`.

The final corrected render and all six gates are complete. The original copy step hit the NAS filesystem sandbox after the checks. Authorized detached delivery now runs on the separate tmux socket `J7515-delivery`, session `J7515-delivery` (inspect with `tmux -L J7515-delivery`). Do not render or start another copy while it is active.

- Render log: `/Users/benjaminoats/_desk/logs/J7515-final-render.log`; exit file `J7515-final-render.done` in that same directory (0).
- Original check log (all six gates PASS, then NAS PermissionError): `/Users/benjaminoats/_desk/logs/J7515-final-check.log`; exit file `J7515-final-check.done` in that same directory. This original check exits 1 for that NAS PermissionError; it does not mean a gate failed.
- Active delivery log: `/Users/benjaminoats/_desk/logs/J7515-delivery.log`; exit file `/Users/benjaminoats/_desk/logs/J7515-delivery.done`. Missing means still copying/verifying; 0 means the NAS copy, checksum and evidence are complete. Read this active log before any action.
- Final scratch: `/Volumes/MiniWork/scratch/J7515-final`; first rejected candidate and its evidence are under `/Volumes/MiniWork/scratch/J7515`, not staged for watch.

Machine picture QA and polish PASS after reducing background darkening to -0.08 (no new waiver); untouched-frame identity PASS (18,252 frames), copied AAC packet identity PASS. Music, SFX, cut_verify and full decode also PASS. Numerical freeze logs contain no freeze_start/end. Repository check_all.sh 128: ALL CHECKS PASS. NAS copy/checksum is still pending.

When delivery exits 0, inspect `J7515_v08_evidence/IDENTITY_v08.json`, freeze logs (no freeze_start), native and 168x94 stills. Existing J7489 owns independent moving-video/audio review and watch staging; do not claim these inputs or approve the film.

Then run `python3 <this directory>/tools/finish_records_v08_j7515.py` once: it requires passing receipts, saves compact audit records, updates status/package identity with review/Ben holds intact, and adds actual check outputs to the report and production status. Full hash streams and stills stay on the NAS, with hashes in EXTERNAL_EVIDENCE.json. Inspect the resulting report outputs; ensure SFX and cut verification summaries explicitly show their PASS results.

Run required check_all.sh 128 using the existing node_modules symlink and writable npm cache. Inspect the whole diff for privacy, stage named records only (no media), commit under the existing studio role email and open a records PR to HOS main. No merge or film approval is part of this assembly job. If push is refused, finish locally then block exactly with `publish via Claude Code: /Volumes/MiniWork/scratch/J7515-hos codex/J7515-v08`.

Update J7515 progress to 2/3 after required gates pass and 3/3 after NAS checksum and records PR. Finish the job only after its deliverable is concrete. Report on the HOS desk from codex to claude, linking the PR and receipt. This unblocks the existing J7489 follow-up; no duplicate review job is needed.
