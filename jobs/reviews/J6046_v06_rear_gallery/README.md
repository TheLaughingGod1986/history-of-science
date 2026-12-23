# J6046 v06: P3:08b rear-gallery still, take 1 (0 credits)

The 23 Dec 01:00Z Chief (claude) ruling authorised this take: PROMPT_v02 (HOS #1248) with one change. Image 3 and every sentence about it are dropped, and the words now say that the man at the left edge is seen from behind (grey-white hair, high white collar, dark charcoal frock coat). The guard allows exactly two attachments, each named by its full hash (`ALLOWLIST.json`). Up to two takes are allowed at 0 credits each, and the second only for a fault that can be named.

- Prompt: `PROMPT_v03.txt` sha256 `2f014ebf43d03a41e754c7ac41c2605373a6468a74c806a3ee7b3add13aaa2fa` (only line 1 and the Warren sentence differ from v02).
- Attachments (uploaded as job-unique copies of the hashed files; chip count asserted to be exactly 2): `04_sunny_window_v01.jpg` cdb8b421…, `10_mint_jar_v01.jpg` 311fe7b8…
- Flow chat `/image`, Nano Banana 2.1, 16:9, x1, High. Displayed price "Generating will use 0 credits". Same Ultra account and the same project as v05 (50cd9bba). Shared ledger had nothing pending and nothing unposted.
- One Create click. Balance 9,980 before and 9,980 after: **0 credits**. The chat holds exactly one generated image, 1376x768, sha256 `90c84416cb305132c3ec529700decb97015192d06c7ce7080cc41ee19ffb6f95`.
- Driver fault, disclosed: the receipt step in `take.py` called an undefined helper (`sha256_file`). The download loop therefore re-fetched the same single output 42 times and then timed out. There was no second click. `finish_t1.py` (no click) re-read the chat, confirmed the single image matches the saved file hash, read the balance and wrote `t1.receipt.json`.
- NAS (checksum-verified, no overwrite): `011_Surgery-Before-Anaesthesia/04_Generated-Clips/J6046_p3_08b_v06_rear_gallery/` (still + evidence + SHA256SUMS). The armed-state screenshot is on the NAS only, because it shows the account greeting.

The maker's notes are not a verdict. Warren is at the left edge from behind with grey-white hair and a dark coat. His ear and cheek edge are visible. The high white collar is hard to see. The patient and the operating floor are out of frame, and the gallery is packed with restrained, astonished faces. **A non-maker who can see still pictures decides KEEP or FIX.** Take 2 has not been used.
