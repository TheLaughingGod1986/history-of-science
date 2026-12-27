# J7177 v07: HOS 011 repairs F04-F07 per the Chief ruling on J7179

Claude Code (claudecode), 27 December 2026. I produced these corrections, so I am not their reviewer. Nothing here is accepted. Zero money, zero credits, no generation. I judged from still frames and measurements only. I claim no motion or audio review.

Ruling applied: Chief (claude) on J7179, HOS PR #1350, 27 Dec 00:44Z. F01, F02 and F03 need Flow remints. They are not authorised here and stay open for the Chief's separate job.

Unchanged: the PICTURE_PLAN v06b (a0055f4b…, sha asserted by `build_v07.py`), row order, in/out and durations, delta -13.92, both WAVs, the 5/8/15/25/45 milestones, every other row binding, and all originals on the NAS.

| Finding | v07 change | New binding / value |
|---|---|---|
| F04 | P4:08a (328.52–335.58) becomes an archive composite of the Moulton stereoview, left panel (NYPL G90F337_135F, PD-Scan/PD-US, source sha256 e23821ab…a926). It uses the v08 house mat and paper. The float view window is 92 % of the panel height and tilts slowly from the top to the base (0 → 90.66 px). It is scaled 0.8555 (a downscale) to 909×900. The whole monument, from the group down to the granite basin, is in frame on every frame. The credit is baked for the whole row: `Ether Monument, Boston Public Garden. John S. Moulton, c.1865-90. NYPL / Public domain`. There is no label. | `P4_08a_arch_ether_monument_moulton_v07.mp4` 9abd20d1bfba2ab5ad9d428d10ff902efc1d460b07a590e70652942b4f3f9269, 212 frames at 30 fps, all distinct |
| F05 | P4:07a uses a fixed crop `1080:608:4:112` of the **unpatched** original d9642bf1…6e74, scaled with Lanczos to 1920×1080, across all 192 frames. There is no temporal edit, fill, freeze, stretch, blur or inpaint. The delogo binding 1a4f0159… is not used. | `P4_07a_lite8s_t01_crop1080x608_v07_silent.mp4` 019d04e9655d6df3adbb663860346aafe54d9dccc604c9e1ad9256165943eae2, 192 frames at 24 fps, window [0, 5.35) |
| F06 | The "No claimant named" card is dropped from external_overlays and unified_timeline. It is added to `held` with the reason. | cue schedule v07 |
| F07 | No change. P4:08b stays affe8881…834a, a candidate for J5669. The v06 `credits[]` row for P4:08b still carried the pre-F07 sha 5961c817. I corrected it to affe8881. Its times are unchanged. | — |

## Checks (CHECKS_v07.json)

- Full decode with `-xerror`: 0 errors on both new files. Frame counts: P4:07a 192 (129 needed for [0, 5.35)), P4:08a 212 (212 needed for 7.06 s at 30 fps).
- Magenta detector: a pixel counts when (r+b)/2 − g > 60. I calibrated it on the original, where the spot peaks at 86 on f128 and every other used frame stays ≤ 50. Original used window: 36 px on f128 only. v07 crop: **0 px on every used frame f0–f128**. One frame outside the window, f149 (6.21 s), shows 119 px inside the crop. It is never used.
- Cue schedule v07: 70 unified events (−1 F06 card, +1 F04 credit), 0 overlaps in unified, baked and external. One label or credit at a time. The P4:08a credit ends at 335.58, where the P4:08b credit begins: two adjacent credits, not stacked.
- Half-second and full-size evidence is on the NAS at `07_Edit-Project/J7177_repairs_v07/evidence/`: `p407a_v07_halfsecond_sheet.jpg`, `p408a_v07_halfsecond_sheet.jpg`, `p407a_v07_f000/f064/f128_fullsize.png`, `p407a_v07_f128_lowerright.png` and `p408a_v07_f000/f106/f211_fullsize.png`.
- A first F04 render had an en dash that the credit font cannot draw, so a gap showed in "1865–90". I moved it aside, not deleted, to `04_Generated-Clips/J7177_repairs_v07/superseded_endash_glyph/`. The bound render uses a plain hyphen.

## For the reviewer (J5669)

- F04: P4:08b cuts straight to the CC0 DSC04197 close-up of the same monument. It is a different photo, so it is not a repeat, but the cut needs checking.
- F05: the crop loses the inkwell/quill at the far left and the right tip of the loose sheet.
- This is not the full set. F01–F03 are still open, so J5669 cannot pass the film on v07 alone.

## Files

`BINDING_MANIFEST_v07.json` (one manifest for all four), `OVERLAY_CUE_SCHEDULE_v07_j7177.json`, `build_v07.py`, `render_f04_moulton_v07.py`, `checks_v07.py`, `CHECKS_v07.json`, `f04_render_result.json`.
