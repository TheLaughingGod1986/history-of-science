# J4773 HOS 009 s06 v02: spoken selection (run 9, claudecode, 4 Dec 2026)

Bounded selection pass under the 21:40 Chief ruling (15-minute cap; ~8 active minutes used). Existing locked VO only, original words intact, no new VO, no speed change, nothing spent.

## Proposed selection (in play order)

| # | Source take | Cut in-out (s) | Words |
|---|---|---|---|
| 1 | hos_009_part05_falling_around_the_world_v01.wav | 0.10-8.36 | "Newton's law didn't stop at the Moon. The same pull keeps the Earth falling around the Sun, and the planets, and the moons of Jupiter." |
| 2 | hos_009_part04_the_moon_test_v01.wav | 67.90-70.50 | "Newton checked it against the real Moon." |
| 3 | hos_009_part04_the_moon_test_v01.wav | 70.95-74.90 | "Years later, he wrote that the two answered pretty nearly." |
| 4 | hos_009_part04_the_moon_test_v01.wav | 75.15-78.95 | "The apple and the Moon were obeying the same rule." |

All cut points sit inside RMS silences (< -55 dB, 10 ms windows): Part 05 0.00-0.13, 8.31-9.03; Part 04 67.17-67.98, 70.38-71.03, 74.78-75.26, 78.84-79.34. Whole sentences only; no phoneme is cut.
Raw windows total 18.61 s; with joins of about 0.25 s the cut is about 18.6-18.9 s (inside 16-19). If the build runs long, tighten the two Part 04 internal pauses only.
Spoken words: 46 (24 + 7 + 9 + 10; counted from the locked script text). The v01 REPORT/BUILD mismatch (47 vs 56) is superseded; v02 records the count from this table.

## Why this answers the FIX

- OPEN: v01 opened on the cup sentence (surprise "same force" at 2.96 s). v02 opens on "Newton's law" (word times 0.00-0.74 s from the v01 words file, 5.32-6.06 there) and "didn't stop at the Moon" (0.82-2.12 s): subject at once, the claim that the law reaches past the Moon by about 1.5-2.1 s, and "the same pull keeps the Earth falling around the Sun" from 2.5 s. Honest note for the reviewer: the strongest surprise word ("Earth falling around the Sun") lands near 2.5-3.5 s; "didn't stop at the Moon" is the 1.5 s beat. faster-whisper word starts run 0.15-0.4 s early on this Mini.
- LOOP: last line "...The apple and the Moon were obeying the same rule." runs straight into the first line "Newton's law didn't stop at the Moon." A real sentence-to-sentence link (same rule -> the law goes further), not a thematic jump. It is also the long's own order: Part 04's result comes before Part 05's opening line.
- Tides sentence (and its haunted factual load) is dropped; the cup sentence is dropped.

## Fact items for Gemini (new caption, WHO card, retained claims)

1. "The same pull keeps ... the moons of Jupiter" (locked long text; retained).
2. "Years later, he wrote that the two answered pretty nearly" (Newton's memorandum, c. 1714/1718: "...found them answer pretty nearly").
3. WHO card: Isaac Newton, 1642-1727 (born 25 Dec 1642 Old Style; died 20 Mar 1727 OS / 31 Mar 1727 NS), role "English mathematician and physicist".
4. Caption line 1 draft: "Newton's gravity works on the Moon and planets" (concrete fact).
5. Title drafts: "What Is Newton's Law of Universal Gravitation?" (kept from v01); alt "Does Gravity Work in Space?".

## HOS 003 crop feasibility (21:07 ruling)

Not performed. No log, sheet or crop artifact dated after the 21:07 ruling exists in ~/_desk/J4773 or /Volumes/MiniWork/scratch/J4773; the next run switched to HOS 009 without recording it.

## Long's live title

Live title of long wiyfRnsTfTY read via public oEmbed at 21:48Z, 4 Dec 2026: "How Isaac Newton Proved Gravity Using the Moon" (long_title_oembed.json). A Data API or Studio read is still owed before final delivery, per the ruling.

## Gemini result (agy gemini-4-neon-high, run 9, GEMINI_FACTS.md, findings unedited)

A sentence 2 OK, B sentences 3-4 OK (Newton's 1718 draft to Des Maizeaux, CUL MS Add. 3968.41 f. 85r, "found them answer pretty nearly"), C sentence 5 OK, E caption OK, F2 "Does Gravity Work in Space?" OK, G loop OK.
FLAG D: person card "1642-1727" mixes calendar styles (NS 1643-1727); "physicist" is a later word (Newton was a natural philosopher). Card wording is for the review lane to decide before the build.
FLAG F1: "What Is Newton's Law of Universal Gravitation?" promises a definition the cut does not give. Gemini prefers "Does Gravity Work in Space?" (draft only).
Note: "the two" has no spoken antecedent until sentence 5; the picture during sentences 3-4 should pair the apple/Earth and the Moon.
