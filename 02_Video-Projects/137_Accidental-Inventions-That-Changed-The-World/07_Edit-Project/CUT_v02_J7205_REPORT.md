# HOS 137 cut_v02 (silent bed): J7205, Chief ruling of 27 Dec on jobs/reviews/J7006

Maker: claudecode (worker). Parked for the Chief and an independent reviewer. GBP 0, no new narration, no generation.

NAS: `studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v02/` (beside cut_v01, which is unchanged). Hashes: `CUT_v02_J7205_SHA256SUMS.txt` (same file as `cut_v02/SHA256SUMS.txt`).
Long: `hos137_cut_v02_silent_bed.mp4`, 596.18 s (v01 605.38 s), -20.2 LUFS, true peak -3.7 dBTP. sha256 d389ee7ae5769fc3...

## The three fixes
1. **Sentence out.** Part-01 VO 5.90-15.10 s removed: the whole sentence "Not by blind luck. Each time an experiment went wrong, a prepared mind paused to ask why the mistake actually worked." Both edges sit inside measured silences (5.57-6.45 s and 14.58-15.63 s, below -45 dBFS RMS). The question ("...remake the modern world?", ends 5.57 s) now runs into "From a beating heart" at 6.44 s. Everything after moves 9.20 s earlier. The closing explanation is kept (old 569-588 s = new 560.02-578.90 s). The "WHY DID IT WORK?" overlay (P1:OV02), which sat on the removed sentence, is dropped.
2. **Opening pictures.** A different approved picture at least every 4.00 s up to 30 s. Apparatus close-up from 0.00 s: P1:01, resistor into the circuit. Cuts at 0.00, 3.00, 5.90, 9.40, 12.70, 14.68, 18.68, 22.68 and 26.20 s, all inside the CLIP_DECISIONS_v02 approved windows. The code graphic P1:04b.2 (10 kOhm intended vs 1 MOhm installed) starts on "megohm" at 26.20 s. Its settled end frame (the resistance bars) is held 2.06 s, to 32.69 s, through "one hundred times too large". Only 3.80 s of that shot is inside the first 30 s. This hold replaced the run-1 P1:01 reuse that picture_qa failed ("same stretch as 0:02"). **For the reviewer:** this is the longest picture in the film at 6.49 s.
3. **Cream card** "Peels clean, no residue" (P5:OV_J7205_PEEL, FACT, upper right): 504.80-507.00 s, over "peeling clean without residue" at 504.86-506.66 s.

Captions (`hos137_long_en_gb_v02.srt`), VO and SFX stems, cut list and overlays are rebuilt on the new timeline. Unchanged segments are byte-copied from the v01 scratch (SEED_SEGMENTS_v02.json); 12 are rendered fresh.

## Gates
- picture_qa: PASS, 0 of 129 fail, 7 to look at (low-detail house cards, as in v01). It uses `--reviewed-ok REVIEWED_OK_CUT_J6995_v01.json` (the v01 worker waivers for the J6899 code-graphic inset border and P2:01c; listed for the independent reviewer to confirm). Raw run without waivers: 3 fails, the same 3 rows as v01.
- polish_gate: PASS with the same waiver file (raw: the same 3 rows).
- sfx_kit level: PASS (VO -20.2, SFX -50.5, 9 hits; warns fewer than 1 a minute).
- film_score.py: measured values are below. Nothing is written to the OWB ledger: the maker does not mark its own film. The independent reviewer records the marks.

## Chapters (v02 times)
0:00 The Wrong Resistor
1:52 The Hot Stove Spill
4:04 The Flask That Refused to Shatter
5:47 The Mouldy Dish
7:53 The Glue That Wouldn't Hold

## Questions: asked and settled (v02 film seconds)
| Question | Asked | Settled |
|---|---|---|
| Title: how did five lab mistakes survive the bin and remake the world? | 0.10-5.57 | 560.02-578.90 (prepared mind noticed, tested, refused to throw it away), 94-97% |
| What would you expect to hear from a circuit 100x off? | 33.16-36.68 | 41.08-58.58 (pulsed, matched a heartbeat) |
| What if an accident arrives only after five years of failure? | 107.60-112.20 | 145.56-169.14 (the 1839 stove spill) |
| Why did nobody else discover vulcanization first? | 170.46-173.54 | 174.40-185.16 |
| What would you see when you look down? | 263.28-266.24 | 267.22-273.68 |
| Case closed? Not yet (rhetorical bridge) | 336.84-340.26 | 340.78-346.82 |
| How did the final mistake end up on your desk? | 467.40-472.84 | 553.30-558.76 (Post-it Notes launch, 1980) |
| "Why?" (closing tease, radar and chocolate bar) | 591.64-592.00 | left open on purpose |

## Measured for film_score (maker's measurements, not marks)
storyStarts 0.10 s (title question); answerGivenAway: no (the "prepared mind" answer now first comes at 571.76 s); main question answered at 578.90 s of 596.18 (97%); longestPicture 6.49 s (P1:04b.2 with the held end frame).

Next: an independent cut review and film score (not claudecode), then the music bed after 30 December.
