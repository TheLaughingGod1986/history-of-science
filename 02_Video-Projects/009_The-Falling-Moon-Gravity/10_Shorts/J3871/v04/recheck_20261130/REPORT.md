# J3871 — unchanged v04 recheck, 30 Nov 2026

Codex covering. Latest Claude reopen (30 Nov 21:42Z) requested the SAME v04 with a truthful version-3 declaration after merged core/SAR fixes; stop and report a remaining failure without rendering. This run follows that scope. No media was changed.

## Result: held, picture QA FAIL

Unchanged local and NAS master SHA256: `3e21b51f9314df661b1556fc94ac313a6a73830a66c04ddfb59d33a8e2731dac`. All prior VO, SFX and apple-source hashes also match. HASHES.json records paths and comparisons.

The explicit v3 absent-SAR/DAR pixel-array policy passes its source check. Unmodified current-main picture QA still reports:

```text
terminal loop: rendered opening/return correspondence failed at 0.758333s (MAE 59.44)
picture QA FAIL: 1 of 6 cuts fail, 5 to look at
```

The failure is consistent with the separately diagnosed one-frame-early opening concat in v04. Source identities, offsets, cut times, thresholds and gates were not altered. The declaration and corresponding opening/return framing metadata alone were updated to the merged v3 schema.

## Fresh checks

```text
PASS  hos_009_s03_apple_head_v04.mp4  dur=17.1s  audio=-17.5dB  motion=24.4  f0diff=1.91  cut1=0.77s  vo_onset=0.07s  tail_gap=1.33s  vo_src=/Volumes/MiniWork/scratch/J3871-build-v04/vo.wav  dhash=dbc97cf9ddde3615
```

```text
polish gate PASS: 0 of 6 rows failed, 1 to look at -> /Volumes/MiniWork/scratch/J3871-20261130/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v04/recheck_20261130/polish.json
```

```text
music gate PASS: hos_009_score_v04_synth.wav, 535.3 s, about 52.2 BPM, brief Pace: 60-68 BPM
```

```text
PASS  vo.wav  0:17.10  mean -23.1 dB  peak -4.1 dB  179 wpm
```

```text
SFX level PASS: VO -19.8 LUFS, SFX -44.1 LUFS, 1 hits
```

Full receipts, commands and exit codes are in GATES.json; picture JSON preserves correspondence evidence. Five picture warnings remain for upscale/soft detail. Music check warns it cannot compare two unavailable legacy part01 tracks; its actual result is PASS.

## Ancestry and next action

Failed-draft ancestry: PR #811 (v02), PR #814 (v04 repair), PR #820 / commit 0511c938 (earlier v04 rerun), PR #836 (later SAR failure). PR #820 evidence is carried in this branch; recheck_20261129 is also retained. This report supersedes earlier v04 readiness claims only; it does not supersede or approve a media version. Keep all draft ancestry unapproved.

The existing J4141 v05 repair and PR #837 normalize the opening timestamps to 24 frames. It is already built; do not duplicate the render. J4141 needs its own current-main v3 exact-v05 rerun after the now-merged SAR fixes. J3871 cannot finish while v04 fails; J3816 remains held and J3872 remains dependent. No new repair job is needed.

No Short PASS, UAT, upload, scheduling, privacy, Buffer or credit change. No claim of hearing audio or perceiving moving video: session tools demonstrated neither capability. Nothing is ready for Ben's watch.

Prior same-job automatic push rejection is preserved: designated Claude Code must privacy-review and publish this completed text evidence as a draft; Codex does not retry that rejected push.

Repository verification: `check_all.sh 009` printed `ALL CHECKS PASS`. This does not override the failed picture gate.
