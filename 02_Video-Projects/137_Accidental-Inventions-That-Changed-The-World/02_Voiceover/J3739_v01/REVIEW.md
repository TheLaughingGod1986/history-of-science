# J3739 voice evidence review — 12 December 2026

Codex covering. Existing batch completed; no new generation or credit spend in this continuation. No audio listening or VO PASS claimed.

All seven NAS WAV hashes independently verified. Original receipts and Scribe timings retained. Six of seven required vo_check runs failed. Number normalization can cause transcript flags, but text cannot establish pronunciation or performance.

| Take | Seconds | vo_check exit | SHA-256 |
|---|---:|---:|---|
| hos137_part01_v01 | 121.44 | 1 | 76fbf98d7c6843c64345076a3252019d3b9443a45447242c6475056ce37bea73 |
| hos137_part02_v01 | 129.68 | 1 | 340f3641b7a57fe4b8b0bf7b8cc2ab70ee51c0a67bffdb14db7680f4474f3048 |
| hos137_part03_v01 | 100.72 | 0 | 3a63e9660a147d2dfad8e9a32147f8678b5e73f1b4ac7d30e9e321b7a38cf17d |
| hos137_part04_v01 | 124.0 | 1 | 20e829cd82889175353081690b66e9dfb7a0cd3550e46496c7ef632fe3cd5835 |
| hos137_part05_v01 | 117.04 | 1 | 28e47f246c82eb97568da4169b6d5e0cc4ab376bb5369bba5adac12e5fd77ad2 |
| hos137_s01_v01 | 22.56 | 1 | 33d5e7f3b4239477b2fb405314076273544bc28fb55bbd50c4ff014d436fd44c |
| hos137_s02_v01 | 21.92 | 1 | f1b50da9ff3b18ef22d92997ca05197242f2674ab09dd1b6dce9d53aea04f199 |

Short S01 is 22.56 s (21.28 s at 1.06×); S02 is 21.92 s (20.68 s at 1.06×). Both require a new delivery at the locked words, then full checks; neither can be passed through allowed speed adjustment alone.

Long parts 01, 02, 04 and 05 require audio review of flagged sentences before choosing pickups. Part 03 has a passing mechanical gate but Scribe REVIEW; it still needs review. Pace warnings alone do not override Ben’s selected HOS natural long preset.

Next: an audio-capable session listens to the named flags and chooses bounded pickups; retake both Shorts at 16–19 s without changing locked words or exceeding atempo 1.06. Preserve v01; use new stems, live balance and shared recorder guard. Re-run all required checks and submit for Chief VO PASS. No picture spend before PASS.

## Required check outputs

### hos137_part01_v01_vo_check

```text
FAIL  hos137_part01_v01.wav  2:01.44  mean -23.1 dB  peak -3.7 dB  131 wpm
   first minute: title_question 42.32s
   FAIL  delete at ~0:47.50: script 'suddenly pulsed for point milliseconds less than' / heard 'suddenly pulsed for milliseconds less than' — listen, then regenerate that sentence alone if real
   FAIL  replace at ~1:20.24: script 'rune elmqvist and ake senning implanted the' / heard 'rune elmqvist and orca senning implanted the' — listen, then regenerate that sentence alone if real
   warn  pace 131 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
   warn  replace at ~0:33.84: script 'he accidentally grabbed megohm resistor instead of' / heard 'he accidentally grabbed the mega ohm resistor instead of' — sounds alike (likely the transcriber); listen
   warn  replace at ~1:11.06: script 'buffalo surgeons william chardack and andrew gage' / heard 'buffalo surgeons william chardak and andrew gage' — sounds alike (likely the transcriber); listen
   warn  replace at ~1:31.08: script 'however in june chardack and gage completed' / heard 'however in june chardak and gage completed' — sounds alike (likely the transcriber); listen
```

### hos137_part02_v01_vo_check

