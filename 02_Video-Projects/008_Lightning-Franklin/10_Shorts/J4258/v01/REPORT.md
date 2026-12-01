# J4258 — HOS 008 Short s05: *What Were Franklin's Bells?* (v01 DRAFT, NOT PASSED)

- **Producer:** `gemini` (assembly job J4258; not self-approving, parked for non-producer watch-and-listen QA & Chief Short PASS)
- **Film selected:** `008_Lightning-Franklin` (*Benjamin Franklin's Kite Experiment Explained*, `YqCWYlv_LCY`, aired 26 Nov 2026) — tied for fewest built Shorts across locked HOS longs (`004`: 8+, `005`: 8, `006`: 8, `007`: 4, `008`: 3, `009`: 3; `010` not locked) and first in locked-long order.
- **Master (NAS):** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4258/v01/hos_008_s05_franklins_bells_v01.mp4`
- **SHA-256:** `541fb99451c5aca158823f91ab18b7a7a166e2b5fd65effd79f9b74c898c148a`
- **Duration:** `16.40 s` (`952×1692`, 30 fps exact 492 frames, upscale `2.35×`, full-bleed 9:16)
- **NAS parity:** `27/27` files SHA-256 verified (`stems/vo.wav`, `stems/bed.wav`, `stems/sfx.wav`, master, meta, QA bundle)
- **Spend:** `£0` / `0 credits` (existing locked VO, approved 3D plates, own 008 score bed, house SFX kit_v01)
- **Upload / Schedule / Buffer:** None (never uploaded).

## Title Draft & Search Evidence
- **Primary draft:** `What Were Franklin's Bells?`
- **Alternative draft:** `Why Did Benjamin Franklin Wire Bells to His Lightning Rod?`
- **Search evidence:** `10_Shorts/evidence_2026-12-01_s05_franklins_bells_public_search.json` (`"Franklin's bells"` is an exact YouTube GB autocomplete hit; top competing videos 32k–89k views).
- **Promoted long on screen (9.00–13.80 s):** `Benjamin Franklin's Kite Experiment Explained` (`YqCWYlv_LCY`, verified against 2026-11-30 snapshot).

## VO & Picture Summary
- **VO:** Untouched locked `02_Voiceover/hos_008_part05_the_rod_on_every_roof_v01b.mp3` (`0.05–15.42 s`, `atempo = 1.00`, SHA-256 `e5e86140d0b7e5598eb8eeca39d0f260c2dcc9b698b36c119a8c51283c990c38`).
  > *"In September seventeen fifty-two, Franklin put an iron rod on top of his own house. He ran a wire from it into the house and hung two little bells by the stairs. Whenever a storm cloud passed overhead, the bells rang on their own."*
- **Loop sentence:** *"Whenever a storm cloud passed overhead, the bells rang on their own. In September seventeen fifty-two, Franklin put an iron rod on top of his own house."*
- **Picture (all 1752-accurate approved HOS 008 3D cartoon plates, steady crop per shot):**
  1. `0.00–2.30 s` (`bells_1`): `01_house_rod_t1.mp4` (`0.90–3.20 s`, `cx=640`) — Franklin's brick house + chimney rod; lightning flashes at ~1.3 s.
  2. `2.30–5.80 s` (`bells_2`): `06_rod_fitting_t1.mp4` (`0.50–4.00 s`, `cx=960`) — Fixing the iron lightning rod up the brick house wall.
  3. `5.80–10.60 s` (`bells_3`): `02_wire_bells_t1.mp4` (`0.80–5.60 s`, `cx=920`) — Franklin wiring the two brass bells by the stairs and stepping back.
  4. `10.60–13.50 s` (`bells_4`): `17_roofs_storm_t1.mp4` (`1.00–3.90 s`, `cx=1450`) — 1752 Philadelphia brick roofs under dark storm clouds and lightning.
  5. `13.50–15.50 s` (`bells_5`): `03_bells_ring_t1.mp4` (`4.80–6.80 s`, `cx=1360`) — Two brass bells swinging and ringing by the stormy window.
  6. `15.50–16.40 s` (`bells_6`): `01_house_rod_t1.mp4` (`0.00–0.90 s`, `cx=640`) — Prescribed terminal loop preroll (`<= 1.0 s`, no spoken line) flowing directly into `bells_1` (`0.90 s`).
- **Overlays (box-free house style: white Didot italic/bold with ink outline & soft shadow):**
  - Frame-0 concrete-fact hook (`0.00–2.25 s`, `y=8.5–18% H`): `Franklin wired lightning` / `to ring bells in his house.`
  - `WHEN` date call-out (`2.45–5.55 s`, inside 16:9 centre band `y=630..770`, left over open brick wall): `Philadelphia` / `September 1752`
  - Exact live long title (`9.00–13.80 s`, top `y=185`): `Full film` / `Benjamin Franklin's Kite Experiment Explained`
  - Bottom captions throughout (`2.57–15.50 s`, above Shorts UI).
- **Music & SFX:** `05_Music/lightning008_score_bed_v02.mp3` (offset `180.0 s`, `1.5 s` qsin crossfade into `178.5–180.0 s` for seamless loop wrap) + one `kit_v01` ink tick at `2.45 s` (WHEN card onset).

## Unmodified Gate Results (all 6 exit 0)
- **`gate_shorts_open.py check` (exit 0):** `PASS hos_008_s05_franklins_bells_v01.mp4 dur=16.4s audio=-17.5dB motion=12.74 f0diff=2.19 cut1=2.3s vo_onset=0.04s tail_gap=1.07s dhash=8ecaccc848487210`; full-bleed `0/17` (1 fps) & `0/33` (2 fps) padded; loudness & true peak PASS.
- **`picture_qa.py --terminal-loop` v3 (exit 0):** `picture QA PASS: 0 of 6 cuts fail, 6 to look at`.
- **`polish_gate.py` (exit 0):** `polish gate PASS: 0 of 6 rows failed, 1 to look at` (`bells_3` low-detail WARN only, same clean warm plaster wall).
- **`music_gate.py` (exit 0):** `music gate PASS: lightning008_score_bed_v02.mp3, 539.6 s, about 66.7 BPM, brief Pace: 64-72 BPM`.
- **`sfx_kit.py level` (exit 0):** `SFX level PASS: VO -19.4 LUFS, SFX -34.9 LUFS, 1 hits`.
- **`vo_check_py312.sh` (exit 0):** `PASS vo.wav 0:16.40 mean -22.5 dB peak -4.1 dB 165 wpm`.

## Next Step
Needs non-producer watch-and-listen QA (with verified `audio_input` + `moving_video_input`) and Chief Short PASS before any staging for Ben watch or upload.
