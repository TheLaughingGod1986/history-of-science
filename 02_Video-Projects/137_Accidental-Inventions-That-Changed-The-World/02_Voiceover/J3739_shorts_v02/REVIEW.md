# J3739 bounded Shorts retake result — FIX (length)

Codex covering, 16 Dec 2026. Producer evidence only; no listening or VO PASS claimed. J6027 authorizes at most two new takes per Short, then bounded pause trim and atempo <=1.06. That cap is exhausted.

Both locked script hashes match: long `d2a359c4cb30b707b9ac723693372c6faba1d65ca1d32d8241a2b9a3c25caecb`, Shorts `62ff7c99d88c0416f0b6a23191b8fb60e1915776c91fc67e2d5fb67163f0da94`.

| Short | v01 preserved | v02 | v03 | Best legal fallback | Length |
|---|---:|---:|---:|---:|---|
| S01 | 22.56 s | 24.32 s | 25.12 s | 20.383313 s | FAIL |
| S02 | 21.92 s | 23.52 s | 22.08 s | 19.136313 s | FAIL |

All retakes use Ben Orbit Narrator, eleven_v3, house legacy Shorts settings speed 1.04. v02 uses the unchanged original input. v03 replaces sentence-stop punctuation with commas to encourage continuity; no spoken word changes. Exact submitted inputs and API-applied settings are preserved. Total TTS input 1,156 characters, within the approximately 1,200-character cap. Live preflight balance 54,535 / 128,179, paid extension disabled; no top-up or overage. Dry runs preceded each take. House el_client/el_guard handled the one-recorder lock.

Fallback copies start from the shorter v01 originals. Only -45 dB detected silence is removed: >0.6 s pauses to 0.6 s, and sentence boundaries to 0.318 s before atempo 1.06 (at least 0.30 s after). FALLBACK.json preserves boundaries, removed intervals, exact filters, durations and SHA-256. Original media and manifests remain untouched. No word cuts, no endpoint shortening. New media is on the film NAS under `02_Voiceover/J3739_shorts_v02/`; source v01 stays beside it in `J3739_v01/`.

Required vo_check_py312.sh outputs are preserved below. Main still contains the old number matcher; repaired checker from J6032 PR #1136, commit fe40a47fcfbc1b1399796d3405cb1319233294a2, was also run against each new/fallback take with pinned Python 3.12. Thresholds unchanged. Main FAIL is retained, never called PASS. Repaired word/level/endpoint PASS does not override the desk duration FAIL. PR #1136 must complete its own Chief review. The long takes are not regenerated or newly approved in this job.

Next: independent non-producer Chief decides a shorter script or other explicitly scoped remedy; Codex produced these takes and cannot give its own PASS. Gemini J6033 remains the independent listening lane after a compliant delivery. No further retakes, picture spend or publication authorized. No Ben action needed.

## Pasted check outputs

