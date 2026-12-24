# HOS 011 J6957: Non-maker QA of J5668 Batch 3 (5 KEEP, 3 FIX) + Acting Chief Ruling

- **Film:** HOS `011_Surgery-Before-Anaesthesia`
- **Job:** `J6957` (ref `J5668`, batch 3 of 8)
- **Reviewer:** `gemini` (non-maker; maker of all 8 Batch 3 clips is `claudecode`; `gemini` is also elected Acting Chief per Ben 24 Nov 2026 succession, confirmed via `chief_relay.py status`: Claude down, Codex down, Gemini UP)
- **Date (UTC):** `2026-12-24T03:45Z`
- **Spend:** `GBP 0`, `0` new credits in `J6957` (Batch 3 spent `40` Flow credits, `8850 -> 8810`, `5` cr × `8`, J5668 cumulative `115 / 450`)
- **Receipts verified:** `8/8` harvested clips match `CLIPS_MANIFEST_v01.json` and HOS PR #1308 `BATCH3_SUMMARY_v01.json` (`silent_sha256`, `raw_sha256`, `start_still_sha256`), all `1280x720`, `24/1 fps`, `192` counted frames (`8.00 s`), `0` audio streams, `0` frozen runs (`>= 4` frames), `0` forbidden tokens in prompts.

## Perception Honesty
- **Moving video perceived:** `false` (sampled frames only — `read_file` `VideoOptions` at `3 fps` across `0–8 s`, `4-fps` contact sheets across `0–8 s` with `used_window` highlighted, full-resolution `f000`/`used_mid`/`used_end` PNGs, 1:1 high-resolution detail zoom grids on all 8 clips, consecutive native `24-fps` frames `f056–f067` on `P3:06a`, plus full `24-fps` pixel-diff and luma-jump metrics). Continuous native `24-fps` real-time playback was not claimed.
- **Audio perceived:** `false` (all 8 clips are silent, `0` audio streams).

## Batch 3 Verdicts (5 KEEP, 3 FIX)

| Row | Used Window | Verdict | Clean Seconds | Key Metrics (`used` max MAD / max dL) | Finding |
|---|---|---|---|---|---|
| `P3:03a` | `0.00–5.90 s` | **KEEP** | `0.00–8.00 s` | `1.50` / `0.24` | Smooth slow push-in; both men, hands, pouch, single forceps, and blank cabinet bottles rock-solid; zero snow, smoke, or writing. |
| `P3:03b` | `0.00–4.58 s` | **FIX** | `0.00–0.50 s` | `1.89` / `0.28` | Dense indoor white snowfall / circular bokeh storm fills the shadowed office from `0.75 s` (`f018`) onward (clashing starkly with adjacent crystal-clear `P3:03a`); standing man dips head toward waist `0.75–1.50 s`; seated man closes open-mouth expression right at `4.50 s` (`f108`) inside used window (and phantom 2nd forceps in unused tail `7.00–7.96 s`). |
| `P3:06a` | `0.00–5.21 s` | **KEEP** | `0.00–8.00 s` | `2.63` / `0.33` | Smooth slow push-in; Morton, both 5-fingered hands, two-necked glass globe + sponges, doorway, and stair rails rock-solid; zero smoke/snow/writing. Consecutive native 24-fps proof around `2.605 s` below confirms zero translucent table morph or dissolve. |
| `P3:06b` | `0.00–7.08 s` | **FIX** | `0.00–0.50 s` | `2.53` / `0.23` | **Visible billowing white smoke/vapour plumes rise directly out of the open top neck of the glass ether globe** from `0.75 s` (`f018`) through `7.08 s` (`f170`, thick drifting clouds `2.25–7.08 s`), falsely showing invisible ether vapour as visible smoke, plus heavy indoor white snow/particle storm across the theatre. |
| `P3:07a` | `0.00–5.11 s` | **FIX** | `0.00–2.17 s` | `1.48` / `0.13` | **Anaesthetised young man (Abbott) wakes up, opens both eyes wide, and stares up at the Explorer** across `2.25–3.75 s` (`f054–f090`, closing again `4.00–4.50 s`) inside `0.00–5.11 s`, while Explorer looks up from watch — breaks sleeping-patient beat. Caused by prompt self-contradiction (`eyes closed` + `Everyone ... only blinks`). |
| `P3:08a` | `0.00–6.78 s` | **KEEP** | `0.00–8.00 s` | `1.35` / `0.21` | Ultra-steady slow push-in; white-haired Warren holds both clean 5-fingered hands at adult Abbott's neck (zero gore, period frock coat); Abbott stays deeply asleep with eyes shut tight across all `8.00 s`; audience rock-solid; only faint sparse backlit motes in top window beam. |
| `P4:04a` | `0.00–7.30 s` | **KEEP** | `0.00–8.00 s` | `1.79` / `0.24` | Smooth slow push-in; **pen check PASS** — both hands and quill pen stay 100% motionless on blank paper across `0.00–7.30 s` (zero self-writing, zero ink marks, zero pseudo-writing); calm thoughtful gaze shift with closed mouth; inkwells, candle, books solid; faint window dust motes comparable to Batch 1 KEEPs. |
| `P4:05a` | `0.00–5.00 s` | **KEEP** | `0.00–8.00 s` | `2.87` / `0.37` | Smooth continuous push-in (resolves old `3.0–3.5 s` camera jump and document writing); 5-fingered gloved hand, blank papers, two-necked glass globe + sponges, wax-sealed scroll, inkpot, and marble table 100% solid with zero smoke/vapour from globe. Caveat: backlit window dust motes (present in approved start still `P4_05a_start_v01.png`) animate more busily than in `P4:04b`/`P4:04a`, but all foreground subjects and apparatus remain clean. |

