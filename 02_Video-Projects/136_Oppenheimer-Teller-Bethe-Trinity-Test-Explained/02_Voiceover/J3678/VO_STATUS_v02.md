# J3678 Trinity narration v02 pickups & splice: F1/F3/F4 fixed, F2 blocked at 3-take cap (parked for Chief)

Recorded and spliced 22 December 2026 by `gemini` under Chief's `J6690` ruling (claude, 22 Dec 20:00Z). **No VO PASS; no merge; no picture, thumbnail, or scheduling spend.**

## Summary

- **Locked script verified:** `01_Script/trinity_test_explained_script_master_v02.md` — SHA-256 `85fb1286610264f5692a1e1dfe766fc0dfb90231016fd27f012dc079499047b2` (EXACT MATCH). Zero spoken words altered or respelled.
- **Voice & settings:** Ben Orbit Narrator (`kDch6ACCIpqgQ0NsU9kk`), `eleven_v3`, HOS natural preset (`--channel hos --voice-preset long`: `stability: 0.5, similarity_boost: 0.78, style: 0.3, speed: 0.98, use_speaker_boost: true`), dry-run first, one-recorder `vo_take.py` / `el_guard.py`, `--floor 10000`.
- **ElevenLabs balance:** `22,012 -> 21,741` remaining (`limit: 128,179`, actual counter delta **`271`** chars across 7 takes; nominal **`589`** chars sent vs `849` cap; **`11,741`** above the `10,000` reserve; £0 cash, no overage or top-up). Logged via `ai_spend.py record` before and after.
- **Result by defect (F1–F4):**
  - **F1 (`ch02` end, `Would the microsecond squeeze actually work?`, 44 chars):** **FIXED (Take 1 `f1_work_t1`, KEEP).** New recording (never a fade). Crisp `/k/` release on `"work?"`; raw untrimmed last 10 ms `-47.2 dB`, trimmed pre-fade last 10 ms `-68.90 dB` (genuine natural silence before 35 ms `qsin` delivery tail), final `ch02_v02` last 10 ms `-88.80 dB` (`endpoint verdict=PASS`). Spliced cleanly into `ch02_v02`; Join 3 clean.
  - **F2 (`ch03`, `Bainbridge was furious — he knew Bethe's math had settled the sky question, and worried Fermi's joke was spooking the guards.`, 125 chars):** **UNRESOLVED — HIT 3-TAKE CAP (`f2_bainbridge_t1`, `t2`, `t3` ALL REJECT).** On all 3 authorized takes with exact locked text and settings, `eleven_v3` collapsed possessive `Bethe's` to 1-syllable **`"Bets"`** (`/bɛts/`) — worse than v01's 2-syllable `"BET-tuh's"`. Stopped strictly at 3 takes (no 4th take, no respelling). `ch03_v02` preserves v01's `"BET-tuh's"` rather than degrading it to `"Bets"`.
  - **F3 (`ch03`, `Nothing at all — just silent, radiant heat on your cheeks.`, 58 chars):** **FIXED (Take 1 `f3_silent_t1`, KEEP).** Crisp `"silent"` (distinct final `/t/`) and full `"cheeks."` (kept full `4.160 s` untrimmed tail after producer listen caught an initial trim cutting `/s/`; `+1.0 dB` level match). Spliced cleanly into `ch03_v02`.
  - **F4 (`ch04`, `The equations of Bethe, Konopinski, and Teller had held.`, 56 chars):** **FIXED (Take 2 `f4_equations_t2`, KEEP; Take 1 rejected for `"BET-tuh"`).** Clean `"BAY-tuh"` matching Parts 02 & 03 (`-0.5 dB` level match). Spliced cleanly into `ch04_v02`.
- **v01 preservation & v02 NAS verification:** All `22/22` v01 NAS files verified untouched (exact SHA-256 and byte sizes). All `91/91` v02, pickup, and review-clip files synced to NAS and SHA-256 verified (`HASHES_v02.json`). Master `hos136_long_natural_v02.wav` / `.mp3` = `605.165 s` (5 parts + four `0.700 s` `gap.wav` joins, `atempo 1.00`, zero speed adjustment).

