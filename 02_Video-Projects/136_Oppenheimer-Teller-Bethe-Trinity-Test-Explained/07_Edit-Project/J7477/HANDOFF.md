# J7477 — HOS 136 Trinity cut_v05 (builder: claudecode, 30 Dec 2026)

Cut: studio-live `07_Edit-Project/cut_v05/hos136_cut_v05_with_music.mp4`, sha256 `21ea82e5…6ce5`, 558.755 s.
Made from cut_v04 (sha `05065e66`, untouched: it is the spare in the old order). No new narration, GBP 0.

## What changed (J6885 film-score fixes)
1. Opening label on P1:01a is now TRINITY TEST, 16 JULY 1945; COULD IT IGNITE? moved to P1:01a2. One label at a time.
2. Cut "Why did the equations rule out an ignited sky?" (row P1:14a, v04 79.81-83.59 s).
   Moved "Here was the paradox at the heart of the physics." .. "Case closed? Not yet." (rows P2:23a-P2:33a, v04 140.04-216.73 s)
   into Part 5, after "Overhead, the sky remained clear blue." and before "The equations of Bethe, Konopinski, and Teller had held."
   Cut "Bainbridge was furious ... spooking the guards." (rows P4:55a-P4:55b, v04 404.55-413.03 s).
3. Description: added the Trinitite/Scherff credit line and re-timed its chapters. On-screen Scherff credit is now 2.0 s solo
   (the P5:67b | P5:67b2 picture cut moved 1.2 s later; the VO did not move).
4. "measured with torn paper" kept: the VO has no silence of even 0.1 s between "redesign" and "measured", so there is no clean edit point.

## Join proof (no listening claimed: the listening is J6885's re-mark, by someone other than this builder)
Every join is a picture-row boundary inside a VO silence below -45 dBFS, at least 0.25 s in total, breaths kept.
VO stem levels at each join are in `EDL_v05_J7477.json` (vo_joins); a fresh faster-whisper (small.en) transcript
of the final mix +/-4 s round each join, with mix levels either side, is in `JOIN_CHECK_v05.json`:
- 1:19.81  "... handed the mystery to his sharpest theorists." | Part 2 card | "Hans Bethe and Emil Konopinski attacked ..."
- 2:16.26  "... into the cold sky around it." | "Because in April 1944, an unexpected ..."
- 5:24.08  "... ignite New Mexico or the entire planet." | "Then, at 5:29 in the morning, ..."
- 7:18.84  "Overhead, the sky remained clear blue." | "Here was the paradox at the heart of the physics."
- 8:35.53  "... Case closed? Not yet." | "The equations of Bethe, Konopinski and Teller had held."
Music bed: the v04 laid bed cut at the same points with 1 s equal-power crossfades.

## Gates (GATES_v05.json)
picture_qa 0 and polish_gate 0 (with REVIEWED_OK_CUT_J6884_v01.json; raw runs exit 1 on the same reviewed hits as v04),
music gate PASS, SFX level PASS, loudness -19.3 LUFS integrated, -2.9 dBFS peak. Render warnings: none.
Chapters: 0:00 / 1:19 / 2:26 / 4:45 / 7:04. Captions: `cut_v05/hos136_cut_v05.en.srt` (231 cues, mapped from v04).

## Tools
`tools/build_v05_j7477.py` (edit inputs) and `tools/assemble_v05_j7477.py` (v03c assembler + prebuilt VO, 5-word label, credit minimum).
Next: J6885 re-marks cut_v05. Not approved by this job.
