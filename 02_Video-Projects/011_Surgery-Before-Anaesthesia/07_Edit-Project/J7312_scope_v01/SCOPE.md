# J7312 — opening constraints and alternatives

MacBook worker `macbook`, 28 December 2026. No compliant t02-prefix solution under the brief's simultaneous constraints. This is a constraint finding, not an exhaustive visual audit of the library or a picture PASS.

## Binding conflict

`studio/RULES.md`, Polish pass, requires picture changes every 4–6 s. Its faster-cut exception applies to 008–010 only, not 011. J7312 forbids waiving picture-change rules, freezing or stretching. J5669 v03 permits t02 only f0–35 inclusive at 24 fps: [0,1.5). A cut from that prefix necessarily occurs before the 4 s minimum. Any transition that continues displaying t02 beyond 1.5 s exceeds the reviewed source window. A cut earlier only increases the conflict. Therefore this requested prefix route cannot be compliant as written, irrespective of the second source.

## Exact inputs checked locally

SHA-256 calculated from NAS bytes this session:

- `04_Generated-Clips/J7297_p1_01_t02_clips_v01/P1_01_lite8s_t02_silent.mp4`: `6206278f82942a2f860eaab416226d7486abef2fbeca4e2a18de614a92e13e97`. Only proposed source window [0,1.5), f0–35; independent visual recommendation remains J5669's, not a new MacBook acceptance.
- `04_Generated-Clips/hybrid_v01/P1_01b_t01.mp4`: `a702ed751f711095200ffae98a2a3410d063da2c0c67a029a477924ae5be2dc3`. Existing P1:03 source [0,3.8), described in v06b as an empty strapped chair and surgical case. Potential contrasting before-state, not accepted as an answer-image replacement.

## Concrete alternatives for Chief scoping

1. Omit t02 entirely and identify a different existing moving ether-demonstration source able to sustain 4.20 s. Require source-level visual review, exact window/hash and two-sided join evidence before approving a replacement. The original P1:01 binding is not presumed clean: F01 supersedes its earlier KEEP recommendation. This route respects the picture band but a qualifying source has not been established here.
2. If the Chief explicitly resolves the 1.5 s cut conflict, a bounded candidate is t02 [0,1.5) at timeline [0,1.5), then chair [0,2.7) at timeline [1.5,4.2), followed by unchanged P1:02 at 4.2. This is NOT compliant under current instructions: both 1.5 and 2.7 s holds fall below 4 s. Chair repeats at P1:03 [10.4,14.2), so review repetition and semantic contrast as well. Do not build on this suggestion without new scope.

Both fixed-duration alternatives keep narration untouched, P1:02 at 4.2–10.4, title ending 3.88, promise ending 9.92, and every later timeline position (including 25/45 s milestones) unchanged. Route 2 retains the accepted answer image at frame zero but loses it at 1.5; Chief must judge the contrast against the spoken question. No milestone PASS is claimed. Moving the promise earlier instead would desynchronise its locked narration and is not proposed.

No join media was produced: there is no compliant candidate to submit for join acceptance. A frame-sheet attempt stopped because the default Python lacks Pillow; no dependency was installed. No full render, generation, spend, source modification, NAS write or live operation occurred.

Preserve all resolved v02 findings and all six F08 placements. J4644 must call `draw_label_at` with `OVERLAY_PLACEMENTS_v01_j7286.json`. J5669 independent recheck follows any Chief-approved repair. J4643/J4644 remain held. Chief review required; no release.
