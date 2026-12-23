# J5932: v05 geometry guide and prompt for HOS 011 P4:09a ONLY (fix level knees)

Producer: Claude Code (`claudecode`), 14 December 2026. **Preparation only. Nothing here is accepted.** An independent, non-producer Chief must review this before any Flow attachment or the single-row v06 Create (1 Create max, 0 retries, 0 credits, GBP 0). Nothing was generated, no Flow page was opened, 0 credits and GBP 0 were spent. `draw_guides_v05.py` draws plain vector shapes with PIL and reads no image file; no archive or generated pixels were used. I viewed DSC04197 (NAS `J2563_archive_sources_v08/P4_08b_ether_monument.jpg`, sha256 `a97f61e85f41…`) by eye only, as a reference; the drawing script never reads it.

**Out of scope (not redrawn, no prompt):** P5:07b v04 (`5f9d1ba7`, J5895), P4:08a v05 (`f622d648`, J5931) and P5:15a v05 (`a7c33f14`, J5931), all ACCEPTED as KEEP_START_ONLY.

## Inputs

- The J5931 Chief ruling on HOS origin/main (`jobs/reviews/J5931/CHIEF_REVIEW.md`, `STILL_DECISION.json`; HOS PR #1103 merged at `f29123b8`).
- HOS draft PR #1096 head `1b6b6f9e`: `draw_guides_v04.py`, `mkprompts_v04.py`, `PROMPTS_v04.json` (sha256 `08356917…`), `CHECKS_v04.md`. v05 is a patch of these; capital, shaft, slab, youth, hands and option-B framing are unchanged code.

## Evidence

New NAS folder `…/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5932_geometry_guides_v05/`: 7 files (2 PNGs at 1376x768 RGB, `draw_guides_v05.py`, `mkprompts_v05.py`, `measure_v05.py`, `GUIDES_v05.json`, `PROMPTS_v05.json`). Every NAS copy matches the local file byte for byte (PNG SHA-256 compared).

| File | sha256 |
|---|---|
| `P4_09a_guide_clean_v05.png` (no lettering; image 3 if accepted) | `e20b07f645fa07e139554e3b63e9469921f99a83aea8e0206538831343bd4578` |
| `P4_09a_guide_v05.png` (labelled, Chief only) | `a26cf759ef70773e12f5c7eefa6b1b3ea7758af8fcee7bf43191b2de4c3c6ad6` |
| `PROMPTS_v05.json` | `1048a7f4651836ca8e75a5afeff3c87351bbf893af4320da87aba248d880ba55` |
| `draw_guides_v05.py` | `d80cc8f4a16cb75421aae219ae316cc96b60697c69e9407ce5ffcc479022dff7` |
| P4:09a row prompt v05 | `f2bf628237d3bc96b9037bb308f4969eda8a487e4e69389fc903afa63ca7ab77` (v04 `de0bfbd1…`) |
| P4:09a resolved full prompt v05 | `ae18a64cbac566e23dcfe4dbf602d11929caf18f9036f9f48bbfa0e65fb2328f` (v04 `637f0b09…`) |

- Guided STYLE LOCK unchanged, sha256 `f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929` (asserted in `mkprompts_v05.py`).
- J5737 anti-leakage suffix unchanged and verbatim, sha256 `15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6` (asserted).
- Attachment order unchanged: `[04_sunny_window_v01.jpg (cdb8b421), 10_mint_jar_v01.jpg (311fe7b8), P4_09a_guide_clean_v05.png]`.
- Read-only checks, nothing written: rejected P4:09a v05 still `5d43fec6`, accepted `f622d648` and `a7c33f14`, v04 clean guide `0bf37c1e` still hash as before; HOS 011 `status.json` on origin/main still `509942803084`. Shared base `_flow_still_v01.py` / `_mint_flow_v01_pass1.py` not opened for writing.

## 1. What changed

1. **Knees (#4), guide.** In v04, the torso's lower-left corner sat at (0.18, 0.64) of the group box, the lap's outline started at (0.16, 0.60), and the man's left elbow stood out at (0.22, 0.50). Together they made a tall grey block over the left thigh, which Flow read as a high left knee. In v05:
   - the torso tapers to a waist that meets the hip inboard at (0.32, 0.76);
   - the left shoulder moves in to (0.22, 0.31) and the left elbow is tucked in over his own body at (0.30, 0.50);
   - the viewer-LEFT thigh is a low, nearly flat outline from the hip to a knee at (0.03, **0.88**) by the left slab corner;
   - the viewer-RIGHT draped knee peak stays at (0.88, **0.43**), behind the youth's ribs and hanging arm;
   - the thin grey 1 px pyramid envelope line is dropped, because it crossed the zone that must read as open sky.

   Measured on the clean guides by `measure_v05.py` (group box 509,74 to 771,470; 0 = top, 1 = slab top):

   | Clean-guide measurement | v04 | v05 |
   |---|---|---|
   | Open background, x 0.00-0.22, y 0.40-0.78 | 64.8% | **100%** |
   | First grey under the shoulder line at x=0.15 | 0.359 (torso block) | **0.833** |
   | First grey under the shoulder line at x=0.18 | 0.359 | **0.821** |
   | First grey under the shoulder line at x=0.05 | 0.826 | 0.841 |
   | Lap top at x=0.97, below the youth's head | 0.424 | 0.424 |

   Honest limit: the left thigh's top edge reaches 0.82-0.84 next to the knee and climbs to 0.76 at the hip, so it sits a little higher than the 0.85-0.92 band at its inner end. The knee itself is at 0.88.
2. **Knees (#4), prompt.** The P4:09a man block (`MON_GROUP_09A`) now says the viewer-LEFT thigh "lies LOW and almost flat, down at the level of the slab top", with "open blue sky above his left thigh and hip". It adds "Nothing tall rises over his left thigh: his left elbow stays tucked in against his own side, over his body, not over his left leg". It keeps the high viewer-RIGHT knee "rising directly behind the youth's ribcage and hanging arm", and "the knees are never level".
3. **Column (#2) and close-up framing, prompt.** `MON_COLS_09A` now asks for ONE fused figure-8 double-lobed monolith of polished warm red granite. The two lobes are carved from one block "with a natural soft vertical shaded crease where the two touching lobes meet", matching DSC04197 as described in the ruling. The prompt bans an air gap, detached cylinders, a pitch-black cutout slit, and any sky or background inside the shaft. The shaft "runs straight down and cleanly out of the bottom of the frame". **"it stands on ONE single unified stepped base collar" is removed** (asserted in `mkprompts_v05.py`). The v04 "never a dark vertical groove, line, stripe…" wording would forbid the natural crease, so it is replaced. `MON_NEVER_09A` drops the twin-base-collar and dark-groove bans, because no base is in this crop. It bans detached shafts and a black slit or gap instead.
4. **Unchanged:** the guide's shaft shading (it passed #2 at J5931), capital, slab and underside, youth, hands, option-B framing, style lock, suffix and chip order.

## 2. Per-feature checks for the v06 P4:09a still (pass all, or FIX)

1. **Capital.** One squat, flat-sided, octagonal oak-leaf frieze block wrapping the shaft top. FAIL on bells, flare, volutes or two capitals.
2. **Column (aligned with DSC04197).** ONE solid fused figure-8 double-lobed monolith of polished warm red granite, with a natural vertical shaded crease where the two touching lobes meet, running cleanly out of the bottom of the frame. A shaded crease is correct and is NOT a defect. FAIL on:
   - an air gap between the lobes, or two detached cylinders;
   - a pitch-black cutout slit, or sky or background visible inside the shaft;
   - a base, collar or steps pulled into this close-up (zoomed out).
3. **Slab.** Flat grey slab with cut-off corners, underside visible from the low angle.
4. **Man's knees.** The viewer-RIGHT knee is unmistakably the high point of his lap, behind the youth's ribcage and hanging arm. The viewer-LEFT thigh lies low and nearly flat near slab level, with its knee by the left slab corner and open sky above the left hip and thigh. FAIL if:
   - the knees are level, or the left knee is the high one;
   - a tall grey mass (an elbow, robe or thigh) rises over the left thigh.

   Measure the knee crests in pixels: the right crest must sit clearly above the left one.
5. **Youth.** Kneels upright between the man's knees, sagging back, head to viewer-right, head joined to neck and shoulders, arm hanging over the raised right knee.
6. **Hands.** Cloth hand touching the youth's chest; supporting hand touching his shoulder.
7. **Framing.** Option B: low angle, blue sky, autumn oak leaves in the corners. No inscriptions.
8. **No leakage.** No red/blue lines, circles, axes, borders, stick figures, flat fills or lettering from the guide.

## 3. Direct visual check of the v05 guides (producer's own look, not acceptance)

I viewed both PNGs and a crop of the group.
- **Clean guide:** the man's torso narrows to his hip. His left arm runs down his own side and across to the cloth on the youth's chest. To the left of the torso, everything from the shoulder line down to the low thigh is empty background. The left thigh is a low wedge ending in a small pale knee at slab level. On the right, the draped lap still climbs to the tall peak behind the youth's arm, so the knees cannot be read as level. It has no lettering.
- **Labelled guide:** callouts mark the low left knee (0.88), the open sky zone, the tucked elbow and the high right knee (0.43), for the Chief only. As in v04, each leader line runs through its own label text. It stays legible, and it is never attached.
- **Departure from DSC04197, for the Chief to weigh:** in the real photograph the man's left forearm and elbow sit out over his left side, above a left thigh whose knee is lower than the right one. The ruling asks for no tall grey block on the left, so v05 tucks the elbow in over his body (guide and prompt). This is a deliberate simplification to stop Flow reading a high left knee, not a match to the real pose. If the Chief prefers the real arm position, only `l_shoulder`/`l_elbow` in `draw_guides_v05.py` and one prompt sentence change.
- **Risk to watch:** the torso's straight left edge now drops vertically to the hip. Flow could render it as a high hip rather than a knee. The prompt's "lies LOW and almost flat" and the flat thigh outline should guard against that, but only a still can prove it.

## Holds and scope

Never attach the rejected P4:09a stills (v04 `fd8b27fd`, v05 `5d43fec6`), any labelled guide or any archive photo. Preserved untouched:
- all originals and accepted starts;
- the v01-v04 guides and the v03-v05 stills;
- HOS `status.json`;
- HOS PRs #1102, #1096 and #1079;
- the J5717, J5729, J5924, J5668, J5669, J5678, J4643, J4644 and Ben holds.

This is not a picture-stage PASS, a Create authorisation or a Flow attachment approval. Next: independent non-producer Chief review of this guide and prompt. Only if both are accepted does a separate single-row v06 still job follow (1 Create max, 0 retries, 0 credits, GBP 0).
