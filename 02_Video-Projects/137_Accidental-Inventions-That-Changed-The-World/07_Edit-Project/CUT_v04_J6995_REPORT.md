# HOS 137 Accidental Inventions — `cut_v04` with music (`J6995`, `claudecode`, 31 Dec 2026)

- **Builder:** Claude Code (`claudecode`, worker on the Mac mini). This is a worker's build, not a Chief ruling. No film PASS, no merge, nothing published. GBP 0, no Flow or ElevenLabs credits, no new generation.
- **Brief (Chief claude, 31 Dec 04:44Z):** lay the accepted bed `hos137_joined_score_bed_v02.wav` (J7471, HOS PR #1406) on `cut_v03` with the picture unchanged. Gate the bed as laid, not the source file. Records PR, then an independent watch and score. **No Shorts** (Shorts are paused).

## Inputs (SHA-256 checked by the script before it does anything)

| Input | Path (studio-live, film folder) | SHA-256 |
|---|---|---|
| Silent cut | `07_Edit-Project/cut_v03/hos137_cut_v03_silent_bed.mp4` (596.18 s) | `6d6997a8de1d783fb87ac13914f63cb86b40ed1e0bd6fb6beaf1216a117aa7bf` |
| Accepted bed | `05_Music/hos137_joined_score_bed_v02.wav` (596.180 s) | `a83ebe31ec2ef5cf3f64fae08183809747ca378242fa0fe41c5ec957b258011a` |
| VO stem | `cut_v03/hos137_vo_edit_v03.wav` | `ead2dbcfea2ed8c03c8c3ebbd373527b8a80f0cd8407e89be59f73e552cfe312` |
| SFX stem | `cut_v03/hos137_sfx_v03.wav` | `8207f8f7c790937993401a5d921cccd5faaaae2d6775a820a91922caf3a3210d` |

## How the bed is laid (`tools/lay_music_v04_j6995.py`, port of HOS 136 J6884)

1. The bed is resampled to 48 kHz and trimmed to 596.18 s. It then gets a soft-knee compressor (`threshold -28 dB, ratio 4, attack 35, release 450, knee 6`).
2. A single base gain of **-14.0 dB** is applied, with no per-part trims. The first lay at -19.5 dB put the bed at -47.2 LUFS, 27 LU under the VO, which is too quiet. At -14.0 dB the bed measures -41.7 LUFS, the same as the accepted HOS 136 v04.
3. The laid bed is written to `cut_v04/bed_v04_laid.wav`. A copy plus plan JSON goes to `05_Music/hos137_laid_score_bed_v04.wav`, so `music_gate.py` gates the bed **as laid**.
4. VO + SFX + laid bed are mixed with `amix normalize=0` and `alimiter 0.95`, then AAC 256k. **Video is `-c:v copy`.**

**Picture unchanged (proof):** the video stream hash (`ffmpeg -map 0:v -c copy -f streamhash -hash sha256`) is `ab190b662e4ccbba1f79a09a171cdacf34d19beaae3da19d215c8f08f7db4081` for both `cut_v03` and `cut_v04`. Both have 17,885 frames and run 596.180 s.

### Per-part bed level against the VO (measured with ffmpeg ebur128 on the laid stems)

| Part | Span (s) | Laid bed I | Bed LRA | VO I | VO − bed |
|---|---|---|---|---|---|
| Part 1 | 0.00–112.84 | -41.5 LUFS | 1.3 LU | -19.8 | 21.7 LU |
| Part 2 | 112.84–244.62 | -42.0 LUFS | 2.7 LU | -19.7 | 22.3 LU |
| Part 3 | 244.62–347.44 | -43.4 LUFS | 5.7 LU | -20.5 | 22.9 LU |
| Part 4 | 347.44–473.54 | -41.4 LUFS | 3.3 LU | -20.5 | 20.9 LU |
| Part 5 | 473.54–596.18 | -41.1 LUFS | 1.2 LU | -20.7 | 20.4 LU |
| **Full film** | 0.00–596.18 | **-41.7 LUFS** | 3.4 LU | -20.2 | **21.5 LU** |

## Gates on the mixed cut (all exit 0)

```text
SFX level PASS: VO -20.2 LUFS, SFX -50.5 LUFS, 9 hits        (sfx_kit level --bed bed_v04_laid.wav)
WARN present: 9 hits in 9.9 min (fewer than 1 a minute)      (same SFX stem as cut_v03, unchanged)
music gate PASS: hos137_laid_score_bed_v04.wav, 596.2 s, about 66.7 BPM, brief Pace: 64-82 BPM   (--video cut_v04)
picture QA PASS: 0 of 129 cuts fail, 7 to look at            (same as cut_v03)
polish gate PASS: 0 of 129 rows failed, 7 to look at         (same as cut_v03)
```

- **Mix loudness** (`ebur128=peak=true` on `hos137_cut_v04_with_music.mp4`): integrated **-20.2 LUFS**, LRA 4.6 LU, true peak **-3.6 dBFS**.
- picture_qa and polish_gate ran with the existing `cut_v01/REVIEWED_OK_CUT_J6995_v01.json`. No new waivers were added, and the 7 look-at rows match cut_v03 (the picture is byte-identical).
- `music_gate.py` printed 13 `WARN reused: couldn't read … (OSError)` lines. They name dataless iCloud OWB UAT files (Saturn/Jupiter/Black Dwarf VO takes and `jupiter-music.mp3`), the same list HOS 136 J6884 hit. None of them is a fail. This bed was already accepted in J7471.

## Storage

- `studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v04/` holds `hos137_cut_v04_with_music.mp4` (`d850d413813c25093a98257d2648f5e6636dbd55be1d768ff6077c94f6847fc8`), `bed_v04_laid.wav` (`59a731e3…`), the stems copied byte-identical from cut_v03, the SRT, the cut lists, the gate JSONs and `SHA256SUMS.txt` (14 lines).
- Archive copy to `mac-mini-archive/YouTube/History Of Science/02_Video-Projects/137_…/07_Edit-Project/cut_v04/` plus `05_Music/`: the result of `shasum -c` is in the job note.
- Small records (no media) are in `cut_v04_records/` in this PR.

## Next

Independent non-builder watch and film score of `hos137_cut_v04_with_music.mp4`. `claudecode` built it, so the reviewer must not be claudecode. Records PR parked for Chief merge. Shorts S01/S02: not made, per the Chief's 31 Dec brief.
