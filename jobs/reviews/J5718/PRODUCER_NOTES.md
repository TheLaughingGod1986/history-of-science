# J5718 producer notes (claudecode)

Eight corrected HOS 011 start stills (v02) for the J5713 FIX rows. One Create per row, 0 credits, GBP 0, no retries; balance 10,050 before and after every Create. The v01 originals in `J5711_start_stills_v01` are untouched (all eight still match their J5713 hashes). NAS: `04_Generated-Clips/J5718_corrected_starts_v02`, sha-verified.

Briefs (`BRIEFS_v01.json`, built by `mkbriefs.py`) rewrite each J5711 brief with the exact J5713 fix. Geometry was written after reading the hash-verified cached references DSC04197 (a97f61e8…), L0058154 (4d21dced…) and M0003436 (cd842561…). No reference is attached as an image input; the only attachments are the two house style refs.

Stale-tile guard (lesson from J5717 P2:08a): every J5711 and J5717 output was staged under clips_root, so `assert_unique_still` refuses a byte copy of an old tile. On the first row it turned down two stale J5711 tiles (P4:07a, P4:07b) and then saved the genuinely new image (see `batch.log`). No output matches any earlier still.

This is not acceptance. Things the producer saw that the independent reviewer should judge:
- P4:09a: stylised, not photoreal, with option B kept. The youth may read as reclining across the lap rather than sagging between the knees, and the capital comes out as two separate foliate caps (one per column) under the slab rather than one band.
- P4:08a: a distant view with the seated group on paired red columns. The same twin-cap tendency appears at small scale. Period passers-by are in the background.
- P5:15a: upright boiler with a separate bottle feeding one nozzle. The spray fans up and to the right, towards the back of the bench behind the tray, rather than clearly down onto the tray.
- P5:09a: a modern white machine with purple and yellow vaporisers and three tubes, each holding one float (the third float rests at the bottom). The scales have tick marks but no numbers. The small round gauges on the front have no numbers.
- P5:07b: three plain cylinders with stepped necks, separate lids, green woven hoses and brass funnel face-pieces with green rims. No gauges, valves or plaques, and clear air.
- P3:10a, P4:07a, P4:07b: no charts, no spiral binding and blank paper as far as the producer can see at full resolution.
