# J3739 — HOS 137 Shorts script-v03 takes

Codex covering. Producer evidence only; no VO PASS.

Verified locked script SHA-256 885e4b0658dbfd95a70c13f97033838b591585576f6bca86a0930ad793b1306d. Exact untagged strings: S01 229 and S02 219 Unicode code points. One submitted take each: 448/896 characters; no second takes. Live preflight balance 53,996. Ben Orbit Narrator, eleven_v3, legacy speed 1.04; sent stability 0.34, API history applied stability 0.5 (same house lock as earlier J3739). API receipts and provider character costs are in TAKE/RESULTS; delayed account counter is not the submitted-character total.

Both originals passed repaired vo_check but exceeded the total-cut length limit (18.88 and 18.80 seconds + 0.4). One fallback per Short: atempo=1.03, no pause removals, no word edits. All originals retained.

| Delivered file | Whole take | With loop breath | Repaired vo_check |
|---|---:|---:|---|
| hos137_s01_scriptv03_t1_fallback.wav | 18.337688 s | 18.737688 s | PASS |
| hos137_s02_scriptv03_t1_fallback.wav | 18.251854 s | 18.651854 s | PASS |

S01 has a Greatbatch / Great batch sounds-alike ASR warning; both have the checker's long-form pace warning. These are explicitly for Gemini's listening review. Codex did not hear these files. Original Scribe word timings and fallback mapped timings included; mapped timings are approximate, not new acoustic alignment. Do not arm the S01 overlay from these mapped onsets without confirming its bounds.

NAS copy: /Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v03/ (hash manifest checked after copy).

Next: J6033 Gemini native-audio review, then independent Chief decision under J6183. Long narration remains outside this commission. No picture work or YouTube changes.

Preflight wrapper collision refused before API submission, spending zero: desk-lock used a directory where el_guard expects a file. Outer wrapper was moved to the locks/wrappers root; el_guard kept its canonical shared one-recorder lock and credit guard. No lock bypass.

## Exact check output

### S01_T1_CHECK.json

```json
{
  "file": "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v03/hos137_s01_scriptv03_t1.mp3",
  "part": null,
  "fails": [],
  "warns": [
    "pace 108 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:03.10: script 'modern battery pacemakers greatbatch grabbed times the' / heard 'modern battery pacemakers great batch grabbed times the' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 18.88,
  "duration": "0:18.88",
  "mean_db": -23.1,
  "peak_db": -4.3,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 28,
  "heard_words": 29,
  "wpm": 108,
  "word_diffs": [
    {
      "at": "0:03.10",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch grabbed times the",
      "heard": "modern battery pacemakers great batch grabbed times the"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 906240,
    "duration_s": 18.88,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -39.34,
    "max_last_100ms_rms_db": -24.65,
    "last_frame_samples": [
      -0.021088,
      -0.021088
    ],
    "last_frame_dbfs": -33.52,
    "last_200ms_10ms_db": [
      -21.67,
      -21.83,
      -21.71,
      -24.01,
      -24.81,
      -23.67,
      -22.65,
      -21.87,
      -22.34,
      -22.8,
      -24.65,
      -25.43,
      -26.85,
      -28.33,
      -28.75,
      -28.58,
      -28.57,
      -29.72,
      -33.84,
      -39.34
    ],
    "trailing_below_minus45_s": 0.0,
    "path": "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v03/hos137_s01_scriptv03_t1.mp3",
    "format": "mp3",
    "completeness": {
      "complete": true,
      "format": "mp3",
      "reasons": [],
      "details": {
        "file_bytes": 303020,
        "id3_bytes": 44,
        "id3v1_bytes": 0,
        "id3_tsse": "Lavf63.1.101",
        "total_mpeg_frames": 789,
        "audio_mpeg_frames": 788,
        "frame_count_matches_info": true,
        "trailing_unparsed_bytes": 0,
        "info_header": {
          "tag": "Info",
          "flags_hex": "0xf",
          "nframes": 788,
          "nbytes": 302976,
          "encoder": "Lavc63.1.",
          "delay_samples": 576,
          "padding_samples": 960,
          "byte_count_exact": true,
          "decoded_samples_expected": 906240
        }
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 18.22,
      "end_s": 18.72,
      "duration_s": 0.5
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "PASS"
}
```

### S02_T1_CHECK.json

```json
{
  "file": "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v03/hos137_s02_scriptv03_t1.mp3",
  "part": null,
  "fails": [],
  "warns": [
    "pace 109 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed"
  ],
  "duration_s": 18.8,
  "duration": "0:18.80",
  "mean_db": -22.2,
  "peak_db": -4.7,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 29,
  "heard_words": 29,
  "wpm": 109,
  "word_diffs": [],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 902400,
    "duration_s": 18.8,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -46.76,
    "max_last_100ms_rms_db": -23.75,
    "last_frame_samples": [
      0.010834,
      0.010834
    ],
    "last_frame_dbfs": -39.3,
    "last_200ms_10ms_db": [
      -19.85,
      -19.91,
      -19.89,
      -20.27,
      -20.57,
      -20.87,
      -21.48,
      -21.81,
      -22.11,
      -22.76,
      -23.75,
      -24.92,
      -26.43,
      -27.3,
      -28.85,
      -30.59,
      -33.05,
      -36.26,
      -42.17,
      -46.76
    ],
    "trailing_below_minus45_s": 0.01,
    "path": "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v03/hos137_s02_scriptv03_t1.mp3",
    "format": "mp3",
    "completeness": {
      "complete": true,
      "format": "mp3",
      "reasons": [],
      "details": {
        "file_bytes": 301868,
        "id3_bytes": 44,
        "id3v1_bytes": 0,
        "id3_tsse": "Lavf63.1.101",
        "total_mpeg_frames": 786,
        "audio_mpeg_frames": 785,
        "frame_count_matches_info": true,
        "trailing_unparsed_bytes": 0,
        "info_header": {
          "tag": "Info",
          "flags_hex": "0xf",
          "nframes": 785,
          "nbytes": 301824,
          "encoder": "Lavc63.1.",
          "delay_samples": 576,
          "padding_samples": 1344,
          "byte_count_exact": true,
          "decoded_samples_expected": 902400
        }
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 18.22,
      "end_s": 18.64,
      "duration_s": 0.42
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "PASS"
}
```