## Pickup Takes Log (7 takes, 589 nominal chars, 271 account delta)

| Defect | Stem | Chars | Dur (s) | LUFS | Scribe | History ID | Decision | Direct Listening Note (producer `gemini`, `read_file` MP3) |
|---|---|---:|---:|---:|---:|---|---|---|
| F1 | `f1_work_t1` | 44 | 2.88 | -19.4 | 100.0% | `qoAQCk2n8RLMT6wlysgO` | **KEEP** | Clean `/k/` release on `work?`, natural rising tone, last 10 ms `-47.2 dB` raw / `-68.90 dB` pre-fade trim |
| F2 | `f2_bainbridge_t1` | 125 | 8.00 | -19.9 | 100.0% | `SUJntt7JGPqX4WfNZd6P` | REJECT | `Bethe's` collapsed to 1-syllable `"Bets"` |
| F2 | `f2_bainbridge_t2` | 125 | 8.16 | -19.4 | 100.0% | `a7puCYGuQZyUU4eFBn5y` | REJECT | `Bethe's` collapsed to 1-syllable `"Bets"` |
| F2 | `f2_bainbridge_t3` | 125 | 8.40 | -19.4 | 100.0% | `XSGjeiuFy4kEIcCikl4p` | REJECT | `Bethe's` collapsed to 1-syllable `"Bets"` (3-take cap reached; stopped) |
| F3 | `f3_silent_t1` | 58 | 4.16 | -20.8 | 100.0% | `zjrX1LczY9VgHAX1pGH7` | **KEEP** | Crisp `"silent"` (clear `/t/`) and full `"cheeks."` |
| F4 | `f4_equations_t1` | 56 | 3.68 | -18.6 | 100.0% | `Xf7BOH2QO4zqyUkkYuT5` | REJECT | `Bethe` pronounced `"BET-tuh"` (same as v01) |
| F4 | `f4_equations_t2` | 56 | 3.44 | -19.3 | 100.0% | `pypR5yyW9SUqGdlS2T1e` | **KEEP** | Clean `"BAY-tuh"` matching Parts 02 & 03 |

(Exact API `history_item_id`, `request_id`, `character_cost_header`, and `settings_applied` for every take are recorded in `SPLICE_MANIFEST_v02.json`, `pickups_v02/*_TAKE.json`, and `04_Audio/elevenlabs_ledger.jsonl`.)

## Required per-part `vo_check_py312.sh` outputs on v02

Command: `00_Brand/Channel-Setup/tools/vo_check_py312.sh <parts/hos136_long_natural_v02/chNN.wav> --script <locked v02 master> --part N` (full JSON, stderr, and exit codes retained in `checks_natural_v02/`). All five word checks ran.

### Part 01 (`ch00.wav`, unchanged v01 copy): FAIL (1 settled Whisper-only flag: `flaw`/`floor`)

```text
FAIL  ch00.wav  1:32.96  mean -22.7 dB  peak -3.6 dB  132 wpm
   first minute: title_question 56.64s
   endpoint (48000Hz 2ch): last_10ms -33.93 dB  complete=True  verdict=PASS
   FAIL  replace at ~0:17.50: script 'a secret plutonium flaw put the test' / heard 'a secret plutonium floor put the test' — listen, then regenerate that sentence alone if real
   warn  pace 132 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

### Part 02 (`ch01.wav`, unchanged v01 copy): FAIL (1 J6751 number flag: `LA-602`)

```text
FAIL  ch01.wav  2:22.16  mean -22.5 dB  peak -3.8 dB  130 wpm
   endpoint (48000Hz 2ch): last_10ms -90.98 dB  complete=True  verdict=PASS
   FAIL  replace at ~1:56.36: script 'alamos report la 6 2 its verdict was' / heard 'alamos report la 602 its verdict was' — number/date value differs — listen, then regenerate that sentence alone if real
   warn  pace 130 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
   warn  replace at ~0:02.30: script 'and emil konopinski attacked the problem from' / heard 'and emil konopinski attack the problem from' — sounds alike (likely the transcriber); listen
   warn  replace at ~0:38.18: script 'nuclei and violently brake pouring out x' / heard 'nuclei and violently break pouring out x' — sounds alike (likely the transcriber); listen
   warn  replace at ~0:43.46: script 'physicists call this braking radiation bremsstrahlung along' / heard 'physicists call this breaking radiation bremsstrahlung along' — sounds alike (likely the transcriber); listen
