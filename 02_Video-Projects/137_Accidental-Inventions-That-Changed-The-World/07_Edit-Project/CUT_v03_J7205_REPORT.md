# HOS 137 cut_v03 (silent bed): J7205, Chief FIX ruling of 27 Dec 09:46Z (from J7214 review)

Maker: `gemini` (worker; claimed under Chief 27 Dec 14:46Z standing dispatch). Parked for the Chief and an independent non-maker reviewer (**must NOT be `gemini`**; `J6996` / independent cut score must be marked by a different agent). GBP 0, no new narration, no generation.

NAS: `studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/cut_v03/` (beside `cut_v01` and `cut_v02`, both unchanged).
Hashes: `07_Edit-Project/CUT_v03_J7205_SHA256SUMS.txt` (identical to `cut_v03/SHA256SUMS.txt`).
Long: `hos137_cut_v03_silent_bed.mp4`, `596.18 s` (`1920×1080` H.264 30 fps, AAC stereo 48 kHz, `673,851,344` bytes), `-20.2 LUFS`, true peak `-3.7 dBTP`, `sha256 6d6997a8de1d783fb87ac13914f63cb86b40ed1e0bd6fb6beaf1216a117aa7bf`.

## The three Chief-ordered fixes (on top of `assemble_v02_j7205.py`, nothing else)
1. **Leftover label `P1:OV03` removed.** Dropped `P1:OV03` (`"FIVE PREPARED MINDS"`, `10.40–13.60 s`) alongside `P1:OV02` (`"WHY DID IT WORK?"`), with no replacement label. Confirmed by direct playback (`0:00–0:36`) and full-res frame `11.5 s`: zero text over `P1:03.2` (`9.70–13.50 s`). The `"prepared mind"` answer now first appears/is spoken in the closing synthesis (`560.02–578.90 s`).
2. **Opening pictures widened; `P1:04b.2` shortened to `4.79 s`.** Every approved picture up to `0:30` stays `≤ 4.00 s` (all strictly inside `CLIP_DECISIONS_v02.json` approved windows, keeping `P1:02.2 < 2.50 s` before the head turn), and `P1:04b.2` moves from `26.20–32.69 s` (`6.49 s`, `2.06 s` dead freeze) to `27.90–32.69 s` (`4.79 s`, `0.36 s` settled end frame):
   - `P1:01` `0.00–3.00` (`3.00 s`, approved `[0, 5.92]`) — apparatus close-up from `0.00 s`
   - `P1:02.1` `3.00–5.90` (`2.90 s`, approved `[0, 4.56]`)
   - `P1:03.1` `5.90–9.70` (`3.80 s`, approved `[0, 4.71]`)
   - `P1:03.2` `9.70–13.50` (`3.80 s`, approved `[0, 4.06]`)
   - `P1:02.2` `13.50–15.90` (`2.40 s`, approved `[0, 4.63]`)
   - `P1:04a.1` `15.90–19.90` (`4.00 s`, approved `[0, 4.04]`)
   - `P1:04a.2` `19.90–23.90` (`4.00 s`, approved `[0, 4.04]`)
   - `P1:04b.1` `23.90–27.90` (`4.00 s`, approved `[0, 5.49]`)
   - `P1:04b.2` `27.90–32.69` (`4.79 s`; `4.433 s` code graphic + `0.357 s` settled end frame; `2.10 s` inside `[0, 30]`)
   - Longest picture across the entire 129-shot film is now **`6.00 s`** (`P2:04a`, `P3:04a`, `P4:02.1`, `P4:02b`, `P5:04`), within the HOS `4–6 s` pacing cap.
3. **Duplicate `P5:OV_J7205_PEEL` removed.** Dropped the stacked upper-right card (`504.80–507.00 s`). Confirmed by direct playback (`500–512 s`) and full-res frames `506.0 s` and `506.8 s`: `P5:02c.3`'s own bottom-center cream Didot italic `"Peels clean, no residue"` is bright, readable over *"peeling clean without residue"*, obeys the one-label rule, and stays completely clear of the lifting yellow paper strip.