### S01_FALLBACK_CHECK.json

```json
{
  "file": "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v03/hos137_s01_scriptv03_t1_fallback.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 111 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:03.02: script 'modern battery pacemakers greatbatch grabbed times the' / heard 'modern battery pacemakers great batch grabbed times the' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 18.34,
  "duration": "0:18.34",
  "mean_db": -22.6,
  "peak_db": -3.9,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 28,
  "heard_words": 29,
  "wpm": 111,
  "word_diffs": [
    {
      "at": "0:03.02",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch grabbed times the",
      "heard": "modern battery pacemakers great batch grabbed times the"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 880209,
    "duration_s": 18.337688,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -34.09,
    "max_last_100ms_rms_db": -22.39,
    "last_frame_samples": [
      -0.023071,
      -0.023071
    ],
    "last_frame_dbfs": -32.74,
    "last_200ms_10ms_db": [
      -21.99,
      -21.23,
      -21.37,
      -21.19,
      -23.39,
      -24.57,
      -23.18,
      -22.29,
      -21.41,
      -22.06,
      -22.39,
      -24.29,
      -25.01,
      -26.46,
      -27.69,
      -28.04,
      -28.18,
      -28.38,
      -29.55,
      -34.09
    ],
    "trailing_below_minus45_s": 0.0,
    "path": "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v03/hos137_s01_scriptv03_t1_fallback.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 3520914,
        "declared_riff_bytes": 3520914,
        "declared_data_bytes": 3520836,
        "actual_data_bytes": 3520836,
        "block_align": 4,
        "nframes": 880209,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 17.7,
      "end_s": 18.18,
      "duration_s": 0.48
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "PASS"
}
```

### S02_FALLBACK_CHECK.json

```json
{
  "file": "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v03/hos137_s02_scriptv03_t1_fallback.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 112 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed"
  ],
  "duration_s": 18.25,
  "duration": "0:18.25",
  "mean_db": -21.7,
  "peak_db": -4.2,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 29,
  "heard_words": 29,
  "wpm": 112,
  "word_diffs": [],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 876089,
    "duration_s": 18.251854,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -42.23,
    "max_last_100ms_rms_db": -22.11,
    "last_frame_samples": [
      0.006805,
      0.006805
    ],
    "last_frame_dbfs": -43.34,
    "last_200ms_10ms_db": [
      -19.49,
      -19.22,
      -19.53,
      -19.49,
      -19.66,
      -19.89,
      -20.29,
      -20.96,
      -21.3,
      -21.47,
      -22.11,
      -23.23,
      -24.23,
      -25.92,
      -26.96,
      -28.6,
      -30.02,
      -32.22,
      -35.55,
      -42.23
    ],
    "trailing_below_minus45_s": 0.0,
    "path": "02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v03/hos137_s02_scriptv03_t1_fallback.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 3504434,
        "declared_riff_bytes": 3504434,
        "declared_data_bytes": 3504356,
        "actual_data_bytes": 3504356,
        "block_align": 4,
        "nframes": 876089,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 17.68,
      "end_s": 18.1,
      "duration_s": 0.42
    },
    "gate": {
      "verdict": "PASS",
      "fails": [],
      "warns": [],
      "review_flag": false,
      "checks": {
        "file_complete": true,
        "last_word_ok": true,
        "no_high_level_chop": true
      },
      "thresholds": {
        "review_db": -25.0,
        "chop_fail_db": -18.0,
        "min_word_duration_s": 0.06,
        "retired_raw_decay_gate": "150 ms below -45 dB retired per J5705 Chief disposition"
      },
      "delivery_rule": {
        "curve": "qsin",
        "min_ms": 30,
        "max_ms": 50,
        "window_ms": 50,
        "target_tail_dbfs": -50.0,
        "requires_verified_complete_tail": true,
        "source": "J2286 / J5705 Chief disposition"
      }
    }
  },
  "verdict": "PASS"
}
```

Provider TTS cost: S01 101 credits; S02 96 credits (history and response agree). Submitted-character count stays 448.

Full check_all attempted: npm cache permission error blocked package checks; voice checks above completed independently. See CHECK_ALL.txt.

Check-all retry with an isolated npm cache reached package checks. Status enum corrected to doing (awaiting review). Other package/contract failures are recorded in CHECK_ALL_RETRY.txt; no script/package edits made for this VO job.

Final validation: shared installed node_modules linked into the isolated worktree (untracked); isolated npm cache used. check_all.sh: ALL CHECKS PASS. status_board.py --check: 37 status files and BOARD.json are in order. Full output in CHECK_ALL_FINAL.txt. Earlier failed attempts retained for traceability.
