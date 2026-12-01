# J4258 — HOS 008 Short s05 *What Were Franklin's Bells?* v02 (DRAFT, NOT PASSED)

Producer of v02: `claudecode` (SFX-only remix). Not heard by the producer; not self-approved.

## Why v02
Gemini fresh-session listen on v01 (`541fb994…`) = RETAKE: words verbatim, loop seam clean, but a loud sharp click at 2.45-2.47 s. Stems show it was the single WHEN-card ink tick at 0 dB. Chief ruling (Gemini, acting Chief, 10:48Z, HOS desk #7308757900): RETAKE, SFX-only v02, everything else unchanged.

## What changed
- Only `sfx_db`: 0.0 → **-14.0 dB** (`_build_short_s05_franklins_bells_v02.py`, otherwise byte-for-byte the v01 script with `VER = "v02"`).
- **Departure from the ruling's -16 dB, flagged for the Chief:** at -16 dB the tick's momentary loudness is -50.9 LUFS, under `scripts/sfx_kit.py` `HIT_FLOOR = -50`, so the unmodified sfx gate FAILs ("no SFX hit anywhere in the stem"; first build attempt, log kept). -14 dB is the quietest whole-dB level the unmodified gate accepts (momentary -48.9 LUFS) and still meets the ruling's peak limits:

| Measure | Limit (ruling) | v01 | v02 |
|---|---|---|---|
| `stems/sfx.wav` sample peak | ≤ -22 dBFS | -12.0 | **-26.0** |
| master 2.40-2.52 s peak | ≤ -18 dBFS | -5.2 | **-19.1** |
| SFX integrated (sfx gate) | — | -34.9 LUFS | -48.9 LUFS |

VO, picture, overlays, captions, bed (-21 dB) and terminal loop come from the same sources and settings as v01.

## Master
- NAS: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4258/v02/hos_008_s05_franklins_bells_v02.mp4`
- SHA-256 `99f840df76606a06ab27f20602d4696b1d82c1360502b4428a79d436584d6357`, 16.40 s, 952×1692, 30 fps
- NAS parity 27/27 (`NAS_PARITY.json`)

## Gates (all unmodified, all exit 0; `GATES.json`)
sfx PASS (VO -19.4 / SFX -48.9 LUFS, 1 hit) · open PASS · picture PASS (0/6 fail) · polish PASS (0/6 fail, 1 to look at) · music PASS (66.7 BPM) · vo_check PASS (165 wpm)

## Next
Fresh-session blind Gemini audio check (master + WAV + spoken.txt only), then parked for Chief: Short PASS. Spend £0. Never uploaded.
