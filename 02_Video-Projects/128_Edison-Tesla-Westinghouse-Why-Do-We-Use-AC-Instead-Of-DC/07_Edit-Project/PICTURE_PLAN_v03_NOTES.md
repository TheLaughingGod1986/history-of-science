# HOS 128 picture plan v03 (J6801): notes and closure table

This repairs v02 (J6791, HOS PR #1253 head `407d1193`, kept unmerged) after the independent review J6792 (HOS PR #1254 head `80c60f92`, `PICTURE_PLAN_v02_REVIEW_J6792.md`) and the Chief FIX ruling on J6793. v01 and v02 are unchanged. The locked script (`edison_tesla_ac_dc_script_master_v03.md`) and the passed narration (`hos128_long_natural_v02.wav`) are unchanged. Nothing was generated and nothing was spent (0 credits, GBP 0).

Built by `tools/retime_v03_j6801.py` from `tools/beats_v03_j6801.py` (one picture per cut) and `tools/archive_v03_j6801.py` (archive files). Run it with `HOS128_WAV=<path to the passed WAV>`, because media is not in git. The tool checks the WAV against the ruling's hash before it writes anything.

**Status: awaits the independent re-check and the Chief's price pass.** All 21 archive pictures now have a verified file, licence and read time (the last 5 were added on the second J6801 run, 23 Dec 2026). The plan's `status` field changes only when every archive entry is verified.

## What the tool checks (it stops on any failure)
- Every one of the 1,272 words in `WORD_TIMINGS.json` sits under exactly one cut. No cut falls inside a word.
- Every non-card cut is 6.0 s or shorter (longest: 5.98 s). Cards carry no spoken words.
- Each cut's picture sits on the words it was written for: every beat names its first words, and the tool matches them against the timings.
- No two full-frame diagrams are back to back, and a chapter card between them doesn't count as a break. No diagram runs more than 2 cuts in a row.
- Flow prompts: no person's or company's name, no edit-only words (card, title, caption, label, diagram, text, letters, chart, explainer), no "cutting to" or "snapping back" (one continuous shot each), and "3D cartoon" appears once.
- Every look reference lists exactly the rows that show that person.
- No archive picture is used 5 or more times (the most is 1).
- Every price scenario stays at or under 600 credits.

## Two timelines (F2)
- **VO timeline** (`film_in_s`/`film_out_s`, the same as `vo_in_s`/`vo_out_s`): the passed narration exactly as recorded.
- **Edit timeline** (`edit_in_s`/`edit_out_s`): the edit adds 0.8 s of silence at each of the five part joins. That makes each chapter card 1.5 s long, over the 0.7 s recorded gap plus the 0.8 s added, with no words under it. The narration is not changed or retimed; the edit only adds silence between parts. Edit length: 638.734 s (634.734 s + 5 × 0.8 s). Joins: `PICTURE_PLAN_v03.json` → `timelines.part_joins`.

## First minute (unchanged facts, still flagged)
The answer image is on screen at 0:00. The title question runs 0:00.1–0:06.1, and the first real fact starts at 0:28.9. The **promise ends 1.2 s after its 0:15 limit and the stakes line ends 2.7 s after its 0:25 limit**. That comes from the passed narration. The picture can't fix it, and v03 doesn't hide it: it stays in `first_minute` with `ends_by_limit: false`. The Explorer first appears at 3:35.9 (P2:09b).

## Counts and price (F10)
| | count | credits |
|---|---|---|
| Cuts | 154 | |
| Flow: Nano Banana 2.1 still, then one Veo 3.1 - Lite clip | 105 | 0 + 525 |
| Our own code diagrams | 22 | 0 |
| Credited archive pictures (parallax) | 21 | 0 |
| Chapter cards and end card | 6 | 0 |
| **Try-1 total** | | **525 cr, GBP 0** |
| Reserve to the 600 cap | | 75 |

Prices come from the last live Flow read, 22 Dec 2026 (137 `FLOW_PRICING_LIVE_2026-12-22_J6232.json`): Nano Banana 2.1 0 cr, Veo 3.1 - Lite 5 cr per 4–8 s clip, Omni 1.2 Flash 720p 3 cr per second, Lower Priority not offered. **Prices are re-read live before the pilot.** If they have changed, the tool is re-run before anything is minted.

**Pilot first, inside the 525:** P1:01a (fragile-light hero), P1:03a (sparks and copper) and P2:09b (the Explorer) are minted first on Lite and checked before any other row. **Omni is not authorised by this plan.** Only a Chief ruling after a failed pilot moves a row to Omni.

| scenario | before retries | Lite retries that fit | worst case |
|---|---|---|---|
| A: pilot passes on Lite | 525 | 15 | 600 |
| B: the Explorer fails Lite; both Explorer rows (P2:09b, P5:04b) go to Omni 720p (30 cr) | 550 | 10 | 600 |
| C: fragile light fails Lite; the three first-30-second rows (P1:01a, P1:03a, P1:03c) go to Omni 720p (51 cr). The other 36 fragile-light rows stay on Lite, and their one retry uses steady-light wording | 571 | 5 | 596 |
| B and C | 596 | 0 | 596 |

At most one retry per row, paid only from the reserve, and it stops at the cap. No overage, no top-up. v02's 525 cr (84 clips plus one-in-four retakes) was a planning scenario only; it is superseded.

## Archive pictures
Verified on Wikimedia Commons (API imageinfo, 23 Dec 2026, public domain or "No restrictions"): Edison about 1877 (`Edison and phonograph edit1.jpg`; he was 34 in the line, this is the closest dated PD portrait), Edison in Paris about 1889, Holborn Viaduct (London Illustrated 1872), the Pearl Street plant (about 1885), Westinghouse 1884 and a second LoC Westinghouse portrait, Tesla about 1890 (age 34), Ferraris about 1890, Harold P. Brown (1895, only 435 px: never full-frame), the Albany Capitol (1900), the Electrical Building in 1892, and two 1893 night views of the fair by W. H. Jackson. Exact file names, URLs, sizes and notes: `archive_v03_j6801.py` and `PICTURE_PLAN_v03.json` → `reference_pictures_needed.archive_pictures`.

Also verified: the 1888 blizzard in New York (New-York Historical Society), the 1904 photo of the Adams plant generators (804 px, never full-frame), and Rose and Duane Street in New York, about 1890 (in the Commons utility-poles category; the re-check confirms the wires show).

**Verified on the second J6801 run (23 Dec 2026), so no row goes back to Flow and the price is unchanged:** STANLEY_A (P2:06) = `William-Stanley jr.jpg`, about 1895, in Commons Category:William Stanley, Jr. (the American engineer, not the British W. F. Stanley); only 303 x 396 px, so a small cut-out over the snowy Main Street backdrop, never full-frame. TESLA_PATENT (P3:09a) = sheet 1 of US patent 381,968 (USPTO scan via Google Patents, https://patents.google.com/patent/US381968A/en), 2320 x 3408 px; the sheet reads "N. Tesla, Electro-Magnetic Motor, No. 381,968, Patented May 1, 1888"; public domain (published 1888). It is not on Commons. WEST_ORANGE_LAB (P4:06b) = `Full view of West Orange Laboratory in 1888. (ec549db7...).jpg`, 1888, 4252 x 3318 px. NIAGARA_1890S (P5:06b) = George Barker's `Falls of Niagara LCCN2002716220.jpg`, 1886 (LoC): the closest dated public-domain photo of the falls found; the WHEN card dates the October 1893 contract, not the photo. NIAGARA_LATER (N6:NEXTa) = C. D. Arnold's night photo `Electric tower LCCN93510725.jpg`, Buffalo, 1901, lit by electric light; crop off the printed caption strip. Commons full-text search was refusing requests on the first run; category and exact-title reads found these.

Three planned archive rows went back to Flow because the files found were unsafe: an Auburn prison photo whose place couldn't be confirmed, a French print that shows the execution itself (not dignified), and a Pearl Street file whose subject (dynamo room) couldn't be confirmed.

## Closure table (J6792 F1–F11, M1–M3)
| item | what v03 does | rows (evidence in `parts/*_v03.json`) |
|---|---|---|
| F1 cut-specific pictures | Every cut has its own picture in `beats_v03_j6801.py`, keyed by cut id and tied to its first spoken words (the tool stops on a mismatch). No two Flow prompts are the same. Fixed the named mismatches: P1:01a/b split; P1:03c phone with DC inside; P1:05b Holborn Viaduct engraving; P2:09b Explorer only, P2:09c stalled factory; P3:05a coil prototype, P3:05c roundabout; P4:07b/c dynamo crated at dusk; P4:08a–c prison wall / courthouse steps / shocked readers; P5:03a–f padlock, empty crates, glassworks, racks, sealed globe, stopper lamp; P5:04b Explorer at the White City, P5:05 engineer on the hall floor; P5:06a–f alpine hydro, gorge, generator build, rival factory, Adams plant; P6:04a–f dive, converter hall, cable ship, seabed cable | all 105 Flow rows |
| F2 cards over speech | Cards sit only on the silent 0.7 s gaps, and the edit adds 0.8 s (separate edit timeline). `spoken_under_cut` is empty on all 6 cards. "Wrong." lands on P4:03a with CASE CLOSED? WRONG | P2:01, P3:01, P4:01, P5:01, P6:01 |
| F3 overlays | Each card is placed on the words it names; `overlay_timing` gives the in and out times for each row. STEP UP, STEP DOWN (4 words); FACT 400 lamps on P1:07a; WHO Edison on P1:04b; WHEN June 1884 on P3:03b; WHEN Turin on P3:06, WHO Ferraris on P3:07; WHEN 1886 on P4:03b; WHEN Auburn on P4:08a, WHO Kemmler on P4:08b; FACT stopper bulb on P5:03f; WHEN October 1893 on P5:06b, 26 August 1895 on P5:06e, July 1888 on P3:09c; full 1882–1896 DATA on P5:08a; 50/60 DATA on N6:AC_WAVEb, SCALE on N6:AC_WAVEd, none on P6:02a; N1:DC_DROP DATA + SCALE. DATA 7 = SCALE 7 | see rows |
| F4 first 30 s | P1:03 splits into a 5.36 s, b 3.52 s and c 3.22 s; P1:03c shows the phone | P1:03a–c |
| F5 holds over 6 s | The tool enforces a hard 6.0 s cap (longest 5.98 s, P2:09c). Cuts land on clause ends | all |
| F6 archive run | P3:09a patent drawing, b motor proof (Flow), c Westinghouse (second, different portrait), d handshake (Flow). The reuse count is checked (max 1) | P3:09a–d |
| F7 diagram walls | P5:08b/c and N6:AC_WAVEa are moving Flow plates. P2:02, N2:INDUCTION, P2:08, N3:ROTATING and N6:AC_WAVE are broken up with plates, so no diagram runs more than 2 cuts. Every diagram and archive row names its moving backdrop (`backdrop`). The back-to-back check now skips cards | see rows |
| F8 P3:08 card in Flow | The prompt shows only the Turin study; the FACT card is added in the edit | P3:08 |
| F9 prompt hygiene | Fixed the possessive grammar error; the plaque swap is plain unmarked plates (P4:09d); no multi-shot verbs; the copper balance is gone from P1:08; "explainer" removed; "3D cartoon" once; the name check covers Kemmler, Thomson/Thompson, Houston, General Electric, Sprague, Gaulard, Gibbs, Zipernowsky, Bláthy, Déri and Brown. P4:02a is a real archive portrait over the named ledger plate (P4:02b) | all Flow rows |
| F10 pilot, Omni, recount | Three-row pilot first, Omni scenarios priced and not authorised, totals recounted from the final table (above) | `pricing` |
| F11 hashes | `vo.timings_sha256` = `016fa709…3431` (WORD_TIMINGS.json bytes); `vo.wav_sha256` = `b9e7988f…eda0`, matching the ruling | `PICTURE_PLAN_v03.json` → `vo` |
| M1 part titles | Full titles read from the locked script | `parts/*_v03.json` → `title` |
| M2 notes count | This file counts from the final table | above |
| M3 look references | Rows are listed per person, and the tool checks they match the prompts | `reference_pictures_needed.look_references` |

## For the re-check
The independent re-check must read the exact final commit of this PR. Things to look at: the archive picture choices that are not an exact date match (Edison about 1877, Tesla about 1890, the Capitol in 1900, the Adams plant in 1904, Niagara in 1886); the 39 rows tagged fragile light; whether the short single-clause cuts under 4 s (listed in `flags`) hold as pictures.
