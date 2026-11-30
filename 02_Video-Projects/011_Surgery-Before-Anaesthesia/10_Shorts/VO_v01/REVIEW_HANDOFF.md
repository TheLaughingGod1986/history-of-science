## J3742 — 30 Nov 2026: Shorts VO v01 recorded, listening review pending

Codex recorded the exact locked v03 words (SHA-256 fdc9364761d275fbe7566e36a06bd2227bca737650cb21656dcbf44705f65205) using Ben Orbit Narrator / eleven_v3, base speed 1.04. Both dry runs completed first. S01: 226 characters, 16.48 s. S02: 244 characters, 18.24 s; first word 0.08 s (within 0.15 s). No atempo applied (1.0), trims, word changes, pickups or retakes. Textually, each final “which is why” runs into its locked first sentence; audible loop delivery still awaits listening.

```text
PASS  hos_011_s01_vo_v01.wav  0:16.48  mean -22.7 dB  peak -3.8 dB  153 wpm
PASS  hos_011_s02_vo_v01.wav  0:18.24  mean -22.9 dB  peak -3.9 dB  135 wpm
   warn  pace 135 wpm (< 145); expect a long film — see STUDIO_PLAYBOOK.md §4 speed
```

Both independent faster-whisper word checks ran using vo_check_py312.sh and passed. S01 Scribe: 100%, zero mismatch runs. S02 raw Scribe: REVIEW 90.24%, only numeric formatting (“eighteen forty-two” → “1842”, “twenty” → “20”); independent normalized vo_check PASS. Keep the original REVIEW result intact for the listener. S02's 135 wpm warning is informational; actual 18.24 s is inside the Shorts band. No warmth, pronunciation, stumble or audible loop review is claimed by this text/still-only session. Neither Shorts VO nor picture is approved.

Evidence: 10_Shorts/VO_v01/MANIFEST.json, per-take TAKE metadata, exact extracted scripts, raw Scribe word timings, independent check output, and redacted spend receipts. Audio is excluded from git. Durable media: /Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/10_Shorts/VO_v01 (checksum verification recorded in COPY_VERIFIED.json).

Live subscription before recording: 128179 credits, paid extension disabled. 470 TTS characters requested successfully; subscription counter remained at zero usage (lag), so the guard's local spend receipts are retained. No money, picture generation, upload, scheduling or Studio changes. Higher-priority long VO jobs J3670/J3678 are currently dated January, and credit was ample.

The brief's outer desk-lock wrapper conflicted with the current built-in el_guard lock and refused before spend. As the current audio README explicitly says, subsequent calls used el_guard's one-recorder lock alone; no guard bypass or lock override.

Next: a reviewer with demonstrated audio_input listens to both NAS WAVs, confirms the S02 numeric pronunciations and both causal loops, then Chief decides VO PASS. No Shorts picture spend until that decision.

Repository validation: check_all.sh for HOS 011 completed after using the existing ignored dependency directory and a writable task-local npm cache.

```text
ALL CHECKS PASS
```
