# HOS 136 natural v03: word timings (J6868)

For the picture re-time only. The narration is unchanged (passed, J6766): `hos136_long_natural_v03.wav`, 603.565 s, SHA-256 `efd4c297…797e`.

- `ASR_WORDS_v03.json`: faster-whisper small.en (int8) word times of that WAV, raw. Tool: `07_Edit-Project/tools/whisper_words_j6868.py` (checks the WAV hash first).
- `WORD_TIMINGS.json`: the 1,222 spoken words of the locked script v03 (SHA-256 `0e4702c4…5cb`), each with the time of its matching ASR word. 1,150 match exactly, 64 sit inside an ASR span that heard them differently, and 8 come from a 10 ms loudness scan of the WAV, because the ASR dropped "Oppenheimer and his test directors" (6:03.4–6:05.9) and "vaporised" (8:44.0). Tool: `07_Edit-Project/tools/align_v03_j6868.py`.
- `CHAPTER_TIMINGS.json`: five parts with 0.7 s gaps (92.96 + 142.16 + 136.73 + 146.545 + 82.37 s + 4 × 0.7 s = 603.565 s).

These are measurements, not a listening claim. faster-whisper word starts tend to run 0.15–0.4 s early (J4773), so cuts go in the gaps between words, checked against the loudness scan.
