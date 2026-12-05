# J4911 — HOS 008 Bells v04 & Marly v05: 9.00–14.00 s Title Window Correction & Marly Audio Diagnosis (5 Dec 2026)

Worker: `gemini` (Mac mini specialist worker; no Chief authority claimed, no film-stage PASS, no merge).
Spend: **£0 / 0 generation credits**.
Scope guard: No upload, public playback, swap, schedule, privacy, metadata, Buffer, UPLOADS, open-library, original-master, or original-manifest change. Scheduled originals (`G0IcPkqhDCg` Bells v02, `Q06JznmpgyE` Marly v03) remain the releases; Leyden `WRbU25M0joY` is unchanged. HOS PRs #937 (`e63039b35ea50b31a0fd45f2d2cf5d367ea9a2f6`) and #935 were read as evidence only and are not merged; this PR targets `main` directly from a clean isolated worktree with zero media files in git.

## 1. What changed vs approved builders (v02 / v03) and prior J4907 candidates

Derived freshly from the approved source-layer builders (`_build_short_s05_franklins_bells_v02.py`, `_build_short_s06_marly_lightning_v03.py`) via `J4911/make_builders.py` into new versioned builders `_build_short_s05_franklins_bells_v04.py` and `_build_short_s06_marly_lightning_v05.py`. All existing candidates, masters, and manifests are preserved untouched.

1. **Both title windows corrected to exact `9.00–14.00 s`:**
   - Bells: `9.00–13.80 s` → **`9.00–14.00 s`** (fade in `9.00–9.35`, solid `9.35–13.65`, fade out `13.65–14.00`, integer frames `270..420` at 30 fps).
   - Marly: `9.20–13.80 s` → **`9.00–14.00 s`** (fade in `9.00–9.35`, solid `9.35–13.65`, fade out `13.65–14.00`, integer frames `270..420` at 30 fps).
   - Composited freshly from source layers (no cover/paint patch of burned letters). Independent ROI pixel probe in `VERIFY.json` and full contact sheets confirm title absent at `8.90 s` / `14.00 s` / `14.10 s` and present at `9.50 s`, `11.50 s`, `13.50 s`.
2. **Verified silence cuts preserved (no spoken words altered or stretched):**
   - Bells `GAP_CUTS` (pre-cut): `[(2.200, 2.400), (5.667, 5.833)]` → `16.033 s` (`atempo 1.00`, 5 ms join fades, first word `"In"` at `0.050 s`).
   - Marly `GAP_CUTS` (pre-cut): `[(2.033, 2.367), (5.600, 5.733)]` → `16.133 s` (`atempo 1.00`, 5 ms join fades, first word `"sparks"` at `0.280 s`).
   - Zero acoustic silences `>0.4 s` (`-40 dB`) and zero aligned word gaps `>0.4 s` in the opening `6 s` of either candidate.
3. **Captions, hook, WHEN card, and sidecar SRTs reconciled with the corrected timeline:**
   - **Bells v04:** `HOOK_OUT` reconciled `2.25 → 2.10 s` (matches post-cut Beat 0 cut `2.100 s`, `>=2.00 s` opening hook, eliminates the `0.15 s` bleed onto Beat 1 `rod_fitting` present in J4907 v03, and stays cleanly disjoint from `CARD_IN = 2.25 s`). `WHEN` card `2.250–5.350 s` (`3.10 s` hold, clear of `0–2 s` and `9.00–14.00 s`; ink tick at `2.250 s`). Burned captions (`10` chunks) begin at `2.370 s` (*"Franklin put an iron rod…"*); retimed sidecar SRT (`5` cues) matches aligned words with `0` issues.
   - **Marly v05:** `HOOK_OUT` reconciled `2.25 → 2.05 s` (`>=2.00 s` opening hook, ends inside the `1.900–2.227 s` breath before *"It worked."* at `2.227 s`, eliminating the `23 ms` caption onset clip present in J4907 v04). `WHEN` card `3.917–7.383 s` (`3.467 s` hold, clear of `0–2 s` and `1.617 s` before `9.00–14.00 s` title; ink tick at `3.917 s`). Burned captions (`10` chunks) begin at `2.227 s` (*"It worked."*); retimed sidecar SRT (`7` cues) wraps aligned words cleanly with `0` issues.
