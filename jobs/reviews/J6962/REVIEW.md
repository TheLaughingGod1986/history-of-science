# J6962: HOS 128 Edison and Tesla, early film score on cut_v03 (no music yet)

Reviewer: claudecode, 24 Dec 2026. GBP 0, nothing generated, the cut is unchanged.

**Who made what.** gemini built this cut (J6862). I did one part of the build: HOS PR #1296 (merged 24 Dec), the assembler's audio mux input indices (`[1:a][2:a]` / `[2:a][3:a]`), plus the Bodoni 72 en-dash fallback in the name cards and the archive-plate vertical clearance. So I fixed the cut's sound wiring and two lettering/layout details. I did not plan, choose or edit its pictures, script or narration. If the Chief wants a mark from someone with no hand in the build, J6863 still marks the finished cut.

**What I used.** I did not watch the film moving and did not listen to it. I used:
- `hos128_cut_v03_silent_bed.mp4` on NAS `studio-live` (sha256 `707a3ef4d57bdd01…7180d86337`, matches `SHA256SUMS_cut_v03_J6862.txt`), 1920x1080, 642.734 s, 152 cuts.
- One full-size frame from the middle of every cut (152 frames, read as contact sheets), plus full-size frames at 0.0, 0.5, 1.0, 2.0 and 4.0 s and at the end of each animated number (63.7, 103.6, 119.3, 135.8, 194.2, 542.2 s).
- The cut list `cut_v03/cuts_v01.json`, the word times `02_Voiceover/delivery_natural_v02/WORD_TIMINGS.json`, and the script master v03.
- Loudness, measured again on the cut with `ffmpeg ebur128=peak=true`: I -19.1 LUFS, LRA 5.0 LU, true peak -3.3 dBFS. That matches the J6862 report (VO -19.5 LUFS, SFX -48.1 LUFS, 13 hits).

**Timing note.** Cut times run ahead of the word times by 0.8 s for each part break: Part 1 +0.0 s, Part 2 +0.8 s … Part 6 +4.0 s. The 4 s end card makes up the rest of the difference between 634.7 s and 642.7 s. I checked this against where the cuts fall in Part 6. Every time below is a **cut** time.

**Music is left out.** There is no music bed until J6861 (after 30 Dec). Nothing below marks music, and the sound marks above cover only the voice and the sound effects. J6863 marks the finished cut with music.

## The film score (5 checks, 2 points each)

| Check | Measured | Points |
|---|---|---|
| Opening | The title question is spoken at 0.1 s ("Why does every wall socket use alternating current instead of Edison's direct current?"). The story starts at once, and the first dated fact (Pearl Street, 4 Sept 1882) comes at 28.9 s. The answer is given **in part**, as the house rule asks, at 7.1 s ("Because transformers lift alternating current…"). The motor, the war and the DC twist are held back. Not given away: the same reading as HOS:013. | 2 |
| Question held | Only one question is asked in the first minute, the title's. It is fully settled at 615.6 s ("Alternating current won the war that wired the modern world…"), which is 96% of the film. Niagara to Buffalo, the proof, comes at 511–528 s (80%). | 2 |
| Someone to follow | The AC-against-DC fight, with fortunes and lives at stake, runs all through. Edison opens it (Pearl Street), loses it (1886 report, Brown, GE drops his name) and comes back at 588 s ("Edison's idea returned"). Westinghouse (164 s → 433 s → 480 s) and Tesla (236 s → 466 s) carry the middle. | 2 |
| Planted and paid off | 1) The phone, at 16.8–28.9 s (plate P1:03c and "still puts direct current inside your phone") → 572–588 s (charger, "AC TO DC"). 2) Pearl Street's reach of under a mile and its copper, at 63–92 s → 521–524 s ("22 MILES", "more than twenty times Edison's original reach"). 3) The wall socket in the first second → 532 s, "Look at the wall socket beside you". 4) 1882 → 593 s, "converters that never existed in eighteen eighty-two". | 2 |
| Pictures | The longest hold is P5:02c, 436.8–444.3 s, 7.54 s. Nothing else is over 6.6 s. | 2 |

**Film score: 10/10, no 0. It passes the 8/10 mark.** This is an early mark on a cut with no music. The two FIXes below are cheap polish, not repairs the score needs.

## What the brief asked me to look at hardest

