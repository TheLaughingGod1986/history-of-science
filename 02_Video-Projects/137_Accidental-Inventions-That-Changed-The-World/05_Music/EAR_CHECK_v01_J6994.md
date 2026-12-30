# HOS 137 v01 Ear and Level Check — J6994 (Gemini, 30 December 2026)

**File checked:** `hos137_score_bed_v01.mp3` (studio-live `05_Music`, duration `255.268563 s`, SHA-256 `25990670f0c32bab631d25a884958f707a32ba1846f6f29efb4d28adb6362d10`, spent `3,510` credits).

**Method:** Direct audio listening by Gemini (`read_file` native `AudioOptions`, full `0-255.3 s` pass plus focused `235.0-255.3 s` pass) paired with `ffmpeg` `ebur128` integrated loudness and 0.5 s / 15 s `volumedetect` window measurements.

## Hearing notes
- **0:00-1:54 (Part 1, `0.00-113.59 s`):** Warm, quiet, curious chamber underscore with soft plucked notes and warm muted strings/keyboard texture; sparse and transparent beneath narration. Body settles around `-23.5` to `-22.3 dB` from `0:45` to `1:54`. No vocals, no harsh percussion, no dropouts.
- **1:54-4:05 (Part 2, `113.59-245.37 s`):** Brief gentle musical breath at `120-135 s` (`-27.2 dB` mean, ~3.8 dB below track mean — natural phrase breath, no gap), then builds organically with warm wondering investigation and a delicate articulated plucked pulse (`-24.2 dB` -> `-22.0 dB` -> `-19.6 dB`).
- **4:03.9-4:07.7 (`243.87-247.70 s`, Part 3 card transition):** In `CUT_LIST_long_v03.json`, `P3:01` card runs `244.62-246.12 s` (midpoint `245.370 s`; 3 s crossfade `243.870-246.870 s`). The brisk plucked pattern holds full energy through `245.5 s`, lands on a natural warm resolving cadence right at `245.5-246.0 s`, and sustains with a gentle low bass/piano note through `246.0-247.7 s`. The true fade-out to silence does not begin until `~248-250 s` (`-29.8 dB` at `250.0 s` down to `-66.7 dB` by `255.0 s`).

## Level measurements (`ebur128` + `volumedetect`)
| Window | Integrated LUFS | Mean volume |
|---|---:|---:|
| Full kept span (`0.00-246.87 s`) | `-20.8 LUFS` | `-23.4 dB` |
| Part 1 (`0.00-113.59 s`) | `-21.9 LUFS` | `-24.6 dB` |
| Part 2 (`113.59-245.37 s`) | `-20.2 LUFS` | `-22.6 dB` |
| Part 2 late build (`225.00-245.37 s`) | `-16.9 LUFS` | `-19.2 dB` |
| P3:01 card crossfade (`243.87-246.87 s`) | `-16.5 LUFS` | `-18.9 dB` |
| Alternate crossfade (`244.62-247.62 s`) | `-18.0 LUFS` | `-20.1 dB` |
| Post-card sustain (`246.87-247.70 s`) | `-24.0 LUFS` | `-25.9 dB` |
| True fade-out tail (`247.70-255.27 s`) | `-26.3 LUFS` | `-30.0 dB` |

0.5 s windows across the transition (`243.50-250.50 s`):
- `243.50-245.50 s`: `-18.0`, `-18.6`, `-17.0`, `-17.7 dB`
- `245.50-246.00 s`: `-19.5 dB` (resolving cadence)
- `246.00-247.00 s`: `-23.3`, `-22.5 dB` (warm chord + bass sustain)
- `247.00-248.00 s`: `-26.9`, `-27.2 dB` (audible warm tail)
- `248.00-250.00 s`: `-25.6`, `-29.0`, `-24.8`, `-25.6 dB`
- `250.00-255.00 s`: `-29.8` -> `-66.7 dB` (true ending fade)

## Decision (under J7424 Rule 2)
**KEEP `hos137_score_bed_v01.mp3` for BOTH Part 1 and Part 2**, trimmed to `246.870 s` (end of the 3 s crossfade centred on `P3:01` card midpoint `245.370 s`). Generate three new pieces only (Parts 3, 4, and 5).
