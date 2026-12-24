# HOS 011 J5678: PICTURE_PLAN v06b, opening plates bound (claudecode, 24 Dec 2026)

Binds the 7 J7016 Route B plates that passed the Chief's non-maker review (ruling a8a11d43e4, HOS PR #1343 merge 720398f3) into the v06 retimed plan. Nothing else changes.

- `PICTURE_PLAN_v06b_j5678.json` (sha256 a0055f4be71aed8f…): 89/89 rows bound, 14/14 opening rows, 0 missing. 89 distinct media hashes. Rows run end to end with no gaps, longest row 8.00 s. The script asserts that every row other than the 7 is byte-identical to v06, and that row windows and order did not change.
- Bound plates: the exact hashes from the ruling. Each was re-hashed on the NAS before binding. P1:10 is bound to **v02** 928e15ed; v01 14fde8daf689 is not used. P1:01, P1:06 and P1:12 stay as they were.
- Each plate covers its row window. Overhang is under one frame at 30 fps, there is no audio stream, and every plate is 1920x1080. Each row uses 0.00 s up to the row duration. No freeze, stretch or padding.
- `COMPOSITE_FRAME_CHECKS_v06b_j5678.json` (sha256 c49cff75f2284d6a…): 12/12 pass the near-black rule (mean >= 28, p95 >= 50). That is 5 checks with the external cue drawn on (October 1846, GLASS ETHER GLOBE, ETHER, RIVAL CLAIMANTS, NITROUS OXIDE) and 7 mid-row frames. The frames are in NAS `07_Edit-Project/J5678_composite_checks_v06b/`. The file `01_p1_07a_32p120000000000005s.jpg` there was made by a float-naming bug in the first run. It is identical to `01_p1_07a_32p12s.jpg`, has been superseded, and was left in place (we don't delete on the NAS).
- Note for J5669: the top-centre "October 1846" cue sits over the bright dome skylight on P1:07a. Its shadowed cream text is lower contrast there than on the other rows. This is for J5669 to judge; the cue schedule v05 is unchanged.
- How it was checked: frame metrics and still frames only. No motion playback and no audio were judged.
- Unchanged from v02 package (PR #1338): VO v02 abb6d94b, delta -13.92 s, cue/credit schedule v05, captions, description v04, music/end-screen retime.

Hand-off: J5669 (codex) can now accept this independently. J4643 and J4644 stay held. This is not a picture PASS. Nothing was uploaded or scheduled. 0 credits, GBP 0.

Rebuild: `python3 bind_opening_plates_v06b.py` (needs the NAS mounted).
