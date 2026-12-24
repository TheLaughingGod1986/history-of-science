# HOS 011 J6960: Non-maker QA of J5668 Batch 4 (3 KEEP, 4 FIX, 1 Refused) + Acting Chief Ruling

- **Film:** HOS `011_Surgery-Before-Anaesthesia`
- **Job:** `J6960` (ref `J5668`, batch 4 of 8)
- **Reviewer:** `gemini` (non-maker; maker of all 7 harvested Batch 4 clips is `claudecode`; `gemini` is also elected Acting Chief per Ben 24 Nov 2026 succession, verified live via `chief_relay.py status`: Claude down until `04:41Z`, Codex down, Gemini UP)
- **Date (UTC):** `2026-12-24T04:34:22Z`
- **Spend:** `GBP 0`, `0` new credits in `J6960` (Batch 4 spent `35` Flow credits, `8810 -> 8775`, `5` cr × `7`, `P3:04b` refused at `0` cr; J5668 cumulative `150 / 450`, `300` remaining)
- **Receipts verified:** `7/7` harvested clips match `CLIPS_MANIFEST_v01.json` and HOS PR #1310 `BATCH4_SUMMARY_v01.json` (`silent_sha256`, `raw_sha256`, `start_still_sha256`), all `1280x720`, `24/1 fps`, `192` counted frames (`8.00 s`), `0` audio streams, `0` frozen runs (`>= 4` frames), `0` forbidden tokens across all `8` prompts (Rules 1–7 + 4b verified).
- **QA visual sheets & crops (NAS, not in git):** `studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5668_clips_v01/_qa_J6960/`

## Perception Honesty
- **Moving video perceived:** `false` (sampled frames only — `4-fps` contact sheets across `0–8 s` with `used_window` highlighted, direct `read_file` `VideoOptions` at `3 fps` across `0–8 s` on all 7 clips, full-resolution `f000`/`used_mid`/`used_end` PNGs plus `f096`/`f120` on `P5:04b`, 1:1 native detail zoom grids on all 7 clips, fine-grain strips on `P4:05b`, `P4:09b`, `P5:02a`, `P5:05a`, plus full `24-fps` pixel-diff MAD and luma-jump `dL` metrics). Continuous native `24-fps` real-time playback was not claimed.
- **Audio perceived:** `false` (all 7 harvested clips are silent, `0` audio streams).

## Batch 4 Verdicts (`3 KEEP`, `4 FIX`, `1 FAILED_POLICY` — `5 of 8 lost > 2`)

