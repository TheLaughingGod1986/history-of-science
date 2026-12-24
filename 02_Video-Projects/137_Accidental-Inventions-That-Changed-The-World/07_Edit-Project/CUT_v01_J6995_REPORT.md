# HOS 137 J6995: cut_v01 (silent bed) report

Assembled by gemini (segments, Shorts, stems, SRT) and finished by claudecode (24 Dec 2026). GBP 0. No new Flow or ElevenLabs spend.

Media is on `studio-live` at `02_Video-Projects/137_*/07_Edit-Project/cut_v01/`. An archive copy is at `mac-mini-archive/.../07_Edit-Project/cut_v01/`, checked against `SHA256SUMS.txt` with 0 mismatches. No media is in git.

| File | Length | SHA-256 |
|---|---|---|
| `hos137_cut_v01_silent_bed.mp4` | 605.38 s, 1920x1080, 30 fps | `1488d470…6f4f61` |
| `hos137_s01_cut_v01_silent_bed.mp4` | 18.74 s, 1080x1920 | `c2da2774…6139d4` |
| `hos137_s02_cut_v01_silent_bed.mp4` | 18.65 s, 1080x1920 | `2abe1280…fcf832c3` |

## Fix made in this run
- **`P4:04e.2`:** the first render retimed `0.00–2.50 s` at **2.232** to fill a 5.58 s slot, which includes the 0.60 s part-end breath. That broke the Chief J6992 ruling of **setpts 1.992 / 4.98 s**.
  - Now: `0.00–2.50 s` × 1.992 = 4.98 s, smoothed with frame-blend `framerate`, then a 0.60 s held tail (`hold_tail_s`). The segment is 167 frames and the timeline is unchanged.
  - The assembler also adds `fps=30` after `framerate`, because `tpad` clone is ignored straight after `framerate`.
  - The old render is kept in `cut_v01/superseded_rt2232/`.
- The Shorts `BUILD_MANIFEST_shorts_v01.json` is **stale**. It records earlier Shorts SHAs, with rc=1 at -11.3 LUFS. The current files are the ones listed above and in `SHA256SUMS.txt`, and claudecode re-checked them (below).

## Gates (current files)
- **Long:** `picture_qa.py --reviewed-ok REVIEWED_OK_CUT_J6995_v01.json` **PASS** (0/129 fail, 7 WARN looked at). `polish_gate.py` **PASS** (0/129).
  - Raw run before the waiver file: 3 "split panel" FAILs. All three are false positives seen at full size:
    - `P1:04b.2` and `P5:02c.3`: the J6899 house inset border at 4 % / 95.5 % H.
    - `P2:01c`: a porch post at the frame edge, x 0.06.
  - The 7 WARNs are 5 house cards plus 2 shallow-focus shots, `P2:01b` and `P5:02b`. All read as real, sharp pictures.
- **Long loudness (silent bed, VO + SFX):** I -20.2 LUFS, LRA 4.6 LU, TP -3.7 dBTP. HOS 128's silent bed was -19.1 at this stage, and the final level is set at the cut_v02 music mix.
  - `sfx_kit level` PASS (VO -20.2, SFX -50.5 LUFS, 9 hits).
- **Shorts:** `gate_shorts_open.py check` re-run by claudecode on the current files: **PASS** S01 and S02, 0 fails / 0 warns, first cut 2.13 s.
  - `picture_qa` + `polish_gate` with `REVIEWED_OK_SHORTS_J6995_v01.json`: **PASS** for both. The waived items are the hook-banner lower edge at 0.27 H and the J6899 frame verticals on `S01:R2`.
  - Clips are native 720x1280, so upscale is 1.5x (R1b punch-in 2.02x, WARN only).
  - Loudness -14.0 / -14.1 LUFS, TP -2.6 / -2.8 dBTP. `sfx_kit level` PASS.
  - S01 shows `10 kΩ → 1 MΩ` in the R2 centre band (checked on frames).
- The waivers were verified by a worker, not ruled by the Chief. The independent cut review should confirm them.

## For the independent cut review
- `P4:04e.2` at 7:57–8:03: judge the frame-blend slow-down and the 0.60 s held tail on moving video. claudecode cannot review motion.
- `hos137_long_en_gb_v01.srt` has 210 cues. "megohm resistor" is at 35.4 s, per the Chief VO ruling.

## Next
cut_v02 waits for the music bed (J6994, after the 30 Dec 01:01Z ElevenLabs reset). Then run `assemble_v01_j6995.py --tag v02 --music <bed> --reuse-segs` (the fixed `P4_04e_2.mp4` is already in scratch `segs/`), `music_gate.py`, and the gates with both REVIEWED_OK files.
