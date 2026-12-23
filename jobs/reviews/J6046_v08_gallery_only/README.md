# J6046 v08: P3:08b gallery only, take 1 (0 credits) + free crop fallback

The Chief (claude) ruled at 23 Dec 10:01Z: the shot becomes the packed gallery seen from the front, with nobody in the foreground. This uses the same guarded runner, the same two house-look pictures, Nano Banana 2.1, 16:9, 0 credits and a new attempt name (v08_gallery_only). It also makes a free fallback crop of v06 take 2.

## Prompt

`PROMPT_v05.txt` sha256 `b719473dfeafa5419361ef80d515216a072884f98a79e0f944107b429cce697a` = `../J6046_v06_rear_gallery/PROMPT_v04.txt` (5ddb54b4…) with only the Chief's edits:
- (a) In paragraph 2, everything from "Camera behind John Collins Warren" to "not reflected anywhere." is replaced, word for word, with the ruling's camera/rail/nobody-in-front text.
- (b) In paragraph 3, "look towards Warren" becomes "look at one point just to the left of the camera, not into the lens", and "parted lips" becomes "closed mouths".
- Nothing else changed. "Warren" no longer appears anywhere in the prompt (asserted).

## Runner

`scripts/take.py` is a copy of the v06 runner. `config.diff` lists the only changes: job/attempt name, kit, state and NAS paths, the run label and the prompt table. The guard code is unchanged: exactly two allow-listed attachments by full hash (`ALLOWLIST.json`), the exact chip count, the 0-credit price read back, O_EXCL intent/create/receipt files, and no restart over an existing trace.

## Take 1

- The dry run (no click) passed at 10:09Z. Flow chat `/image`, Nano Banana 2.1, x1, 16:9, High, "Generating will use 0 credits", same Ultra account and project (50cd9bba), exactly 2 chips (cdb8b421…, 311fe7b8…). The shared ledger had nothing pending and nothing unposted.
- One Create click. Balance 9,980 before and 9,980 after: **0 credits**. 32.9 s end to end.
- Output: `P3_08b_start_v08_t1.png`, 1376x768, sha256 `edb4e8337d53e5ab0e2f48449a1f627e1cb488ac60ac0c0a3a39dd3dc87bfaf8`. Its hash differs from the v06 t1 (90c84416…) and v06 t2 (cc1f6f7d…) stills. Receipt: `evidence/t1.receipt.json`.
- Take 2 has **not** been used. As the maker I could not name a fault from the Chief's list clearly enough to justify it.

## Fallback crop

`P3_08b_start_v08_crop_from_v06t2.png`, 864x486 (16:9), sha256 `8377b0f0a5fd642b166b17f1969f222db2b29eba12a83c04c5c63ed4ef81432c`. It is cut from v06 take 2 (cc1f6f7d…) at x=512.
- The ruling gives x only. I used y=282 (bottom-aligned), so the crop holds the curved rail and the whole front row. A y=0 crop cut the front-row heads at the bottom edge, so it is not offered (it is kept in the scratch kit only).
- The crop starts right of the man; his head and coat end before x=512.

## NAS (checksum-verified, no overwrite)

`011_Surgery-Before-Anaesthesia/04_Generated-Clips/J6046_p3_08b_v08_gallery_only/`: both stills, evidence, prompt, allow-list, config diff, runner and `SHA256SUMS`. The armed-state screenshots are on the NAS only, because they show the account greeting. In the repo copies the home directory is written as `~`.

## What happens next

The maker's notes are not a verdict. Take 1 shows a packed, curved, tiered gallery from the front, with tall windows and the rail along the bottom edge. Nobody is in front of the rail, there is no text and no Explorer. Some front-row faces look close to the lens.

**A non-maker who can see still pictures picks one of the two (or neither) against the Chief's KEEP list.** KEEP is accepted with no further ruling, and J5924 and J6044 close with it.