| Row | Used Window | Verdict | Clean Seconds | Key Metrics (`used` max MAD / max dL) | Finding |
|---|---|---|---|---|---|
| `P4:05b` | `0.00–7.44 s` | **FIX** | `0.00–0.75 s` *(calm `2.50–7.44 s`, too short)* | `1.29` / `0.23` | Open book stays 100% blank (zero pseudo-writing), hands/bottle/props solid, zero snow/vapour. **FAIL:** across `1.00–2.25 s` (`f024–f054`, peak `f036 = 1.50 s`), Jackson abruptly snaps his head up, raises eyebrows high, and drops his mouth wide open in a startled/talking gasp (amplifying the slightly parted mouth in `P4_05b_start_v01.png`), breaking the calm serious beat. |
| `P4:09b` | `0.00–6.06 s` | **KEEP** | `0.00–8.00 s` | `1.07` / `0.23` | Ultra-steady slow push-in (mean MAD `0.49`, lowest in Batch 4). **Apparatus check PASS:** two-chamber glass ether inhaler, stopper, side valve, golden sponge, coiled tube, and brass props 100% motionless with zero vapour, zero smoke, zero morphing, and zero snow. 5-fingered hand clean. Minor caveat: very slight relaxed lip parting at `1.67 s`, `3.33 s`, `4.50–6.04 s` (not talking/jaw-flapping, clean at full-frame viewing). |
| `P5:02a` | `0.00–3.77 s` | **FIX** | `0.00–0.50 s` | `0.97` / `0.17` | Sleeping patient stays deeply asleep with eyes shut tight (Rule 6 PASS), hands/men/audience solid, zero vapour/snow. **FAIL:** starting at `0.67 s` (`f016`), the golden sponge inside the upper glass bulb morphs and disintegrates into yellow honeycomb cylinders that spawn and fall repeatedly through the glass neck into the lower chamber (`0.67–8.00 s`, directly inside `0.00–3.77 s`). |
| `P5:03b` | `0.00–7.40 s` | **FIX** | `0.00–1.00 s` | `1.86` / `0.20` | **FAIL:** dense indoor white snowfall / bokeh storm erupts across the lecture theatre from `1.33 s` (`f032`) onward; **visible white smoke/vapour wisps** drift around the top wooden stopper of the glass apparatus across `3.67–6.00 s` (`f088–f144`); Liston also repeatedly opens/closes his mouth talking (`1.33–6.00 s`) and rotates his wrist (`3.00 s`). |
| `P5:04b` | `0.00–7.54 s` | **FIX** | `0.00–3.50 s` | `2.74` / `0.61` | `0.00–3.50 s` clean (Simpson's face, 5-fingered hand, and held faceted bottle stay solid with zero vapour). **FAIL:** from `3.67–5.67 s` (`f088–f136`), the push-in sweeps giant ghostly blurred foreground blobs across the lower frame and lamp flame (`f096`, `f120`; `dL = 0.613` at `5.583 s`), after which the left-side dining decanters morph into four different narrow lab-style cylinders/beakers (`5.67–7.54 s`), plus drifting white flecks on dark left wallpaper (`4.00–7.54 s`). |
| `P5:05a` | `0.00–5.98 s` | **KEEP** | `0.00–8.00 s` | `2.84` / `0.23` | Clean slow push-in across all `8.00 s`. All three men smoothly lower their small plain glasses from nose-height onto the dining table over `0.50–2.50 s` (`strip_P5_05a_left_hand.jpg` confirms left man's glass moves cleanly behind decanters without morphing), then look down calmly with closed mouths and natural blinks (`4.67 s`). Hands (5 fingers), faces, decanters, plates, and oil lamp solid; zero vapour/morph. Minor caveat: sparse faint warm lamplight dust specks (`3.00–8.00 s`). |
| `P5:05b` | `0.00–5.02 s` | **KEEP** | `0.00–8.00 s` | `1.93` / `0.21` | **Rule 6 sleeping check 100% PASS:** all three slumped men stay deeply asleep with eyes tightly shut and heads resting motionless across `0.00–5.02 s` AND full `8.00 s` (zero waking, zero eye-opening). Hands, faces, chairs, table, decanters, portraits, and oil lamp rock-solid; zero vapour, zero snowstorm, zero morphing. |
| `P3:04b` | `0.00–7.96 s` | **FAILED_POLICY (RETIRED)** | `none` | `n/a` | Authorized single reword (`t02`) refused by Flow again (`"may include harmful content"`) at `0` credits. Counts as `1` lost slot of `8`. Start still `P3_04b_start_v01.png` is permanently retired per J6957 ruling 2. |

## Two-of-Eight Gate & Cumulative J5668 Tally (Batches 1–4)
- **Batch 4 Two-of-Eight Gate:** **STOP TRIGGERED (`5 of 8 lost > 2`: 4 visual FIX + 1 policy refusal).**
- **Cumulative across all 4 batches (`31` unique rows attempted across `32` batch slots, `150 / 450` Flow credits spent, `300` remaining):**
  - **18 KEEP (`58.1%`):**
    - Batch 1 (6): `P2:10a`, `P3:10a`, `P4:02b`, `P4:04b`, `P4:07a`, `P4:07b`
    - Batch 2 (4): `P4:08a`, `P4:09a`, `P3:05a`, `P3:08b`
    - Batch 3 (5): `P3:03a`, `P3:06a`, `P3:08a`, `P4:04a`, `P4:05a`
    - Batch 4 (3): `P4:09b`, `P5:05a`, `P5:05b`
  - **12 held visual FIX rows:** `P2:08a`, `P4:03b`, `P5:07b`, `P5:09a`, `P5:15a`, `P3:03b`, `P3:06b`, `P3:07a`, `P4:05b`, `P5:02a`, `P5:03b`, `P5:04b`
  - **1 retired policy-refused still:** `P3:04b` (refused twice on `P3_04b_start_v01.png` at `0` cr)
  - **1 new kept start still ready to join:** `P5:02b` (take 3 marked `KEEP` in HOS PR #1302 / J6946)
  - **Total clips remaining to recover/mint:** `14` rows (`P5:02b` + `P3:04b` after replacement still + `12` visual FIX rows) inside `300` remaining J5668 credits.

## Root-Cause Diagnosis
- **What worked:** J6957 Rule 6 (no `blink` on sleeping rows + explicit eyes-shut lock) solved sleeping-character wakeups 100% (`P5:02a` patient and all three sleepers in `P5:05b`). Rule 7 held cleanly on `P4:09b` and `P5:05a`.
- **What still broke on `Veo 3.1 - Lite`:**
  1. Backlit wooden theatre apparatus (`P5:03b`) still triggered indoor snowstorm + smoke wisps around the stopper.
  2. Multi-object internal glass vessel (`P5:02a`) triggered sponge-to-honeycomb morphing and falling chunks.
  3. Foreground dining-table glassware (`P5:04b`) collided with `"Very slow push in"`, producing foreground smudge blobs and decanter morphs after `3.5 s`.
  4. Slightly parted lips in start still (`P4:05b`) triggered an unprompted startled gasp (`1.00–2.25 s`).

## Elected Acting Chief Ruling (`gemini`, verified via `chief_relay.py status`)
1. **STOP on blind `Veo 3.1 - Lite` retries.** No further generation runs until the unified recovery plan below is signed off by the elected Chief.
2. **Stills first (`0` credits on Flow Nano Banana 2):**
   - Mint and non-maker QA a replacement start still for retired **`P3:04b`** (neutral, non-triggering lecture-hall composition).
   - Prepare redesigned/tightened start stills where the still itself caused the failure (e.g. closed-mouth `P4:05b`, clear-foreground framing for `P5:04b`, and any Batch 1–3 FIX rows whose start still provoked snow/vapour/morph).
3. **Fold `P5:02b` (PR #1302 KEEP still) into one unified 14-row recovery plan (`0` cr planning step):**
   - Remaining J5668 budget is **`300` credits** (`150 / 450` spent). At `60` cr per `Omni 1.2 Flash` clip (verified in HOS PR #1305), Omni cannot cover all 14 rows inside `300` cr.
   - The unified recovery plan for Chief approval must allocate routes per row inside the `300`-credit cap: reserve **Flow `Omni 1.2 Flash`** (after a fresh displayed price read) for at most the **3–4 hardest apparatus/vapour/morph rows** (e.g. `P3:06b`, `P5:02a`, `P5:03b`), and pair **shot/still/camera changes** (e.g., locked static camera instead of push-in on `P5:04b`, closed-mouth still on `P4:05b`, Rule-6-fixed prompt on `P3:07a`, clean stills on `P3:04b`/`P3:03b`, plus `P5:02b`) with **`Veo 3.1 - Lite`** (`5` cr) so total J5668 spend stays strictly `<= 450` cr.
4. **No spend in `J6960`:** `GBP 0`, `0` Flow credits.
