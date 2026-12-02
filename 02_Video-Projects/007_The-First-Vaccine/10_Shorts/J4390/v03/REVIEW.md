# J4390 — HOS 007 James Phipps Short, v03

Codex covering. 2 December 2026. Assembly handoff only; **FIX, not a Short PASS**.

Recovered Claude Code's existing HOS 007 selection and completed its draft. The selection record has 007 and 009 tied at four built Shorts, 008 at five, and later films unlocked. No replacement source was chosen. Title draft: **Who Was James Phipps?** Alternative checked: **First vaccine James Phipps**. Neither phrase was suggested by signed-out autocomplete; title is not locked.

The 18.533 s, 720×1280, 30 fps draft uses only the locked part03 v02b narration (19.80–31.20 + 31.96–38.08 seconds), the locked master v04 picture and this film's existing score. It burns captions throughout, the parent title at 9–14 seconds, and a fading date call-out. No speech speed change, new generation, spend or upload. Corrected caption “Jenna” to “Jenner”; shortened the earlier 20.53 s draft; reduced upscale from 2.67× to 1.78×; reframed James rather than the gap between the people; removed the repeated picture frames in the breath. Existing score was checksum-verified into the worktree's own 05_Music for the unchanged music gate.

Private review master:
`/Volumes/data/studio-live/History Of Science/02_Video-Projects/007_The-First-Vaccine/10_Shorts/J4390/v03/hos_007_s06_james_phipps_v03.mp4`

SHA256: `5d4ade61e361be613797bd66a1a0a770c0bc3d90d8e50e97118e006c87c45960`
Stems and all gate reports are alongside it. SHA256SUMS.json records the saved files. This is not UAT and carries no approval.

## Automated checks

All six unchanged checks returned exit 0. Exact output:

```text
PASS  hos_007_s06_james_phipps_v03.mp4  dur=18.53s  audio=-17.3dB  motion=17.84  f0diff=3.76  cut1=1.77s  vo_onset=0.18s  tail_gap=0.75s  vo_src=/Volumes/MiniWork/scratch/J4390/render_v03/phipps/vo.wav  dhash=014ce3e3073e7ebf
PASS  vo.wav  0:18.52  mean -24.9 dB  peak -5.1 dB  162 wpm
SFX level PASS: VO -21.8 LUFS, SFX -43.7 LUFS, 1 hits
music gate PASS: vaccine_score_bed_v01.mp3, 531.1 s, about 60.0 BPM, brief Pace: 58-64 BPM
Picture QA: PASS (4 cuts, 0 fail, 1 warning)
polish_gate verdict: PASS
```

Picture QA's warning groups the edited master as one source for 18.5 s; the visual sheet shows its distinct hand, boy, writing and house shots. It also flags low detail at 0:06. Open gate warns of 0.18 s narration onset and a possible soft-fill appearance at 14–15 s. The builder uses a full-frame crop with no padding; the still sheet shows soft real room detail there. Music PASS includes warnings that some comparison beds were unavailable. VO PASS includes the “Jenna”/“Jenner” sounds-alike warning and specifically asks for listening. See full logs; none of those warnings is silently approved.

## Required fixes before a Short PASS

1. **OPEN — FIX.** Speech starts “On the fourteenth of May”, introducing the date before the subject and surprise. The fact caption improves the picture but does not meet the spoken opening rule. Select/reorder a usable passage from this long's locked narration; no new words or spend.
2. **LOOP — FIX.** The ending “about eight years old” and date-first opening do not form the prescribed spoken loop, and the house at the end does not match the opening hand shot. Build a deliberate loop from cleared moving picture, with an evidence contract if source frames return.
3. **STYLE — FIX.** Move the date off James's hair/face while keeping it within the central band and outside 0–2 and 9–14 seconds. Consider shorter parent-title display lines for phone readability while preserving its exact wording.
4. Trim leading narration silence and re-run affected gates. Verify the source word timing at joins against the locked recording, then listen and review motion using a session with demonstrated input capabilities. This session inspected stills and measurements only; no hearing or motion review is claimed.
5. Recheck the exact current parent listing title before upload packaging, and get autocomplete support for a final search title. Never upload this draft.

The six automated PASS results do not override these house-rule failures. No final OK or Ben watch request is issued. Per the job brief, park for Short PASS review with these concrete faults; the next action is editing, not waiting for a Chief to become available.

System disk check found about 8 GB free. Required nas_offload.py --apply completed, NAS available, zero eligible folders; the build used MiniWork scratch. No NAS item was deleted. Nothing on YouTube or Buffer changed.

Thread read to #7341960496.

Repository validation: `00_Brand/Channel-Setup/tools/check_all.sh` → `ALL CHECKS PASS`; `git diff --check` clean; builder compiles. The first checks hit missing worktree npm dependencies; rerun used the shared checkout’s existing node_modules through an ignored symlink and a scratch npm cache. No package installation or code change was needed.