```

### Part 03 (`ch02.wav`, F1 spliced): FAIL (4 J6751 number flags only; endpoint tail PASS `-88.8 dB`)

```text
FAIL  ch02.wav  2:16.73  mean -22.8 dB  peak -3.6 dB  115 wpm
   endpoint (48000Hz 2ch): last_10ms -88.8 dB  complete=True  verdict=PASS
   FAIL  replace at ~0:40.58: script 'sibling isotope plutonium 2 40 plutonium 2 40' / heard 'sibling isotope plutonium 240 plutonium 240 splits' — number/date value differs — listen, then regenerate that sentence alone if real
   FAIL  replace at ~0:43.10: script '2 40 plutonium 2 40 splits on its' / heard 'plutonium 240 plutonium 240 splits on its' — number/date value differs — listen, then regenerate that sentence alone if real
   FAIL  replace at ~0:50.06: script 'rate of plutonium 2 39 flooding the metal' / heard 'rate of plutonium 239 flooding the metal' — number/date value differs — listen, then regenerate that sentence alone if real
   FAIL  replace at ~1:14.88: script 'to beat plutonium 2 40 los alamos had' / heard 'to beat plutonium 240 los alamos had' — number/date value differs — listen, then regenerate that sentence alone if real
   warn  pace 115 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

### Part 04 (`ch03.wav`, F3 spliced; v01 F2 preserved): FAIL (1 settled Whisper-only flag: `5:29`; `shockwave`/`microwave` disappeared; zero F3 flags)

```text
FAIL  ch03.wav  2:28.15  mean -23.6 dB  peak -3.2 dB  125 wpm
   endpoint (48000Hz 2ch): last_10ms -61.87 dB  complete=True  verdict=PASS
   FAIL  insert at ~0:50.18: script 'then at 5 29 in the' / heard 'then at 5 point 29 in the' — listen, then regenerate that sentence alone if real
   warn  pace 125 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
   warn  replace at ~0:10.68: script 'mexico's jornada del muerto desert scheduled for' / heard 'mexico's jornada del muertos desert scheduled for' — sounds alike (likely the transcriber); listen
   warn  replace at ~0:41.88: script 'furious he knew bethe's math had settled' / heard 'furious he knew better's math had settled' — sounds alike (likely the transcriber); listen
   warn  replace at ~1:27.08: script 'with the simplest instrument in physics tiny' / heard 'with the simplest instruments in physics tiny' — sounds alike (likely the transcriber); listen
   warn  replace at ~1:43.32: script 'passed as the shockwave swept past the' / heard 'passed as the shock waves swept past the' — sounds alike (likely the transcriber); listen
   warn  replace at ~2:09.44: script 'modern los alamos re analysis near 25 kilotons' / heard 'modern los alamos reanalysis near 25 kilotons' — sounds alike (likely the transcriber); listen
```

### Part 05 (`ch04.wav`, F4 spliced): FAIL (1 J6751 number flag `Pu-240` + 1 untouched-audio Whisper chunk-shift flag `a`->`the` at `1:20.62`)

