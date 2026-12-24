# HOS 011 Anesthesia — J7011 / J5668 Step-3 Final Sources Record (Post-J7009 Ruling)

- **Job:** `J7011` (parent `J5668`, finalizing Recovery Step 3 under `orbit-with-ben:jobs/reviews/J7009/CHIEF_RULING.md`, commit `52f91f912a`, 24 Dec 2026)
- **Author / builder (`P3:06b` still push):** `gemini` (`2026-12-24`)
- **Spend & guardrails:** **0 Flow credits**, **GBP 0**, **no generation**, **no upload**, **no schedule change**, **all originals preserved** (including original `SHA256SUMS_STEP3_STILL_PUSHES.txt` and `P3_06b_omni12_8s_omni_t01_{raw,silent}.mp4` on NAS, marked excluded).
- **Cumulative J5668 Flow spend (unchanged):** `278 / 400` recovery cap (`278 / 450` overall cap; 150 initial + 65 Step 2 + 63 Step 3 Omni; GBP 0).

## 1. Record PR Merges Verified (`#1334` and `#1335`)

Both PRs were verified already `MERGED` on HOS `main` at the exact heads named in the `J7009` ruling before `J7011` started:
- **HOS PR `#1334`** (`STEP3_REPORT_v01.md` + Step-3 records): head `fd14ae753ca3857e02804c80a0acd6d827ac5c9b` — `MERGED` (merge commit `0d234920`).
- **HOS PR `#1335`** (`STEP3_OMNI_REVIEW_J7009.md` + `STEP3_OMNI_CLIP_DECISIONS_v01.json`): head `39dc11eaf35fa190fa107f8c79b35f598559a88d` — `MERGED` (merge commit `47c1d6d2`).

## 2. `P3:06b` Kept-Still 2-Cut Slow Push Built (Fallback after `J7009` FIX)

Per `J7009` Chief ruling (`P3:06b` Omni take `P3_06b_omni12_8s_omni_t01` is **FIX** due to vapour rising from the globe neck from ~3.0 s inside used window `0.00–7.08 s`; **do not use the Omni take**):
- **Kept start still:** `04_Generated-Clips/J5905_p3_06b_v02/P3_06b_start_v02.png` (`sha256: 8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97`, `1376x768`, `J5905` KEEP).
- **Builder:** `build_step3_p3_06b_still_push.py` (same subpixel floating-point `PIL.Image.resize(..., LANCZOS, box=...)` pipeline as `build_step3_still_pushes.py`).
- **Output on NAS:** `NAS:studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5668_step3_still_pushes_v01/P3_06b_stillpush_2cut_v01_silent.mp4`
- **SHA-256:** `431fcb037063cd7e231095ddb9df9d4e1f5e2aa712e8d143dd94e1a276fdee7b`
- **Spec:** `1920x1080`, `30/1 fps`, `h264`, `yuv420p`, `bt709`, silent (`0` audio streams), `decode_ok=True`, `214 frames` (`7.1333 s >= 7.08 s`), max upscale `1.666x <= 2.35x`.
- **Cuts (locked-off slow push only, `<= 4.00 s` each, still appears twice max):**
  - Cut 1: `107 f` (`0.0000–3.5667 s`), zoom `1.00 -> 1.045`, centre `(0.50, 0.50)`.
  - Cut 2: `107 f` (`3.5667–7.1333 s`), zoom `1.14 -> 1.185`, centre `(0.51, 0.43)` (framing checked on `framing_checks/P3_06b_stillpush_framing.jpg`, `sha256` recorded in `STEP3_FINAL_SOURCES_v01.json`: full headroom above Morton, ether globe + mouthpiece and Abbott cleanly centred).
- **Automated checks:**
  - `polish_gate.py`: **PASS** (`0 of 2` cuts failed; jitter `reversals=0`, `max_off_trend_px=0.004` / `0.079`, no near-black, no split-panel, no noise fail).
  - NAS checksums verified via `shasum -a 256 -c`: `SHA256SUMS_P3_06b_STILL_PUSH.txt` (`1/1 OK`), original `SHA256SUMS_STEP3_STILL_PUSHES.txt` (`9/9 OK`, untouched), `SHA256SUMS_STEP3_STILL_PUSHES_ALL10.txt` (`10/10 OK`), and `SHA256SUMS_STEP3_FINAL_12ROWS.txt` (`12/12 OK`).

## 3. Final Step-3 Row Sources (`12/12` Rows, Machine-Verified on NAS)

All 12 Step-3 rows are recorded with exact paths, SHA-256 hashes, used windows and technical specs in `STEP3_FINAL_SOURCES_v01.json` (and verified `12/12 OK` against `SHA256SUMS_STEP3_FINAL_12ROWS.txt` relative to `04_Generated-Clips/`):

