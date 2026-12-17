# J6032: repaired vo_check re-run on the seven J3739 v01 takes

Claude Code (claudecode, non-producer worker), 17 Dec 2026 (third run, after the J6032 Chief FIX on numeric verdicts, J6246). Checker: `00_Brand/Channel-Setup/tools/vo_check.py` as repaired in this PR (every spoken or written number is kept as its full value on both sides, so decimals, percent, currency, years and day-month dates match their written forms and a missing or wrong number word FAILs; since J6246 a replace whose number or date values differ, e.g. 1928 heard as 1929 or 25th as 24th, is never demoted to a sounds-alike warning; every threshold unchanged). Run on the pinned Python 3.12 venv (`faster-whisper small.en`), `--json`, against the NAS WAVs (read only). Long parts: `--script 01_Script/accidental_inventions_script_master_v02.md --part N`; Shorts: `--script 02_Voiceover/J3739_v01/short_s0N_spoken.md`. No audio was listened to by this worker; zero spend.

| Take | WAV sha256 | Length | Verdict | Exit |
|---|---|---|---|---|
| hos137_part01_v01 | `76fbf98d7c6843c64345076a3252019d3b9443a45447242c6475056ce37bea73` | 2:01.44 | FAIL (2 fail) | 1 |
| hos137_part02_v01 | `340f3641b7a57fe4b8b0bf7b8cc2ab70ee51c0a67bffdb14db7680f4474f3048` | 2:09.68 | PASS (0 fail) | 0 |
| hos137_part03_v01 | `3a63e9660a147d2dfad8e9a32147f8678b5e73f1b4ac7d30e9e321b7a38cf17d` | 1:40.72 | PASS (0 fail) | 0 |
| hos137_part04_v01 | `20e829cd82889175353081690b66e9dfb7a0cd3550e46496c7ef632fe3cd5835` | 2:04.00 | PASS (0 fail) | 0 |
| hos137_part05_v01 | `28e47f246c82eb97568da4169b6d5e0cc4ab376bb5369bba5adac12e5fd77ad2` | 1:57.04 | PASS (0 fail) | 0 |
| hos137_s01_v01 | `33d5e7f3b4239477b2fb405314076273544bc28fb55bbd50c4ff014d436fd44c` | 0:22.56 | PASS (0 fail) | 0 |
| hos137_s02_v01 | `f1b50da9ff3b18ef22d92997ca05197242f2674ab09dd1b6dce9d53aea04f199` | 0:21.92 | PASS (0 fail) | 0 |

## Every flag, verbatim

### hos137_part01_v01

- FAIL insert at ~0:34.76: script 'he accidentally grabbed 1 megohm resistor' / heard 'he accidentally grabbed the 1 mega ohm' — listen, then regenerate that sentence alone if real
- FAIL replace at ~1:29.16: script 'rune elmqvist and ake senning implanted the' / heard 'rune elmqvist and orca senning implanted the' — listen, then regenerate that sentence alone if real
- warn pace 131 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
- warn replace at ~0:35.26: script 'accidentally grabbed 1 megohm resistor instead of' / heard 'grabbed the 1 mega ohm resistor instead of' — sounds alike (likely the transcriber); listen
- warn replace at ~1:15.76: script 'buffalo surgeons william chardack and andrew gage' / heard 'buffalo surgeons william chardak and andrew gage' — sounds alike (likely the transcriber); listen
- warn replace at ~1:39.60: script 'in june 1960 chardack and gage completed' / heard 'in june 1960 chardak and gage completed' — sounds alike (likely the transcriber); listen

### hos137_part02_v01

- warn pace 129 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
- warn re-checked 1:24.54: 'lead blend at 270 degrees fahrenheit about 132 celsius' is present (the full-file transcription skipped it)
- warn replace at ~0:27.22: script 'lead pawning his belongings and landing repeatedly' / heard 'lead pawning his longings and landing repeatedly' — sounds alike (likely the transcriber); listen
- warn replace at ~0:29.24: script 'landing repeatedly in debtors prison so when' / heard 'landing repeatedly in debtor's prison so when' — sounds alike (likely the transcriber); listen
- warn replace at ~0:57.58: script 'nobody else discover vulcanisation 1st because anyone' / heard 'nobody else discover vulcanization 1st because anyone' — sounds alike (likely the transcriber); listen
- warn replace at ~1:29.56: script 'runny syrup yet vulcanised rubber stays tough' / heard 'runny syrup yet vulcanized rubber stays tough' — sounds alike (likely the transcriber); listen
- warn replace at ~1:33.58: script 'leather to win u s patent 3633 in' / heard 'leather to win us patent 3633 in' — sounds alike (likely the transcriber); listen

