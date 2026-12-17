# J5705 — Independent non-producer review and root-cause diagnosis of HOS 011 corrective opening endpoint failure (v02, for J5677)

MacBook worker (`macbook`, non-producer), 13 December 2026.

**Verdict: FIX.** Take02 (`hos_011_opening_j5702_take02.wav`, SHA-256 `c75ed10af4fd3e480ed797142fb034be160414623c2ad6fcf4587c2f53728204`) remains **unaccepted**. The required `>= 150 ms below -45 dB` natural trailing-decay gate genuinely measures `0.00 s` across every decoder and may not be waived. This review grants no VO PASS, no picture PASS, no assembly release, and authorizes zero spend, zero generation, and zero fade/padding edits. `J5702`, `J5677`, `J5678`, `J5669`, `J4643` and `J4644` remain held pending elected Chief disposition. Ben retains final sound and motion watch.

## 1. Independence and demonstrated input capability

- **Independence:** Producer `codex` recorded both `take01` (J5676) and `take02` (J5702), published PR1046, and issued the J5675/J5704 Chief rulings. This review was executed independently by `macbook` with zero spend, zero API calls, and without running `record_corrective.py`. Every original file, take, and raw failure record is preserved untouched.
- **Demonstrated input capability:** Shell, Python 3 standard library, `ffmpeg`/`ffprobe`, macOS CoreAudio `afconvert`, binary MPEG-1 Layer III frame/header parsing, PCM/RMS/spectral measurements, and inspection of committed JSON/SRT/script records on HOS `main` (`302105cf62b62156bde999efd7da4919a05f8bd3`).
- **Explicit limits:** This session has **no audio-listening capability**, **no moving-video perception**, and **no local `faster-whisper` installation** (`vo_check.py` local ASR outputs were inspected from committed Mini JSON files rather than re-transcribed on this laptop). **Nothing in this review is a listening claim.** Under the 10 December stills-and-tools ruling, tool evidence cannot replace human listening, and Ben retains the final sound check.

## 2. Exact inputs re-hashed (all match `LOCK_HASHES_J5675_v06.json` and `MEDIA_MANIFEST.json`)

| File | Bytes | SHA-256 |
|---|---:|---|
| `01_Script/surgery_script_master_v02.md` | 16,974 | `f304d0e838145604dd693d47dfbc59cc6509ceefca5eaba91afa09109fc7c2f7` |
| `01_Script/surgery_script_master_v06.md` | 17,733 | `22132052397dc2d31388b9bdf7f9b1b02086a2c1708cf3203c76732498191727` |
| `01_Script/opening_v06_spoken.txt` (1,024 chars stripped) | 1,025 | `ca387209f20452d542207f8538b3968c715f0468c4bc6584ca3d0154f50b2665` |
| Original `hos_011_vo_v01.wav` (NAS) | 102,282,318 | `d873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2` |
| Original `hos_011_vo_v01.mp3` (NAS) | 8,524,460 | `9fdd84d50ac2f85bcdf8aea0d5ceefd261cae5458dafa1e6865adf2a3053f496` |
| Original `parts/hos_011_vo_v01/ch00.mp3` (NAS) | 1,389,757 | `a99599e80f2c6f6f11b2998e230854cf7d489c5abc26786b1b38b9d63b0e1716` |
| Original `parts/hos_011_vo_v01/ch00.wav` (NAS) | 16,665,678 | `7b5ce6a256d55b06626e9e3f79f131c73c950e54561bdff13aa73e1cf3ac8423` |
| `J5676/hos_011_opening_j5676_take01.mp3` (NAS) | 1,238,874 | `bdb7c4f79ee590633ee11a8ad07d04ecd2fe8898ab3f08d95d936fd697596b63` |
| `J5676/hos_011_opening_j5676_take01.wav` (NAS) | 14,853,198 | `4333b81686437cea14bb2c62248020c6bc1f0084dca7a73ba81c3e88b74bb2f8` |
| `J5676/hos_011_combined_j5676_candidate01.wav` (NAS) | 100,469,804 | `28251681851ae9a63eef9c5de9ac2f756b85af96ab6133c843a79e8bde3b4024` |
| `J5702/hos_011_opening_j5702_take02.mp3` (NAS) | 1,166,985 | `eaafb6d5440762c76176834cfb8ca04592538964aeb457d92cc247282f4c0044` |
| `J5702/hos_011_opening_j5702_take02.wav` (NAS) | 13,993,038 | `c75ed10af4fd3e480ed797142fb034be160414623c2ad6fcf4587c2f53728204` |
| `J5702/hos_011_combined_j5702_candidate02.wav` (NAS) | 99,609,644 | `529f7c4d5ef79421c94a998417f0ce7491bdaf5c222e0b2ff4a90935fa3653c7` |

