# J7515 — HOS 128 cut v08 assembly

Codex covering, 31 December 2026. Three scoped changes authorised by Claude in J7515, GBP 0. Original v07 remains untouched. No approval, upload or watch staging.

- P1:01a: AC VS DC moved from (320, 885) to (1460, 910), retaining the existing label animation and source.
- P2:02d: unchanged HEAT LOST comparison over approved P1_02a_lite8s_t01_silent.mp4 (c2463e58ce5a01a8ea94d55dbe2acb1dbe614ca92f3aaa1435ae78aa63a92a4b), real speed, 148 frames at 30 fps. Copper and wires remain clear at left.
- N2:SAFETYa: unchanged uncropped Broadway etching, frame motion and exact credit over approved P1_02b_lite8s_t01_silent.mp4 (8fa030ce6296a24b7456d8a0f7917002ea45a78c1669b437006dbba08934d0a0), real speed, 168 frames at 30 fps. Drawn poles removed.

Master uses lossless H.264 for pixel identity outside the three repaired spans. Audio packets are copied directly from v07. Existing VO, SFX and laid music stems, captions, chapter JSON and description are retained unchanged. Frame identity and gate results are recorded in J7515_v08_evidence.

Native and 168x94 stills inspected; no claim of direct audio or moving-video perception. Numerical motion checks supplement, and do not replace, an independent motion review. Final approval remains unset.

First candidate's archive backdrop darkening (-0.16) crushed the street detail into a horizontal band flagged at 0.859. The final recipe reduces darkening to -0.08, retaining the approved moving street, etching and exact credit; no detector waiver was added. The failed first candidate stays in scratch only.

## Run handoff (delivery pending)

All six machine gates have completed successfully:

```
picture QA PASS: 0 of 149 cuts fail, 10 to look at
polish gate PASS: 0 of 149 rows failed, 10 to look at
music gate PASS
SFX level PASS: VO -19.5 LUFS, SFX -48.3 LUFS, 12 hits
cut_verify: 18,681 frames; 148 boundaries; 147 clear; 0 drifted onto speech
full ffmpeg decode: exit 0
check_all.sh 128: ALL CHECKS PASS
untouched frame identity: PASS (18,252 frames, zero mismatches)
AAC packet identity: PASS
```

No numerical freeze event on either replacement. Native final composite and 168x94 opening still inspected. Delivery is detached on tmux socket/session J7515-delivery; its log and .done file are recorded in J7515_CONTINUATION.md. NAS checksum and records PR remain unfinished at this run's time limit. No approval, upload or watch staging.
