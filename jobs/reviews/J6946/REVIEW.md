# J6946: HOS 011 P5:02b take 3 start still, non-maker check

Reviewer: claudecode (non-maker; maker = gemini, J6945). I looked at the images only: full-size PNGs plus 3x and 5x crops. I make no claim about audio or motion. GBP 0.

## Checks
- `shasum -a 256 -c SHA256SUMS` in NAS `J6855_start_stills_v01/`: every entry OK.
- `P5_02b_start_t3.png` sha256 d2ebcf13f634…66ab, 1376x768. Matches the J6945 receipt (branch `gemini/J6945-hos011-p5-02b-t3`, 4bae5e2c).
- Compared with the kept `P4_09b_start_v02.png` (031b750154e5…, J5729_corrected_starts_v02) and `P5_02a_start_t2.png` (a123d7ffa261…).
- Receipt: Nano Banana 2.1, 16:9, x1, High, 0 credits debited (balance 8925 -> 8925). The prompt names no people.

## Ruling: P5:02b take 3 = KEEP
- **Mouthpiece:** it is now a solid dark walnut spool. It has a rounded, closed front lobe (no hollow rim, cup, funnel or trumpet), and the assistant's four fingers wrap the pinched waist. Below his hand the rounded back bulb shows, and the tube enters it at the centre. This matches the hourglass in P4:09b v02 and the held spool in P5:02a t2. The hand hides most of the waist, which the brief counts as a KEEP. A viewer would not see the mouthpiece change shape across the P5:02a -> P5:02b cut.
- **Small difference, not a fault:** the collar where the tube meets the spool is a light grey band here, where P4:09b shows a dark collar. It is a few pixels wide at full frame and reads as a fitting.
- **Tube:** one continuous black tube runs from the brass side fitting on the lower glass vessel, loops left and down along the table, and comes back up into the spool.
- **Faces and hands:** the patient, surgeon and assistant are the same people as in P5:02a t2. Faces are clean. The assistant's hand has four fingers on the spool and no extra digits. The patient's hand on the blanket is fine.
- **Clean frame:** no readable text, no smoke or vapour, no gore. The period dress and the wooden theatre match the other shots.
- Outside the mouthpiece, this take is the clean take-2 frame (the maker measured a mean absolute difference of 2.73 against t2).

The row is cleared for J5668 (batch 4 + P5:02b) to use `P5_02b_start_t3.png` as the start frame. Takes 1 and 2 stay FIX (J6907 / J6943). This KEEP is a start-still decision only; it is not a picture-stage PASS.

No media in git.