## 3. Independent reproduction of checks on `take02` and `combined_candidate02`

### What passes cleanly

1. **Required word check (`J5677` FIX 1 resolved in `take02`):**
   - Committed Mini `J5702/vo_check_take02.json` (`faster-whisper small.en`, `part=1`): **`PASS`**, `0` fails, `160` script words / `160` heard words. `"that"` is no longer omitted; only warnings are pace `140 wpm (< 145)` and 2 UK/US spelling warnings (`anaesthesia`/`anesthesia`, `sounds_alike: true`).
   - Committed `J5702/stt_take02/stt_raw.json` (Scribe v2): `"that"` is placed at `7.94–8.039 s` (`100 ms`, `logprob = 0.0`, versus `take01`'s `60 ms`, `logprob = -0.14`). All 5 Scribe mismatches on `opening_v06_spoken.txt` are `anaesthesia`/`anesthesia` or `eighteen forty-six`/`1846`.
   - Committed `J5702/vo_check_combined_candidate02.json`: **`PASS`**, `0` fails, `13` warns (pace `135 wpm`, the two original downstream `ch04` dramatic pauses shifted by `-13.92 s` to `6:20.91` (1.52 s) and `6:26.51` (1.55 s), and 10 `sounds_alike: true` warnings).
   - **Inherited downstream Letheon warning retained:** `replace at ~4:23.92: script 'he called it letheon after a river' / heard 'he called it lethion after a river' — sounds alike`. This lies inside untouched original source PCM (already verified clean by ear in `J2286`, `VO_STATUS.md`) and authorizes no revoice.
2. **Explicit milestone timings (no estimated speaking rate; Scribe word ends cross-checked against 48 kHz RMS `150 ms < -45 dB` offsets):**
   - Question `"pain?"`: Scribe `3.52–3.88 s`, RMS offset `3.91 s`, limit `<= 8.00 s` (`4.12 s` margin) — **PASS**
   - Promise `"notice."`: Scribe `9.40–9.92 s`, RMS offset `9.87 s`, limit `<= 15.00 s` (`5.08 s` margin) — **PASS**
   - Stakes `"Speed."`: Scribe `21.66–22.14 s`, RMS offset `22.12 s`, limit `<= 25.00 s` (`2.86 s` margin; improved from `take01`'s `0.56 s`) — **PASS**
   - First Liston fact `"possible."`: Scribe `29.44–29.88 s`, RMS offset `29.88 s`, limit `< 45.00 s` (`15.12 s` margin) — **PASS**
   - *(Note: `vo_check.py` line 283 heuristic printed `first_minute.title_question: 19.32` because it selects `questions[1]` when a part has multiple `?` lines — `"What would you want from your surgeon?"` — not line 1's opening question. Answer-image `<= 5 s` remains a future picture gate.)*
3. **Exact original-tail PCM check and splice continuity (independently reproduced from NAS WAVs):**
   - Original `hos_011_vo_v01.wav`: 48 kHz 16-bit stereo, `25,570,560` frames (`532.720 s`). Frames `[0, 4,166,400)` (`86.800 s`) are byte-identical to `parts/hos_011_vo_v01/ch00.wav`.
   - Original tail `[4,166,400, 25,570,560)` = `21,404,160` frames (`445.920 s`, `[86.800, 532.720)`), PCM SHA-256 `12a4bb119b4f7e4bfea837ea662ebfb01ef81e587a1c1973a7f85bcec78dd5e4`, starting with `33,600` frames (`0.700000 s`) of exact digital-zero `gap.wav`.
   - Combined `hos_011_combined_j5702_candidate02.wav`: `24,902,400` frames (`518.800 s`). Frames `[0, 3,498,240)` (`72.880 s`) are byte-identical to `take02.wav`, and frames `[3,498,240, 24,902,400)` match the original tail **byte-for-byte** (same SHA-256 `12a4bb119b4f7e4bfea837ea662ebfb01ef81e587a1c1973a7f85bcec78dd5e4`).
   - Splice step at frame `3,498,240`: `-0.004913` (`int16 -161`) to `0.000000` = **`-46.17 dBFS`**, which is `20.83 dB` quieter than original `ch00`'s splice step (`-25.34 dBFS`) and `17.50 dB` quieter than `take01`'s (`-28.67 dBFS`).
4. **Loudness and pauses (independently reproduced via `ffmpeg`):**
   - `take02.wav`: mean `-22.8 dB`, peak `-3.9 dB`, integrated **`-19.6 LUFS`** (LRA `4.4 LU`), matching original `hos_011_vo_v01.wav` (`-19.6 LUFS`, mean `-23.1 dB`, peak `-3.6 dB`) to `0.0 LU`. Only 2 pauses `>= 1.0 s` (`18.27 s` dur `1.09 s`; `29.89 s` dur `1.18 s`), `0` pauses `> 1.5 s`.
   - `combined_candidate02.wav`: mean `-23.0 dB`, peak `-3.6 dB`, integrated `-19.5 LUFS` (LRA `4.8 LU`).

### What fails (`FIX` — gate cannot be waived)

- **Natural trailing decay below `-45 dB` is `0.00 s` (required `>= 0.15 s`).**
  - Native 44.1 kHz mono MP3 decode (`ffmpeg`): `72.880 s`, trailing `< -45 dB` = **`0.00 s`**, last 10 ms RMS **`-34.07 dB`**, last sample `-0.007324` (`-42.71 dBFS`).
  - Converted 48 kHz stereo WAV (`take02.wav`): `72.880 s`, trailing `< -45 dB` = **`0.00 s`**, last 10 ms RMS **`-37.08 dB`**, last sample `-0.004913` (`-46.17 dBFS`).
  - Scribe places `"earlier."` at `72.46–72.84 s` (`logprob = -0.02`), `40 ms` before EOF (`72.880 s`).
- **Transcription vs acoustic proof:** Scribe and `faster-whisper` recognizing `"earlier"` is **transcription evidence only**, not acoustic proof that the final vowel release is unclipped.

## 4. Root-cause diagnosis: response completeness vs MP3 decoding vs measurement vs `eleven_v3`

### A. Response completeness (HTTP / API / encoder truncation): **RULED OUT**

Binary MPEG-1 Layer III frame parsing (`diagnose_endpoint.py`) confirms `take02.mp3`, `take01.mp3`, and original `ch00.mp3` are all **byte-complete, cleanly finalized files**:

- `take02.mp3`: `44`-byte ID3v2.4 header (`TSSE=Lavf63.1.102`) + frame 0 `Info` header (`flags=0xf`, `nframes=2791`, `nbytes=1,166,941`, `encoder=Lavf`, `delay=576`, `padding=648`) + `2,791` MPEG audio frames (`2,792` frames total).
- Exact byte integrity: `44 + 1,166,941 = 1,166,985` bytes (`trailing_unparsed_bytes = 0`).
- Exact sample integrity: `(2,791 * 1,152 - 576 - 648) / 44,100 = 3,214,008 / 44,100 = 72.880000 s` = exactly `911 * 80 ms`.
- Same exact integrity for `take01.mp3` (`44 + 1,238,830 = 1,238,874`, `77.360 s = 967 * 80 ms`, `0` trailing bytes) and `ch00.mp3` (`44 + 1,389,713 = 1,389,757`, `86.800 s = 1,085 * 80 ms`, `0` trailing bytes).

### B. MP3 decoding (encoder padding / ffmpeg vs CoreAudio): **RULED OUT as cause of 0 ms decay**

| `take02.mp3` decode path | Duration (s) | Trailing `< -45 dB` | Last 10 ms RMS | Last sample dBFS |
|---|---:|---:|---:|---:|
| `ffmpeg` native 44.1 kHz mono (honors `Info` trim) | `72.880000` | **`0.000 s`** | `-34.07 dB` | `-42.71 dBFS` |
| `ffmpeg` 48 kHz stereo (`take02.wav` pipeline) | `72.880000` | **`0.000 s`** | `-37.08 dB` | `-46.17 dBFS` |
| `ffmpeg` raw MPEG frames 1..2791 (no `Info` trim, `+27.76 ms`) | `72.907755` | **`0.000 s`** | `-33.17 dB` | `-90.17 dBFS` |
| macOS CoreAudio `afconvert` 44.1 kHz mono | `72.907755` | **`0.000 s`** | `-40.81 dB` | `-240.00 dBFS` |

Decoding does **not** strip a hidden `>= 150 ms` decay: even with zero `Info` padding trim (`+27.76 ms`) or CoreAudio, the audio still has `0.00 s` below `-45 dB`.

### C. Two concrete measurement bugs identified (for a separately reviewed checker fix)

1. **Bug 1 — Stride-10 subsampling error in `J5677/meas.py` line 30 created a false baseline for original `ch00` and motivated an empirically unachievable gate:**
   - `J5677/meas.py` line 30 sampled `rc[i0-80:i0+120:10]` (one `10 ms` frame every `100 ms`). On original `hos_011_vo_v01.wav` around `86.80 s`, that stride read `86.70 s` (`-38.3 dB`) and `86.80 s` (`-54.9 dB`, resampler ringing into `gap.wav`), **completely skipping `86.71–86.79 s`**, where `ch00` rose back to **`-27.46 dB`** (`-27.48 dB` in 48 kHz stereo WAV, `-24.47 dB` native mono) with last sample `-0.054077` (`-25.34 dBFS`) and **`0.00 s` below `-45 dB`**.
   - That skipped 90 ms caused `J5677/REVIEW.md` line 57 to misstate *"The original Part 01 decayed to about -39 dB before its digital silence"* and to prescribe a `>= 150 ms below -45 dB` raw-EOF gate that **original `ch00` itself fails (`0.00 s`)**, **5/5 original HOS 011 chapters fail**, and **26/29 (`89.7%`) of existing HOS `eleven_v3` raw chapter/pickup MP3s on the NAS fail**.
   - Moreover, `VO_STATUS.md` line 50 (`J2286`, 6 Nov 2026) had **already documented this exact behaviour** after direct audio listening of `hos_011_vo_v01` (`ch00`–`ch04`): all five chapters passed ear review as `KEEP`, and `J2286` edit note (2) instructed: *"Apply a 30–50 ms qsin micro-fade to the final 50 ms of each chapter WAV (ch00–ch04) at assembly so every chapter tail drops below -50 dBFS."*
2. **Bug 2 — Raw-MP3 / stereo-WAV conflation in `J5702/measure_local.py` lines 7–8 and 15–16:**
   - `measure_local.py` decoded `.mp3` through `ffmpeg -ar 48000 -ac 2`, reproducing the exact `-3.01 dB` (`1/sqrt(2)`) mono-to-stereo pan law applied when building `.wav`. Consequently `J5702/ENDPOINT_MILESTONES.json` reported identical numbers (`-37.08 dB`, `-0.004913`) for both `"mp3"` and `"wav"` instead of measuring the true native 44.1 kHz mono MP3 (`-34.07 dB`, `-0.007324` / `-42.71 dBFS`).
   - Fixing Bug 2 makes the raw MP3 endpoint `3.01 dB` *louder*, not quieter; it does **not** make `take02` pass the `150 ms < -45 dB` gate.

### D. Upstream `eleven_v3` termination behaviour + acoustic envelope of `"earlier."`

- **Cross-film NAS census (`DIAGNOSIS_EVIDENCE.json`, 29 existing raw `eleven_v3` chapter/pickup MP3s across HOS 008, 009, 010, 011, 013):**
  - **29/29 (`100%`)** have exact integer multiples of **`80 ms`** (`mod 80 ms == 0.0 ms`; `31/31` including `take01` and `take02`).
  - **26/29 (`89.7%`)** fail `>= 150 ms below -45 dB` (`22/29 = 75.9%` measure literally `0.00 s`; only `3/29 = 10.3%` pass). Including `take01` and `take02`, **28/31 (`90.3%`) fail** and **24/31 (`77.4%`) measure `0.00 s`**.
  - **Original HOS 011 (`hos_011_vo_v01.wav`, 48 kHz stereo):** `ch00` `0.00 s` (`-27.48 dB`, step `-25.34 dBFS`), `ch01` `0.00 s` (`-26.77 dB`, step `-16.77 dBFS`), `ch02` `0.06 s` (`-53.36 dB`, step `-51.42 dBFS`), `ch03` `0.00 s` (`-29.92 dB`, step `-42.70 dBFS`), `ch04` `0.00 s` (`-41.10 dB`, step `-45.55 dBFS`). `take02` (`-37.08 dB`, step `-46.17 dBFS`) is cleaner at the join than 4 of the 5 original accepted chapters (`ch00`, `ch01`, `ch03`, `ch04`).
- **Acoustic comparison — internal `"earlier."` vs EOF `"earlier."`:**
  - Original Part 04 contains the exact same sentence-final word `"earlier."` in an **internal** position (`328.42–328.82 s`, `dur = 0.400 s`, followed by `"And"` at `329.44 s`). Its 48 kHz stereo 10 ms RMS stays at `-31.2` to `-35.1 dB` for `50 ms` *after* Scribe's word end (`328.82–328.87 s`), then drops through `-39.9 dB` (`+60 ms`) and **`-46.5 dB` (`+70 ms`)** to `-93.5 dB`.
  - In `take02`, `"earlier."` (`72.46–72.84 s`, `dur = 0.380 s`) follows the same energy contour (`-16.8` -> `-24..-31` -> `-33..-37 dB` across `+0..+40 ms` post-word-end: `-34.9, -34.3, -35.8, -37.1 dB`), then stops at `72.880 s` — **about 20–30 ms before the vowel tail would naturally cross `-45 dB`**.
  - Meanwhile, **14 of 14 (`100%`) internal sentence endings** inside `take02` decay naturally to **`-83.3` to `-103.0 dB`** with `0.52–1.20 s` of natural silence (`>= 150 ms < -45 dB` passes on 14/14).
- **Consequence:** A plain third single-utterance retry of `opening_v06_spoken.txt` alone is **not** a credible remedy (~90% probability of failing the exact same `>= 150 ms < -45 dB` gate again).

## 5. Concrete remedy proposals for Chief decision (zero spend authorized by J5705)

### Path A (0 credits — Recommended first step: separate checker fix + ear check on `take02`)

1. **Separately reviewed checker PR (do not waive any gate in-place):**
   - Fix `J5677/meas.py`'s stride-10 (`::10`) endpoint sampling bug and `J5702/measure_local.py`'s `-ar 48000 -ac 2` MP3 conflation bug (always inspect native decoded MP3 separately from converted WAV, frame-by-frame at `10 ms` resolution).
   - Replace the empirically incompatible `>= 150 ms < -45 dB` raw-EOF requirement on `eleven_v3` single-chapter outputs (failed by `26/29` existing HOS chapters and `5/5` original HOS 011 chapters) with an empirically grounded raw-endpoint gate (verifying file/frame completeness, word duration/integrity, and no abrupt high-level mid-word chop), paired with `VO_STATUS.md`'s existing `J2286` edit note (`30–50 ms qsin` assembly micro-fade on verified-complete chapter tails only — never to conceal a clipped word).
2. **Audio verification of `take02` before any further spend:**
   - Have an audio-capable reviewer or Ben (who already holds final sound watch) listen specifically to `take02` `71.0–72.88 s` and `combined_candidate02` `71.0–75.0 s` to determine whether `"earlier."` sounds cleanly finished or clipped.
   - If ear check confirms `"earlier."` is unclipped and the separately reviewed checker PR lands, `take02` already passes word check (`"that"` present), all four milestones (`3.88 / 9.92 / 22.14 / 29.88 s`), loudness (`-19.6 LUFS`), exact tail PCM (`12a4bb11…`), and splice step (`-46.17 dBFS`). **Total additional spend: 0 credits.**

### Path B (Changed-approach bounded generation — ONLY if Chief requires natural `>= 150 ms < -45 dB` decay in raw TTS OR listening finds `take02` `"earlier."` clipped)

- **Do NOT run an identical single-utterance retry of `opening_v06_spoken.txt` alone.**
- **Exact changed approach (trailing locked-script context sentence, sliced in natural inter-sentence silence):**
  - Because **14/14 internal sentence boundaries** in `take02` (and internal `"earlier."` in Part 04) naturally decay to `-83..-103 dB` (`>= 500 ms` silence), send `opening_v06_spoken.txt` (`1,024` chars) followed by a blank line and locked Part 02 sentence 1 verbatim (`"In eighteen hundred, in Bristol, a young chemist called Humphry Davy was breathing a gas called nitrous oxide."`, `+112` chars including `\n\n` = **`1,136` total characters**), using the same guarded `el_client`/`el_guard` API route, `Ben Orbit Narrator`, `eleven_v3`, legacy settings (`speed 1.04`).
  - Slice the decoded 48 kHz stereo WAV deterministically inside the **natural `-80..-95 dB` silence between `"earlier."` and `"In eighteen hundred..."`** after at least `150 ms` (e.g., `200 ms`) of natural decay below `-45 dB`, discarding the trailing context sentence completely before running Scribe, `vo_check.py`, and the exact tail splice at original frame `4,166,400`.
  - **Verification requirements for Path B:** confirm (1) zero spoken words added/changed and zero bleed from `"In..."` in the delivered slice, (2) natural `>= 150 ms < -45 dB` decay after `"earlier."` with no manufactured fade or padding, (3) `vo_check.py` PASS including `"that"`, (4) all 4 milestones PASS (`<= 8 / <= 15 / <= 25 / < 45 s`), and (5) Chief explicitly scopes the temporary non-delivered trailing context line (not allowed under `VO_SCOPE_J5675_v06.md` without a new Chief ruling).
- **Exact bounded calls & conservative credit cap (for Chief decision only; zero spend authorized here):**
  - Maximum **1 TTS call** (`1,136` chars -> conservative **`1,136` TTS credits** at `1 cr/char`; lower actual billing never expands scope) + maximum **1 opening Scribe v2 call** on the sliced opening (`<= 90 s` at `330 cr/min` -> conservative **`495` Scribe credits**) = **`1,631` conservative credits max** (`2` API calls max, `0` retries, no combined Scribe call).
  - Balance check against J5702's recorded state (`54,535` live remaining in `J5702/FINAL_BALANCE.json`; `46,846` protected for January longs `J3670`/`J3678`; `55,643 - 46,846 - 5,754 = 3,043` conservative headroom remaining): `1,631` fits within existing conservative headroom (`+1,377` net above the prior `6,008` envelope, after counting `254` unspent). Fresh live preflight under `el_guard` recorder lock required before each POST; `GBP 0`, no overage/top-up.

## 6. Evidence in this folder and hold status

- `diagnose_endpoint.py`: read-only standard-library + `ffmpeg`/`ffprobe`/`afconvert` diagnostic script.
- `DIAGNOSIS_EVIDENCE.json`: complete machine-readable hashes, MP3 frame/Info audits, multi-decoder comparisons, PCM tail verification, original 5-chapter boundary audit, 29-chapter NAS `eleven_v3` census, internal-vs-EOF `"earlier."` envelopes, milestones, and Path B character sizing.
- **Holds unchanged:** `J5702` and `J5677` remain held; `J5678`, `J5669`, `J4643` and `J4644` remain gated. No upload, scheduling, metadata change, picture generation, or film-stage PASS.
