# 137 Shorts: shorter-script PROPOSAL v03 (J6169), NOT LOCKED

**Status:** Advisory proposal only. Claude Code (claudecode) wrote it on 16 Dec 2026 for job J6169 and spent nothing (£0.00, no TTS, no picture).
- This file locks nothing. `SHORTS_SCRIPTS_v02.md` is still the locked script (hash `62ff7c99d88c0416f0b6a23191b8fb60e1915776c91fc67e2d5fb67163f0da94`), and this proposal does not change it.
- Every take is kept: v01, v02, v03 and both fallbacks.
- The long script is not touched.
- An independent Chief who did not produce or review these takes must lock the script and write an explicit, bounded VO commission. Codex produced the takes and Gemini owns the J6033 listening review, so neither may approve this proposal or those takes.
- J3739 stays held until that lock and commission are recorded.

## 1. Why the v02 words cannot pass 16–19 s

v02 was budgeted at 42 spoken words at 150 wpm, giving 17.2 s. Six real takes, all with the house voice lock (Ben Orbit Narrator, eleven_v3, speed 1.04, applied stability 0.5), came out much longer:

| Short | Syllables (v02) | v01 | v02 | v03 | Best legal fallback (pauses ≥0.30 s, atempo 1.06) |
|---|---:|---:|---:|---:|---:|
| S01 | 75 | 22.56 s | 24.32 s | 25.12 s | 20.38 s FAIL |
| S02 | 69 | 21.92 s | 23.52 s | 22.08 s | 19.14 s FAIL |

- **Observed rate, pauses included:**
  - S01 runs at 0.301–0.335 s per syllable.
  - S02 runs at 0.318–0.341 s per syllable.
  - That is 107–119 wpm, not 150.
  - At these rates, 42 words would need 2.44 words/s. That is 23–37% faster than any take so far.
- **Pauses are not the main cost.** Scribe word timings show 15.0–16.7 s of word-on time in every take, before any pause. The fallback already cut every pause to the floor the ruling allows and applied the maximum atempo, and it still failed.
- **The setting that controls speed is fixed.** Speed 1.04 is the voice lock. The API overrode stability to 0.5 on every call. The v03 trick (sentence stops replaced by commas) made S01 *longer* (25.12 s against 24.32 s). Take-to-take spread is about 8%, so a further unchanged retake is expected to land between 21.9 and 25.1 s raw and about 19.1 to 20.4 s after the fallback. That is outside 16–19 s.
- **Conclusion:** the word count is the problem, not the read. Another unchanged retake would spend characters and is very unlikely to pass.

## 2. Delivery budget for the proposal (from observed takes, not 150 wpm)

Each budget below uses that Short's own observed raw rate range. It assumes no pause trim and no atempo.

| Short | Syllables | Words | Fastest observed rate | Slowest observed rate | Window | Margin |
|---|---:|---:|---:|---:|---|---|
| S01 v03 proposal | 55 | 37 | 16.55 s | 18.43 s | 16.0–19.0 | +0.55 / −0.57 s |
| S02 v03 proposal | 52 | 32 | 16.54 s | 17.73 s | 16.0–19.0 | +0.54 / −1.27 s |

- **Stress test across all six takes (0.301–0.341 s/syllable):**
  - S01 lands at 16.55–18.76 s, which is inside the window.
  - S02 lands at 15.65–17.73 s.
  - The only out-of-window case is S02 read at S01's fastest pace (15.65 s). For that case, the v02 spec's 0.4 s loop breath brings the runtime to 16.05 s.
- **If a take still runs over 19.0 s:** the J6027 fallback is unchanged. At the fallback rate (0.272–0.277 s/syllable) it brings both Shorts to about 14.1–15.2 s, so it would only ever be needed lightly. Any J6027 bound above 19.0 s still applies as written.
- **TTS size:** the proposed inputs are 234 characters (S01) and 217 characters (S02). Two takes per Short would cost about 900 characters. The number of takes is the Chief's call in the commission.

## 3. Before / after words

### S01: How Did One Wrong Resistor Invent the Pacemaker?

**Before (locked v02, 42 spoken words, 75 syllables):**
> One wrong resistor sparked modern battery pacemakers. Greatbatch accidentally grabbed one hundred times the resistance. His circuit pulsed one point eight milliseconds. Then it paused one second, matching a human heartbeat and launching implantable pacing in nineteen sixty — proving once again how…

