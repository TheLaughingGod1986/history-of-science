# J4773 HOS 009 s06 v03: repaired spoken selection (claudecode, 4 Dec 2026, 22:28-22:35Z)

Selection repair only under the J4782 FIX (HOS PR #926 @ 1792d685). Used the 7 remaining minutes (15 total, 8 used earlier). Same film (HOS 009), locked take only (Part 03, `02_Voiceover/hos_009_part03_the_cannon_on_the_mountain_v01.wav`), original words whole and in delivered order inside each window, no new VO, no speed change, nothing rendered, nothing spent.
Replaces the v02 selection. All v02 Part 04/05 windows, the "answered pretty nearly" line and the Jupiter line are dropped.

## Selection (play order)

| # | Cut in-out (s), Part 03 take | Locked script text | Words |
|---|---|---|---|
| 1 | 3.70-9.50 (5.80 s) | "The Moon isn't held up at all. It really is falling. It just never lands." | 15 |
| 2 | 47.80-56.40 (8.60 s) | "That is an orbit. Not something floating, but something falling, and moving sideways so fast that it never hits." | 19 |
| 3 | 0.00-3.40 (3.40 s) | "Newton's answer was so simple it is easy to miss." | 10 |

Word count (whitespace, locked script text): 15 + 19 + 10 = **44**.
Cut points sit in RMS silences (< -55 dB, 10 ms windows, 16 kHz mono): 3.13-3.76, 9.43-10.62, 47.22-47.92, 56.33-57.17, and 3.13-3.76 again for the out-point of row 3. Take length 80.88 s. Row 3 starts at the head of the take (0.00); check the first 50 ms for breath at build.
**Duration:** 5.80 + 8.60 + 3.40 = **17.80 s** of source. Joins *replace* the silence already inside each window (no silence added). If the builder adds three 0.25 s gaps the cut is 18.55 s; either way it is inside 16-19 s at atempo 1.00. Exact render length must be re-measured.

## Opening (spoken surprise)
faster-whisper word starts (Part 03 words file, run 9; they run 0.15-0.4 s early on this Mini), relative to cut-in 3.70: "The" 0.04, "Moon" 0.14, "isn't" 0.40, "held up" 0.74-1.18, "at all" 1.18-1.32 (+ ~0.3 s ASR lag gives ~1.6 s), "it really is falling" 2.14-2.96. The completed spoken surprise ("The Moon isn't held up at all") ends by about 1.3-1.6 s. Self-contained: subject named in the first two words. A reviewer must confirm the exact time by listening at build; not rounded into a pass here.

## Loop (last line -> first line)
Row 3 end + row 1 start: "Newton's answer was so simple it is easy to miss: the Moon isn't held up at all." The opener is the content of "Newton's answer", so the pair reads as one sentence with the answer as its complement.
Honest note for the lock reviewer: the locked script punctuates "miss." with a full stop, and this is the long's own order (Part 03 sentences 1 -> 2). The editorial claim is that the spoken join completes "Newton's answer" (an unfinished reference) with what the answer is, not just a logical step between two finished claims like the rejected v02 pair. If the reviewer reads it as two sentences, s06 has no compliant loop in this budget (see "Tried").

## Context / antecedents
- Row 2 "That is an orbit": "That" = the falling-but-never-landing Moon of row 1, immediately before. No missing quantity or comparison.
- Row 3 "Newton's answer": the loop gives it its content (row 1). Newton is named only here, so the WHO card sits over row 3 (about 14.4-17.8 s), outside 0-2 s and the title window.
- No claim about Jupiter, the Earth's orbit, tides or the Moon test.

## Picture needed (approved 009 plates only; crops not verified in this budget)
Candidates from 07_Edit-Project logs: `01_moon_falling` (row 1), `02_cannon_world` / `05_shot_orbit_c1` (row 2, cannonball falling round the world = "something falling ... never hits"), v01's approved `newton_c1` (row 3, WHO card). Builder must confirm each is an approved KEEP plate and crops cleanly to 9:16 before render.

## Display text (for Gemini, normal lane; changed claims)
- WHO card: **Isaac Newton / 1643-1727 · English mathematician** (J4782 ruling text; unchanged).
- Title draft (new): **Why Doesn't the Moon Fall to Earth?** Alternative kept as draft: "Does Gravity Work in Space?". "What Is Newton's Law of Universal Gravitation?" discarded per ruling.
- Caption line 1 draft (new): "The Moon is always falling toward Earth - it just keeps missing."
- Retained spoken claims are locked long text: the Moon falls continuously; an orbit is falling plus sideways speed (Newton's cannon). Gemini to check title and caption against them.

## Tried inside the budget
- Part 03 "And that's what the Moon is doing." -> "The Moon isn't held up..." : two finished sentences; rejected.
- Part 03 "...sideways and down, forever." -> row 1: two sentences; also pushes past 19 s with rows 1-2.
- Opening on "Not something floating, but something falling..." (true one-sentence loop from "That is an orbit"): fails the antecedent rule at 0 s; rejected.

Next: fresh independent selection lock (not claudecode), then Gemini display check, then build v03 + six gates. No render until locked.
