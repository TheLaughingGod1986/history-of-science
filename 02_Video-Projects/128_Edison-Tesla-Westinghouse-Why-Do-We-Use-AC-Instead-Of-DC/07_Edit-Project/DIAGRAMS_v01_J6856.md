# HOS 128 diagrams and cards v01 (J6856, claudecode, 23 Dec 2026)

Made under `CHIEF_RULING_PICTURES_v03.md` and `CHIEF_ROW_CHANGES_v03.json`. GBP 0, no credits. This is a maker's delivery, not a KEEP: someone who did not make them looks at them next.

**Where:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/07_Edit-Project/J6856_diagrams_v01/`
- one render per row, `hos128_<row>_v01.mp4` (1920x1080, 30 fps CFR, H.264, bt709, silent, exact frame count for `edit_dur_s`)
- `MANIFEST_v01.json`: row, edit in/out, spoken line, label, backdrop, sha256 and bytes of every file, lowest mean and p95 luma (copy beside this note)
- `STILLS_SHEET_v01_1..4.jpg` and `STILLS_SHEET_v01.md`: three stills per diagram (one per card) beside the spoken line
- `stills/`: the individual stills

**Rows: 28.** The brief says 20 diagrams; `PICTURE_PLAN_v03.json` totals and the part boards hold 22 `code_graphic` rows, so all 22 are drawn, plus the 6 cards (P2:01, P3:01, P4:01, P5:01, P6:01 at 1.5 s; end card P6:05 at 4.0 s, "History of Science / DISCOVERY. WONDER. PROOF.").

**Look.** Cream, gold and copper parts with body (rimmed brass gauges, copper windings on iron cores, transformer cases, lit lamps, sockets, a charger, a battery, a chip) on a lifted dark-brown period paper that moves by two textures breathing into each other. No blur and no slow motion anywhere; no sub-pixel drift. Every frame clears the near-black gate (lowest mean about 66, lowest p95 about 74). Labels are Didot italic, one at a time, four words at most (asserted in code). Every part builds on its own spoken word from `02_Voiceover/delivery_natural_v02/WORD_TIMINGS.json`.

**Changes file applied:** P3:05b label TWO STAGGERED WAVES; P5:08a is only the distance bar, UNDER 1 MILE and 22 MILES (no timeline; the date markers go to their own rows in the edit). P1:02a's new label TRANSFORMERS LIFT AC sits over a clip row, so it is an edit overlay, not one of these.

**Backdrops.**
- Paper texture, final: 17 diagrams (the full-frame paper rows, and every row whose clip is in `paper_texture_backdrop_for_diagrams_that_used`: P1:06, P2:02b, P2:07b, P2:08d, P3:05a, N6:AC_WAVEa) and the 6 cards.
- Darkened clip, waiting for the clip: N2:INDUCTIONd (N2:INDUCTIONc), P5:08a (P5:07b), N6:AC_WAVEe (N6:AC_WAVEd), N6:RECTIFYa and N6:RECTIFYb (P6:03c). Each has `<row>_overlay.mov` (ProRes 4444 with alpha) and `<row>_paper_preview.mp4`. When the clip is kept: `python3 tools/layin_v01_j6856.py --dir <folder> --row <row> --clip <clip.mp4>` trims (never stretches or loops) and darkens the clip, lays the overlay on, checks the near-black gate and writes `<row>_LAYIN.json` with hashes. If the clip is too short, it stops; use the paper preview.

**Numbers (01_Script/SOURCES.md):** Pearl Street 1882, 110 V DC, about 400 lamps, about 85 customers, 0.25 sq mi (source 2); Great Barrington 500 V to 3,000 V, six basement transformers to 100 V, 20 businesses (source 3); 22 miles Niagara to Buffalo, 1896 (source 7); 50 and 60 cycles a second (source 8). The gauges in N1:DC_DROPa/b show the drop with unnumbered needles, so no invented voltages are on screen.

**Not run here:** `scripts/picture_qa.py` and `polish_gate.py` take an assembled cut and its cut list, so they run at the edit.

**Rebuild:** `python3 tools/diagrams_v01_j6856.py --film <film dir> --out <dir> [--rows ID,ID]`, then `python3 tools/sheet_v01_j6856.py --dir <dir>`.