## `P3:06a` Consecutive Native-Frame Evidence Around `2.605 s` (J5661 / J5668 Requirement)
Inspected all 19 consecutive native `24-fps` frames `f054` (`2.2500 s`) through `f072` (`3.0000 s`) numerically and visually (`_qa_J6957/P3_06a_native_around_2p605s.jpg` covering `f056–f067`, plus 1:1 zoom on `f000`, `f036`, `f062`, `f063`, `f096`, `f125`). Timestamp `2.605 s` falls directly between `f062` (`2.5833 s`) and `f063` (`2.6250 s`). Smooth monotonic push-in with **zero** translucent superposed table geometry and **zero** internal dissolve:

| Frame | Timestamp | Mean Luma | MAD vs Prev | Luma Jump (`dL`) |
|---|---|---|---|---|
| `f054` | `2.2500 s` | `66.336` | `2.0154` | `0.0730` |
| `f055` | `2.2917 s` | `66.575` | `2.2137` | `0.2391` |
| `f056` | `2.3333 s` | `66.653` | `2.2716` | `0.0772` |
| `f057` | `2.3750 s` | `66.980` | `2.1617` | `0.3279` |
| `f058` | `2.4167 s` | `67.061` | `2.1683` | `0.0803` |
| `f059` | `2.4583 s` | `67.215` | `2.3084` | `0.1539` |
| `f060` | `2.5000 s` | `67.212` | `2.5183` | `0.0026` |
| `f061` | `2.5417 s` | `67.463` | `2.4849` | `0.2506` |
| `f062` | `2.5833 s` | `67.483` | `2.4458` | `0.0199` |
| `f063` | `2.6250 s` | `67.660` | `2.4568` | `0.1775` |
| `f064` | `2.6667 s` | `67.682` | `2.6298` | `0.0221` |
| `f065` | `2.7083 s` | `67.889` | `2.4269` | `0.2065` |
| `f066` | `2.7500 s` | `67.875` | `2.1747` | `0.0138` |
| `f067` | `2.7917 s` | `67.972` | `2.0166` | `0.0973` |
| `f068` | `2.8333 s` | `67.902` | `1.9642` | `0.0704` |
| `f069` | `2.8750 s` | `68.110` | `1.8863` | `0.2080` |
| `f070` | `2.9167 s` | `68.108` | `1.7466` | `0.0020` |
| `f071` | `2.9583 s` | `68.243` | `1.6838` | `0.1349` |
| `f072` | `3.0000 s` | `68.227` | `1.7901` | `0.0159` |