4. **Full-bleed 9:16 picture, continuous plates, terminal loop v3, and approved 2-pass loudnorm preserved.** Built in `/Volumes/MiniWork/scratch/J4911/` (not `_desk`), then copied to NAS `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4911/{bells_v04,marly_v05}/` with verified byte-for-byte SHA-256 parity.

## 2. Exact-file verification & unmodified gate summary

| Metric / Gate | Bells v04 (`G0IcPkqhDCg` candidate) | Marly v05 (`Q06JznmpgyE` candidate) |
|---|---|---|
| Duration / geometry | `16.033 s` (`952×1692`, `30 fps`, `481` frames) | `16.133 s` (`952×1692`, `30 fps`, `484` frames) |
| Title window (metadata + ROI probe) | **`9.00–14.00 s`** (`PASS`) | **`9.00–14.00 s`** (`PASS`) |
| `HOOK_OUT` / `WHEN` card | `2.100 s` / `2.250–5.350 s` | `2.050 s` / `3.917–7.383 s` |
| Opening `6 s` acoustic silences `>0.4 s` (`-40 dB`) | `0` | `0` |
| Opening `6 s` aligned word gaps `>0.4 s` | `0` (max `0.353 s`) | `0` (max `0.327 s`) |
| First aligned word | `"In"` (`0.050–0.110 s`) | `"sparks"` (`0.280–0.760 s`) |
| Final AAC integrated / true peak (`ebur128=peak=true`) | **`-14.4 LUFS` / `-2.7 dBTP`** | **`-14.4 LUFS` / `-2.3 dBTP`** |
| Full decode (`ffmpeg -v error -f null -`) | `PASS` | `PASS` |
| Caption & sidecar SRT alignment (`verify_j4911.py`) | `PASS` (`5` SRT cues, `10` burned chunks, `0` issues) | `PASS` (`7` SRT cues, `10` burned chunks, `0` issues) |
| Terminal loop v3 (`picture_qa.py --terminal-loop`) | `rendered_correspondence`, `errors: []`, MAE `[4.66, 1.59, 1.06, 0.58]` | `rendered_correspondence`, `errors: []`, MAE `[6.07, 0.86, 0.33, 0.56]` |
| `gate_shorts_open.py` | **PASS** (exit `0`) | **PASS** (exit `0`) |
| `picture_qa.py` | **PASS** (exit `0`, 6 warnings inspected) | **PASS** (exit `0`, 5 warnings inspected) |
| `polish_gate.py` | **PASS** (exit `0`, 1 warning inspected) | **PASS** (exit `0`, 1 warning inspected) |
| `music_gate.py` | **PASS** (exit `0`, 2 warnings inspected) | **PASS** (exit `0`, 2 warnings inspected) |
| `sfx_kit.py level` | **PASS** (exit `0`, VO `-19.3`, SFX `-48.9`, 1 hit) | **PASS** (exit `0`, VO `-20.8`, SFX `-48.9`, 1 hit) |
| `vo_check_py312.sh` (unmodified) | **PASS** (exit `0`, `168 wpm`) | **FAIL** (exit `1`, `Marly`/`mali` at `~0:05.98`, `130 wpm` warn) |

## 3. Inspection of every warning (no metric substitutes for hearing or motion review)

