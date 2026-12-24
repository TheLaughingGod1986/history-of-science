# HOS 011 Anesthesia — J7008 / J5668 Recovery Step 3 (3 Omni 1.2 Flash takes + 9 kept-still slow pushes)

- **Job:** `J7008` (parent `J5668`, Recovery Step 3 per `orbit-with-ben:jobs/reviews/J7007/CHIEF_RULING.md` and `CHIEF_RULING_RECOVERY_v01.md`)
- **Maker:** `gemini` (completed `2026-12-24T15:18Z`; **no KEEP/FIX verdict claimed by maker on any Omni take**)
- **Record merges completed first (via `safe_pr_merge.py` under `J7007` Chief ruling, while `Chief: Gemini`):**
  - HOS PR `#1332` (`6b9807ed` -> merge commit `3bb476944f37555f30885eaf32181d237591eb5c`)
  - HOS PR `#1333` (`f7cbd249` -> merge commit `801442414e0cb6d5faf2d9ccc91586f16a29704c`)
- **Flow priority check:** Confirmed no stills job for the 21 January film (HOS 137 Accidental Inventions, already past stills and `cut_v01`) was waiting on Flow.
- **Spend & caps (subscription credits only, GBP 0, no top-up, no upload):**
  - **Step 3 Omni 1.2 Flash (3 takes):** **63 Flow credits** (`7945 -> 7882`, exact debit verified before and after every Create; reservation `HOS011_J7008_STEP3_OMNI_3` cleanly released).
    - Per-take cap: `<= 60` cr each (actual: `24`, `15`, `24` cr — exact lengths `8s`, `5s`, `8s` matched to each row's `used_window` at `3` cr/s, saving 117 cr vs the 180-cr cap).
    - Step 3 cap: `63 / 180` cr
    - J5668 cumulative: **`278 / 400`** recovery cap (`278 / 450` overall cap; 150 initial + 65 Step 2 + 63 Step 3)
  - **Step 3 kept-still slow pushes (9 rows):** **0 Flow credits**, **GBP 0** (rendered locally from kept stills, zero generation).
- **Guardrails:** Executed under `studio-9222.lock` + `SharedFlowAccounting` writer lock, finishing at `15:18Z` (>1.5 hours clear of the `16:55–18:00Z` port-9222 blackout). Camera locked off (`P3:06b`, `P5:02a`) or very slow push in (`P5:09a`), zero pans. Zero forbidden tokens across all 3 prompts (no `smoke`, `steam`, `mist`, `vapour`, `vapor`, `mask`, `float`, `blink`, `air`, `spray`, `dust`, `particle`, `breath`, `nozzle`, `sponge`, `window`, etc.). Required preservation line present on `3/3` prompts.

## Part A: Harvested Omni 1.2 Flash Apparatus Clips (`3/3`, `PENDING_NON_MAKER_STEP3_OMNI_CHECK`)

- **Model & settings:** Google Flow `Omni 1.2 Flash`, `16:9`, `720p`, `x1`, `1280x720`, `24/1 fps`, audio stripped (`0` audio streams), `decode_ok=True` on `3/3` rows.
- **NAS dir:** `NAS:studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5668_clips_v01/`
- **NAS checksums:** `SHA256SUMS_STEP3_OMNI.txt` verified **`6/6 OK`** (`shasum -a 256 -c`).

| Row | Take | Length (Used) | Camera | Start Still (SHA-256 prefix) | Silent File | Silent SHA-256 | Raw SHA-256 | Frames / Spec | Credits (Bal) |
|---|---|---|---|---|---|---|---|---|---|
| `P3:06b` | `omni_t01` | `8 s` (`0.00–7.08 s`) | locked-off | `P3_06b_start_v02.png` (`8133e3fb5440`, J5905 KEEP) | `P3_06b_omni12_8s_omni_t01_silent.mp4` | `dcca50a7f26d7b2b6cb360a1bb968a261ef831633fe9920f041475c231d4f3ba` | `2af55dc6c5a7446180101c0c555d5b78c4f95e914500c5c0bbb4b3e55b8f93e1` | `192 f, 1280x720, 24fps, 0 aud` | `24` (`7945->7921`) |
| `P5:02a` | `omni_t01` | `5 s` (`0.00–3.77 s`) | locked-off | `P5_02a_start_t2.png` (`a123d7ffa261`, J6907 KEEP) | `P5_02a_omni12_5s_omni_t01_silent.mp4` | `643af5610c572d87eb3294e5fd5872294bd205526a322453ab4a123a7ce2949a` | `078b2072192d4fdcb2eb98b44dc7de9f923a92b47d46f556b9f0de5b5771eba6` | `120 f, 1280x720, 24fps, 0 aud` | `15` (`7921->7906`) |
| `P5:09a` | `omni_t01` | `8 s` (`0.00–6.70 s`) | very slow push in | `P5_09a_start_v02.png` (`1291d63baf9b`, J5718 KEEP) | `P5_09a_omni12_8s_omni_t01_silent.mp4` | `0b1f390ca6f5665b2d2fbfd0621f7ebf30c56bac4c6fb73c67ffd84ffbb83a3b` | `c7277a6311ca368dc29c2b62a67b5609bd70a39ec99464ec753fd4107275622f` | `192 f, 1280x720, 24fps, 0 aud` | `24` (`7906->7882`) |

## Part B: Prepared 9 Kept-Still Slow-Push Clips (`9/9`, 0 credits, GBP 0, no generation)

- **Spec:** `1920x1080`, `30/1 fps`, `h264`, `yuv420p`, `bt709`, silent (`0` audio streams), `decode_ok=True`. Every line exceeds `4.0 s`, so every clip uses a clean hard cut to a second, closer framing of the same kept still (`<= 4.00 s` per cut; still appears at most twice in the film; max upscale `1.79x <= 2.35x`).
- **Smoothness & `polish_gate.py`:** Rendered via subpixel floating-point `PIL.Image.resize(..., LANCZOS, box=...)`. All `18/18` sub-cuts pass push-jitter (`0` wobble fails), near-black (`0` fails), and low-detail (`0` fails). `8/9` pass raw `polish_gate.py`; `P4:03b` Cut 1 triggers only a single architectural vertical-trim false positive (`split panel: vertical seam at 0.052, 0.136` on the left corridor door jambs in `P4_03b_start_v01.png`, while Cut 2 passes raw).
- **Mandatory still locks verified:**
  - `P3:04b` uses `P3_04b_start_rec_t2.png` (`sha256: 0e86d53178741d1b01ad18354da779025f451486dc779d41ea0e40bd0e291057`), NOT the original and NOT take 1.
  - `P5:15a` uses `P5_15a_start_rec_t1.png` (`sha256: a71a5f5ee127759ee24f42d31437fbb2b5b040f6855d5b4ecf42732b572a904d`), the idle apparatus with no spray.
- **NAS dir:** `NAS:studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5668_step3_still_pushes_v01/`
- **NAS checksums:** `SHA256SUMS_STEP3_STILL_PUSHES.txt` verified **`9/9 OK`** (`shasum -a 256 -c`). Framing verification sheets (`framing_checks/*_stillpush_framing.jpg`) saved on NAS.

| Row | Used Window | Cut 1 + Cut 2 (Frames @ 30fps) | Max Upscale | Kept Still (SHA-256 prefix) | Output File | Output SHA-256 |
|---|---|---|---:|---|---|---|
| `P3:04b` | `0.00–7.96 s` | `3.97 s + 4.00 s` (`119+120 = 239 f`) | `1.76x` | `P3_04b_start_rec_t2.png` (`0e86d5317874`, Chief-selected t2) | `P3_04b_stillpush_2cut_v01_silent.mp4` | `3c67b8371d8bb7347cf41f76dd4f0bf69ec31be388712a2543a11c9728971f36` |
| `P3:07a` | `0.00–5.11 s` | `2.57 s + 2.57 s` (`77+77 = 154 f`) | `1.67x` | `P3_07a_start_v02.png` (`185aa2a7b6fa`, J5920 KEEP) | `P3_07a_stillpush_2cut_v01_silent.mp4` | `18b765101d8ced9953fcd2e5a22ece174fa7fcfd3c6871d7424306bb762f1ed4` |
| `P4:03b` | `0.00–6.92 s` | `3.47 s + 3.47 s` (`104+104 = 208 f`) | `1.79x` | `P4_03b_start_v01.png` (`6bb74ce90910`, J5713 KEEP) | `P4_03b_stillpush_2cut_v01_silent.mp4` | `4877303ac867d681374f781034c3294fc65e4c02d38345d858d2d3eb9b968aa6` |
| `P4:05b` | `0.00–7.44 s` | `3.73 s + 3.73 s` (`112+112 = 224 f`) | `1.68x` | `P4_05b_start_rec_t1.png` (`c256eb29c629`, J6997 KEEP) | `P4_05b_stillpush_2cut_v01_silent.mp4` | `f8f9dc99edf69455a159f5006c65e3c9498bfb7526a82849babf23dab9f37329` |
| `P5:02b` | `0.00–5.04 s` | `2.53 s + 2.53 s` (`76+76 = 152 f`) | `1.67x` | `P5_02b_start_t3.png` (`d2ebcf13f634`, J6946 KEEP) | `P5_02b_stillpush_2cut_v01_silent.mp4` | `d4650b388cf77e8129472da82813dbf70c5c7c178feb7ad6620ea971e6b1ee3d` |
| `P5:03b` | `0.00–7.40 s` | `3.73 s + 3.73 s` (`112+112 = 224 f`) | `1.69x` | `P5_03b_start_t1.png` (`aba1d53157cc`, J6907 KEEP) | `P5_03b_stillpush_2cut_v01_silent.mp4` | `27293c402f046708fdab352956acc9c02f35069a15c2400910ce6553d5e7f9ba` |
| `P5:04b` | `0.00–7.54 s` | `3.80 s + 3.80 s` (`114+114 = 228 f`) | `1.68x` | `P5_04b_start_rec_t1.png` (`350389b341d3`, J6997 KEEP) | `P5_04b_stillpush_2cut_v01_silent.mp4` | `74ac61706df0133ccd5f3290797db70b529618708e6f58de39047a725024d142` |
| `P5:07b` | `0.00–6.54 s` | `3.30 s + 3.30 s` (`99+99 = 198 f`) | `1.64x` | `P5_07b_still_v04.png` (`5f9d1ba7ad0c`, J5895 KEEP) | `P5_07b_stillpush_2cut_v01_silent.mp4` | `4101e67b4c61cb2dfb356e0aab0af7eab51d9a2f9127e43039063f17d109f944` |
| `P5:15a` | `0.00–7.70 s` | `3.87 s + 3.87 s` (`116+116 = 232 f`) | `1.67x` | `P5_15a_start_rec_t1.png` (`a71a5f5ee127`, J6997 KEEP) | `P5_15a_stillpush_2cut_v01_silent.mp4` | `1414b46bbedebd64dc3dfa2dda3bd1e22d7adeaa743378d9b5bfeee9da5d338b` |

## Handoff

- **Independent non-maker QA required (`--for claudecode`, `--kind qa`):** `gemini` made all 3 Omni 1.2 Flash takes and all 9 still-push clips and may NOT judge them.
- **Fallback rule (`J7007` Chief ruling):** If any Omni take's used seconds are not clean, that row also uses its kept still with our own slow push. Then stop — no further takes, whatever the result.
- **`J5668` remains open** (hold updated to wait on the Step-3 Omni non-maker check). This is not picture PASS or assembly release.
