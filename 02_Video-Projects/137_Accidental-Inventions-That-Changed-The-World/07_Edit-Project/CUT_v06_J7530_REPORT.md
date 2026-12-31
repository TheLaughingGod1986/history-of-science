# HOS 137 cut_v06 (long only): J7530, Chief FIX ruling by codex on J6996, 31 Dec 2026

Maker: `claudecode` (worker). Not marked and not published by the maker. Returns to the independent Codex J6996 for the non-maker recheck and the mark/watch handoff. GBP 0, no narration, no generation, no YouTube action. Both Shorts stay held and were not touched.

NAS: `studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v06/`, beside `cut_v05` (unchanged; v05 master SHA256 `71bb4f258ccb643f83dd55bfa37489b14902df833705ea0ba86c51ba46ca5d51` re-verified before the build).
Master: `hos137_cut_v06_with_music.mp4`, SHA256 `77fb0bd42178dd16571482c57f1f83640065f322f727f2639fdb89abd3826eb9`, 675,119,944 bytes, 17,885 frames (= v05), 596.18 s.
Audio: stream copied from v05. Audio streamhash `8d7ba0bb...28d1d9a4` is identical to v05 (asserted in the build). Voice, SFX, captions and laid music are unchanged.
Hashes: `07_Edit-Project/CUT_v06_J7530_SHA256SUMS.txt` (= `cut_v06/SHA256SUMS.txt`, 52 files).
Archive: `mac-mini-archive/.../07_Edit-Project/cut_v06/`, `shasum -a 256 -c` gave 52/52 OK (`cut_v06_records/ARCHIVE_CHECK_v06_J7530.txt`).

## The fix
The card is P1:OV09 "1.8 ms pulse" (DATA, upper right), which was on screen 43.60-46.70 s. The cut from P1:04.1 (apparatus) to P1:04.2 (inventor) falls at 46.42 s, which is encoded frame 1393, the first inventor frame.
`tools/assemble_v06_j7530.py` wraps `assemble_v05_j7517.py`, so the J7517 top-left P1:OV10 and P5:OV11 moves and all J7205 fixes are kept. It sets the OV09 film_out from 46.70 to 46.42, so the card's 0.25 s fade, and its shadow, now end at the cut. Only P1:04.1 and P1:04.2 were re-rendered. The other 127 segments come from the v05 concat list. Picture was muxed `-c copy` with the v05 audio. The card's words, number and pulse trace are unchanged, and it is fully readable on the apparatus shot from 43.60 s to about 46.17 s, then fades out on the apparatus.
PSNR against the v05 segments: in P1:04.1, frames 166-171 changed (the fade now ends at the cut) and the rest are >= 49 dB. In P1:04.2, frames 1-9 changed (card removed) and the rest are about 47 dB (re-encode only).

## Frame check (every output frame 46.20-46.90 s)
`cut_v06/frames_46.2-46.9/n01386.jpg` .. `n01407.jpg` (22 frames, viewed one by one):
- 1386-1392 (46.20-46.40): apparatus shot. The pulse card fades out over the upper right. It never covers a person.
- 1393 (46.43): first inventor frame. No card, fade or shadow.
- 1393-1407: no card on any frame. The face, glasses, forehead, hands and scope are clear.

## Card states (`cut_v06/card_frames_v06/`)
- Pulse card: 43.70 (fade-in), 45.00 (full), 46.30 / 46.40 (fading, apparatus only).
- SCALE card P1:OV10, top-left per J7517: 46.95, 48.00, 48.80, 49.10, 50.20, 51.10. Both states, clear of head, hands and scope. It does not start until after the pulse card has gone, so the two cards are never on screen together.
- Office card P5:OV11, top-left per J7517: 546.50, 547.60, 548.00, 548.70, 549.00, 549.80, 550.90. Clear of every head, hand and yellow note.

## Gates on the final mixed v06 (raw output in `cut_v06_records/`)
```text
SFX level PASS: VO -20.2 LUFS, SFX -50.5 LUFS, 9 hits
music gate PASS: hos137_laid_score_bed_v04.wav, 596.2 s, about 66.7 BPM (--video v06, --others COMPARISON_FILES_J6994_v02)
Loudness: I -20.2 LUFS, LRA 4.6 LU, true peak -3.6 dBFS
picture QA PASS: 0 of 129 cuts fail, 7 to look at (same low-detail card WARNs as v05)
polish gate PASS: 0 of 129 rows failed, 7 to look at
```
The cut list, SRT, cuts and pool are copied unchanged from v05: the voice and cut timing did not change.

## Next
Independent Codex J6996 re-marks v06. The maker does not mark its own cut.
