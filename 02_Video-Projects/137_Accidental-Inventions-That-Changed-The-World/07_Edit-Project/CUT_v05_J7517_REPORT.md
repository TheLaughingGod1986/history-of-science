# HOS 137 cut_v05 (long only): J7517, Chief FIX ruling by codex on J6996, 31 Dec 2026

Maker: `claudecode` (worker). Not marked and not published by the maker. Returns to the independent Codex J6996 for the non-maker recheck and the mark/watch handoff. GBP 0, no narration, no generation, no YouTube action. Both Shorts stay held (Chief 31 Dec 04:44); they were not touched.

NAS: `studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v05/`, beside `cut_v04` (unchanged; v04 master SHA256 `d850d413...6847fc8` re-verified before the build).
Master: `hos137_cut_v05_with_music.mp4`, SHA256 `71bb4f258ccb643f83dd55bfa37489b14902df833705ea0ba86c51ba46ca5d51`, 675,111,261 bytes, 17,885 frames (= v04), 596.18 s.
Audio: stream copied from v04. Audio streamhash `8d7ba0bb...28d1d9a4` is identical to v04 (asserted in the build). Voice, SFX, captions and the accepted laid music are unchanged.
Hashes: `07_Edit-Project/CUT_v05_J7517_SHA256SUMS.txt` (= `cut_v05/SHA256SUMS.txt`, 26 files).
Archive: `mac-mini-archive/.../07_Edit-Project/cut_v05/`, `shasum -a 256 -c` gave 26/26 OK (`cut_v05_records/ARCHIVE_CHECK_v05_J7517.txt`).

## How it was built
`tools/assemble_v05_j7517.py` wraps the cut_v03 picture assembler (`assemble_v03_j7205.py`, PR #1367). It patches `render_long_overlay_png()` for `P1:OV10.*` and `P5:OV11.*` only: it renders the original card unchanged (same words, type, pulse/blink bar and 9-of-10 squares), crops it with its shadow, scales it, and pastes it at a new position. Only the two segments that carry these cards were re-rendered (`P1:04.2` 46.42-51.16 s, `P5:03c` 546.02-551.88 s). The other 127 segments come from the cut_v03 scratch (the v04 video stream equals the v03 picture). No neighbouring segment carries part of either card. Picture was concatenated and muxed with `-c copy` against the v04 audio.

## The three fixes
1. **P1:OV10 SCALE card, both states (46.90-51.15 s).** Scaled 0.78 to 476x218, top-left (40,24), so it sits in the dark shelf/lamp area at upper left. It clears the inventor's glasses, eyes, forehead and hair, both hands and the oscilloscope screen and housing through the push-in. Checked at 46.95, 48.00, 48.80 (the faulted frame), 49.10, 50.20 and 51.10 s (both the `<0.002 s pulse` and `100-400 ms blink` states, including fade-in and fade-out). The words, timing, comparison bar and legibility are unchanged. A lower-left position was rejected because it covered the scope's front knobs and valves.
2. **P5:OV11 DATA card, both states (546.44-550.94 s).** Scaled 0.85 to 518x238, top-left (300,20). It now sits over the wood wall, the painting top and the corkboard top only. Checked at 546.50, 547.60, 548.00, 548.70, 549.00 (the faulted frames), 549.80 and 550.90 s. It clears every head (the standing man at left passes below it with about 12 px to spare at 548 s), every hand and every yellow note. It does not cover any other person. "90% buyer intent" and "9 of 10 offices" keep their timing and are readable at phone size.
3. **Cut list `P1:02.1` / `P1:02.2` spoken text.** These now use the final en-GB caption coverage of their windows. No audio was changed.
   - `P1:02.1` (3.00-5.90): was "Not by blind luck. Each time an experiment went wrong," and is now "the rubbish bin and remake the modern world?"
   - `P1:02.2` (13.50-15.90): was "a prepared mind paused to ask why the mistake actually worked." and is now "saved millions, starting in Buffalo."
   (`tools/cutlist_fix_v05_j7517.py`, output `cut_v05_records/CUT_LIST_long_v05.json`.)

The three J7205 fixes are intact because none of their segments was re-rendered: P1:OV03 is still removed, the opening timing is still widened with `P1:04b.2` at 4.79 s, and the duplicate peel card is still removed.

## Gates on the final mixed v05 (raw output in `cut_v05_records/`)
```text
SFX level PASS: VO -20.2 LUFS, SFX -50.5 LUFS, 9 hits
WARN present: 9 hits in 9.9 min (fewer than 1 a minute)
music gate PASS: hos137_laid_score_bed_v04.wav, 596.2 s, about 66.7 BPM, brief Pace: 64-82 BPM
   (--video on v05; --others = the HOS files in 05_Music/COMPARISON_FILES_J6994_v02.json, not the OWB defaults)
Loudness: I -20.2 LUFS, LRA 4.6 LU, true peak -3.6 dBFS
picture QA PASS: 0 of 129 cuts fail, 7 to look at   (--reviewed-ok cut_v01/REVIEWED_OK_CUT_J6995_v01.json)
polish gate PASS: 0 of 129 rows failed, 7 to look at (same waiver file)
```
The 7 look-at rows are the same inherited low-detail house cards and shallow-DOF warnings as v03/v04.

## Evidence
- `cut_v05/card_frames_v05/` on the NAS: 13 full-resolution stills (start, middle and end of both states of both cards).
- NAS `07_Edit-Project/J7517_card_frames_v05_sheet.jpg` (outside cut_v05, so its SHA256SUMS stays valid): 48.8, 548, 549 and 51.1 s side by side.

## Not done (by design)
No mark, film score write, publish, Shorts, thumbnail/title, upload, schedule or privacy change. The second reader's 1:16-1:46 trim note is advisory and was not acted on.
