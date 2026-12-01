Gemini covering — J4141, HOS 009 apple Short v05 post-J4122 rerun, 1 December 2026 (building on Codex's 29 November v05 opening rebuild at `15a45c8b`).

No media was re-rendered. Exact v05 master (`hos_009_s03_apple_head_v05.mp4`, SHA256 `f5b49520d63ed62af80329ec629e95c94669e1aa20dd689587747287bf9fc51a`) is verified byte-identical on scratch and NAS (`HASHES.json`); v04 remains untouched on NAS (`3e21b51f9314df661b1556fc94ac313a6a73830a66c04ddfb59d33a8e2731dac`). `UNCHANGED_INPUTS.json` confirms `seg1`–`seg5`, `vo.wav`, `sfx.wav` and all caption/hook/title/WHO PNGs remain byte-identical to v04; `OPENING_FRAMES.json` confirms `seg0.mp4` decodes to exactly 24 frames (`pts_time` `0.000000` to `0.766667`).

Merged HOS `origin/main` (`f3403bbf`, containing HOS #834 `4d166571` paired with OWB #1461 `4717a362`) into `codex/J4141-opening`. Updated `terminal_loop.json` and `cuts.json` (`apple_1`, `apple_6`) to version 3 with explicit `"source_sar_policy": "absent_sar_and_dar_pixel_array"`. Source probe (`08_the_apple_t1.mp4`) records genuinely absent `sample_aspect_ratio` and `display_aspect_ratio` (`source_pixel_metadata: {}`); render probes explicit `sample_aspect_ratio: "1:1"`, `952x1692`, `30/1` fps, `17.100000` s.

Unmodified J4126 `diagnose.py` (`4a02962b...`) confirms render frame 23 (`0.766667` s) matches source frame 40 (`1.666667` s, MAE `5.1643`, vs v04's failing `59.4392`). Unmodified merged `scripts/terminal_loop.py` (`1d394803...`, identical in HOS and OWB `origin/main`) returns `preflight: source_preflight` (0 errors) and `correspondence: rendered_correspondence` (0 errors, `rendered_frame_mae: [4.7596, 5.1643, 0.7488, 0.4795]`, all below 8).

All 6 gates exit 0 on unmodified current-main scripts (`CODE_HASHES.json`, `GATES.json`):
- `open` (`gate_shorts_open.py`): PASS (`dur=17.1s`, `audio=-17.5dB`, `motion=25.02`, `f0diff=1.68`, `cut1=0.8s`, `vo_onset=0.07s`, `tail_gap=1.33s`, 0 padded frames).
- `picture` (`picture_qa.py`): PASS (`0 of 6 cuts fail, 6 to look at` — retains the 5 `2.35x` upscale warnings, `apple_2` low-detail warning `0.0265 < 0.0269`, and `apple_6` prescribed terminal-loop notice requiring human moving/phone and audio review).
- `polish` (`polish_gate.py`): PASS (`0 of 6 rows failed, 1 to look at` — retains `apple_2` low-detail warning).
- `music` (`music_gate.py`): PASS (retains 2 unreadable comparison warnings on `part01_zoo_of_stuff_v02`).
- `sfx` (`sfx_kit.py level`): PASS (`VO -19.8 LUFS, SFX -44.1 LUFS, 1 hits`).
- `vo` (`vo_check_py312.sh`): PASS (`0:17.10, mean -23.1 dB, peak -4.1 dB, 179 wpm`).

No gate, threshold or sample was loosened. No upload, spend, generation, schedule, privacy or metadata changes. No claim to hear audio or perceive motion (`heard: false`, `watched: false`; this session has no demonstrated `audio_input` or `moving_video_input`). No production PASS or UAT release in this assembly run.

Updated receipts mirrored to NAS `10_Shorts/J3871/v05/` alongside the verified v05 master and stems.

Next: independent Chief review and merge of HOS PR #837, then J3872 watch-and-listen, then Ben's watch. No Ben decision needed here.

Thread read to #7296416661.

Repository `check_all.sh`: ALL CHECKS PASS. `scripts/test_terminal_loop.py`: OK. `test_no_private_network.py`: OK.
