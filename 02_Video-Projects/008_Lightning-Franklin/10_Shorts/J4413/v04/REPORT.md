Codex covering J4413 — HOS 008 Leyden-jar Short v04 repair.

Built a separate s07_leyden_jar v04 from PR #878. Removed the late WHO card. One compact, sourced WHEN label, “Late 1740s”, fades over moving picture at 2.45–4.90 s, inside the centre band (x32–243, y578–644). Philadelphia remains source context in metadata. The out point is earlier than the 5.60 s target because phone sheets showed the hand rising into that space after 5 s. The card is gone before the hand rises. Ink tick moved to 2.45 s. Full film is now 40 px with a 6 px outline; exact long title remains at 9.00–13.80 s.

Gemini independently verified date/location and appended exact quotes/URLs to FACT_NOTES: 1751 primary edition (Smithsonian/Dibner copy), Franklin Institute and American Philosophical Society. Founders Online returned an anti-bot challenge; it was not bypassed. Installed Argon identifier used: gemini-pro-orchestrator-argon. Its findings are preserved without rewriting.

VO and bed stems match v03 byte for byte; pause edits and picture cuts also match. No spoken word, plate, runtime or native loop recipe changed. Final mix peak limiter was adjusted after the moved tick exposed a true-peak failure; every final gate was rerun. Failed intermediate mixes were not approved. An initial NAS draft with the longer card is preserved under J4413/v04; it is superseded by the exact v04-final master below.

Master: /Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4413/v04-final/hos_008_s07_leyden_jar_v04.mp4
SHA-256: e08bd1ded93bd7c25ef4d3bfaa591c44341c37e1b2fa4e70d878c72cd817f4ff
Five NAS files verified against local hashes (NAS_PARITY.json).

All six unmodified gates exit 0:
```
SFX level PASS: VO -20.6 LUFS, SFX -48.9 LUFS, 1 hits
PASS  hos_008_s07_leyden_jar_v04.mp4  dur=18.87s  audio=-16.6dB  motion=21.44  f0diff=3.12  cut1=2.8s  vo_onset=0.00s  tail_gap=1.07s  vo_src=/Volumes/MiniWork/scratch/J4413-output-v04/stems/vo.wav  dhash=04f023b819b0df57
picture QA PASS: 0 of 6 cuts fail, 6 to look at -> /Volumes/MiniWork/scratch/J4413-hos/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4413/v04/picture/PICTURE_QA.md, /Volumes/MiniWork/scratch/J4413-hos/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4413/v04/picture/picture_qa_review.jpg
polish gate PASS: 0 of 6 rows failed, 1 to look at -> /Volumes/MiniWork/scratch/J4413-hos/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4413/v04/polish.json
music gate PASS: lightning008_score_bed_v02.mp3, 539.6 s, about 66.7 BPM, brief Pace: 64-72 BPM
PASS  vo.wav  0:18.85  mean -23.5 dB  peak -4.0 dB  188 wpm
```

Phone sheets cover date, the full title interval and the now-clear late jars. Codex inspected stills only, not audio or motion. Independent exact-hash QA is J4414, followed by elected-Chief ruling and Ben’s final watch. No media approval is inherited from v03.

Warning correction: v03 low detail was jar_3, not jar_2. In final v04, polish’s low-detail warning is jar_5 (the removed WHO text no longer adds edges). All six picture rows retain upscale warnings. Reviewer must inspect these. Music passes, but comparison against the two unavailable zoo beds did not run; no cross-library comparison is claimed.

Repository check_all.sh: ALL CHECKS PASS. No change to the long’s approval/stage, no upload, scheduling, YouTube, Buffer or spend. £0 / 0 credits.

Worktree: /Volumes/MiniWork/scratch/J4413-hos
Branch: codex/J4413-v04
Thread read to #7346757662.

Review sheets: verified NAS paths/hashes in PHONE_SHEETS.json (date, full title, late jars, full-cut/opening and picture warnings). Publication branch: codex/J4413-v04.