- **`picture_qa.py` `2.35x` upscale warnings (Bells `bells_1..6`, Marly `marly_1..5`):** Expected from the approved 16:9 `1280×720` Veo source plates scaled `3008×1692` and cropped full-bleed `952×1692` (same geometry as scheduled Bells v02 and Marly v03). Inspected full-size per-row sheets (`picture_qa_review.jpg`) and full contact sheets (`*_full_sheet.jpg`) — clean and legible as stills, with no new blur or artifacts.
- **`picture_qa.py` / `polish_gate.py` low-detail warnings:**
  - Bells `bells_3` (`02_wire_bells_t1.mp4`, edge density `0.0242 < p5 0.0265`): smooth sunlit plaster wall behind Franklin's hands wiring the brass bells; visually clean on `picture_qa_review.jpg`, no banding.
  - Marly `marly_4` (`05_marly_garden_c1_t1.mp4`, edge density `0.0483 < p5 0.0491`): open stormy sky behind the wooden sentry box; visually clean on `picture_qa_review.jpg`.
- **`picture_qa.py` terminal-loop notices (Bells `bells_6`, Marly `marly_5`):** `rendered_correspondence` passed with `errors: []`. Per gate notice, still-sample correspondence does **not** establish seamless continuous motion; this session does **not** claim `moving_video_input` or motion approval. Continuous moving-video / phone review remains for independent QA (J4912) and Ben.
- **`music_gate.py` warnings (`part01_zoo_of_stuff_v02.mp3` / `.wav` `OSError`):** Verified in `music_gate.py:others_default` — two evicted iCloud placeholder stubs in HOS's iCloud UAT folder (Film 002 Part 01 voiceover takes, not music beds). Both Shorts use 008's own score bed (`lightning008_score_bed_v02.mp3`, `539.6 s`, `66.7 BPM` within `64–72 BPM`).
- **`vo_check_py312.sh` Marly `pace 130 wpm (< 145)` warning:** Inherited from locked Part 03 natural speed (`atempo 1.00`, intentionally unaccelerated per brief).
- **`vo_check_py312.sh` Marly `FAIL` (`Marly` / `mali` at `~0:05.98`):** Independently auditioned via demonstrated `audio_input` (`read_file`); full evidence in `AUDIO_DIAGNOSIS.md`. Verdict: **100% ASR transcription false positive** (standard non-rhotic British English `/ˈmɑːli/`), **not** a pronunciation error. Unmodified check still returns exit `1` and is **not waived**.

## 4. SHA-256 inventory (verified against archived NAS files in `VERIFY.json`)

### Source stems
- Bells locked VO (`02_Voiceover/hos_008_part05_the_rod_on_every_roof_v01b.mp3`): `e5e86140d0b7e5598eb8eeca39d0f260c2dcc9b698b36c119a8c51283c990c38`
- Marly locked VO (`02_Voiceover/hos_008_part03_a_kite_in_the_storm_v01.mp3`): `94ca02f76daa22b3a138ecd0977f9e69cff2a71ca270f62b4962a8398758c086`
- Score bed (`05_Music/lightning008_score_bed_v02.mp3`): `40937135976eeb99fe33acedc5924b0bd41f89b20244b81a2759da7792f4404c`
- House SFX ink tick (`06_Sound-Effects/kit_v01/sfx_hos_tick_ink_v01.wav`): `98db8f2fa3b13009ea96249ab973c52cde133461c90945b34f0f0936d2127e9d`
- All 9 source Veo plate hashes: recorded in `VERIFY.json`.