### hos137_s01_fallback_v01_house_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_fallback_v01.wav",
  "part": null,
  "fails": [
    "delete at ~0:08.00: script 'his circuit pulsed point milliseconds then it' / heard 'his circuit pulsed milliseconds then it' — listen, then regenerate that sentence alone if real"
  ],
  "warns": [
    "pace 124 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:02.50: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 20.38,
  "duration": "0:20.38",
  "mean_db": -23.7,
  "peak_db": -3.9,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 34,
  "heard_words": 34,
  "wpm": 124,
  "word_diffs": [
    {
      "at": "0:02.50",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch accidentally grabbed times",
      "heard": "modern battery pacemakers great batch accidentally grabbed times"
    },
    {
      "at": "0:08.00",
      "op": "delete",
      "sounds_alike": false,
      "script": "his circuit pulsed point milliseconds then it",
      "heard": "his circuit pulsed milliseconds then it"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 978399,
    "duration_s": 20.383312,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -72.36,
    "max_last_100ms_rms_db": -32.58,
    "last_frame_samples": [
      -0.000214,
      -0.000214
    ],
    "last_frame_dbfs": -73.39,
    "last_200ms_10ms_db": [
      -21.21,
      -21.49,
      -21.89,
      -22.39,
      -23.14,
      -24.87,
      -27.83,
      -28.71,
      -30.38,
      -32.57,
      -32.58,
      -33.73,
      -35.63,
      -40.82,
      -50.84,
      -55.05,
      -57.52,
      -60.91,
      -66.32,
      -72.36
    ],
    "trailing_below_minus45_s": 0.06,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_fallback_v01.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 3913674,
        "declared_riff_bytes": 3913674,
        "declared_data_bytes": 3913596,
        "actual_data_bytes": 3913596,
        "block_align": 4,
        "nframes": 978399,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 19.72,
      "end_s": 20.12,
      "duration_s": 0.4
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
  "verdict": "FAIL"
}
```

### hos137_s01_fallback_v01_repaired_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_fallback_v01.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 124 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:02.50: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 20.38,
  "duration": "0:20.38",
  "mean_db": -23.7,
  "peak_db": -3.9,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 34,
  "heard_words": 35,
  "wpm": 124,
  "word_diffs": [
    {
      "at": "0:02.50",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch accidentally grabbed times",
      "heard": "modern battery pacemakers great batch accidentally grabbed times"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 978399,
    "duration_s": 20.383312,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -72.36,
    "max_last_100ms_rms_db": -32.58,
    "last_frame_samples": [
      -0.000214,
      -0.000214
    ],
    "last_frame_dbfs": -73.39,
    "last_200ms_10ms_db": [
      -21.21,
      -21.49,
      -21.89,
      -22.39,
      -23.14,
      -24.87,
      -27.83,
      -28.71,
      -30.38,
      -32.57,
      -32.58,
      -33.73,
      -35.63,
      -40.82,
      -50.84,
      -55.05,
      -57.52,
      -60.91,
      -66.32,
      -72.36
    ],
    "trailing_below_minus45_s": 0.06,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_fallback_v01.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 3913674,
        "declared_riff_bytes": 3913674,
        "declared_data_bytes": 3913596,
        "actual_data_bytes": 3913596,
        "block_align": 4,
        "nframes": 978399,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 19.72,
      "end_s": 20.12,
      "duration_s": 0.4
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

### hos137_s01_v02_house_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v02.wav",
  "part": null,
  "fails": [
    "delete at ~0:10.50: script 'his circuit pulsed point milliseconds then it' / heard 'his circuit pulsed milliseconds then it' — listen, then regenerate that sentence alone if real"
  ],
  "warns": [
    "pace 104 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:03.32: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 24.32,
  "duration": "0:24.32",
  "mean_db": -22.4,
  "peak_db": -3.8,
  "pauses_over_1s": [
    [
      4.3,
      1.15
    ]
  ],
  "asr": "faster-whisper small.en",
  "script_words": 34,
  "heard_words": 34,
  "wpm": 104,
  "word_diffs": [
    {
      "at": "0:03.32",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch accidentally grabbed times",
      "heard": "modern battery pacemakers great batch accidentally grabbed times"
    },
    {
      "at": "0:10.50",
      "op": "delete",
      "sounds_alike": false,
      "script": "his circuit pulsed point milliseconds then it",
      "heard": "his circuit pulsed milliseconds then it"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1167360,
    "duration_s": 24.32,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -90.35,
    "max_last_100ms_rms_db": -90.31,
    "last_frame_samples": [
      3.1e-05,
      3.1e-05
    ],
    "last_frame_dbfs": -90.17,
    "last_200ms_10ms_db": [
      -57.14,
      -58.99,
      -61.15,
      -67.35,
      -75.79,
      -83.3,
      -92.35,
      -91.04,
      -90.1,
      -90.31,
      -90.31,
      -90.63,
      -90.36,
      -90.31,
      -90.31,
      -90.35,
      -90.97,
      -90.84,
      -90.95,
      -90.35
    ],
    "trailing_below_minus45_s": 0.22,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v02.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4669518,
        "declared_riff_bytes": 4669518,
        "declared_data_bytes": 4669440,
        "actual_data_bytes": 4669440,
        "block_align": 4,
        "nframes": 1167360,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 23.44,
      "end_s": 23.98,
      "duration_s": 0.54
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
  "verdict": "FAIL"
}
```

### hos137_s01_v02_repaired_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v02.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 104 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:03.32: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 24.32,
  "duration": "0:24.32",
  "mean_db": -22.4,
  "peak_db": -3.8,
  "pauses_over_1s": [
    [
      4.3,
      1.15
    ]
  ],
  "asr": "faster-whisper small.en",
  "script_words": 34,
  "heard_words": 35,
  "wpm": 104,
  "word_diffs": [
    {
      "at": "0:03.32",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch accidentally grabbed times",
      "heard": "modern battery pacemakers great batch accidentally grabbed times"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1167360,
    "duration_s": 24.32,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -90.35,
    "max_last_100ms_rms_db": -90.31,
    "last_frame_samples": [
      3.1e-05,
      3.1e-05
    ],
    "last_frame_dbfs": -90.17,
    "last_200ms_10ms_db": [
      -57.14,
      -58.99,
      -61.15,
      -67.35,
      -75.79,
      -83.3,
      -92.35,
      -91.04,
      -90.1,
      -90.31,
      -90.31,
      -90.63,
      -90.36,
      -90.31,
      -90.31,
      -90.35,
      -90.97,
      -90.84,
      -90.95,
      -90.35
    ],
    "trailing_below_minus45_s": 0.22,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v02.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4669518,
        "declared_riff_bytes": 4669518,
        "declared_data_bytes": 4669440,
        "actual_data_bytes": 4669440,
        "block_align": 4,
        "nframes": 1167360,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 23.44,
      "end_s": 23.98,
      "duration_s": 0.54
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

### hos137_s01_v03_house_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v03.wav",
  "part": null,
  "fails": [
    "delete at ~0:09.82: script 'his circuit pulsed point milliseconds then it' / heard 'his circuit pulsed milliseconds then it' — listen, then regenerate that sentence alone if real"
  ],
  "warns": [
    "pace 100 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:03.02: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 25.12,
  "duration": "0:25.12",
  "mean_db": -23.8,
  "peak_db": -3.8,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 34,
  "heard_words": 34,
  "wpm": 100,
  "word_diffs": [
    {
      "at": "0:03.02",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch accidentally grabbed times",
      "heard": "modern battery pacemakers great batch accidentally grabbed times"
    },
    {
      "at": "0:09.82",
      "op": "delete",
      "sounds_alike": false,
      "script": "his circuit pulsed point milliseconds then it",
      "heard": "his circuit pulsed milliseconds then it"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1205760,
    "duration_s": 25.12,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -87.08,
    "max_last_100ms_rms_db": -54.98,
    "last_frame_samples": [
      3.1e-05,
      3.1e-05
    ],
    "last_frame_dbfs": -90.17,
    "last_200ms_10ms_db": [
      -31.26,
      -31.43,
      -32.33,
      -32.48,
      -33.27,
      -34.23,
      -37.22,
      -40.79,
      -45.6,
      -49.69,
      -54.98,
      -60.96,
      -65.15,
      -68.44,
      -69.9,
      -73.84,
      -75.22,
      -79.44,
      -85.39,
      -87.08
    ],
    "trailing_below_minus45_s": 0.12,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v03.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4823118,
        "declared_riff_bytes": 4823118,
        "declared_data_bytes": 4823040,
        "actual_data_bytes": 4823040,
        "block_align": 4,
        "nframes": 1205760,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 24.38,
      "end_s": 24.84,
      "duration_s": 0.46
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
  "verdict": "FAIL"
}
```

### hos137_s01_v03_repaired_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v03.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 100 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:03.02: script 'modern battery pacemakers greatbatch accidentally grabbed times' / heard 'modern battery pacemakers great batch accidentally grabbed times' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 25.12,
  "duration": "0:25.12",
  "mean_db": -23.8,
  "peak_db": -3.8,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 34,
  "heard_words": 35,
  "wpm": 100,
  "word_diffs": [
    {
      "at": "0:03.02",
      "op": "replace",
      "sounds_alike": true,
      "script": "modern battery pacemakers greatbatch accidentally grabbed times",
      "heard": "modern battery pacemakers great batch accidentally grabbed times"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1205760,
    "duration_s": 25.12,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -87.08,
    "max_last_100ms_rms_db": -54.98,
    "last_frame_samples": [
      3.1e-05,
      3.1e-05
    ],
    "last_frame_dbfs": -90.17,
    "last_200ms_10ms_db": [
      -31.26,
      -31.43,
      -32.33,
      -32.48,
      -33.27,
      -34.23,
      -37.22,
      -40.79,
      -45.6,
      -49.69,
      -54.98,
      -60.96,
      -65.15,
      -68.44,
      -69.9,
      -73.84,
      -75.22,
      -79.44,
      -85.39,
      -87.08
    ],
    "trailing_below_minus45_s": 0.12,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s01_v03.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4823118,
        "declared_riff_bytes": 4823118,
        "declared_data_bytes": 4823040,
        "actual_data_bytes": 4823040,
        "block_align": 4,
        "nframes": 1205760,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 24.38,
      "end_s": 24.84,
      "duration_s": 0.46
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

### hos137_s02_fallback_v01_house_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_fallback_v01.wav",
  "part": null,
  "fails": [
    "delete at ~0:12.30: script 'hit boise offices percent wanted to buy' / heard 'hit boise offices wanted to buy' — listen, then regenerate that sentence alone if real"
  ],
  "warns": [
    "pace 132 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed"
  ],
  "duration_s": 19.14,
  "duration": "0:19.14",
  "mean_db": -22.5,
  "peak_db": -3.8,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 36,
  "heard_words": 35,
  "wpm": 132,
  "word_diffs": [
    {
      "at": "0:12.30",
      "op": "delete",
      "sounds_alike": false,
      "script": "hit boise offices percent wanted to buy",
      "heard": "hit boise offices wanted to buy"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 918543,
    "duration_s": 19.136312,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -49.89,
    "max_last_100ms_rms_db": -24.95,
    "last_frame_samples": [
      0.000793,
      0.000793
    ],
    "last_frame_dbfs": -62.01,
    "last_200ms_10ms_db": [
      -22.54,
      -22.61,
      -22.21,
      -22.56,
      -22.3,
      -23.55,
      -23.25,
      -23.36,
      -23.67,
      -24.1,
      -24.95,
      -26.11,
      -26.61,
      -28.21,
      -28.45,
      -29.61,
      -32.11,
      -34.81,
      -38.13,
      -49.89
    ],
    "trailing_below_minus45_s": 0.01,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_fallback_v01.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 3674250,
        "declared_riff_bytes": 3674250,
        "declared_data_bytes": 3674172,
        "actual_data_bytes": 3674172,
        "block_align": 4,
        "nframes": 918543,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 18.6,
      "end_s": 18.98,
      "duration_s": 0.38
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
  "verdict": "FAIL"
}
```

### hos137_s02_fallback_v01_repaired_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_fallback_v01.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 132 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed"
  ],
  "duration_s": 19.14,
  "duration": "0:19.14",
  "mean_db": -22.5,
  "peak_db": -3.8,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 36,
  "heard_words": 36,
  "wpm": 132,
  "word_diffs": [],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 918543,
    "duration_s": 19.136312,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -49.89,
    "max_last_100ms_rms_db": -24.95,
    "last_frame_samples": [
      0.000793,
      0.000793
    ],
    "last_frame_dbfs": -62.01,
    "last_200ms_10ms_db": [
      -22.54,
      -22.61,
      -22.21,
      -22.56,
      -22.3,
      -23.55,
      -23.25,
      -23.36,
      -23.67,
      -24.1,
      -24.95,
      -26.11,
      -26.61,
      -28.21,
      -28.45,
      -29.61,
      -32.11,
      -34.81,
      -38.13,
      -49.89
    ],
    "trailing_below_minus45_s": 0.01,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_fallback_v01.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 3674250,
        "declared_riff_bytes": 3674250,
        "declared_data_bytes": 3674172,
        "actual_data_bytes": 3674172,
        "block_align": 4,
        "nframes": 918543,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 18.6,
      "end_s": 18.98,
      "duration_s": 0.38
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

### hos137_s02_v02_house_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v02.wav",
  "part": null,
  "fails": [
    "delete at ~0:15.48: script 'hit boise offices percent wanted to buy' / heard 'hit boise offices wanted to buy' — listen, then regenerate that sentence alone if real"
  ],
  "warns": [
    "pace 107 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:05.62: script 'silver's microscopic spheres peeled cleanly away in' / heard 'silver's microscopic spheres pealed cleanly away in' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 23.52,
  "duration": "0:23.52",
  "mean_db": -23.3,
  "peak_db": -4.1,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 36,
  "heard_words": 35,
  "wpm": 107,
  "word_diffs": [
    {
      "at": "0:05.62",
      "op": "replace",
      "sounds_alike": true,
      "script": "silver's microscopic spheres peeled cleanly away in",
      "heard": "silver's microscopic spheres pealed cleanly away in"
    },
    {
      "at": "0:15.48",
      "op": "delete",
      "sounds_alike": false,
      "script": "hit boise offices percent wanted to buy",
      "heard": "hit boise offices wanted to buy"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1128960,
    "duration_s": 23.52,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -57.47,
    "max_last_100ms_rms_db": -28.03,
    "last_frame_samples": [
      0.002106,
      0.002106
    ],
    "last_frame_dbfs": -53.53,
    "last_200ms_10ms_db": [
      -22.32,
      -22.5,
      -22.44,
      -23.2,
      -23.2,
      -23.16,
      -23.59,
      -24.32,
      -25.29,
      -26.94,
      -28.03,
      -29.03,
      -29.52,
      -29.92,
      -31.62,
      -35.2,
      -39.39,
      -43.21,
      -50.14,
      -57.47
    ],
    "trailing_below_minus45_s": 0.02,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v02.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4515918,
        "declared_riff_bytes": 4515918,
        "declared_data_bytes": 4515840,
        "actual_data_bytes": 4515840,
        "block_align": 4,
        "nframes": 1128960,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 22.9,
      "end_s": 23.32,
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
  "verdict": "FAIL"
}
```

### hos137_s02_v02_repaired_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v02.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 107 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed",
    "replace at ~0:05.62: script 'silver's microscopic spheres peeled cleanly away in' / heard 'silver's microscopic spheres pealed cleanly away in' — sounds alike (likely the transcriber); listen"
  ],
  "duration_s": 23.52,
  "duration": "0:23.52",
  "mean_db": -23.3,
  "peak_db": -4.1,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 36,
  "heard_words": 36,
  "wpm": 107,
  "word_diffs": [
    {
      "at": "0:05.62",
      "op": "replace",
      "sounds_alike": true,
      "script": "silver's microscopic spheres peeled cleanly away in",
      "heard": "silver's microscopic spheres pealed cleanly away in"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1128960,
    "duration_s": 23.52,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -57.47,
    "max_last_100ms_rms_db": -28.03,
    "last_frame_samples": [
      0.002106,
      0.002106
    ],
    "last_frame_dbfs": -53.53,
    "last_200ms_10ms_db": [
      -22.32,
      -22.5,
      -22.44,
      -23.2,
      -23.2,
      -23.16,
      -23.59,
      -24.32,
      -25.29,
      -26.94,
      -28.03,
      -29.03,
      -29.52,
      -29.92,
      -31.62,
      -35.2,
      -39.39,
      -43.21,
      -50.14,
      -57.47
    ],
    "trailing_below_minus45_s": 0.02,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v02.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4515918,
        "declared_riff_bytes": 4515918,
        "declared_data_bytes": 4515840,
        "actual_data_bytes": 4515840,
        "block_align": 4,
        "nframes": 1128960,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how",
      "start_s": 22.9,
      "end_s": 23.32,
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

### hos137_s02_v03_house_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v03.wav",
  "part": null,
  "fails": [
    "delete at ~0:14.28: script 'hit boise offices percent wanted to buy' / heard 'hit boise offices wanted to buy' — listen, then regenerate that sentence alone if real"
  ],
  "warns": [
    "pace 114 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed"
  ],
  "duration_s": 22.08,
  "duration": "0:22.08",
  "mean_db": -22.4,
  "peak_db": -3.5,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 36,
  "heard_words": 35,
  "wpm": 114,
  "word_diffs": [
    {
      "at": "0:14.28",
      "op": "delete",
      "sounds_alike": false,
      "script": "hit boise offices percent wanted to buy",
      "heard": "hit boise offices wanted to buy"
    }
  ],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1059840,
    "duration_s": 22.08,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -49.99,
    "max_last_100ms_rms_db": -26.83,
    "last_frame_samples": [
      0.006409,
      0.006409
    ],
    "last_frame_dbfs": -43.86,
    "last_200ms_10ms_db": [
      -26.63,
      -27.43,
      -27.58,
      -27.52,
      -26.91,
      -26.11,
      -27.55,
      -27.26,
      -26.89,
      -27.41,
      -28.06,
      -27.45,
      -27.31,
      -26.83,
      -27.59,
      -29.01,
      -30.58,
      -34.45,
      -43.45,
      -49.99
    ],
    "trailing_below_minus45_s": 0.01,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v03.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4239438,
        "declared_riff_bytes": 4239438,
        "declared_data_bytes": 4239360,
        "actual_data_bytes": 4239360,
        "block_align": 4,
        "nframes": 1059840,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how.",
      "start_s": 21.56,
      "end_s": 21.96,
      "duration_s": 0.4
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
  "verdict": "FAIL"
}
```

### hos137_s02_v03_repaired_vo_check.log

```json
{
  "file": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v03.wav",
  "part": null,
  "fails": [],
  "warns": [
    "pace 114 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed"
  ],
  "duration_s": 22.08,
  "duration": "0:22.08",
  "mean_db": -22.4,
  "peak_db": -3.5,
  "pauses_over_1s": [],
  "asr": "faster-whisper small.en",
  "script_words": 36,
  "heard_words": 36,
  "wpm": 114,
  "word_diffs": [],
  "first_minute": {},
  "endpoint": {
    "sample_rate": 48000,
    "channels": 2,
    "frames": 1059840,
    "duration_s": 22.08,
    "frame_ms": 10,
    "frame_stride": 1,
    "last_10ms_rms_db": -49.99,
    "max_last_100ms_rms_db": -26.83,
    "last_frame_samples": [
      0.006409,
      0.006409
    ],
    "last_frame_dbfs": -43.86,
    "last_200ms_10ms_db": [
      -26.63,
      -27.43,
      -27.58,
      -27.52,
      -26.91,
      -26.11,
      -27.55,
      -27.26,
      -26.89,
      -27.41,
      -28.06,
      -27.45,
      -27.31,
      -26.83,
      -27.59,
      -29.01,
      -30.58,
      -34.45,
      -43.45,
      -49.99
    ],
    "trailing_below_minus45_s": 0.01,
    "path": "/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/02_Voiceover/J3739_shorts_v02/hos137_s02_v03.wav",
    "format": "wav",
    "completeness": {
      "complete": true,
      "format": "wav",
      "reasons": [],
      "details": {
        "valid_riff": true,
        "file_bytes": 4239438,
        "declared_riff_bytes": 4239438,
        "declared_data_bytes": 4239360,
        "actual_data_bytes": 4239360,
        "block_align": 4,
        "nframes": 1059840,
        "byte_count_exact": true
      }
    },
    "last_word": {
      "word": "how.",
      "start_s": 21.56,
      "end_s": 21.96,
      "duration_s": 0.4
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

Repository validation: `check_all.sh 02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World` → `ALL CHECKS PASS` (full output CHECK_ALL.txt). Voice desk duration remains FAIL.
