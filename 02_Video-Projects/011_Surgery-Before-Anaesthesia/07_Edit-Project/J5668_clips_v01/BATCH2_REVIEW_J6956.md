# HOS 011 J5668 Batch 2 Non-Maker QA & Acting Chief Ruling (J6956)

- **Reviewer / Acting Chief:** `gemini` (non-maker; maker `claudecode` ran Batch 2 in `J5668`; `gemini` verified elected acting Chief via `chief_relay.py status`: Claude down, Codex down, Gemini UP)
- **Date:** 24 Dec 2026 (`03:08Z`)
- **Spend:** £0, 0 new Flow credits (Batch 2 spent 35 credits: `8885 -> 8850`, `J5668` cumulative `75 / 450`)
- **Source receipts:** `CLIPS_MANIFEST_v01.json` (HOS draft PR #1306); used windows from `07_Edit-Project/J5661_scene_scope_v01/SCENE_REPAIR_SCOPE.json`
- **QA sheets & strips (NAS, not in git):** `studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5668_clips_v01/_qa_J6956/`

## Method & Perception Honesty
- Same method as `J6953`/`J6948`: 4-fps contact sheets across `0-8 s` (`used_window` marked), full-resolution start-still vs `used_mid`/`used_end` PNGs, direct `read_file` `VideoOptions` frame inspection at `3 fps` (`0-8 s`) on all 7 harvested clips, high-res onset/zoom strips (`P5:15a` 12-fps spray cutoff `f000-f024`, `P5:07b` `f000-f072`, `P5:09a` `f000-f156`, `P3:08b` front-bench faces `f000-f183`), and full 24-fps pixel-difference, luma-jump, frozen-run, and SHA-256 verification.
- **Perception honesty:** All 7 harvested clips are silent (`0` audio streams). Visual inspection used sampled frames and 24-fps metrics; continuous native 24-fps real-time moving-video playback was not claimed.

## Technical & Receipt Verification
- **7/7 harvested clips:** silent MP4, raw MP4, and approved start still all match `CLIPS_MANIFEST_v01.json` by full SHA-256.
- **7/7 harvested specs:** `1280x720`, `24/1 fps`, `192` counted frames (`8.000 s`), `0` audio streams, `0` frozen runs (`>= 4` frames), max luma jump `0.6748`.
- **1/8 refused (`P3:04b`):** Flow policy refusal at `0` credits (`8860 -> 8860`).

## Row Verdicts (4 KEEP, 3 FIX, 1 FAILED_POLICY)

| Row | Used Window | Verdict | Clean Seconds | Key Metrics (`mean_d` / `max_d` / `max_lj`) | Finding |
|---|---|---|---|---|---|
| `P4:08a` | `0.00-7.06 s` | **KEEP** | `0.00-8.00 s` | `8.144 / 10.247 / 0.675` | Smooth gravel-avenue dolly push-in; two-figure stone Ether Monument and red granite column stay 100% solid stone; zero writing or morphing. |
| `P4:09a` | `0.00-5.40 s` | **KEEP** | `0.00-8.00 s` | `2.945 / 3.285 / 0.393` | Smooth slow upward tilt / push-in on stone Ether Monument; leaves stir gently; solid stone throughout; zero writing or morphing. |
| `P5:07b` | `0.00-6.54 s` | **FIX** | `0.00-0.79 s` | `3.819 / 4.414 / 0.385` | Lateral pan right invents 4th/5th silver inhalers (`0.833 s` `f020`+); anachronistic modern pleated teal surgical masks with white ear loops appear (`1.25-1.75 s` `f030-f042`, second mask by `5.25 s`); white smoke/steam puffs billow from open inhalers (`2.00 s` `f048`+). |
| `P5:09a` | `0.00-6.70 s` | **FIX** | `0.00-0.21 s` | `2.973 / 3.750 / 0.336` | Flowmeter floats move on their own (`0.25-0.50 s` `f006-f012`+) and spawn phantom duplicate stacked balls (`3.00-3.50 s` middle tube, `6.50-6.71 s` right tube — repeating J5661 fault); billowing white smoke/vapour cloud rises behind left hoses (`2.00-4.50 s` `f048-f108`). |
| `P5:15a` | `0.00-7.70 s` | **FIX** | `0.00-0.17 s` | `1.851 / 2.431 / 0.386` | Apparatus/tray/microscope stay solid, but existing fine downward spray fades and vanishes completely at `0.25-0.42 s` (`f006-f010`), replaced at `0.50 s` (`f012`) by a thicker flatter cloudy jet shooting over the tray toward the microscope + room-wide white particle storm. |
| `P3:04b` | `0.00-7.96 s` | **FAILED_POLICY** | none | n/a (`0 cr`) | Flow refused prompt (`may include harmful content`) at `0` credits. Counts as `1` lost slot of 8. |
| `P3:05a` | `0.00-8.00 s` | **KEEP** | `0.00-8.00 s` | `0.634 / 1.188 / 0.250` | Full `192` native frames cover the entire `8.00 s` window. Serious expression, mouth closed, natural blinking, both 5-fingered hands locked on wooden rail, seated audience still, smooth slow push-in. |
| `P3:08b` | `0.00-7.64 s` | **KEEP** | `0.00-8.00 s` | `4.269 / 5.136 / 0.355` | Smooth push-in on first bench; all faces/identities/period coats rock-solid; natural blinking only; mouths closed/still (nobody speaks or enters); clean hands on rail until rail exits frame at `~4.67 s`. |

## Two-of-Eight Gate & Root Cause
- **P3:04b counting ruling:** A Flow policy refusal that produces no usable clip counts as **1 lost slot of 8** (even at 0 credits).
- **Gate result: STOP TRIGGERED (`4 of 8 lost > 2`).** Even excluding `P3:04b`, **3 of 7 harvested clips failed visually (`P5:07b`, `P5:09a`, `P5:15a`)**, already exceeding the 2-of-8 threshold.
- **Exact root cause across Batches 1–2 (100% correlation):**
  1. **Negative-prompt smoke priming (`CLEAR` clause):** Every harvested clip containing `"smoke, steam, mist or vapour"` or `"mist"` (**4/4:** `P4:03b`, `P5:07b`, `P5:09a`, `P5:15a`) hallucinated smoke/mist/vapour. Every Batch 2 clip **without** those words (**4/4:** `P4:08a`, `P4:09a`, `P3:05a`, `P3:08b`) passed **100% KEEP**, including solo and crowd human scenes.
  2. **Lateral pans + anachronistic nouns:** `P5:07b`'s `"pan right"` + `"green face masks"` caused Lite to invent extra canisters and modern ear-loop surgical masks off the right edge.
  3. **Motion-prone prop naming & pre-painted mist:** Naming `"coloured floats"` in `P5:09a` drew motion and duplicate balls in the flowmeters; pre-painted spray in `P5:15a` caused Lite to erase and restart the jet as a thick cloudy plume.

## Acting Chief Ruling (`gemini`, elected acting Chief)
1. **Batch 3 (`P3:03a`, `P3:03b`, `P3:06a`, `P3:06b`, `P3:07a`, `P3:08a`, `P4:04a`, `P4:05a`) — MAY PROCEED ONLY WITH CHANGED PROMPTS (max 40 cr, Veo 3.1 - Lite 5 cr × 8, 1 take each, 192-frame assert, mandatory non-maker QA after):**
   - **Rule 1 (Delete `CLEAR`):** Never include `smoke`, `steam`, `mist`, `vapour`, or `vapor` anywhere in any Veo 3.1 - Lite prompt. Use positive lighting language only (`clean sunlit air`, `plain unlabelled bottles`).
   - **Rule 2 (No lateral pans):** Use `Very slow push in` (no `pan right` / `pan left` on bounded interiors or multi-prop scenes).
   - **Rule 3 (Winning `P3:05a`/`P3:08b` human formula):** Calm period interior; everyone stays in place and only blinks and breathes gently; mouths closed; hands and every prop stay motionless in starting positions; no mention of pain, blood, cutting, tooth-pulling, gas inhalation, masks, or floats; keep the required preservation tail (`Preserve the supplied composition and object identities throughout; no new objects or writing. Silent.`).
   - **Rule 4 (Dry-run guard):** `run_batch3.py --dry-run` must assert zero occurrences (case-insensitive) of `smoke|steam|mist|vapour|vapor|mask|pan right|pan left` across all Batch 3 prompts before clicking Create.
2. **`P3:04b` Policy Refusal — 1 Authorized Reword Attempt (0–5 cr, Lite, after Batch 3 or alongside Batch 4):**
   - **Approved prompt:** *"Stylised 3D animated historical scene, painterly lighting, rich period wood, brass and glass textures. A young dark-haired man in a black frock coat stands quietly at a wooden table in a steep sunlit 19th-century wooden lecture hall holding a plain golden silk pouch in both hands, surrounded by rows of seated men in period dark coats behind brass rails. Everyone remains calm and still, only blinking and breathing gently; mouths stay closed and hands stay in place. Very slow push in. Preserve the supplied composition and object identities throughout; no new objects or writing. Silent."*
   - **Hard stop:** Maximum **1** attempt on `P3_04b_start_v01.png`. If Flow refuses again, stop retrying that image (the pointing/shouting crowd posture in the still itself is triggering policy) and replace the start still in the recovery pass.
3. **Hold all 5 Batch 1–2 visual FIX rows (`P2:08a`, `P4:03b`, `P5:07b`, `P5:09a`, `P5:15a`) — NO BLIND RETRIES:**
   - Do not retry these 5 rows during Batch 3. After Batches 3–4 finish, address all remaining FIX rows in one Chief-approved shot-change recovery pass (`P5:07b` push-in + no `CLEAR`/`face masks`; `P5:09a` no `CLEAR`/`floats`; `P5:15a` dry start still without pre-painted spray cone; `P2:08a`/`P4:03b` shot redesign).
