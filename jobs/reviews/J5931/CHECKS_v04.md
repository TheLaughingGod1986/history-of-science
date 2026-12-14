# J5921: v04 geometry guides and prompts for HOS 011 P4:08a, P4:09a, P5:15a (fixes from the J5895 Chief ruling)

Producer: Claude Code (`claudecode`), 14 December 2026. **Preparation only. Nothing here is accepted.** An independent, non-producer Chief must review this before any Flow attachment or v05 still Create. Nothing was generated (paid or free), no Flow page was opened, 0 credits and GBP 0 were spent. `draw_guides_v04.py` draws plain vector shapes with PIL and reads no image file; no archive or generated pixels were used. **P5:07b is out of scope**: its v04 still (`5f9d1ba7`) is ACCEPTED as KEEP_START_ONLY, so no guide or prompt was redrawn for it.

## Inputs

- The J5895 Chief ruling on HOS origin/main (`jobs/reviews/J5895/CHIEF_REVIEW.md`, `STILL_DECISION.json`; HOS PR #1095 merged at `ea6d389b`).
- OWB PR #1999 head `fc77f5e2`: `draw_guides_v03.py`, `mkprompts.py`, `PROMPTS_v03.json` (sha256 `4d58e44b…`), `CHECKS_v03.md`. v04 is a patch of the v03 script; capital, slab, youth, hands and both framings are unchanged code.

## Evidence

New NAS folder `…/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5921_geometry_guides_v04/`: 6 PNGs (1376x768 RGB, labelled + clean for three rows), `draw_guides_v04.py`, `GUIDES_v04.json`, `PROMPTS_v04.json`. Every NAS copy was hash-checked against the local render (`GUIDES_v04.json`). Older folders were read, never written: the four rejected/accepted v04 stills still hash `a82c0ef4`, `fd8b27fd`, `5f9d1ba7`, `e2646ccd`, and the v03 clean guides still hash `62c1f360`, `9d8da20d`, `c5ba8e5f`, `32dbd862`.

| Row | Labelled v04 sha256 | Clean v04 sha256 | Row prompt v04 sha256 | Resolved full prompt sha256 |
|---|---|---|---|---|
| P4:08a | `cecff08131a436f9a61e58711b55103e55aa6e99f1241e78bba8767cd6549153` | `7a48cae909052e617942f2ea3ef11344ea7a2e1520870d4d7f62f0f1b5cb5473` | `f7c8cb130461590747324483316b7f3784408983cbd16d9da4cae2cb2a52c885` | `0e595722bfd614600badebaec2987522d0f42c46d2798c6d22d6c0536a79225e` |
| P4:09a | `251c3ac27e82858377feabbf1f9017fda7767e3c7ab6bdc07af080bfe89b9064` | `0bf37c1ea42652e2c22c32c0d3f82ea1c7835bb8c223fb73a226c0b67a9312a5` | `de0bfbd1753d008a445bf99bb4fbaf80e2327d48fad517b299bd9f9dde31385d` | `637f0b09f0bbee2e4a798c8ed91d7bdfec732b905a253e4aa8b5e6d2055012c0` |
| P5:15a | `9a9b7cf1144c0b3de0e9bb7235fee6909ccf4bd7c2e5499dcc55bbdde2d0dbb0` | `6010b711b7b3884c9af02b6b29ee861ed9ab91623584a9354e100a3f963720b9` | `458b1d15a8eeedc945b62efb7a809f558cf8a323996bf6dbb1f5c0cda940efce` | `1a1d71e9647f12eb2c6d3846654b5154e92651d651fa54bd99881ba0a47a1143` |

- `draw_guides_v04.py` sha256 `73947fb911a55d550ade018b7209ae577555ab1d748e69560b4bbb79f75cb54e`
- `PROMPTS_v04.json` sha256 `083569177854d4f45b6b05d4a20ee8189920f6df2ce7b84b8b45654cb8b0265f` (built by `mkprompts_v04.py`)
- Guided STYLE LOCK unchanged, sha256 `f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929` (asserted in `mkprompts_v04.py`)
- J5737 anti-leakage suffix unchanged and verbatim, sha256 `15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6` (asserted)
- Shared base scripts `_flow_still_v01.py` and `_mint_flow_v01_pass1.py` not opened for writing.

## 1. What changed, by Chief item

1. **P4:08a and P4:09a, column (FAIL #2).** The v03 shaft painted lobe highlights either side of a darker band, which read as a dark brown stripe. v04 shades the whole shaft as one cylinder lit from the left, with two very gentle lobe swells and a crease that dips about 1 luma level. Measured across the shaft at mid-height: P4:08a centre 120 vs outer edges 115 (lit) and 94 (shadow); P4:09a centre 120 vs 112 and 91. The crease is never darker than the shadow edge, so there is no stripe, notch or slit. P4:08a now has **one** collar ring wrapping the whole shaft (1.12 x its width) above two plain stone steps; P4:09a's shaft runs out of frame, as before.
2. **P4:08a and P4:09a, knees (FAIL #4).** The black stick legs and symmetric grey trapezoid are gone. The lap is one draped silhouette: on the viewer's RIGHT the thigh climbs (soft fold line) to a rounded, highlighted knee peak at (0.88, 0.43) of the group box, above the youth's chest line (0.51) and behind his ribs and hanging arm, with a shaded shin below; on the viewer's LEFT the outline slopes straight down to a small knee at (0.03, 0.92) by the slab's cut-off corner. Fold lines are mid-grey, never black.
3. **P5:15a, landing (FAIL #4).** The tray's front bottom edge is on the same bench line (y=640) as the boiler and bottle bases, on one drawn bench top, directly right of the bottle (x 640-940) under the nozzle. The cone is narrower (lands 18% inside each rim, x 694-886; edges 73 and 48 deg below horizontal). The window and its sill moved to the far left (sill ends at x=320, left of the nozzle tip at x=592), so nothing behind the spray path is sill or back bench.
4. **P5:15a, style-ref leak.** No jars or plants are drawn. The prompt now bans green leaves, mint, plants, herbs and jars of leaves anywhere, and asks for a plain clean bench and bare sill (at most one or two plain blank bottles far aside). The attachment order stays as ruled (images 1-2 house style, image 3 clean v04 guide); swapping image 2 for this row is left to the Chief (`style_ref_leak_note` in `PROMPTS_v04.json`).

## 2. Per-feature checks for any later v05 still (pass all, or FIX)

### P4:08a and P4:09a
1. **Capital.** One squat, flat-sided, octagonal oak-leaf frieze block wrapping the shaft top. FAIL on bells, flare, volutes or two capitals.
2. **Column.** One solid warm red-granite monolith, at most a faint mid-tone crease. FAIL on any dark vertical stripe, groove, cleft, notch or slit, on two separate round shafts, or on background visible inside the shaft. P4:08a: FAIL on twin base collars; exactly one collar and one stepped base.
3. **Slab.** Flat grey slab with cut-off corners (underside visible on P4:09a).
4. **Man's knees.** His viewer-RIGHT knee is clearly the high point of his lap, behind the youth's ribs and hanging arm; his viewer-LEFT knee is clearly low near the left slab corner. FAIL if the knees are level or the left knee is the high one.
5. **Youth.** Kneels upright between the man's knees, sagging back, head to viewer-right, head joined to neck and shoulders, arm hanging over the raised right knee.
6. **Hands.** Cloth hand touching the youth's chest; supporting hand touching his shoulder.
7. **Framing.** P4:08a wide Boston Public Garden park (path, trees, lamps, railings, distant strollers); P4:09a option B low angle, blue sky, autumn leaves. No inscriptions.
8. **No leakage.** No red/blue lines, circles, axes, borders, stick figures, flat fills or lettering from the guide.

### P5:15a
1. **Contact.** Bottle tight against the boiler's right flank on one bench baseline.
2. **One nozzle.** Steam pipe and vertical siphon both end inside one brass nozzle body.
3. **Origin.** Spray starts at the nozzle tip, touching the metal.
4. **Tray plane.** The tray stands on the same midground bench line as the boiler and bottle, directly below the spray. FAIL if it is pulled forward toward the camera or set back.
5. **Landing.** The whole narrow cone lands inside both tray rims among the instruments. FAIL on any mist or rays over the window sill, the back bench or the wall, or past the tray's right rim.
6. **No leaf jars.** FAIL on any green leaves, mint, plants, herbs or jars of leaves anywhere.
7. **Kept.** Wooden handle, square cap, brass microscope far right, blank labels, no decade or city cue.
8. **No leakage.** As for the monument rows.

## 3. Direct visual check of the v04 guides (producer's own look, not acceptance)

I viewed all six PNGs at full size and a 1.5x crop of the P4:09a group.
- **P4:08a and P4:09a (clean and labelled).** The shaft reads as one rounded red-granite mass, light on the left, darker on the right, no central bar. P4:08a shows one collar ring and two plain steps. The man's lap rises on the viewer's right into a tall draped block reaching up to the supporting hand, with a pale knee cap behind the youth's arm, and slopes steeply down on the left to a small knee at slab level; the knees cannot be read as level. Honest limit: the right knee cap sits partly under the supporting hand, so the "peak" reads as a high shoulder of drapery more than a separate round knee; the height difference is unmistakable.
- **P5:15a (clean and labelled).** Boiler, bottle and tray stand on the same line of one bench top; the cone lands between the tray rims with white tray rim showing either side; nothing sits behind the spray but plain wall; the window and sill sit at the far left behind the boiler handle. The blue origin/target circles and axis line remain on the clean guide, as in v03 (the J5895 review found 0/4 schematic leakage with them).
- **Clean guides** carry no lettering; labelled guides are for the Chief only.

## Holds and scope

Never attach the rejected v04 stills (`a82c0ef4`, `fd8b27fd`, `e2646ccd`), any labelled guide or any archive photo. Preserved untouched: originals, accepted starts (including P5:07b v04 `5f9d1ba7`), v01/v02/v03 guides, v03/v04 stills, narration, source windows, and the J5717/J5729/J5912/J5920/P3:08b/J5668/J5669/J5678/J4643/J4644/Ben holds. This is not a picture-stage PASS, Create authorisation or Flow attachment approval. Next: independent non-producer Chief review of these three guides and prompts, then (only if accepted) a separate zero-credit v05 still job.