### hos137_part03_v01

- warn pace 135 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
- warn replace at ~0:19.36: script 'see when you looked down the flask' / heard 'see when you look down the flask' — sounds alike (likely the transcriber); listen
- warn replace at ~1:17.72: script 'glass was costly carmakers hesitated so triplex' / heard 'glass was costly car makers hesitated so triplex' — sounds alike (likely the transcriber); listen

### hos137_part04_v01

- warn pace 116 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
- warn replace at ~0:51.12: script 'not purify or stabilise penicillin in bulk' / heard 'not purify or stabilize penicillin in bulk' — sounds alike (likely the transcriber); listen
- warn replace at ~1:03.82: script 'pathology pathologist howard florey biochemist ernst chain' / heard 'pathology pathologist howard flory biochemist ernst chain' — sounds alike (likely the transcriber); listen
- warn replace at ~1:20.54: script 'of may 1940 florey injected 8 mice' / heard 'of may 1940 flory injected 8 mice' — sounds alike (likely the transcriber); listen
- warn replace at ~1:50.32: script 'and earned fleming florey and chain the' / heard 'and earned fleming flory and chain the' — sounds alike (likely the transcriber); listen

### hos137_part05_v01

- warn pace 126 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed

### hos137_s01_v01

- warn pace 112 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
- warn replace at ~0:04.50: script 'modern battery pacemakers greatbatch accidentally grabbed 100' / heard 'modern battery pacemakers great batch accidentally grabbed 100' — sounds alike (likely the transcriber); listen

### hos137_s02_v01

- warn pace 115 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
- warn replace at ~0:10.18: script 'in 74 art fry anchored choir bookmarks' / heard 'in 74 art frye anchored choir bookmarks' — sounds alike (likely the transcriber); listen

## J6246 re-run (numeric verdict fix, 17 Dec 2026)

Checker: this branch at `8761be15` (the vo_check fix commit). The J6032 Chief probe showed `main()` returning PASS when the script's 1928 was heard as 1929, or 25 May as 24 May: the >= 0.7 spelling ratio demoted those replaces to sounds-alike warnings. Now a replace whose number or date values differ always FAILs, with "number/date value differs" in the message. Thresholds and spelling aliases are unchanged. Tests: 22/22 `test_vo_check.py` (6 new `Verdict` tests through `main()` and its exit code, with ASR and media mocked: wrong year, day and amount, a missing number word, correct equivalent forms, spelling aliases), and 15/15 `tests/test_vo_endpoint.py`. The new wrong-year and wrong-day tests FAIL on `ac4ac946`.

The table and flags above come from this run. All seven WAV hashes, verdicts, exit codes and flag lines are byte-identical to the `ac4ac946` run. None of the real takes' word diffs has a differing number or date value (`number_values_differ` is false on every diff), so the fix changes no verdict on these takes. The Part 01 outcome below still applies unchanged.

No audio was listened to by this worker; no spend, no new take, no status change.

## Outcome (earlier run, unchanged: J6027 condition not met, parked for Chief)

Checker head `c2e102fb` (PR #1136 branch), 16/16 `test_vo_check.py` + 15/15 `tests/test_vo_endpoint.py`. All seven WAV hashes are byte-identical to the 15 Dec run and to J6027.

Parts 02-05 show no FAIL. Part 01 shows the accepted Åke/orca flag **and one more word flag**, so under J6027 the conditional VO PASS for Parts 01-05 v01 does **not** take effect from this run. The vo stage stays as it was. The film's status was not changed to done.

The extra flag, verbatim:

> FAIL insert at ~0:34.76: script 'he accidentally grabbed 1 megohm resistor' / heard 'he accidentally grabbed the 1 mega ohm' — listen, then regenerate that sentence alone if real

The script line is "he accidentally grabbed **a** one-megohm resistor". The raw faster-whisper words at 0:33-0:37 are "he accidentally grabbed **the** one mega ohm resistor". The 15 Dec checker dropped "a"/"one" before a number, so it reported this as a sounds-alike warning ('megohm' / 'the mega ohm'). Now "one" is kept as `1`, so the extra "the" stands alone as an insert. Whether the take says "a" or "the" (or whether this is the transcriber) needs a listen at 0:34-0:36. This worker has no audio input and does not claim to have heard it. The Chief decides: (a) treat it as accepted like Åke, (b) an audio-capable listen, or (c) a one-sentence retake.

No spend, no new take, no listening claimed.
