# HOS 009 s04 v02: When Did Halley's Comet Come Back? (J4292 RETAKE, DRAFT, NOT PASSED)

Retake of v01 (Newton's cannonball) per Gemini Acting-Chief RETAKE, desk #7313910265 / PR #870 comment #7313910832.

- Master: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J4292/v02/hos_009_s04_halleys_comet_v02.mp4`, sha256 `314ff8d8…62bdc`, 18.90 s, 952x1692, NAS parity matches.
- VO: locked `hos_009_part05_falling_around_the_world_v01.mp3` 14.80-33.75 s, atempo 1.00. Only edit: the silence after "seventeen fifty-eight." (23.76-25.02) tightened to 0.45 s by dropping 23.985-24.795 (0.81 s). No spoken word changed.
- Spoken: "Halley used Newton's law to work out the path of a bright comet, and he made a bold prediction. It would come back in seventeen fifty-eight. Halley died years before it was due, but on Christmas night seventeen fifty-eight, the comet appeared in the sky right on time." It loops back into "Halley used Newton's law…".
- Picture (each plate once, plus the terminal loop of the opening plate; holds 2.6-5.2 s; no flips):
  - 0.00-2.60 `part05 03_halley_comet_path_t1` @2.50: pen draws the comet's ellipse round the Sun (frame 0 + hook "Halley named the year his comet would return")
  - 2.60-7.70 `part04 08_halley_visit_t1` @0.50: Halley in Newton's rooms; WHO card "Edmond Halley 1656 to 1742" (dates from the 009 script) at 2.80-5.70, inside this one shot, on shoulder/table, clear of the face
  - 7.70-12.80 `part05 03_halley_comet_path_c1_t1` @1.00: marker travels the inked ellipse
  - 12.80-18.00 `part05 04_comet_1758_t1` @1.00: Christmas night 1758, watcher at the telescope, comet in the sky
  - 18.00-18.90 terminal loop: `03_halley_comet_path_t1` [1.60, 2.50) into frame 0
- Deviations from the retake brief (for the Chief to rule on):
  1. Four plates, not three. Unmodified picture_qa has SAME_STRETCH = 10 s, so each 8 s plate can appear once. Three KEEP plates alone forced 5-8 s holds (v01's fail). I added `03_halley_comet_path_t1`, the sibling render of KEEP `03_halley_comet_path_c1_t1`. The KEEP list's `04_comet_1758_c1_t1` does not exist.
  2. Frame 0 is the pen-drawn path, not `04_comet_1758`. When I measured the gate's own `frame0_diff_0_1_5s` on the telescope plate it read 0.77-1.25 at every in-point I tried (fail < 1.50). The drawn path @2.50 reads 3.54.
  3. Which figure in `08_halley_visit` is Halley: I cropped the younger long-haired man, following the 009 script ("Halley, about twenty-eight… across from an older Newton"). Please confirm.
- Title: "When Did Halley's Comet Come Back?" (alt "How Did Halley Predict His Comet?"). public_search.py: no autocomplete for either; weak top results (`public_search_2026-12-01.json`).
- Gates (unmodified, all exit 0): sfx, open, picture (+ terminal loop v3), polish, music, vo. Warns: open motion 9.4 < 10 in the first second; polish low detail on one row (0.0499 vs 0.0501); upscale 2.35x softness notes.
- Not done by the producer: blind audio check and moving-picture check. heard=false, watched=false.
- £0, 0 credits. Never uploaded.
