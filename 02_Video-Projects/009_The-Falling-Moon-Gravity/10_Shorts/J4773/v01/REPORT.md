# HOS 009 Short s06 v01: What Is Newton's Law of Universal Gravitation? (J4773, DRAFT, NOT PASSED)

Producer: `gemini` (specialist worker). Test B search-titled Short (HOS PR #261) cut from locked HOS 009 long (*How Isaac Newton Proved Gravity Using the Moon*, `wiyfRnsTfTY`). Not passed, not self-approved, never uploaded.

## 1. Film Selection
- Audited all edit-locked HOS longs (`004`–`009`; `010`, `011`, `013` are not edit-locked):
  - `004`: 8 built Shorts
  - `005`: 8 built Shorts
  - `006`: 5 built Shorts (`s04`–`s08`, 2 live via J2169); raw long plates absent from NAS `04_Generated-Clips`
  - `007`: 4 built Shorts (`s04`, `s05`, `variolation`, `eradication`) + `s06` James Phipps shelved under Chief ruling `#7342931516` (2 Dec 2026); raw long plates for parts 2–5 absent from NAS
  - `008`: 6 built/scheduled Shorts (`A`, `C`, `s04`–`s07`)
  - **`009`: 5 built/scheduled Shorts** (`A`, `B`, `s03` Apple, `s04` Halley's Comet, `s05` Astronauts Float) — fewest among eligible locked longs with full raw 3D cartoon plates and locked VO intact on NAS.

## 2. Title Draft & Public Search Evidence
- **Primary draft:** `What Is Newton's Law of Universal Gravitation?`
  - Signed-out YouTube autocomplete (GB, `public_search_2026-12-04.json`): **YES** (`what is newton's law of universal gravitation`).
  - Education neighbours: Sabins 1.82M · CrashCourse 1.41M · Professor Dave Explains 566k · Khan Academy 123k.
- **Alternative draft:** `How Does Gravity Keep Planets in Orbit?` (autocomplete: **YES**, `how does gravity keep planets in orbit`).

## 3. Spoken VO & Loop
- **Source:** locked `02_Voiceover/hos_009_part05_falling_around_the_world_v01.mp3` (SHA-256 `10ebaf45388d4041090efe29c678f5689d061b42d1ab88ace84ef9fcf0035171`), `atempo 1.00`, zero words cut or altered.
- **Exact intervals:** `82.700–87.920 s` (5.220 s), then `0.060–8.350 s` (8.290 s), then `8.910–13.700 s` (4.790 s). One inter-sentence pause between `"Jupiter."` and `"The"` tightened from `0.78 s` to `0.22 s`.
- **Spoken (47 words):**
  *"The force that drops a cup off your table is the same force that steers the planets. Newton's law didn't stop at the Moon. The same pull keeps the Earth falling around the Sun, and the planets, and the moons of Jupiter. The Moon even pulls back on the Earth and lifts the oceans into tides."*
- **Spoken loop:** `"...lifts the oceans into tides."` → `"The force that drops a cup off your table is the same force that steers the planets."`
- **Format:** `18.90 s`, `952×1692` (full-bleed 9:16), `30 fps`, integrated loudness `-14.40 LUFS`, true peak `-2.74 dBTP`.

## 4. Picture Plan (5 Approved 009 KEEP Plates + Prescribed Terminal Loop v3)
Every beat aligns on an exact 30 fps frame boundary; holds `2.40–4.90 s` (all `≤ 6.0 s`); zero Explorer; zero plate reuse outside the prescribed terminal loop.

| Beat | Timeline | Plate | Src In | Crop X | Purpose |
|---|---|---|---|---|---|
| 1 | `0.00–2.40 s` | `part05/raw/v01/08_cup_and_planets_t1.mp4` | `0.60 s` | `480` | Frame 0 + hook `"One force drops a **cup** / and steers the **planets**"` (`0.00–2.25 s`, `y 236–468`) |
| 2 | `2.40–5.30 s` | `part05/raw/v01/01_one_law_t1.mp4` | `3.80 s` | `1000` | Glowing 3D Sun & orbiting planets (`"...is the same force that steers the planets."`) |
| 3 | `5.30–8.60 s` | `v05_tranche2_archive/05_working_alone_c1_t1.mp4` | `0.40 s` | `1360` | Young Isaac Newton at desk (J2582 KEEP `0.00–5.16 s`) + **WHO card** `Isaac Newton / 1642 to 1727` (`5.35–8.50 s`, right-aligned over dark coat, clear of face) |
| 4 | `8.60–13.50 s` | `part05/raw/v01/01_one_law_c1_t1.mp4` | `2.60 s` | `1580` | Inked solar system map gliding to Jupiter & its moons + **exact live long title** (`9.10–13.30 s`, `y 104–291`) |
| 5 | `13.50–18.30 s` | `part05/raw/v01/02_tides_harbour_t1.mp4` | `1.50 s` | `920` | Full Moon over rising harbour tide (`"...lifts the oceans into tides."`) |
| 6 | `18.30–18.90 s` | `part05/raw/v01/08_cup_and_planets_t1.mp4` | `0.00 s` | `480` | Prescribed terminal loop v3 native preroll (`[0.00, 0.60)`) into frame 0 |

- **Music:** own `05_Music/hos_009_score_v04_synth.wav` at offset `340.0 s` (`-21.0 dB`, `1.50 s` `qsin` loop crossfade).
- **SFX:** one house `kit_v01/sfx_hos_tick_ink_v01.wav` at `5.35 s` (`-14.0 dB`, matching Chief-ruled level on 008 s05 v02 & 009 s05 v02).

## 5. Automated Gates (All 6 Unmodified, All Exit 0)
```text
SFX:     SFX level PASS: VO -20.8 LUFS, SFX -49.1 LUFS, 1 hits
OPEN:    PASS  hos_009_s06_universal_gravity_v01.mp4  dur=18.9s  audio=-16.9dB  motion=12.84  f0diff=4.31  cut1=2.4s  vo_onset=0.05s  tail_gap=0.64s  dhash=2115611121882000 (0 warnings)
PICTURE: picture QA PASS: 0 of 6 cuts fail, 6 to look at (terminal loop v3 PASS)
POLISH:  polish gate PASS: 0 of 6 rows failed, 1 to look at (grav_3 low-detail wall warning 0.0307 < 0.0348)
MUSIC:   music gate PASS: hos_009_score_v04_synth.wav, 535.3 s, about 52.2 BPM, brief Pace: 60-68 BPM (warn: 2 unavailable zoo_of_stuff beds not compared)
VO:      PASS  vo.wav  0:18.90  mean -23.8 dB  peak -5.1 dB  178 wpm
```

## 6. Master & NAS Parity
- **NAS master:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J4773/v01/hos_009_s06_universal_gravity_v01.mp4`
- **SHA-256:** `9af646dd403a6c81688acbc6bb8091ff041012499df88bafd1c7e90c37ba262a`
- Master, 3 WAV stems (`stems/vo.wav`, `stems/bed.wav`, `stems/sfx.wav`), metadata, sheets, and QA artifacts match local SHA-256 hashes (see `NAS_PARITY.json`).

## 7. Points for Chief & Independent Reviewer
1. **WHO card vertical band:** `Isaac Newton / 1642 to 1727` (`5.35–8.50 s`) sits at `y = 1000–1132` over Newton's dark coat (19 px past the nominal 16:9 centre-band bottom `1113`, clear of his face, collar, and bottom captions at `y ~ 1280`). Flagged for Chief ruling.
2. **VO joins:** Two splice points (`5.22 s` between `"planets."` and `"Newton's"`, and `13.51 s` between `"Jupiter."` and `"The"`). Needs real independent listening to verify natural cadence and zero click/artifact.
3. **Standard warnings:** `2.35×` upscale across all 6 rows; `grav_3` (`newton_c1`) edge-density warning (`0.0307 < 0.0348`); `music_gate` could not compare two unavailable `zoo_of_stuff` beds.
4. **Not done by producer:** No audio playback or moving-video review was performed (`heard=false`, `watched=false`); only sampled stills and automated measurements were inspected. Independent non-producer listen & watch review is required before Chief Short PASS.

Spend: **£0 / 0 credits**. Nothing uploaded, scheduled, or changed on YouTube or Buffer.
