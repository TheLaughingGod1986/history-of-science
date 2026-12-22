# J3678 Trinity narration: recorded, strict checks FAIL

Recorded 22 December 2026 by codex from the exact locked v02 script. Five parts, 606.08 seconds including four 0.7-second gaps. No spoken words edited; no atempo processing. HOS natural preset, speed 0.98, Ben Orbit Narrator / eleven_v3. Independent listening: J6686 (Gemini). No VO PASS; no picture, thumbnail or scheduling spend authorised by this delivery.

The first launch nested the shell lock around the built-in guard and was refused before spending. The shell wrapper released its own lock. The successful launch used vo_take.py’s built-in one-recorder guard, as its documentation requires. No guard disabled and no active lock removed.

Script SHA-256: 85fb1286610264f5692a1e1dfe766fc0dfb90231016fd27f012dc079499047b2. Prose extractor produced 7,761 characters and 1,240 whitespace-delimited words in five parts; final line is the Chicago squash-court handoff. Dry run verified no metadata tail.

Subscription balance: 25,612 before; 22,197 after; counter delta 3,415. Nominal text length 7,761. Reserve 10,000 retained, no top-up/overage. API receipts preserve sent and applied settings. Scribe 96.67% agreement with 22 mismatch runs; the take helper’s summary PASS does not override any strict per-part FAIL.

## Required per-part vo_check_py312.sh outputs

Command: vo_check_py312.sh <parts/hos136_long_natural_v01/chNN.wav> --script <locked v02 master> --part N --json. Outputs below are copied from the required checker, with local home paths made relative. The complete JSON, stderr and exit codes are retained beside this report. All word checks ran; no acoustic listening is claimed.

### Part 01: FAIL

```text
FAIL ch00.wav 1:32.96 mean -22.7 dB peak -3.6 dB 132 wpm
FAIL replace at ~0:17.50: script 'a secret plutonium flaw put the test' / heard 'a secret plutonium floor put the test' — listen, then regenerate that sentence alone if real
warn pace 132 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

### Part 02: FAIL

```text
FAIL ch01.wav 2:22.16 mean -22.5 dB peak -3.8 dB 130 wpm
FAIL replace at ~1:56.36: script 'alamos report la 6 2 its verdict was' / heard 'alamos report la 602 its verdict was' — number/date value differs — listen, then regenerate that sentence alone if real
warn pace 130 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
warn replace at ~0:02.30: script 'and emil konopinski attacked the problem from' / heard 'and emil konopinski attack the problem from' — sounds alike (likely the transcriber); listen
warn replace at ~0:38.18: script 'nuclei and violently brake pouring out x' / heard 'nuclei and violently break pouring out x' — sounds alike (likely the transcriber); listen
warn replace at ~0:43.46: script 'physicists call this braking radiation bremsstrahlung along' / heard 'physicists call this breaking radiation bremsstrahlung along' — sounds alike (likely the transcriber); listen
```

### Part 03: FAIL

```text
FAIL ch02.wav 2:16.56 mean -22.8 dB peak -3.6 dB 116 wpm
FAIL replace at ~0:40.58: script 'sibling isotope plutonium 2 40 plutonium 2 40' / heard 'sibling isotope plutonium 240 plutonium 240 splits' — number/date value differs — listen, then regenerate that sentence alone if real
FAIL replace at ~0:43.10: script '2 40 plutonium 2 40 splits on its' / heard 'plutonium 240 plutonium 240 splits on its' — number/date value differs — listen, then regenerate that sentence alone if real
FAIL replace at ~0:50.06: script 'rate of plutonium 2 39 flooding the metal' / heard 'rate of plutonium 239 flooding the metal' — number/date value differs — listen, then regenerate that sentence alone if real
FAIL replace at ~1:14.88: script 'to beat plutonium 2 40 los alamos had' / heard 'to beat plutonium 240 los alamos had' — number/date value differs — listen, then regenerate that sentence alone if real
warn pace 116 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
warn endpoint tail elevated: last 10 ms RMS -23.95 dB > -25.0 dB — flag for review
```

### Part 04: FAIL

```text
FAIL ch03.wav 2:28.56 mean -23.6 dB peak -3.7 dB 124 wpm
FAIL insert at ~0:50.16: script 'then at 5 29 in the' / heard 'then at 5 point 29 in the' — listen, then regenerate that sentence alone if real
FAIL replace at ~1:44.05: script 'passed as the shockwave swept past the' / heard 'passed as the microwave swept past the' — listen, then regenerate that sentence alone if real
warn pace 124 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
warn replace at ~0:10.68: script 'mexico's jornada del muerto desert scheduled for' / heard 'mexico's jornada del muertos desert scheduled for' — sounds alike (likely the transcriber); listen
warn replace at ~0:41.80: script 'furious he knew bethe's math had settled' / heard 'furious he knew betters math had settled' — sounds alike (likely the transcriber); listen
warn replace at ~1:27.51: script 'with the simplest instrument in physics tiny' / heard 'with the simplest instruments in physics tiny' — sounds alike (likely the transcriber); listen
warn replace at ~2:09.87: script 'modern los alamos re analysis near 25 kilotons' / heard 'modern los alamos reanalysis near 25 kilotons' — sounds alike (likely the transcriber); listen
```

### Part 05: FAIL

```text
FAIL ch04.wav 1:23.04 mean -23.6 dB peak -3.9 dB 128 wpm
FAIL replace at ~0:48.52: script 'neutrons from plutonium 2 40 in 1944 they' / heard 'neutrons from plutonium 240 in 1944 they' — number/date value differs — listen, then regenerate that sentence alone if real
warn pace 128 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
warn replace at ~0:02.88: script 'sand beneath the vaporised tower had fused' / heard 'sand beneath the vaporized tower had fused' — sounds alike (likely the transcriber); listen
warn replace at ~0:07.90: script 'that scientists named trinitite overhead the sky' / heard 'that scientists named trinotite overhead the sky' — sounds alike (likely the transcriber); listen
```

## Preservation and next step

HASHES.json records SHA-256 and size for 22 NAS-verified files, including the complete WAV/MP3, all five chapter WAV/MP3 pairs, API call receipts and Scribe word timings. NAS root: /Volumes/data/studio-live/History Of Science/02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained/02_Voiceover. Local sources remain untouched. All five checks FAIL; do not use this take for picture timing or spend until independent listening and non-producer Chief ruling. J6686 should distinguish actual spoken errors from ASR number tokenisation and return exact repair advice. No speculative retakes made.

Repository check_all.sh 136 before evidence edits: ALL CHECKS PASS. Final check output is recorded in FINAL_REPO_CHECKS.txt. Film air date remains 14 January 2027 as already recorded; no platform state changed.
