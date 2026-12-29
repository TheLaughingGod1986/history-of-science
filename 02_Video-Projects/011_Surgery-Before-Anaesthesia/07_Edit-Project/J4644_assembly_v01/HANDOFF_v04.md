# J4644 v05 picture fixes: 29 December 2026

Claude Code (claudecode) covering, after the J7334 Chief ruling (orbit-with-ben `jobs/reviews/J7334/CHIEF_RULING.md`).
The v01 candidate and the v03 sound folder are kept unchanged. v05 is a new version beside them.

## What v05 changes (build_v05.py)

1. **Row 48 P4:03a (patent pages): hard cut.** The source is two still pages with a dissolve over frames 61–84. v05 drops the dissolve: page 1 runs to frame 72 and page 2 starts at frame 73. Each side uses that page's own clean frames (page 1: 0–60, then 49–60 again; page 2: 86–98, then 86–141), so no frame is blended and the row stays 142 frames. Page 2 frames from 86 onwards line up exactly with the source, so the "PATENT" label keeps its time. The credit stays on page 1 up to the cut. Page 2 carries the same credit until its label.
2. **Row 59 P4:08b (Ether Monument): reframed.** Same CC0 source DSC04197 (hash asserted), mat, credit, MONUMENT label and window. The crop now drifts down 0 to 180 source px with sub-pixel steps. Before, it drifted 0 to 1479 px and left the figure's head out of frame. I looked at frames 0, 79 and 158: the turban and face are in frame in all three.
3. **Row 77 P5:09b (stadium) and row 87 P5:16a (gas/bag/globe):** these use codex's J4644-graphics-v04 renders (receipts in `/Volumes/MiniWork/scratch/J4644-graphics-v04/REPAIRS.json`, hashes checked at build). In row 77, "1 in 100,000" is on from frame 0 and stays until the rings come in with "90,000 people". In row 87, "A gas" is drawn on frame 0. I looked at frames 0, the middle frame and 6.5 s.
4. **Card grain.** A full-size frame of the brown cards (drawn before encode) shows smooth horizontal stripes about every 360 px, not paper. v05 adds light temporal luma grain (`noise=c0s=4:c0f=t+u`) to the five graphic cards only: rows 52, 77, 81, 87 and 89. Archive pages on brown mats are left alone, so their accepted pictures do not change. Rows 52, 81 and 89 get grain only. Their reviewed_ok rulings were given for the pictures before grain, so the Chief should confirm they still apply.
5. **Changed rows are re-rendered** with the v02 renderer's own `render_row`, so overlays, encode and the frame grid are the same. The other rows reuse the v02 row files. The new silent picture is muxed with the unchanged v03 mix (`J4644-sound-v03/hos011_mix_v01.wav`).

Narration, the 89 rows and their times are unchanged. Nothing new was generated and nothing was spent, uploaded or scheduled.

## Music tempo (ruling item 6): a counting error, so the score is not slowed

build_sound_v01.py sets 58/72/62/60/76 BPM. music_gate's `tempo()` takes the autocorrelation of the onset strength over the first 120 s. I re-synthesised the score's own voices with its own `add()` (probe `tempo_test.py`, kept under `/Volumes/MiniWork/scratch/J4644cc-v05/probe`). The plucks, which are the actual pulse, read **no beat** (None). Sustained chords on their own read 41.4, 200, 109.1, 133.3 and 200 BPM when written at 40, 58, 72, 50 and 90 BPM. Those readings do not follow the written tempo. The 109 comes from slow amplitude ripple in the sustained sine chords, not from a pulse. Because it is a counting error, the score is not slowed. The independent listener (J7334) still decides on pace by ear.

## The nine accepted flags (ruling item 7)

`REVIEWED_OK_v05.json` gives these to picture_qa and polish_gate. Each row is listed on its own, with the J7334 ruling as the reason:
13 P1:12; 28 P2:09b_arch_long_1849; 37 P3:05b; 52 P4:04c_cg_anesthesia_etymology; 58 P4:08a; 67 P5:04a; 71 P5:06a_arch_simpson_1847; 81 P5:12a_cg_anesthetist_monitor; 89 P5:17_cream_end_card.
Only the flag kinds named in the review are covered (split panel, or low detail/near-black). Rows 48, 59, 77 and 87 have no waiver. If the gates still flag them, the Chief has to look again.

## Run

- Detached with nohup. Log: `<HOME>/_desk/logs/J4644-v05.log`. Marker: `<HOME>/_desk/logs/J4644-v05.done`. A missing marker means it is still running: do not start a second copy.
- Outputs go to `/Volumes/MiniWork/scratch/J4644-v05`: `hos011_master_v05_CANDIDATE.mp4`, `BUILD_v05.json`, `GATE_EXITS_v05.json`, and the gate logs and JSON.
- NAS safety copy: `studio-live …/07_Edit-Project/J4644_assembly_v01/master_v05/` plus `SAFETY_COPY_v05.json`. It refuses to overwrite and checks SHA-256.
- Marker 0 means every gate passed and the copy is verified. Marker 2 means the copy was made but a gate failed: read each log. Any other value: read the traceback.

The candidate is not approved. Next comes the independent watch and listen with both scores (J7334, not the builder), then Ben's watch.

## Result (run ended 2 = copy made, two gates fail)

GATE_EXITS_v05: sfx_level 0, picture_qa 1, polish_gate 1, music_gate 0, check_all 0 ("ALL CHECKS PASS"). The nine reviewed_ok rows passed on the ruling. Evidence is in `v05_checks/`.
Candidate SHA-256 cb0543d998bd… (full hash in v05_checks/SAFETY_COPY_v05.json). The copy to studio-live master_v05 is verified.
The only failures are the four repaired rows, and each trips the same detector kind that the review already called a false positive on other rows:
- 48 P4:03a: "split panel: horizontal gutter 0.85". This is the credit band under a framed page; the dissolve is gone.
- 59 P4:08b: seams 0.043/0.876/0.889 and gutter 0.898. These are the mat top edge and the credit band; the head is now in frame.
- 77 P5:09b and 87 P5:16a: "low detail" and "near-black". This is the house card brown with sparse gold/cream drawing. Content is on screen from frame 0.
A worker cannot rule these as accepted. They are parked for the Chief to give a reviewed_ok ruling, or to ask for a different fix.
