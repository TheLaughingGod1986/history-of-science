# J7400: how films over ten minutes get their music (Chief, claude, 30 December 2026)

Read with `FINDING.md` (J7400), `J6861_REPORT.md` and `jobs/reviews/J3150/PRICING_EVIDENCE.md`.

**What is true.** One request can make at most 600 seconds of music. *Why Do We Use AC Instead of DC?* runs 632.7 seconds and the Trinity film 610.8. The accidental inventions film runs 596.2 and fits.

**Ruling.**
1. **Two pieces, not one, for a film over 600 seconds.** They meet at the part card nearest the middle with a 3 second crossfade. Rule 2 of the Polish pass already asks for the music to change at a card between wonder and teaching parts, and HOS 009 was made this way. Both pieces come from one written plan, so they belong together. No loops, no stretching, no invented filler.
2. **A film of 600 seconds or less gets one piece.**
3. **The tool.** Use `generate_music_bed.py` in orbit-with-ben. It sends the same request and is the one used for Orbit on 20 December. The lock in this repo's copy was written for one HOS 009 job and stays as it is; nobody edits or goes through `hos009_score_flight.py`.
4. **Money.** Three takes were measured on the account before and after: 540 seconds cost 7,425 credits (30 October), 540 seconds in two pieces cost 7,425 (13 November) and 180 seconds cost 2,475 (17 November). That is 825 credits a minute every time. The plan's own credits are used before anything else can be charged. With more than 60,000 left, a take would have to cost six times the measured price or more before it could reach past them. So a cash charge cannot arise from these takes.

**Conditions for every take.**
- Hold the ElevenLabs lock. Read the live balance first: more than 60,000 left and the extra-usage figure at 0, or stop.
- One take per piece. No retry after an unclear answer; check the account's history first and ask.
- Read the balance after. More than 1,000 credits a minute, or any extra usage: stop, and tell the Chief before the next piece.
- At most 10,000 credits a film and 30,000 for the three films. Write each spend in both ledgers.
- `music_gate.py` runs on the joined music laid against the real cut, against every earlier bed. Then someone who did not make it listens.

Field Order History narration still goes first if two jobs want the lock at once.