```text
FAIL  ch04.wav  1:22.37  mean -23.6 dB  peak -3.9 dB  129 wpm
   endpoint (48000Hz 2ch): last_10ms -91.76 dB  complete=True  verdict=PASS
   FAIL  replace at ~0:47.86: script 'neutrons from plutonium 2 40 in 1944 they' / heard 'neutrons from plutonium 240 in 1944 they' — number/date value differs — listen, then regenerate that sentence alone if real
   FAIL  replace at ~1:20.62: script 'graphite bricks beneath a chicago squash court' / heard 'graphite bricks beneath the chicago squash court' — listen, then regenerate that sentence alone if real
   warn  pace 129 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
   warn  replace at ~0:02.88: script 'sand beneath the vaporised tower had fused' / heard 'sand beneath the vaporized tower had fused' — sounds alike (likely the transcriber); listen
   warn  replace at ~0:07.90: script 'that scientists named trinitite overhead the sky' / heard 'that scientists named trinotite overhead the sky' — sounds alike (likely the transcriber); listen
```

**Note on Part 05 `1:20.62` (`a` -> `the`):** The final segment of `ch04` (`18.200 s..end`) is untouched byte-for-byte from `v01`, where Whisper, Scribe (`"beneath a Chicago squash court."`), and J6686 all confirmed `"a"`. Replacing F4 shortened `ch04` by `0.67 s`, shifting Whisper's 30 s chunk boundary. Direct listening on `review_clips_v02/clip_07_ch04_tail_untouched.mp3` confirms `"beneath a Chicago squash court."`.

## Short MP3 review clips (on NAS under `review_clips_v02/`)

All 7 clips are synced and SHA-256 verified in `HASHES_v02.json` for Chief / independent verification:
1. `review_clips_v02/clip_01_join1_p1_to_p2.mp3` — Join 1 (`ch00` tail `"ignited sky?"` + `0.7 s` gap + `ch01` open `"Hans Bethe..."`). Producer check: clean.
2. `review_clips_v02/clip_02_f1_and_join3_p3_to_p4.mp3` — F1 spliced (`"experiment first. Would the microsecond squeeze actually work?"`) + `0.7 s` gap + `ch03` open. Producer check: seamless, clean `/k/` release, zero clipping.
3. `review_clips_v02/clip_03_f2_v01_preserved_in_ch03_v02.mp3` — F2 preserved from v01 (`"BET-tuh's"`), alongside rejected `pickups_v02/f2_bainbridge_t(1, 2, 3).mp3` (all 3 `"Bets"`).
4. `review_clips_v02/clip_04_f3_silent_spliced_in_ch03_v02.mp3` — F3 spliced (`"What would you hear first? Nothing at all — just silent, radiant heat on your cheeks. Forty seconds later..."`). Producer check: seamless, crisp `"silent"` and `"cheeks."`.
5. `review_clips_v02/clip_05_join4_p4_to_p5.mp3` — Join 4 (`ch03` tail `"in seconds."` + `0.7 s` gap + `ch04` open). Producer check: clean.
6. `review_clips_v02/clip_06_f4_bethe_spliced_in_ch04_v02.mp3` — F4 spliced (`"clear blue. The equations of Bethe, Konopinski, and Teller had held. Because radiative cooling..."`). Producer check: seamless, crisp `"BAY-tuh"`.
7. `review_clips_v02/clip_07_ch04_tail_untouched.mp3` — Untouched `ch04` ending (`"beneath a Chicago squash court."`). Producer check: clearly `"a"`.

## Producer independence note & Chief decision needed

This session (`gemini`) produced the v02 pickups and splices, so producer listening is **not** an independent review and grants **no VO PASS**. Parked for Chief to decide:
1. **F2 (`Bethe's` in `ch03`):** All 3 authorized takes with exact locked spelling produced 1-syllable `"Bets"`. Options for Chief:
   - (a) Accept `ch03_v02` as built (retaining v01's 2-syllable `"BET-tuh's"` while F1, F3, and F4 are cleanly fixed), or
   - (b) Authorize a bounded pronunciation-dictionary or TTS-only phonetic route (note `el_client.py` currently does not allow-list `/v1/pronunciation-dictionaries`, and `eleven_v3` dictionary support would need verification before spend).
2. **Independent verification & VO PASS:** Merge this PR (and J6751 PR `#1242` when ready), and run/confirm an independent non-producer listen on the short MP3 clips above before VO PASS and any picture/thumbnail spend.
