# J4644 exact-frame repair and detached picture render

Codex covering, 29 December 2026. Continuation of HANDOFF.md; this is an unfinished intermediate, not a film PASS or watch copy.

The four apparent source shortages came from rounding shot lengths independently instead of rounding absolute timeline boundaries. Re-rendered only our own chapter card, stadium graphic and two archive composites using their original drawing code, original source images, original time samples n/30 and baked cues. Required counts: P2:01 90; P3:05b 240; P3:09a 165; P5:09b 218. The final extra samples remain inside each nominal approved duration. No film boundary, narration, text, crop, motion formula or cue was retimed. No frame freeze, interpolation, credit spend or generative picture service. Originals remain unchanged.

FRAME_REPAIRS_v02.json records exact code substitutions, source-script hashes and four output hashes. COMPARISON_v02.json compares every common original frame against its new render: SSIM All >=0.999947 (re-encoding differences). All four fully decode and match required counts. These are mechanical checks, not motion acceptance; independent review still applies.

Renderer preflight output:

    VERIFIED 89 picture sources, accepted opening, derivative narration and six placement overrides
    {"source_frame_shortfalls": []}

Repository checks: status_board.py --check reports 37 status files and BOARD.json in order; check_all.sh exits 0 with ALL CHECKS PASS; git diff --check clean. Complete local repository-check log: /Volumes/MiniWork/scratch/J4644-repo-checks-v02.log. These do not replace final-film gates.

## Running picture render

- Worktree /Volumes/MiniWork/scratch/J4644-codex-wt; branch codex/J4644-final-assembly; HOS PR #1379.
- tmux J4644-picture-v02
- Log /Users/benjaminoats/_desk/logs/J4644-picture-v02.log
- Exit marker /Users/benjaminoats/_desk/logs/J4644-picture-v02.done
- Outputs /Volumes/MiniWork/scratch/J4644-picture-v02
- Repair media /Volumes/MiniWork/scratch/J4644-frame-repairs-v02

Check the marker before resuming. Missing marker with live tmux means still running: never launch a duplicate. Marker 0 means inspect OUTPUTS_v01.json and all 89 receipts, then complete sound and gates. Nonzero means inspect the failure before rerun. Earlier v01 marker is 1 and belongs to the superseded failed attempt; do not confuse it with v02. v02 re-renders all rows because the code fingerprint changed; old outputs remain untouched.

## Remaining work

Picture/narration outputs are explicitly marked INCOMPLETE_NO_MUSIC_OR_SFX_NOT_FOR_BEN. Build the film's own full-runtime music and period SFX with separate stems under the existing authorized route; this continuation made neither. Check final combined cues, title presentation over the accepted opening, and rights credits; run all picture, polish, music, SFX, episode and HOS checks. Copy the finished master to studio-live and verify hashes in the same run. Obtain independent final review and both scores before staging Ben's motion/sound watch. Thumbnail and package dependencies remain. No upload, scheduling or date change.

System disk remains under 20 GB. The mandated nas_offload --apply returned "waits: another offload is already running"; no duplicate offload was started. All new scratch is on MiniWork (over 150 GB available at preflight).
