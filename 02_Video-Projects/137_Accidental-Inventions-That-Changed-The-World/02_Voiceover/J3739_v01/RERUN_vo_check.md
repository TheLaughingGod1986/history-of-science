# J6032: repaired vo_check re-run on the seven J3739 v01 takes

Claude Code (claudecode, non-producer worker), 15 Dec 2026. Checker: `00_Brand/Channel-Setup/tools/vo_check.py` as repaired in this PR (decimals, percent, currency, degrees and day-month dates match their written forms on both sides; cardinals and every threshold unchanged). Run on the pinned Python 3.12 venv (`faster-whisper small.en`), `--json`, against the NAS WAVs (read only). Long parts: `--script 01_Script/accidental_inventions_script_master_v02.md --part N`; Shorts: `--script 02_Voiceover/J3739_v01/short_s0N_spoken.md`. No audio was listened to by this worker; zero spend.

| Take | WAV sha256 | Length | Verdict | Exit |
|---|---|---|---|---|
| hos137_part01_v01 | `76fbf98d7c6843c64345076a3252019d3b9443a45447242c6475056ce37bea73` | 2:01.44 | FAIL (1 fail) | 1 |
| hos137_part02_v01 | `340f3641b7a57fe4b8b0bf7b8cc2ab70ee51c0a67bffdb14db7680f4474f3048` | 2:09.68 | PASS (0 fail) | 0 |
| hos137_part03_v01 | `3a63e9660a147d2dfad8e9a32147f8678b5e73f1b4ac7d30e9e321b7a38cf17d` | 1:40.72 | PASS (0 fail) | 0 |
| hos137_part04_v01 | `20e829cd82889175353081690b66e9dfb7a0cd3550e46496c7ef632fe3cd5835` | 2:04.00 | PASS (0 fail) | 0 |
| hos137_part05_v01 | `28e47f246c82eb97568da4169b6d5e0cc4ab376bb5369bba5adac12e5fd77ad2` | 1:57.04 | PASS (0 fail) | 0 |
| hos137_s01_v01 | `33d5e7f3b4239477b2fb405314076273544bc28fb55bbd50c4ff014d436fd44c` | 0:22.56 | PASS (0 fail) | 0 |
| hos137_s02_v01 | `f1b50da9ff3b18ef22d92997ca05197242f2674ab09dd1b6dce9d53aea04f199` | 0:21.92 | PASS (0 fail) | 0 |

## Every flag, verbatim

### hos137_part01_v01

- FAIL replace at ~1:21.70: script 'rune elmqvist and ake senning implanted the' / heard 'rune elmqvist and orca senning implanted the' — listen, then regenerate that sentence alone if real
- warn pace 131 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
- warn replace at ~0:33.84: script 'he accidentally grabbed megohm resistor instead of' / heard 'he accidentally grabbed the mega ohm resistor instead of' — sounds alike (likely the transcriber); listen
- warn replace at ~1:11.24: script 'buffalo surgeons william chardack and andrew gage' / heard 'buffalo surgeons william chardak and andrew gage' — sounds alike (likely the transcriber); listen
- warn replace at ~1:31.62: script 'however in june chardack and gage completed' / heard 'however in june chardak and gage completed' — sounds alike (likely the transcriber); listen

### hos137_part02_v01

- warn pace 129 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
- warn re-checked 1:16.38: 'lead blend at degrees fahrenheit about celsius' is present (the full-file transcription skipped it)
- warn replace at ~0:26.50: script 'lead pawning his belongings and landing repeatedly' / heard 'lead pawning his longings and landing repeatedly' — sounds alike (likely the transcriber); listen
- warn replace at ~0:28.16: script 'landing repeatedly in debtors prison so when' / heard 'landing repeatedly in debtor's prison so when' — sounds alike (likely the transcriber); listen
- warn replace at ~0:56.38: script 'nobody else discover vulcanisation first because anyone' / heard 'nobody else discover vulcanization first because anyone' — sounds alike (likely the transcriber); listen
- warn replace at ~1:27.86: script 'runny syrup yet vulcanised rubber stays tough' / heard 'runny syrup yet vulcanized rubber stays tough' — sounds alike (likely the transcriber); listen
- warn replace at ~1:31.72: script 'leather to win u s patent in june' / heard 'leather to win us patent in june' — sounds alike (likely the transcriber); listen

### hos137_part03_v01

- warn pace 135 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
- warn replace at ~0:19.22: script 'see when you looked down the flask' / heard 'see when you look down the flask' — sounds alike (likely the transcriber); listen
- warn replace at ~1:13.50: script 'glass was costly carmakers hesitated so triplex' / heard 'glass was costly car makers hesitated so triplex' — sounds alike (likely the transcriber); listen

### hos137_part04_v01

- warn pace 116 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
- warn replace at ~0:49.36: script 'not purify or stabilise penicillin in bulk' / heard 'not purify or stabilize penicillin in bulk' — sounds alike (likely the transcriber); listen
- warn replace at ~1:01.40: script 'pathology pathologist howard florey biochemist ernst chain' / heard 'pathology pathologist howard flory biochemist ernst chain' — sounds alike (likely the transcriber); listen
- warn replace at ~1:18.96: script 'fifth of may florey injected mice with' / heard 'fifth of may flory injected mice with' — sounds alike (likely the transcriber); listen
- warn replace at ~1:45.28: script 'and earned fleming florey and chain the' / heard 'and earned fleming flory and chain the' — sounds alike (likely the transcriber); listen

### hos137_part05_v01

- warn pace 126 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed

### hos137_s01_v01

- warn pace 112 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
- warn replace at ~0:02.64: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen

### hos137_s02_v01

- warn pace 115 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
- warn replace at ~0:08.62: script 'away in art fry anchored choir bookmarks' / heard 'away in art frye anchored choir bookmarks' — sounds alike (likely the transcriber); listen

## Outcome against the J6027 condition

Parts 01-05: the only word flag is Part 01's `Åke` (Whisper "orca"), the rendering the Chief accepted by name in `CHIEF_VO_RULING_J6027.md`. Every former number/date flag (`point`, `dollars`, the two dates, `percent`) is gone, and no new FAIL appeared. The WAV hashes are the ones in the ruling. All five endpoint gates PASS. The remaining lines are pace and "sounds alike" warnings, the same kind the ruling already saw (Part 03 PASSed with one).

**The conditional Chief VO PASS for Parts 01-05 v01 (J6027) has taken effect.** This worker gives no PASS of its own: it records that the stated condition was met. Ben's final watch remains the listening check.

Shorts S01/S02 v01: the words are clean, but these takes are 22.56 s and 21.92 s. They still fail the 16-19 s desk rule and stay under the J3739 retake and the J6033 listen. Nothing here changes them.

## How this run was made

- Pass 1 ran on the first repair. It cleared Parts 02, 03 and 05. In Part 04 it still flagged `on the third of september` / heard `on third september`, because Whisper wrote "3rd September" (a digit ordinal right before the month). The checker now treats that form as the same date, and a regression test plus a negative test (`4th September`) were added. Then all seven takes were re-run from scratch on the final checker (commit `5905d5c1`). The table above is that final run.
- Raw JSON for both passes: `~/_desk/J6032/rerun/` (final) and `~/_desk/J6032/rerun_pass1/` on the Mini.
- Scope note: cardinal numbers stay dropped from both sides before the diff, as before this job. So a wrong or missing cardinal ("one hundred" vs "two hundred") is still not caught by the word check. Missing `point`, `percent`, `dollars`, ordinals and months now FAIL, as the negative tests show.