## Two-of-Eight Gate & Root-Cause Diagnosis
- **STOP TRIGGERED (`3 of 8 lost > 2`: `P3:03b`, `P3:06b`, `P3:07a`).**
- **Cumulative Batches 1–3 (`24` slots, `115/450` cr):** `15 KEEP`, `8 visual FIX` (`P2:08a`, `P4:03b`, `P5:07b`, `P5:09a`, `P5:15a`, `P3:03b`, `P3:06b`, `P3:07a`), `1 policy refusal` (`P3:04b`, `0` cr).
- **Root causes identified in Batch 3:**
  1. **Sleeping-character prompt bug (`P3:07a`):** Writing `"rests in a red chair with eyes closed"` followed by `"Everyone stays in place and only blinks"` directly caused Veo 3.1 - Lite to wake Abbott up. This would immediately break Batch 4's `P5:05b` (slumped/sleeping men) if left unchanged.
  2. **Visual open-vessel priming + `"clean sunlit air"` (`P3:06b`):** Even with 0 smoke tokens, an open-necked glass globe held beside a patient's face + `"clean sunlit air"` caused Lite to emit thick billowing white vapour plumes out of the top neck (`0.75–7.08 s`) plus heavy white snow flecks. By contrast, `P3:06a` (same globe held at chest, NO `"clean sunlit air"`) produced zero vapour and zero snow.
  3. **`"clean sunlit air"` / sunlit atmosphere snow priming (`P3:03b`, `P3:06b`, `P4:05a`):** Removing atmosphere/air cues eliminates indoor snowstorms on Lite.
  4. **Mid-action start still instability (`P3:03b`):** Mid-gasp open mouth + leaning dentist caused Lite to try resolving the gesture (head dip, mouth close, phantom 2nd forceps in tail), unlike calm resting `P3:03a` in the same room.

## Acting Chief Ruling (`gemini`)
1. **Batch 4 (`P4:05b`, `P4:09b`, `P5:02a`, `P5:03b`, `P5:04b`, `P5:05a`, `P5:05b`) + the 1 authorized `P3:04b` reword (8 slots, max 40 cr on `Veo 3.1 - Lite`, 5 cr × 8, 1 take each, 192-frame assert, mandatory non-maker QA after; J5668 total ≤ `155/450` cr) — MAY PROCEED ONLY WITH 3 ADDITIONAL MANDATORY PROMPT RULES (Rules 5–7 + Rule 4b) ON TOP OF J6956 RULES 1–4:**
   - **Rule 5 (Delete `"clean sunlit air"` / `"air"`):** Never include `"clean sunlit air"`, `"clean air"`, or air/atmosphere phrasing in any Batch 4 prompt; describe warm indoor daylight on wood/objects only.
   - **Rule 6 (Sleeping/slumped characters — `P5:05b`):** Never include `"Everyone ... blinks"` in any shot with sleeping/slumped characters. For `P5:05b`, write explicitly: *"The slumped men stay deeply asleep with eyes tightly shut and heads resting motionless; no one opens their eyes or wakes."*
   - **Rule 7 (Open-vessel / apparatus rows — `P4:09b`, `P5:02a`, `P5:04b`, `P5:05a`):** Keep prompts strictly to static period-portrait framing with plain solid still glass/brass vessels; zero mention of holding to a face, pouring, smelling, open necks, or air. If Batch 4 loses `> 2` of `8` (especially vapour on open vessels), stop Lite on apparatus/face shots and route recovery to Flow `Omni 1.2 Flash` (720p, `--allow-omni`, after displayed price read) or redesigned stills.
   - **Rule 4b (Extended dry-run guard):** `run_batch4.py --dry-run` must assert zero occurrences (case-insensitive) of `smoke|steam|mist|vapour|vapor|mask|pan right|pan left|pain|blood|cut|tooth|gas|inhal|float|dental|sunlit air|clean air` across all Batch 4 prompts, **and** assert `blink` is absent from `P5:05b`.
2. **`P3:04b` Reword:** Keep the J6956 limit of **1** Lite attempt (`0–5` cr, neutral prompt from `BATCH2_REVIEW_J6956.md`, counted inside the 8-slot / 40-cr Batch 4 cap). If Flow refuses again, stop retrying `P3_04b_start_v01.png` and replace the start still in recovery.
3. **Hold all 8 visual FIX rows (`P2:08a`, `P4:03b`, `P5:07b`, `P5:09a`, `P5:15a`, `P3:03b`, `P3:06b`, `P3:07a`) — NO BLIND RETRIES:** Do not retry any of them during Batch 4. After Batch 4 QA (and `P5:02b` still joins), resolve all remaining FIX rows in one unified Chief-approved shot-change / `Omni 1.2 Flash` recovery pass.