**After (proposal, 37 words, 55 syllables):**
> One wrong resistor sparked modern battery pacemakers. Greatbatch grabbed one a hundred times too big. His circuit pulsed, then paused one second, just like a heartbeat. In June nineteen sixty, it was implanted, proving once again how…

- **Opening fact:** unchanged word for word, including the Frame-0 caption `One wrong resistor was 100× TOO BIG`.
- **Loop:** unchanged. "…proving once again how / one wrong resistor sparked modern battery pacemakers."
- **Removed:**
  - The spoken `1.8 ms` pulse length.
  - "accidentally", which "wrong" already covers.
  - "launching implantable pacing", now said as "it was implanted".
- **Wording only, no new claim:**
  - "one hundred times the resistance" becomes "one a hundred times too big". This matches the locked Frame-0 caption `100× TOO BIG`.
  - "matching a human heartbeat" becomes "just like a heartbeat".
  - "in nineteen sixty" gains the month, June, which is already sourced.

### S02: How Did Failed Glue Accidentally Invent Post-it Notes?

**Before (locked v02, 42 spoken words, 69 syllables):**
> One failed glue invented Post-it Notes. Spencer Silver's microscopic spheres peeled cleanly away. In seventy-four, Art Fry anchored choir bookmarks. When free sample pads hit Boise offices, ninety percent wanted to buy more — launching nationwide in nineteen eighty, showing how…

**After (proposal, 32 words, 52 syllables):**
> One failed glue invented Post-it Notes. Silver's microscopic spheres peeled cleanly away. In seventy-four, Art Fry put the glue on choir bookmarks. By April nineteen eighty, the notes launched nationwide, showing how…

- **Opening fact:** unchanged word for word, including the Frame-0 caption `Microscopic glue spheres PEEL CLEAN`.
- **Loop:** unchanged. "…showing how / one failed glue invented Post-it Notes."
- **Removed:**
  - The whole Boise Blitz sentence: free sample pads and ninety percent wanting to buy. Long Part 05 still tells it.
  - The first name "Spencer". This moves the Fry line earlier so its overlay can clear 9.0 s (see §5).
- **Wording only:**
  - "anchored choir bookmarks" becomes "put the glue on choir bookmarks".
  - "launching nationwide in nineteen eighty" becomes "By April nineteen eighty, the notes launched nationwide". April is already sourced.

## 4. Source mapping for every retained claim

The proposal makes no new factual claim. Each spoken claim maps to an existing row of `01_Script/FACT_NOTES_v02.md`, already verified in `GEMINI_FACTS_CHECK_v02.md`.

| Spoken claim | FACT_NOTES_v02 row | Source and quote |
|---|---|---|
| S01 one wrong resistor sparked modern battery pacemakers | 2, 7 | PMC3232561 "misread the color coding and got a 1 MΩ resistor by mistake"; mercury-battery self-contained pacemaker (row 7) |
| S01 Greatbatch grabbed one a hundred times too big | 2 | PMC3232561 "required a 10 KΩ resistor … got a 1 MΩ resistor"; 1,000,000 / 10,000 = 100× |
| S01 pulsed, then paused one second, like a heartbeat | 3 | NSTMF "pulsed for 1.8 milliseconds then stopped for 1 second and repeated — a rhythm that exactly mimics the human heart"; PMC3232561 "1 second interval" |
| S01 implanted in June 1960 | 7 | PMC3232561 "The procedure was completed in June 1960 on a 77-year old man"; VA "In 1960 … inserted" |
| S02 microscopic spheres (Silver) | 21 | US3691140A acrylate copolymer microspheres; NIHF Spencer Silver "high level of tack but a low degree of adhesion" |
| S02 peeled cleanly away | 21 | Same row, low-adhesion repositionable microspheres. This is locked v02 wording and was verified in GEMINI_FACTS_CHECK_v02 |
| S02 1974, Art Fry, glue on choir bookmarks | 22 | NIHF Fry "In 1974, while Fry was singing in a church choir … bookmarks … would consistently fall out"; Wikipedia Arthur Fry "using Silver's adhesive to anchor his … bookmark in his hymn book" |
| S02 launched nationwide by April 1980 | 23 | NIHF "introduced throughout the U.S. on April 6, 1980"; 3M "On April 6 … debuted in US stores as Post-it® Notes" |