Retained unchanged from `cut_v02`: part-01 VO cut `5.90–15.10 s` (`D = 9.20 s`, byte-identical VO stem `ead2dbcf...` and en-GB captions `3f9565b4...`, `207` cues); SFX stem rebuilt cleanly for `71` overlays (`66` events, `8207f8f7...`). `118` unchanged segments seeded from `v01` scratch; `11` rendered fresh (`SEED_SEGMENTS_v03.json`).

## Gates (pasted PASS outputs)
- **SFX level (`sfx_kit.py level`):**
  ```text
  SFX level PASS: VO -20.2 LUFS, SFX -50.5 LUFS, 9 hits
  WARN present: 9 hits in 9.9 min (fewer than 1 a minute)
  ```
- **Picture QA (`picture_qa.py --reviewed-ok cut_v01/REVIEWED_OK_CUT_J6995_v01.json`):**
  ```text
  picture QA PASS: 0 of 129 cuts fail, 7 to look at -> .../cut_v03/qa_v03/PICTURE_QA.md, .../cut_v03/qa_v03/picture_qa_review.jpg
  ```
  (Raw run without waivers: the exact same 3 inherited rows as `v01`/`v02` — `P1:04b.2` and `P5:02c.3` code-graphic inset borders, `P2:01c` left porch post — plus the same 7 low-detail house cards / shallow-DOF warnings.)
- **Polish gate (`polish_gate.py --reviewed-ok cut_v01/REVIEWED_OK_CUT_J6995_v01.json`):**
  ```text
  polish gate PASS: 0 of 129 rows failed, 7 to look at -> .../cut_v03/polish_gate_v03.json
  ```
- **Film score (`scripts/film_score.py`):** Ran read-only to confirm ledger status (`HOS:137` currently shows prior `cut v02` `8/10 fix first`). Nothing written to `05_Analytics/scorecard/film_scores.json`: the builder does not mark its own cut.

## Chapters (v03 times, unchanged from v02)
- `0:00` The Wrong Resistor
- `1:52` The Hot Stove Spill
- `4:04` The Flask That Refused to Shatter
- `5:47` The Mouldy Dish
- `7:53` The Glue That Wouldn't Hold

## Questions: asked and settled (v03 film seconds)
| Question | Asked | Settled |
|---|---|---|
| Title: how did five lab mistakes survive the bin and remake the world? | 0.10–5.57 | 560.02–578.90 (prepared mind noticed, tested, refused to throw it away), 94–97% |
| What would you expect to hear from a circuit 100× off? | 33.16–36.68 | 41.08–58.58 (pulsed, matched a heartbeat) |
| What if an accident arrives only after five years of failure? | 107.60–112.20 | 145.56–169.14 (the 1839 stove spill) |
| Why did nobody else discover vulcanization first? | 170.46–173.54 | 174.40–185.16 |
| What would you see when you look down? | 263.28–266.24 | 267.22–273.68 |
| Case closed? Not yet (rhetorical bridge) | 336.84–340.26 | 340.78–346.82 |
| How did the final mistake end up on your desk? | 467.40–472.84 | 553.30–558.76 (Post-it Notes launch, 1980) |
| "Why?" (closing tease, radar and chocolate bar) | 591.64–592.00 | left open on purpose |

## Maker's measurements for `film_score` (measurements only, not marks)
- `storyStarts`: `0.10 s` (title question + apparatus close-up at `0.00 s`)
- `answerGivenAway`: `false` (opening answer sentence cut at `5.90–15.10 s` AND leftover `P1:OV03` `"FIVE PREPARED MINDS"` removed; closing `"prepared mind"` explanation arrives at `560.02–578.90 s`, `97.1%` of `596.18 s`)
- `longestPicture`: `6.00 s` (`P2:04a`, `P3:04a`, `P4:02.1`, `P4:02b`, `P5:04`; `P1:04b.2` is `4.79 s`, and every cut in `0:00–0:30` is `≤ 4.00 s`)

Next: Chief review and independent non-maker verification/marking (not `gemini`), then the music bed after 30 December (`J6996` / post-30 Dec music hold unchanged).
