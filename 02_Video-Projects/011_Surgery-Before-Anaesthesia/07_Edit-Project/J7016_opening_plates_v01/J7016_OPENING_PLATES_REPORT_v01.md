# HOS 011: J7016 / J5678 Route B, 7 Part 01 opening plates (kept-still 2-cut slow pushes)

- **Job:** `J7016` (parent `J5678`). Chief ruling `orbit-with-ben:jobs/reviews/J5678/CHIEF_RULING.md` (`a1989b69dd`), Route B only.
- **Maker:** `claudecode`, 24 Dec 2026, about 22:17 to 22:25Z.
- **Stills used (all 7 have a non-maker KEEP):** 5 t1 stills KEEP by `J7017` (HOS PR #1340). `P1:09` and `P1:11` t2 stills KEEP by `J7020` (Gemini, HOS PR #1342, Chief ruling `2ca58347d3`). The builder checks each still's SHA-256 against these records before it renders anything.
- **Method:** the same as the accepted J5668 Step-3 still pushes (`J5668_clips_v01/build_step3_still_pushes.py`). Builder: `build_j7016_opening_plates.py` in this folder. It does subpixel floating-point PIL LANCZOS box crops and pipes them to ffmpeg: libx264 CRF 16, yuv420p, bt709, `1920x1080`, `30/1` fps, no audio stream. The camera is locked off with a slow push and no pan. Every row is longer than 4 s, so each plate is 2 cuts: a wide push, then a hard cut to a closer push on the same still. Each cut is 4.00 s or less, so each still appears twice. Max upscale is 1.75x, under the 2.35x cap.
- **Spend:** 0 Flow credits, GBP 0. Nothing was generated, uploaded or scheduled. No freeze, stretch or pad. All originals are kept.
- **NAS:** `NAS:studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J7016_opening_plates_v01/`
  - `SHA256SUMS.txt` covers the 7 plates and the superseded P1:10 v01. `shasum -a 256 -c` gives 8/8 OK.
  - `SHA256SUMS_RECORDS.txt` covers the framing sheets, the polish-gate JSON and the manifest. It gives 25/25 OK, so 33/33 OK across both files.
  - `framing_checks/` holds the per-row 2x2 sheets (cut 1 start/end, cut 2 start/end). `polish_gate/` holds the per-row cuts and results.

| Row | Timeline window | Plate file | Cuts (frames @ 30 fps) | Total | Max upscale | Still (SHA-256 prefix) | Plate SHA-256 |
|---|---|---|---|---|---:|---|---|
| `P1:07a` | 30.28–34.30 (4.02 s) | `P1_07a_stillpush_2cut_v01_silent.mp4` | 61 + 60 (2.03 + 2.00 s) | 4.033 s | 1.69x | `P1_07a_start_t1.png` (`198c133ad433`) | `a95077aae2b8b85bdb7c18dc5152737ec43baaf1d9078fb45f39bc3740c080c3` |
| `P1:07b` | 34.30–38.67 (4.37 s) | `P1_07b_stillpush_2cut_v01_silent.mp4` | 66 + 66 (2.20 + 2.20 s) | 4.400 s | 1.69x | `P1_07b_start_t1.png` (`b2a544860520`) | `93aeae23f2a28f2c35b94b20e9bb1c5864e843f6a85cb0bb83ec9a38e481927e` |
| `P1:08` | 38.67–43.68 (5.01 s) | `P1_08_stillpush_2cut_v01_silent.mp4` | 76 + 75 (2.53 + 2.50 s) | 5.033 s | 1.69x | `P1_08_start_t1.png` (`0859504e93f3`) | `f900a68f288c518feebd8c58636ec8e4cea2931fb8060bd6b9837397bb0fa786` |
| `P1:09` | 43.68–50.36 (6.68 s) | `P1_09_stillpush_2cut_v01_silent.mp4` | 101 + 100 (3.37 + 3.33 s) | 6.700 s | 1.70x | `P1_09_start_t2.png` (`e16b9166bdda`) | `41125c638af4e48f02a7a16460ebd0c48922fd13e942ae5c372472b6174aac00` |
| `P1:10` | 50.36–56.81 (6.45 s) | `P1_10_stillpush_2cut_v02_silent.mp4` | 97 + 97 (3.23 + 3.23 s) | 6.467 s | 1.75x | `P1_10_start_t1.png` (`1f9accc027f3`) | `928e15ed4955aede032afea556e121aa5e3884a8fb936860f277884aaaeb5f31` |
| `P1:11` | 56.81–63.32 (6.51 s) | `P1_11_stillpush_2cut_v01_silent.mp4` | 98 + 98 (3.27 + 3.27 s) | 6.533 s | 1.69x | `P1_11_start_t2.png` (`182a1d31be8d`) | `510e16229e895bc01f002f735f12deb3862b984e2082b66592dee8dd5239ee79` |
| `P1:13` | 66.80–72.88 (6.08 s) | `P1_13_stillpush_2cut_v01_silent.mp4` | 92 + 91 (3.07 + 3.03 s) | 6.100 s | 1.69x | `P1_13_start_t1.png` (`037b7d0ef0f9`) | `c7f30a3b340266d49d24933d15ae8382818fc7f74996324f7b31cae5989893a8` |

Each plate covers its row's full window plus less than one frame (≤ 0.033 s) of tail, for the binder to trim.

## Checks

- **Technical (in the builder):** full `ffmpeg -xerror` decode passes. `ffprobe -count_frames` shows exactly the planned frame count, 1 video stream, 0 audio streams, `1920x1080`, `30/1`, h264 yuv420p.
- **`scripts/polish_gate.py`:** 14 cuts, 1 per cut-row entry, run with `run_j7016_polish_gate.py`. Result: 7/7 plates PASS, 0 of 14 cuts failed. Push jitter shows 0 reversals, and the worst off-trend is 0.128 px (P1:08 cut 2) against the 0.35 px limit. There are no near-black, split-panel or noise fails. Six cuts show only the relative WARN `edge density < film p5`, which compares a cut against the other cuts in its own 2-cut file. That is not a floor fail.
- **P1:10 v01 → v02:** in v01, cut 1 (full-frame wide, zoom 1.00–1.035) failed polish_gate near-black: mean 26.59 against the 28.0 floor. The still is a candlelit dark-panel wall and has a non-maker KEEP. So I changed only the framing, not the pixels. v02 cut 1 is zoom 1.08–1.115 at centre (0.50, 0.48), and cut 2 is zoom 1.20–1.245 at (0.50, 0.52). It still shows all three portraits and the candle below them, and both cuts pass. v01 is kept on the NAS (`P1_10_stillpush_2cut_v01_silent.mp4`, `14fde8da…`), and its failed gate result is kept as `polish_gate/P1_10_v01_polish_gate_FAIL.json`. Its framing sheet `P1_10_stillpush_framing.jpg` is the v01 sheet. v02's is `P1_10_stillpush_framing_v02.jpg`.
- **Framing:** I inspected the framing sheets and extracted frames (P1:08 frames 0 and 150) as stills. The closer cut 2 stays on each row's subject: theatre and chair (07a), globe at the mouth (07b), surgeon's hands at the neck (08), observer tiers (09), centre portrait and candle with the side portraits (10), bag, mouthpiece and flask (11), quill on the closed notebook beside the candlestick (13). A crop cannot add pixels the still does not have, so the still-level KEEP findings carry over (no text, vapour, third neck, gore or Explorer).
- **Perception honesty:** these plates are silent pushes on still images. My checks are image inspection of sample frames, ffprobe, the full decode, polish_gate measurements and SHA-256. I make no claim to have watched motion playback.

## Handoff

- Parked for Chief. J5678 binds these 7 plates into PICTURE_PLAN v06b and hands off to J5669.
- `P1:01` and `P1:06` stay bound. `J5669`, `J4643` and `J4644` stay held.
- This is not picture PASS or assembly release. Ben's final watch stands.