### 1. The first 30 seconds: KEEP, with one optional FIX
- **First second:** P1:01a, a lit wall socket in a warm room. A blue-gold pulse runs up the cable to the street wire and a transformer silhouette at dusk, so the answer image is on screen at frame 0. The label "WHY AC WON" comes in at about 1 s.
  It is a thin italic serif about 1/6 of the frame wide, over the bright lightning line. At phone size it will be hard to read. That is a small point, so I am not marking it FIX.
- **Answer in part:** at 7.1 s, as above. The promise ends at 16.2 s and the stakes at 27.7 s. Both are just past the house limits of 0:15 and 0:25. That comes from the passed narration and was already flagged in PICTURE_PLAN_v03. The picture cannot change it.
- **Picture change every 4 s.** The cuts in 0–30 s are 3.78, 3.36, 4.73, 4.94, 5.36, 3.52 and 3.22 s, then P1:04a runs 28.9–33.5 s (4.55 s). Four cuts are longer than 4 s: P1:02a (7.14–11.87), P1:02b (11.87–16.81), P1:03a (16.81–22.17) and P1:04a. All are moving clips inside the house 4–6 s band (rule for 011 on), but they miss the 4 s the brief asks for. The longest is P1:03a.
  - **FIX (optional, cut_v04):** split P1:03a at the word gap after "copper," (19.63–20.17 s). Cut at **19.90 s** and put the existing `flow_n2_safetya` clip (the lightning arcing into a house, kept, first used at 119.6 s) over **19.90–22.17 s**, under "deadly high-voltage risks". P1:03a then runs 3.09 s. The clip is then used twice, well under the limit of 5. Nothing new is generated.

### 2. Stretches over 20 seconds that repeat or say nothing new: one FIX
- **535.1–567.5 s (32 s, the start of Part 6)** is mostly a recap. "Fifty full cycles a second … sixty cycles a second" (535.1–545.1) is the one new fact. The next sentence says it again. Then "transformers boost … then step it safely down for your walls" (555.7–567.5) repeats Part 2 (125.5–129.9, "step voltage up for travel and safely down at the door"). That sentence leads into the phone charger, so it stays.
  - **FIX (cut_v04):** cut the whole sentence **"Fifty or sixty complete cycles every single second, reversing direction twice on every cycle."** That is cut **545.7–555.7 s**: rows N6:AC_WAVEd and N6:AC_WAVEe, in the voice edit at word times 541.71–551.67. Both edges fall on existing cut points and word gaps, after "…in North America." and before "Beyond your town". It saves 10.0 s and drops the "TWICE EVERY CYCLE" plate with it. The music bed for cut_v04 (J6861) should be built for 632.7 s, or cut at the same point.
- **Checked and kept:**
  - Part 2's physics run, 99.9–137.7 s. Each line adds a step: P = VI, heat goes with current squared, ×10 voltage, the 1/100 heat, safety, no box for DC.
  - Part 4's Brown and Kemmler run, 359–403 s. It is all new events.
  - The closing tease for the next film, 623.7–638.3 s (Trinity, "ignite the sky"). It has nothing new about this film, but it is the house end-screen hook, so it stays.

### 3. The pictures in REVIEWED_OK_CUT_J6862_v01.json, at full size: all KEEP
- **code_graphic_p2_02a** (99.9–104.0): the mid-frame shows only "POWER =", but by 103.6 s it is the full "POWER = VOLTAGE × CURRENT" with the dial and the arrow. A viewer sees it build with the words, not a fault.
- **code_graphic_n2_inductiona** (131.0–136.0): a bare "DC" line until the end, when a "?" box and "NO VOLTAGE BOX" come in (135.8 s). It is plain, but it matches the line "direct current had no simple box", so it is not a fault.
- **code_graphic_p2_08a** (185.3–189.7): "500 V SOURCE → STEP-UP" with no output yet. P2:08b finishes it on "3,000 V / SIX TIMES HIGHER" (194.2 s). It is a build across two cuts, not a fault.
- **archive_p1_05b** (Holborn Viaduct, 47.7–51.3): the line at 0.915 is the bottom edge of the walnut and gold frame over the dark room. It reads as a frame.
- **archive_p3_09a** (Tesla patent, 298.6–303.1): the line at 0.811 is the top of the "Tesla patent, 1888" timeline pill. The plate clears it.
- **archive_p4_05a** (Harold P. Brown, 361.4–366.9): the line at 0.911 is wall panelling in the lecture hall. The en dash in "1857 – 1944" draws correctly.
- **flow_p2_03a** (Budapest workshop, 148.3–152.0): the line at 0.809 is the top of the "Budapest, 1885" pill.
- **flow_p6_04c** (grid control room, 597.3–602.4): the lines are window mullions and rack shelves in one continuous room.