| Row | Route | Used Window | Final Silent File (NAS) | SHA-256 | Spec | Ruling / Status |
|---|---|---|---|---|---|---|
| `P3:04b` | Kept-still 2-cut slow push | `0.00–7.96 s` | `J5668_step3_still_pushes_v01/P3_04b_stillpush_2cut_v01_silent.mp4` | `3c67b8371d8bb7347cf41f76dd4f0bf69ec31be388712a2543a11c9728971f36` | `1920x1080 30fps 239f (119+120)` | `J7009` Chief accepted (`P3_04b_start_rec_t2.png`) |
| `P3:06b` | Kept-still 2-cut slow push | `0.00–7.08 s` | `J5668_step3_still_pushes_v01/P3_06b_stillpush_2cut_v01_silent.mp4` | `431fcb037063cd7e231095ddb9df9d4e1f5e2aa712e8d143dd94e1a276fdee7b` | `1920x1080 30fps 214f (107+107)` | `J7011` built per `J7009` FIX fallback (`P3_06b_start_v02.png`); pending `J5669` |
| `P3:07a` | Kept-still 2-cut slow push | `0.00–5.11 s` | `J5668_step3_still_pushes_v01/P3_07a_stillpush_2cut_v01_silent.mp4` | `18b765101d8ced9953fcd2e5a22ece174fa7fcfd3c6871d7424306bb762f1ed4` | `1920x1080 30fps 154f (77+77)` | `J7009` Chief accepted |
| `P4:03b` | Kept-still 2-cut slow push | `0.00–6.92 s` | `J5668_step3_still_pushes_v01/P4_03b_stillpush_2cut_v01_silent.mp4` | `4877303ac867d681374f781034c3294fc65e4c02d38345d858d2d3eb9b968aa6` | `1920x1080 30fps 208f (104+104)` | `J7009` Chief accepted |
| `P4:05b` | Kept-still 2-cut slow push | `0.00–7.44 s` | `J5668_step3_still_pushes_v01/P4_05b_stillpush_2cut_v01_silent.mp4` | `f8f9dc99edf69455a159f5006c65e3c9498bfb7526a82849babf23dab9f37329` | `1920x1080 30fps 224f (112+112)` | `J7009` Chief accepted |
| `P5:02a` | Flow Omni 1.2 Flash 720p | `0.00–3.77 s` | `J5668_clips_v01/P5_02a_omni12_5s_omni_t01_silent.mp4` | `643af5610c572d87eb3294e5fd5872294bd205526a322453ab4a123a7ce2949a` | `1280x720 24fps 120f (5.0s)` | `J7009` Chief KEEP |
| `P5:02b` | Kept-still 2-cut slow push | `0.00–5.04 s` | `J5668_step3_still_pushes_v01/P5_02b_stillpush_2cut_v01_silent.mp4` | `d4650b388cf77e8129472da82813dbf70c5c7c178feb7ad6620ea971e6b1ee3d` | `1920x1080 30fps 152f (76+76)` | `J7009` Chief accepted |
| `P5:03b` | Kept-still 2-cut slow push | `0.00–7.40 s` | `J5668_step3_still_pushes_v01/P5_03b_stillpush_2cut_v01_silent.mp4` | `27293c402f046708fdab352956acc9c02f35069a15c2400910ce6553d5e7f9ba` | `1920x1080 30fps 224f (112+112)` | `J7009` Chief accepted |
| `P5:04b` | Kept-still 2-cut slow push | `0.00–7.54 s` | `J5668_step3_still_pushes_v01/P5_04b_stillpush_2cut_v01_silent.mp4` | `74ac61706df0133ccd5f3290797db70b529618708e6f58de39047a725024d142` | `1920x1080 30fps 228f (114+114)` | `J7009` Chief accepted |
| `P5:07b` | Kept-still 2-cut slow push | `0.00–6.54 s` | `J5668_step3_still_pushes_v01/P5_07b_stillpush_2cut_v01_silent.mp4` | `4101e67b4c61cb2dfb356e0aab0af7eab51d9a2f9127e43039063f17d109f944` | `1920x1080 30fps 198f (99+99)` | `J7009` Chief accepted |
| `P5:09a` | Flow Omni 1.2 Flash 720p | `0.00–6.70 s` | `J5668_clips_v01/P5_09a_omni12_8s_omni_t01_silent.mp4` | `0b1f390ca6f5665b2d2fbfd0621f7ebf30c56bac4c6fb73c67ffd84ffbb83a3b` | `1280x720 24fps 192f (8.0s)` | `J7009` Chief KEEP |
| `P5:15a` | Kept-still 2-cut slow push | `0.00–7.70 s` | `J5668_step3_still_pushes_v01/P5_15a_stillpush_2cut_v01_silent.mp4` | `1414b46bbedebd64dc3dfa2dda3bd1e22d7adeaa743378d9b5bfeee9da5d338b` | `1920x1080 30fps 232f (116+116)` | `J7009` Chief accepted (`P5_15a_start_rec_t1.png`) |

**Explicitly excluded:** `P3_06b_omni12_8s_omni_t01_silent.mp4` (`sha256: dcca50a7f26d7b2b6cb360a1bb968a261ef831633fe9920f041475c231d4f3ba`) and `P3_06b_omni12_8s_omni_t01_raw.mp4` (`sha256: 2af55dc6c5a7446180101c0c555d5b78c4f95e914500c5c0bbb4b3e55b8f93e1`) remain untouched on NAS as originals and must NOT be used.

## 4. Handoff & Boundaries

- **`J5669` independent acceptance handoff:** Verified already queued (`J5669`, `status: open`, `for: codex`, `after: J5678`, `repo: hos`); not duplicated.
- **`J5668` stays open/held:** Not closed by `J7011`. `J5668` remains held to package the complete 38-row deliverables and `J5662`/`J5678`/`J5669` handoff after this Step-3 final record PR is reviewed/merged.
- **Perception honesty:** All 12 clips are silent (`0` audio streams). `P3:06b` still push was verified via `framing_checks/P3_06b_stillpush_framing.jpg` image inspection, `ffprobe`, full `ffmpeg` decode, `shasum -a 256`, and `polish_gate.py`; no moving-video playback or audio hearing is claimed.
- **No picture PASS or assembly release:** This record is not picture PASS or assembly release. Ben's final watch stands.
