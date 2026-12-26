# J7177 repair report v01: F05, F06, F07 repaired; F01-F04 parked for Chief

Claude Code (claudecode), 26 December 2026. Producer of these corrections, so not their reviewer. Zero money, zero generation credits, no generation. Still frames and tool results only: no motion or audio review is claimed.

Nothing in v06b changes: row order, durations, delta -13.92, VO WAVs, 5/8/15/25/45 milestones and original files are all untouched. The new input set is two replacement bindings plus one cue edit, in REPAIR_MANIFEST_v01.json and OVERLAY_CUE_SCHEDULE_v06_j7177.json.

## Repaired (for independent review, not accepted)

| Finding | Change | New file / value |
|---|---|---|
| F05 | P4:07a native f128 magenta spot filled from its own surrounding pixels (26x20 px, that frame only). Same take, window [0,5.35), 192 frames, 24 fps. Not a freeze or stretch. f129 still has the spot but is outside the window. | 1a4f0159…31fd |
| F06 | "No claimant named" now 345.10-346.26 (was 347.10), so it ends before the 346.28 cut to Liston. It can't start earlier (reveal rule: last anchor word at 345.10). That leaves 1.16 s for three words, so readability is for the reviewer to judge. | schedule v06 |
| F07 | P4:08b re-rendered from the same CC0 DSC04197 with MONUMENT on the dark paper below the mat (glyphs y 970-1013; mat ends 962). Label and credit times unchanged. A credit frame decodes identical to v08. | affe8881…834a |

Combined cue audit on v06: 70 unified events, 0 overlaps. The F06 card ends 0.02 s before the cut. MONUMENT 338.94-340.44 stays between the two credit spans.

## Not repaired: Chief decision needed (F01-F04)

I checked the existing approved material on the NAS. None of it covers these windows faithfully without promoting a variant the review rejected, reusing a shot already in the film, or using a new source. Per the brief, I am returning bounded options and generating nothing.

- **F03 Simpson (P5:04b/05a/05b, 388.04-406.58).** Every existing P5:05a/05b take (J5668 lite8s t01, hybrid_v01, J5897/J5903 starts) shows the white-cravat, chin-bearded Simpson. The only P5:04b image that matches them is J5744 P5_04b_start_v03, which is also chin-bearded. The bow-tie, bare-chin Simpson exists only for P5:04b (start_rec_t1, J5717, J5729, J5668 t01/t02, the still push). Sheet: simpson_existing_variants_sheet.png. Options: (a) the Chief changes the facts specification to accept the chin-bearded/white-cravat Simpson, and P5:04b becomes a still push of J5744 v03 (local edit, 7.54 s); (b) the Chief authorises a bounded zero-credit or costed remint of P5:05a and P5:05b from the bare-chin/bow-tie P5:04b anchor. Without one of these, F03 can't be closed.
- **F01 opening Morton/Abbott (P1:01, 0-4.20).** The chosen Morton/Abbott pair (red chair) appears only in P1:07b (J7016 still push, used at 34.30) and P3:06b (still push, used at 217.97). P3:06a's unused tail is only 2.79 s, not 4.20. Options: (a) a 4.20 s still push from the P3_06b or P1_07b approved plate, accepting a repeated image in the film; (b) a bounded remint of P1:05a with those references.
- **F02 opening Liston (P1:06, 22.42-30.28, 7.86 s).** I found no existing take of the approved high-forehead, dark-cravat Liston for this window. Options: (a) a still push of an already approved Liston plate, which repeats an image; (b) a bounded remint of P1:03a with the approved Liston reference.
- **F04 monument architecture (P4:08a, 328.52-335.58, 7.06 s).** DSC04197 (CC0, already cleared) shows only the group and the column capital, not the Gothic fountain base. ARCHIVE_SOURCES_BRIEF_v01 already lists a full-view Commons photo (Ether_Monument,_Boston_Public_Garden_-_DSC09052.JPG) and an 1860s Moulton stereoview, but neither is downloaded or cleared. Options: (a) the Chief clears one of those free Commons sources (zero cost), and P4:08a becomes a still push of the real base; (b) P4:08a is cropped to the upper group only, which avoids inventing a base (7.06 s inside the 8 s take; needs a stills check that a faithful window exists).

## Files

- REPAIR_MANIFEST_v01.json: bindings, hashes, windows, edits, decode results
- OVERLAY_CUE_SCHEDULE_v06_j7177.json: built by build_cue_schedule_v06.py from v05
- render_monument_label_v01.py: the F07 renderer
- Evidence outside git: ~/_desk/J7177/evidence (f127-129 before/after, f128 full size, half-second sheets for both repaired rows, P4:08b before/after full frame, Simpson variant sheet)

Next: the Chief rules F01-F04. Once all seven are closed, the full set goes back to independent J5669. J4643 and J4644 stay held. No PASS, assembly, UAT or upload.