```text
FAIL  hos137_part02_v01.wav  2:09.68  mean -22.9 dB  peak -3.9 dB  129 wpm
   FAIL  delete at ~1:43.62: script 'died in nearly dollars in debt years' / heard 'died in nearly in debt years' — listen, then regenerate that sentence alone if real
   warn  pace 129 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
   warn  re-checked 1:16.38: 'lead blend at degrees fahrenheit about celsius' is present (the full-file transcription skipped it)
   warn  replace at ~0:26.50: script 'lead pawning his belongings and landing repeatedly' / heard 'lead pawning his longings and landing repeatedly' — sounds alike (likely the transcriber); listen
   warn  replace at ~0:28.16: script 'landing repeatedly in debtors prison so when' / heard 'landing repeatedly in debtor's prison so when' — sounds alike (likely the transcriber); listen
   warn  replace at ~0:56.38: script 'nobody else discover vulcanisation first because anyone' / heard 'nobody else discover vulcanization first because anyone' — sounds alike (likely the transcriber); listen
   warn  replace at ~1:27.86: script 'runny syrup yet vulcanised rubber stays tough' / heard 'runny syrup yet vulcanized rubber stays tough' — sounds alike (likely the transcriber); listen
   warn  replace at ~1:31.72: script 'leather to win u s patent in june' / heard 'leather to win us patent in june' — sounds alike (likely the transcriber); listen
```

### hos137_part03_v01_vo_check

```text
PASS  hos137_part03_v01.wav  1:40.72  mean -23.6 dB  peak -4.5 dB  135 wpm
   warn  pace 135 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
   warn  replace at ~0:19.22: script 'see when you looked down the flask' / heard 'see when you look down the flask' — sounds alike (likely the transcriber); listen
   warn  replace at ~1:13.50: script 'glass was costly carmakers hesitated so triplex' / heard 'glass was costly car makers hesitated so triplex' — sounds alike (likely the transcriber); listen
```

### hos137_part04_v01_vo_check

```text
FAIL  hos137_part04_v01.wav  2:04.00  mean -23.6 dB  peak -4.0 dB  116 wpm
   FAIL  delete at ~0:00.20: script 'on the third of september' / heard 'on third september scottish' — listen, then regenerate that sentence alone if real
   FAIL  delete at ~0:00.60: script 'on the third of september scottish bacteriologist' / heard 'on third september scottish bacteriologist' — listen, then regenerate that sentence alone if real
   FAIL  delete at ~1:13.42: script 'penicillin on saturday the fifth of may florey injected' / heard 'penicillin on saturday may flory injected' — listen, then regenerate that sentence alone if real
   warn  pace 116 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
   warn  replace at ~0:48.48: script 'not purify or stabilise penicillin in bulk' / heard 'not purify or stabilize penicillin in bulk' — sounds alike (likely the transcriber); listen
   warn  replace at ~0:59.64: script 'pathology pathologist howard florey biochemist ernst chain' / heard 'pathology pathologist howard flory biochemist ernst chain' — sounds alike (likely the transcriber); listen
   warn  replace at ~1:14.96: script 'fifth of may florey injected mice with' / heard 'on saturday may flory injected mice with' — sounds alike (likely the transcriber); listen
   warn  replace at ~1:41.82: script 'and earned fleming florey and chain the' / heard 'and earned fleming flory and chain the' — sounds alike (likely the transcriber); listen
```

### hos137_part05_v01_vo_check

```text
FAIL  hos137_part05_v01.wav  1:57.04  mean -23.7 dB  peak -4.0 dB  126 wpm
   FAIL  delete at ~1:07.64: script 'with free samples percent of testers out' / heard 'with free samples of testers out' — listen, then regenerate that sentence alone if real
   warn  pace 126 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

### hos137_s01_v01_vo_check

```text
FAIL  hos137_s01_v01.wav  0:22.56  mean -24.0 dB  peak -3.9 dB  112 wpm
   FAIL  delete at ~0:09.16: script 'his circuit pulsed point milliseconds then it' / heard 'his circuit pulsed milliseconds then it' — listen, then regenerate that sentence alone if real
   warn  pace 112 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
   warn  replace at ~0:02.64: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen
```

### hos137_s02_v01_vo_check

```text
FAIL  hos137_s02_v01.wav  0:21.92  mean -22.9 dB  peak -3.8 dB  115 wpm
   FAIL  delete at ~0:14.68: script 'hit boise offices percent wanted to buy' / heard 'hit boise offices wanted to buy' — listen, then regenerate that sentence alone if real
   warn  pace 115 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
   warn  replace at ~0:08.62: script 'away in art fry anchored choir bookmarks' / heard 'away in art frye anchored choir bookmarks' — sounds alike (likely the transcriber); listen
```


Repository validation: `check_all.sh` ALL CHECKS PASS after linking the existing installed dependencies into the isolated worktree. This does not pass the failed audio gates.
