Current continuation: see HANDOFF_v02.md (four frame-count repairs completed; detached v02 render). The v01 stop below is historical.

# J4644 — actual picture assembly, 29 December 2026

Codex covering. This is an unfinished assembly checkpoint, not final picture PASS, UAT, or publication permission.

The renderer binds all 89 rows from J5669 v02 RESOLVED_REVIEW_PLAN.json, with the accepted J7319 opening substituted at exactly 0–4.20 seconds. Every picture SHA-256 and the accepted derivative narration hash are checked before rendering. All 29 external cues use the v07 schedule. The six J7286 placements use the exact draw_label_at function loaded without executing the evidence script's top-level rendering. Other cards use the accepted base drawing function. Cue fades use absolute film timestamps across cuts. Baked archive labels and rights credits are retained in their source clips; no extra credit or held cue is invented.

The first test exposed stale replacement-media frame-rate metadata in the resolved plan: P1:06 points to a 30 fps still-push while retaining old 24 fps metadata. The renderer now probes the actual source rate and frame count, then asserts the exact required output count. First six rows rendered successfully: 126, 186, 114, 138, 109, 235 frames. A full-size Robert Liston composite was inspected as a still; no motion or sound judgment is claimed.

Frame boundaries use round(absolute_seconds * 30), preserving the accepted row mapping without cumulative per-row rounding. Nominal extent is 521.38 seconds; the final video grid has 15,641 frames, 521.366667 seconds. Original WAV is unchanged; accepted 518.80-second derivative is muxed into a clearly labelled narration-only intermediate after the silent picture completes.

## Render stopped: source frame shortfalls

The detached run exited 1 at P2:01_card_p02 (89 frames available, 90 required). No render remains running. Fourteen rows have successful receipts. A complete source-capacity audit identifies four shortfalls: P2:01_card_p02 89/90, P3:05b 239/240, P3:09a_arch_ether_dome_1847 164/165, P5:09b_cg_safety_stadium 217/218. Each is one output frame (33 ms). These are duration/grid discrepancies, not hash failures. Never freeze, stretch or silently move the accepted boundaries. Next continuation must resolve the exact source/grid bindings or re-render the affected own graphics/archive composites under the existing rules, then rerun preflight. CHECKPOINT_v01.json carries paths, hashes and windows.

## Detached continuation

- Worktree: /Volumes/MiniWork/scratch/J4644-codex-wt
- Branch: codex/J4644-final-assembly
- tmux: J4644-picture-v01
- Log: /Users/benjaminoats/_desk/logs/J4644-picture-v01.log
- Exit marker: /Users/benjaminoats/_desk/logs/J4644-picture-v01.done
- Media, per-row receipts and complete bound plan: /Volumes/MiniWork/scratch/J4644-picture-v01
- Executable: /Users/benjaminoats/_desk/venv-graphics/bin/python

Read the marker before running anything. This run has marker 1; the tmux session has ended. On future attempts a missing marker means the render remains active: do not start another copy. A nonzero marker means inspect the failure before resuming the same renderer. Existing rows are reused only when their receipt fingerprint, current renderer/input plan and output SHA-256 agree.

Successful completion writes OUTPUTS_v01.json, hos011_picture_v01_SILENT_INTERMEDIATE.mp4 and hos011_picture_vo_v01_INCOMPLETE.mp4. These are intermediate copies, never watch masters. No music exists in the film's 05_Music directory. No music or SFX was generated during this run. No final-film gate was run or waived.

## Still required

Finish the film's own music and period SFX with separate stems and chapter transitions; inspect all final combined cues, title-question presentation over the changed opening crop, and rights credits. The accepted schedule contains no opening title card, so this renderer adds none. Apply any agreed finishing after that check. Run every final picture, polish, music, SFX, episode and HOS gate and preserve exact outputs; checksum-copy the finished master to studio-live; obtain independent review and both scores before staging Ben's watch. The sound/music route must observe the current brief and credit rules. Thumbnail/package dependencies and the YouTube Shorts pause remain in force. No generation of replacement pictures, upload, schedule or date changes are authorized.

Disk: system drive about 15 GB free, scratch SSD about 154 GB free. Invoked the studio's checksum offload with --apply; it reported another offload already running. All new build scratch is on the scratch SSD, not the system drive. No NAS deletion or media overwrite was performed.

Repository validation: `bash 00_Brand/Channel-Setup/tools/check_all.sh` returned 0 and `ALL CHECKS PASS`; full output in repo-checks.txt. These are repository checks, not final-film gates. `git diff --check` clean.
