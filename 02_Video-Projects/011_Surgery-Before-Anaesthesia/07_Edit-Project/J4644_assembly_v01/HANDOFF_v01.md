# J4644 v01: resolved HOS 011 assembly inputs, plus the build recipe

Claude Code (claudecode), 29 December 2026. This is step 1 of the J4644 assembly: the inputs and a plan. No media was made. GBP 0, 0 credits, no generation, upload or scheduling. This is not a picture PASS.

## Inputs, hash-verified on the NAS this run (`ASSEMBLY_INPUTS_v01.json`)

- **Picture, 89 rows:** these are the `J5669_review_v02/RESOLVED_REVIEW_PLAN.json` rows. That plan already carries the seven accepted rebinds (J7177 v07 P4:08a, J7177 v01 P4:08b, J7230 v08 P4:07a, J7243 v02 P1:06/P5:05a/P5:05b, J7225 P1:01 superseded below). There is one override: **P1:01 = J7319 `P1_01_opening_two_shot_v01.mp4` `afd8cdab…b67e6`** (J5669 v04 KEEP). It is already 1920x1080 at 30 fps with 126 frames, so use it at [0, 4.2) with no rescale.
  - 89/89 SHA-256 match, with 89 distinct hashes. Rows run end to end with no gaps, from 0 to **521.38 s**.
  - Frame grid: 30 fps, `frame_in = round(in_s*30)` and `frame_out_excl = round(out_s*30)`, as recorded per row. This matches the J7230 v08 cfr_grid rule.
- **Narration:** the derivative `02_Voiceover/J5678/hos_011_vo_v02_j5678.wav` `abb6d94b…7fbad` matches (518.80 s). The film ends at 521.38 s, with a 2.58 s end-card hold. The original locked `hos_011_vo_v01.wav` `d873f1d0…300ae2` matches and stays unchanged.
- **Overlays and credits:** `J7177_repairs_v07/OVERLAY_CUE_SCHEDULE_v07_j7177.json`, with 29 external overlays, 41 baked intervals, 24 credits and 13 held. This is the J7286 base schedule.
- **Six moved labels:** `J7286_label_placement_v01/OVERLAY_PLACEMENTS_v01_j7286.json`. Draw them with `draw_label_at` (copy the function verbatim from `render_label_placements_v01.py`: Didot index 1, 64 px, shadow (+3,+4) of (20,12,8,190), fill (245,234,209)). Draw every other cue with the base J5678 style. Never use `draw_external_overlay` for these six.

## Gaps found (not blockers for picture)

1. **No music bed exists for 011** (`J5678_retime_v02/MUSIC_AND_END_SCREEN_RETIME_v01.json`: "J4644 final assembly generates … score bed"). The house route uses no paid generation: it is original deterministic NumPy synthesis, as in HOS 009 `05_Music/_build_hos009_score_v04_synth.py` and the HOS 013 J6288 score (£0, 0 credits). Use the retimed part windows and the 2–4 s crossfades at the part cards in that JSON (full runtime 0–521.38). Do **not** use `generate_music_bed.py` or `generate_sfx_from_script.py`. Both are ElevenLabs tools, and the Chief ruled out new generation.
2. **SFX:** use OWB `scripts/sfx_kit.py make --house hos` (own synthesis, ink kit), and check the level with `sfx_kit.py level`.

## Build recipe for the next run (template: HOS 013 `07_Edit-Project/_assemble_cut_v01.py` / `_assemble_cut_v02.py`, J6318)

1. Copy the 013 assembler to `J4644_assembly_v01/assemble_v01.py`. Read rows and hashes from `ASSEMBLY_INPUTS_v01.json` and assert every hash before rendering.
2. Render each row at 1920x1080 30 fps CFR from its source window, on the frame grid above. Composite the v07 external overlays and credits from the J5678 word timings, using `draw_label_at` for the six J7286 cues.
3. Build the score: 009 or 013 synth builder, 521.38 s, parts and crossfades from the J5678 music JSON. Then the SFX kit stems. Mix VO, music and SFX with the 013 two-pass −14 LUFS loudnorm, and keep separate stems.
4. Write the output on the NAS to `07_Edit-Project/J4644_assembly_v01/master/` (new folder, no overwrites). Render in tmux with a log and a `.done` marker, because a full render will not fit one 25-minute run.
5. Gates: picture_qa, polish_gate, music_gate, sfx level, the episode gate and the HOS check_all. Record the exact output. Check the title over the J7319 shot-2 crop (title ends 3.88 s) and all final combined cues and rights credits as stills.
6. Checksum-copy the master to studio-live. Queue the independent final review (non-claudecode), scores, and watch staging with the thumbnail/Shorts dependencies. Ben keeps the motion/sound watch.

Worktree: `/Volumes/MiniWork/scratch/j4644-inputs`, branch `claudecode/j4644-inputs-v01`. Rebuild with `python3 -I resolve_inputs_v01.py <07_Edit-Project> <out.json>` (needs the NAS mounted, about 80 s).