The new spoken specifics, "June" and "April", come from rows 7 and 23 as written. They are not new claims, so no fresh Gemini source check is triggered. If the Chief disagrees, the fallback is to drop both month words. That makes S01 54 and S02 50 syllables, and S02 then risks the 16.0 s floor.

## 5. Updated overlay timing

Times are estimated from syllable position at each Short's fastest and slowest observed rate. The editor must place each overlay on the measured word onsets of the approved take.

**S01 rows (fast | slow):**

| Row | Fast | Slow | Spoken |
|---|---|---|---|
| 1 | 0.00–4.21 | 0.00–4.69 | One wrong resistor sparked modern battery pacemakers. |
| 2 | 4.21–7.22 | 4.69–8.04 | Greatbatch grabbed one a hundred times too big. |
| 3 | 7.22–11.44 | 8.04–12.73 | His circuit pulsed, then paused one second, just like a heartbeat. |
| 4 | 11.44–16.55 | 12.73–18.43 | In June nineteen sixty, it was implanted, proving once again how… |

- **Teach overlay, changed:** `1.8 MS PULSE` is no longer spoken, so it cannot stay. The proposal is **`10kΩ → 1MΩ`** (3 tokens), hand-inked per §2.6.
  - Sync: from the onset of "Greatbatch" to the end of "big" plus 0.3 s.
  - Estimated placement: about 4.2–7.5 s fast, 4.7–8.3 s slow. That is about 3.3–3.6 s long, which is within the 4.0 s limit, inside the 16:9 band and clear of 0–2 s and 9–14 s.
  - The values are row 2 sources (10 kΩ intended, 1 MΩ fitted).
  - Row 3 cannot carry an overlay, because "paused one second" falls at about 8.6–10.3 s, inside the long-title window.

**S02 rows (fast | slow):**

| Row | Fast | Slow | Spoken |
|---|---|---|---|
| 1 | 0.00–2.86 | 0.00–3.07 | One failed glue invented Post-it Notes. |
| 2 | 2.86–6.68 | 3.07–7.16 | Silver's microscopic spheres peeled cleanly away. |
| 3 | 6.68–11.45 | 7.16–12.28 | In seventy-four, Art Fry put the glue on choir bookmarks. |
| 4 | 11.45–16.54 | 12.28–17.73 | By April nineteen eighty, the notes launched nationwide, showing how… |

- **Teach overlay, kept:** **`1974 CHOIR BOOKMARK`** (3 tokens).
  - Sync: from the onset of "In seventy-four", held until 8.9 s.
  - Estimated length: about 2.2 s fast, 1.7 s slow.
  - **Chief decision needed:** if the approved take's "In" starts after 7.4 s, the hold falls under 1.5 s. Either drop the overlay (house rules allow *at most* one) or accept a short hold. The proposal does not decide this.

**Long title and R7:**
- The long-title banner stays at 9.0–14.0 s and is never spoken.
- The R7 lower-third runs from 14.0 s and fades out at (runtime − 0.3 s), not at the fixed 16.9 s, because the runtime now depends on the approved take.
- Then comes the ≤0.3 s Frame-0 match-cut crossfade, as in v02.

**Unchanged from v02:** titles, Frame 0 plates, Frame-0 captions, loop design, release slots and picture prompts. Row 2 of S01 still shows Greatbatch picking the 1 MΩ resistor. Row 4 of S02 moves from the Boise offices plate to a 1980 store-shelf / office-desk launch plate. Prompts are written at picture stage, after the VO PASS.

## 6. What the independent Chief is asked to decide

1. **Script lock.** Accept, amend or reject the S01 and S02 wording above. If accepted, copy it as `SHORTS_SCRIPTS_v03.md` with a new hash. v02 stays as history.
2. **Bounded VO commission.** Set:
   - the number of takes per Short (suggested: at most two);
   - the character cap (suggested: about 900);
   - the unchanged house voice lock;
   - live balance read first, no overage.
   The J6027 fallback stays available. Then come vo_check (repaired), J6033 native-audio review by Gemini, and the Chief's Shorts VO PASS.
3. **S02 overlay.** Rule on the short `1974 CHOIR BOOKMARK` hold (§5).
4. **Facts.** Confirm that the June and April month words need no fresh Gemini check, or order one.

Long J6027/J6032 conditions are separate and unchanged. No picture generation, upload, schedule or privacy change.