### Scheduled originals (preserved untouched) & prior J4907 candidates
- Bells scheduled original MP4 (`J4258/v02/hos_008_s05_franklins_bells_v02.mp4`): `99f840df76606a06ab27f20602d4696b1d82c1360502b4428a79d436584d6357` (VO stem `74895235cdb2266e68ae5cdca2b68404b7e6f4afda3165ac68e36ce2a11c8c00`, SRT `921bfb25bbfd7fdeebc599b271e0deb949bb543faaabd4c8c08c0b13dbf22d77`)
- Marly scheduled original MP4 (`J4322/v03/hos_008_s06_marly_lightning_v03.mp4`): `ca4e890b2838e6df1b6a7ccb665e6e050808d971dc1ca52bfd55b9a08ee4a384` (VO stem `d752b0b99c13ff6464599f62408dce1f88a9780eb8ec5ff6ba6b13b786383503`, SRT `c5db65463bc153d28ef88b2c9866cd11034c14a758b0a6920de6cdc776bfa8a4`)
- Prior J4907 Bells v03 MP4: `57997d2f4a48b12fbf3abf075f09b6ca60220920877fe45caac7d511f40d9747` (VO stem `05fd8a8954556eb440166754bf68e11185da5418b186dd50d5b3b0a0f0c4271b`)
- Prior J4907 Marly v04 MP4: `81ee408df5287e5311145360752aa3c4099020f4693688d513dbb34d72e187a5` (VO stem `669454bdb2d8fcd8ec0519c4e8448c5c8453fbb592a16ef8534789a540f4bc03`)

### New J4911 candidates (NAS `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4911/`)
- **Bells v04 (`bells_v04/hos_008_s05_franklins_bells_v04.mp4`, `8,025,750 B`):** `81d36f510aae740b0265ffb24e6d3f854667a25f35ba1efb2ec79b52bc00ebd9`
  - VO stem: `05fd8a8954556eb440166754bf68e11185da5418b186dd50d5b3b0a0f0c4271b`
  - Bed stem: `15859972817942a83f986fbb50d3e192e24720c16fc61572e4664549616fb54d`
  - SFX stem: `9e3315a889b5b096adab7df1908ace473c35f37207568caad3692ce59f63cc89`
  - `words.json`: `5859f97fe9d2d6214512c88719f225f80de6e88408a5acc37d22c1253b08ae97`
  - `meta.json`: `24c2723bd5cdd4f8ad9e75c8982898d40f5d839dc0192e755da43a508ec6fbd6`
  - Sidecar SRT (`hos_008_s05_franklins_bells_v04.en-GB.srt`): `9e2e337793a4f9c1cb4326782c4e28b99b567823f7862ba06bf736d2321e25fd`
- **Marly v05 (`marly_v05/hos_008_s06_marly_lightning_v05.mp4`, `11,022,564 B`):** `0e198306524402d67d717933b6b3f1d8a32230167af829e694334ec8a30c8cd5`
  - VO stem: `669454bdb2d8fcd8ec0519c4e8448c5c8453fbb592a16ef8534789a540f4bc03`
  - Bed stem: `0b681ad41f68f949d5a5a24ba209cfab6b63db673fcd4d70c9ff4c97ec3361f7`
  - SFX stem: `dff109912d4f266bcf7488ca5729ec9ef6dd71c704bc2f31f2ac9e461a17adf1`
  - `words.json`: `0e3184148c4f2d7261ae18d70eab1dd9799ffbfdcee35d45749786cc4de3f330`
  - `meta.json`: `7edd72f3682fc830ab19a0d6cb07876f3e2b4568b0681c2d8504f2ce288f2ed0`
  - Sidecar SRT (`hos_008_s06_marly_lightning_v05.en-GB.srt`): `a9f19217847e5db8b6b4bdeab77f7f759197835d04c40acaaf064cfa5196f608`

## 5. Next step (parked for elected Chief)

- Bells v04 resolves all automated gates (`6/6 PASS`) and the `9.00–14.00 s` title window.
- Marly v05 resolves the `9.00–14.00 s` title window and `5/6` gates, and direct `audio_input` listening proves `"Marly"` is cleanly pronounced `/ˈmɑːli/` (ASR transcription homophone `mali`, not a VO defect), **but the unmodified `vo_check_py312.sh` still exits `1`**.
- **Not claiming technical completion; not handing to Ben.** J4911 is parked for elected Chief Codex to rule on the Marly `vo_check` false-positive waiver/resolution before handing Bells v04 and Marly v05 to independent QA (J4912, non-producer reviewer with demonstrated audio + moving-video capability).
