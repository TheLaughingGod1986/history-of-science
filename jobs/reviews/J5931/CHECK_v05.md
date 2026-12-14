# J5931: producer's direct still-image check of the three v05 stills against CHECKS_v04.md

Producer: Claude Code (`claudecode`), 14 December 2026. I looked at each full 1376x768 PNG, plus crops at 2x (P4:08a monument group and shaft), 1x (P4:09a group and capital) and 2x (P5:15a spray and tray). This is the producer's own look, not acceptance. **All three rows are FIX.** As the brief requires, no second take was made.

## P4:08a `P4_08a_still_v05.png` (sha256 `f622d64899afce7b2501bc3a002ecec1cdfce372f8f079a9dff3ae9f6bd13294`): FIX

1. Capital: PASS. One squat frieze block of carved leaves wraps the shaft top, with no bell, flare or volutes. It looks round or flat-fronted rather than clearly octagonal at this distance.
2. Column: **FAIL.** The red-granite shaft reads as two round shafts side by side, with a dark vertical seam down the middle from capital to collar. One collar ring above two plain stone steps (PASS on its own).
3. Slab: PASS. A flat grey slab with squared corners.
4. Man's knees: UNCLEAR. His viewer-LEFT knee is low by the left slab corner. On the viewer's right, the drapery rises behind the youth's back and arm, but no distinct raised knee can be seen; the youth's own knees fill the right foreground.
5. Youth: PASS. He kneels upright between the man's knees and sags back, with his head to viewer-right and joined to his neck. His arm hangs on the right side.
6. Hands: PASS. The cloth hand is on the youth's chest and the supporting hand is at his shoulder.
7. Framing: PASS. A wide park with a gravel path, trees, lamps, railings and distant strollers. No inscriptions.
8. No leakage: PASS. No guide lines, circles, axes, flat fills, stick figures or lettering.

## P4:09a `P4_09a_still_v05.png` (sha256 `5d43fec6d5713a700b48afd7d212a41ff0d9c7f2dc104946e6ac77a1f0022259`): FIX

1. Capital: PASS. A squat, flat-sided octagonal block with an oak-leaf frieze.
2. Column: **FAIL.** The visible shaft is two rounded lobes with a dark vertical seam between them. It reads as two shafts, the same failure as in v04.
3. Slab: PASS. A flat grey slab with cut-off corners and its underside visible.
4. Man's knees: PASS (marginal). On the viewer's right, his drapery rises high behind the youth's ribs and hanging arm. His viewer-LEFT knee and foot are low at the left slab corner.
5. Youth: PASS. He kneels between the man's knees and sags back, with his head to viewer-right. His arm hangs down over the right side.
6. Hands: PASS. The cloth hand is on the chest and the supporting hand is at the shoulder and head.
7. Framing: PASS. Low angle, blue sky, autumn oak leaves, no inscriptions.
8. No leakage: PASS.

## P5:15a `P5_15a_still_v05.png` (sha256 `a7c33f143065b455ca123d3f195bd52b86ac6bf1cb9c5b4d6b37c5566f1199d2`): FIX

1. Contact: PASS. The bottle stands tight against the boiler's right flank, on the same bench top.
2. One nozzle: PASS. The steam pipe from the cap and the vertical siphon from the bottle meet in one brass nozzle body.
3. Origin: PASS. The spray starts at the nozzle tip.
4. Tray plane: PASS. The tray stands on the same front bench line as the boiler and bottle bases, to the right of the bottle.
5. Landing: **FAIL.** The cone fans out down-right and fades in mid-air above the tray's back rim. Its far end hangs in front of the back bench, shelf bottles and wall, and no mist reaches the tray bed or the instruments.
6. No leaf jars: PASS. No leaves, mint, plants, herbs or leaf jars anywhere. The back shelf holds three plain blank bottles.
7. Kept: PASS. Wooden handle, square cap, brass microscope at far right, no labels, no decade or city cue. The window is at the far left behind the boiler.
8. No leakage: PASS. No circles, axis lines or lettering from the guide.

## Summary

| Row | Verdict | Failing feature |
|---|---|---|
| P4:08a | FIX | #2 column (two shafts, dark central seam); #4 right knee unclear |
| P4:09a | FIX | #2 column (two lobes, dark central seam) |
| P5:15a | FIX | #5 landing (spray fades mid-air over the back bench, not into the tray) |

The v04 guide fixes worked for the knees on P4:09a, the leaf-jar ban, the far-left window and the shared bench line. Nano Banana 2.1 still draws the column as two shafts on both monument rows, even though the guide shades one cylinder. The spray now stays clear of the window sill but still stops short of the tray. Next steps are for the independent Chief.
