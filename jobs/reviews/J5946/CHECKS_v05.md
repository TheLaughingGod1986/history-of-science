# J5946 — CHECKS for a future HOS 011 `P3:08b` v05 start still (guide-assisted)

Producer: `claudecode`. For the independent non-producer Chief. These checks apply to the single v05 Create that may follow
only if a Chief accepts this guide + prompt (1 Create max, 0 retries, 0 credits / GBP 0). Any single FIX line = FIX.

Inputs to verify before the Create (exact_ref_count = 4, in this order):
1. `04_sunny_window_v01.jpg` `cdb8b421…` 2. `10_mint_jar_v01.jpg` `311fe7b8…` 3. accepted `P3:08a` v02 `a2172c31…`
4. `P3_08b_guide_clean_v05.png` (hash in `GUIDES_v05.json`). Never attached: v01 `a88a81cc`, v02 `da12bfc5`, v03 `d3057360`,
v04 `9d5cc385`, `P3:06b` v02 `8133e3fb`, the labelled guide, `b0b89ce5`, `727acc35`, `ee1bcbd8`, `cc2161ec`, archive pixels.
Prompt: `PROMPTS_v05.json` `resolved_full_prompt` sent literally; Flow detail prompt starts `FOUR ATTACHED IMAGES`.

## 1. Warren (left of centre)
| Check | PASS | FIX |
|---|---|---|
| Position | Warren's whole figure (incl. hands) sits within x ≈ 0.18–0.46 of the width | centre or right of frame, or swapped with Abbott |
| Frontal torso | lapels, white shirt front, high white collar and dark cravat/bow tie visible at centre chest | back, back seam or rear tail buttons visible |
| Head | three-quarter front-left: both eyes or near eye + nose turned to viewer-left, face readable | strict profile, back of head, or face turned right toward Abbott |
| Chin | chin and lower jaw clean-shaven; at most short sideburns by the ears | any chin beard, jaw beard or white stubble on the chin/jaw |
| Gesture | right hand opens toward viewer-left and/or left hand at lapel/side | any hand or arm extends right toward Abbott |

## 2. Separation
| Check | PASS | FIX |
|---|---|---|
| Gap | no limb, hand, prop or body of either man inside x ≈ 0.45–0.58 (background tiers allowed) | an arm/hand crosses the gap |
| Gaze | the two men do not look at each other | mutual gaze, or either man's eyes fixed on the other |

## 3. Abbott (right midground)
| Check | PASS | FIX |
|---|---|---|
| Position/seat | seated upright in the red-upholstered wooden chair, figure within x ≈ 0.58–0.87 | bed, recliner, standing, slumped |
| Eyes | open, calm, looking forward / slightly down toward the room | closed, or turned up/left at Warren |
| Facing | body/head three-quarter front-left | head turned right (exposes his RIGHT neck — the v04 failure) |
| Compress | ONE small compact folded off-white linen compress on the viewer-right side of his neck (his anatomical LEFT), below the jaw, separate from the V-neck collar | compress on viewer-left side, a tall stiff collar strip, a wrap across the front throat, a modern adhesive plaster, or no compress |
| Throat | front throat bare | front throat covered |
| Age | clearly adult 21-year-old | childlike |

## 4. Gallery and room
| Check | PASS | FIX |
|---|---|---|
| Gallery | every visible spectator is an adult man in dark period coat, white collar, dark tie (check rows 1–3 at 2x zoom) | any woman, bun, long hair, shawl, child or young boy |
| Camera | inside the curved tiers: tiers wrap behind and down the sides; near spectators at a lower corner | camera in the pit facing only back tiers behind Warren |
| Room | warm sunlit wooden Ether Dome, tall arched windows, dome/skylight glow; red chair continuity with `P3:08a` v02 | modern room, white coats, stethoscopes, botanical jars |

## 5. Leakage and hygiene
| Check | PASS | FIX |
|---|---|---|
| Schematic | finished 3D cartoon render; no guide lines, flat fills, stick figures, dashed lines, borders | any visible schematic element or flat cut-out look copied from Image 4 |
| Style | Animistry-class house look from Images 1–2 | photoreal / flat 2D |
| Text | zero readable letters/numbers | any lettering |
| Explorer / jars | no Explorer character; no plant jars | either present |
| Likeness | Warren and Abbott match `P3:08a` v02 likeness | different men |

## Measurable notes
- x fractions are of the 1376 px width (0.45 = 619 px, 0.58 = 798 px). The guide itself: Warren 0.199–0.403, Abbott 0.624–0.821,
  0 character pixels in the gap (`P3_08b_guide_v05.measure.json`). Allow ±0.03 on the still.
- A still that passes every row is a candidate start frame; acceptance is the Chief's call, not the producer's.
