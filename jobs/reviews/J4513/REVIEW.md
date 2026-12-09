# J4513: HOS 013 row 49 take-3, independent 6 fps contact-sheet motion review

Reviewer: Claude Code on the Mini (`claudecode`, Opus 5.5). Not the producer: Gemini made the row 49 take-3 still (J3759) and clip (J3760). Worker review only. **This is not KEEP, not a motion PASS, and it gives no film-stage OK.** `keep` stays false until the Chief signs off.

Brief: J4508 (Codex Chief ruling, 3 Dec), using the method in the Claude Chief capability rulings of 5 Dec 09:50Z and 14:55Z: ffmpeg frames at 6 fps (every 4th frame at 24 fps), laid out as numbered contact sheets and judged frame by frame.

## Clip

- `P04_12_lyell_hooker_bundle_t3.mp4`. The raw (`part04/raw/v01_retake2/`) and archive (`archive_v01_retake2/`) copies both read SHA-256 `b0b6c361d4e93b956097e929d2f2a8111848eba00348cc60dd58b6a661cf1962`. That matches `jobs/reviews/J3760/RETAKE2_RECEIPT.json`.
- The clip is h264, 1280x720, 24 fps, 192 frames, 8.000 s.
- The used window is 0.00-5.36 s (frames 0-128). The whole 8 s clip was judged as well.

## Input and method (what this session could actually perceive)

- **Input:** still images only. This session cannot play video and does not claim to have watched continuous motion. Live motion and sound are covered by Ben's phone watch of the finished cut, as the 5 Dec 09:50Z ruling says (J4598 precedent).
- **Frames:** `ffmpeg -i clip.mp4 -vf "select=not(mod(n\,4))" -fps_mode passthrough` gave 48 frames: frames 0, 4, 8 … 188, i.e. 0.000, 0.167, 0.333 … 7.833 s.
- **Sheets:** `contact_sheet.py` (in this folder) put the frames on 6 sheets of 8 tiles each (640x360 per tile, 4x2 grid). Each tile is labelled with its sample number, source frame and timestamp. I read all 6 sheets.
- **Hard-jump check:** ffmpeg `signalstats` YDIF over all 192 consecutive frame pairs. The mean is 3.85 and the maximum is 5.36 (frame 191). The next highest are 5.09 (f188), 5.02 (f174), 5.01 (f138) and 4.97 (f108). There is no spike, so no cut or jump. This is a measurement and supports the frame read; it does not replace it.

Sheets on the NAS: `.../013_Darwin-Wallace-Evolution/04_Generated-Clips/archive_v01_retake2/sheets/J4513_6fps/`

| Sheet | Frames | Window | SHA-256 |
|---|---|---|---|
| `P04_12_lyell_hooker_bundle_t3_6fps_sheet0.png` | f0-f28 | 0.000-1.167 s | `73878619c72555eba7181da0d9fcfc864e3d37344a19559598e03b29079dd2fc` |
| `..._sheet1.png` | f32-f60 | 1.333-2.500 s | `6629cd622ec590229903b4c0a45df1d9870ae41ad68d88d42f567e049df6b1c7` |
| `..._sheet2.png` | f64-f92 | 2.667-3.833 s | `a99f9eb3d464ad6a9ace0621911517bb104f612f21c1ed9beb8bdcd9de9d9bac` |
| `..._sheet3.png` | f96-f124 | 4.000-5.167 s | `a2d92edfb01c77f6487522faa5ffcb1816d19b0debb9a1abf16ed65848670f89` |
| `..._sheet4.png` | f128-f156 | 5.333-6.500 s | `2d76c8020cd641632516f0ce63140b6e598fd71b637d245822254eb821d9b595` |
| `..._sheet5.png` | f160-f188 | 6.667-7.833 s | `96d13a2b86b15b921a77f133144a36b5f8a1da9362ddec7dfa7b680d6f6c81d9` |

## What the frames show (0.00-5.36 s, every sample from f0 to f128)

- **Shot:** a steady tracking shot. Two period gentlemen in frock coats and top hats walk side by side, left to right, along the foot of a broad stone staircase with a balustrade. The staircase slides slowly and evenly behind them, with no jump in its position from one sample to the next. The editorial deviation (walking beside the steps, not climbing them) was accepted in J4508.
- **Bundle:** there is one ribbon-tied bundle of papers, carried by the nearer man (right) against his chest. In all 33 samples in the window it keeps the same size and the same cross-tied dark ribbon with a bow at the centre. It never doubles, splits, changes shape or passes between the men.
- **Hands:** the nearer man's right hand stays under the right edge of the bundle. A cuffed hand stays under its lower-left edge, which reads as his left hand cradling it. The farther man's free arm swings naturally with his stride, and the hand stays a five-finger hand in every sample. Nothing appears or vanishes between frames, and no fingers merge into the paper.
- **Faces:** both men keep the same features throughout, with no morphing between samples. The nearer man has a long nose and sideburns and a worried, slightly open-mouthed look. The farther man has a slimmer face and sideburns and turns his head a little.
- **Walk:** the stride cycle is about 0.67 s. Legs and coat tails stay in step with it, and no leg is in an impossible position.
- **Edges:** the hat brims, the coat outlines and the balustrade stay clean, with no warping or boiling between samples.

**Faults found in 0.00-5.36 s: none.**

## Rest of the clip (5.50-7.83 s, f132-f188, outside the used window)

Same as above. From about 7.17 s (f172) a stone newel pedestal comes in at the left edge as the camera passes the end of the stairs. It is smooth and is not a defect. It is outside the window anyway. No faults.

## Notes for the Chief (observations, not rulings)

1. The nearer man looks anxious, with his mouth open and brows raised, all through the clip. That is a question of tone against the locked line, not a motion fault. Listed only so the Chief can weigh it.
2. The limit of this method: at 6 fps, three frames in every four were not looked at as pictures. The YDIF scan covers all 192 frame pairs and shows no jump, but a one-frame flicker on a small area (such as a hand) could fall below both. Ben's phone watch is the continuous-playback check.

## Recommendation (worker)

On the 6 fps contact sheets this take shows no motion fault in the used 0-5.36 s window or the full 8 s. I recommend the Chief consider row 49 take-3 for KEEP, with continuous playback left to Ben's watch of the finished cut as ruled. `keep` stays false here, and the receipt is unchanged.

No generation, no spend (£0, 0 credits). No other row was touched.