None of these would look like a fault to a viewer.

The other animated numbers are fine too. The P1:07b dial reads 110 V DC and ends on "¼ SQUARE MILE". The P2:02d bars end on "1/100, ONE-HUNDREDTH THE HEAT". The N6:AC_WAVEb counter counts up and lands on "50 CYCLES A SECOND / UK & EUROPE" (the mid-frame catches it at 48). N6:AC_WAVEc shows 60.

### 4. Names, dates and numbers on screen against the spoken words: all match, KEEP

| On screen | Spoken / fact |
|---|---|
| Pearl Street, 1882 · ~400 LAMPS · 110 V DC · ¼ SQUARE MILE | "4th of September, 1882 … about four hundred lamps … one hundred and ten volts … a quarter of a square mile" |
| Thomas Edison, 1847 – 1931, inventor & station founder · photos c. 1878 and Paris c. 1889 | Edison b. 11 Feb 1847, so 34 at Holborn (Jan 1882): matches "thirty-four-year-old" |
| Holborn Viaduct, London, 1872 (engraving date) | "under London's Holborn Viaduct" |
| ¼–1 MI DC drop graphic | "past a mile" |
| ×10 voltage / 1/100 heat | "ten times the voltage … one-hundredth the wasted heat" |
| Budapest, 1885 · CLOSED-CORE TRANSFORMER | "In eighteen eighty-five … three Budapest engineers … closed iron core" |
| George Westinghouse, 1846 – 1914 · William Stanley Jr., 1858 – 1916 | correct |
| Great Barrington, 1886 · 500 V → 3,000 V, SIX TIMES HIGHER · 500 V street line, six basement transformers · 3,000 V peak, 100 V, THIRTY TIMES LOWER, 20 lamps | "twentieth of March, 1886 … five hundred volts up sixfold to three thousand … six basement transformers … one hundred volts, thirty times lower … twenty businesses" |
| Nikola Tesla, 1856 – 1943 · New York, June 1884 | "June 1884, twenty-seven-year-old Nikola Tesla": b. July 1856, so 27 |
| Turin, 18 March 1888 · Galileo Ferraris, 1847 – 1897 · "Never patented his motor" | "eighteenth of March, 1888 … Turin … never patented his work" |
| Tesla patent, 1888 (patent sheet "Patented May 1, 1888") · July 1888 | "first of May, 1888 … In July 1888, Westinghouse … licensed" |
| New York, 1886 (confidential report) · New York, March 1888 (blizzard) | correct |
| Harold P. Brown, 1857 – 1944 · West Orange, 1888 · NY State Capitol, Albany | correct |
| Auburn, 6 August 1890 · William Kemmler, 1860 – 1890 | "sixth of August, 1890 … Auburn Prison" |
| 15 April 1892 | "fifteenth of April, 1892 … General Electric" |
| Chicago Fair, 1893 · W. H. Jackson photo, 1893 · Electrical Building print | correct. The bid figures ($554k against $399k) are spoken only, with no graphic: fine. |
| October 1893 · Adams Plant, 1895 · Niagara to Buffalo, 1896 · 22 MILES against UNDER 1 MILE | "October 1893 … twenty-sixth of August, 1895 … fifteenth of November, 1896 … twenty-two miles to Buffalo" |
| 50 cycles UK & Europe / 60 cycles | "fifty … in Britain and Europe, or sixty … in North America" |
| Electric Tower, Buffalo, 1901 (C. D. Arnold / LoC / PD) | over "Nearly half a century after Niagara lit Buffalo": the tower is a picture of Buffalo lit up, and is not dated in the voice |

I found no mismatches.

## Summary for cut_v04 (J6862)

| # | Time (cut_v03) | Change | Verdict |
|---|---|---|---|
| 1 | 545.7–555.7 s | Cut the sentence "Fifty or sixty complete cycles every single second, reversing direction twice on every cycle." with rows N6:AC_WAVEd + N6:AC_WAVEe (−10.0 s). Build or cut the music to the new 632.7 s length. | FIX |
| 2 | 19.90–22.17 s | Split P1:03a at 19.90 s and put the kept `flow_n2_safetya` clip under "deadly high-voltage risks". | FIX (optional) |
| – | everything else | Pictures, reviewed-OK hits, on-screen facts, loudness | KEEP |

Film score on cut_v03 without music: **10/10, no 0.** This is not a final PASS. J6863 marks the finished cut_v04 with music, and Ben watches after that.

No media in git.
