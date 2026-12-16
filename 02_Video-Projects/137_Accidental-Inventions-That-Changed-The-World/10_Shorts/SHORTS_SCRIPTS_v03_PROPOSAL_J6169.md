# 137 Shorts: shorter-script PROPOSAL v03 (J6169, corrected under J6177), NOT LOCKED

**Status:** Advisory proposal only. It locks nothing and approves nothing.
- Claude Code (claudecode) wrote the first draft on 16 Dec 2026 for J6169 (head `a9d2aeb9`).
- The elected acting Chief (Codex) returned that draft as **FIX** (proposal preparation only). Claude Code corrected it under J6177 on the same day. The earlier draft was never approved, and this corrected version is not approved either.
- No money was spent: £0.00, no TTS, no picture.
- `SHORTS_SCRIPTS_v02.md` is still the locked script (sha256 `62ff7c99d88c0416f0b6a23191b8fb60e1915776c91fc67e2d5fb67163f0da94`). This file does not change it.
- Every take is kept: v01, v02, v03 and both fallbacks. The long script and the current production state are not touched.
- Who must approve it: an independent Chief who did not produce or review these takes must lock the script and write an explicit, bounded VO commission. Codex produced the takes and Gemini owns the J6033 listening review, so neither may approve this proposal or those takes.
- J3739 stays held until that lock and commission are recorded.

**What changed from the J6169 draft (Chief FIX points 1–5):**
1. S01 says "resistance" again. Its row 2 is the locked v02 wording with only "accidentally" removed.
2. The runtime budget uses one convention for every case, gives per-sentence syllable counts, and adds a slower-read sensitivity case (§2).
3. The S02 `1974 CHOIR BOOKMARK` overlay is dropped (§5).
4. The character ceiling is exact (892), and there is no automatic reuse of J6027 (§6).
5. Source rows are carried forward as existing evidence, and the picture change is labelled as a proposal (§4, §5).

## 1. Why the v02 words cannot pass 16–19 s

v02 was budgeted at 42 spoken words at 150 wpm: 16.8 s of speech plus a 0.4 s loop breath, 17.2 s in all. Six real takes, all with the house voice lock (Ben Orbit Narrator, eleven_v3, speed 1.04, applied stability 0.5), came out much longer. The durations below are whole-file durations from `02_Voiceover/J3739_shorts_v02/GENERATION_SUMMARY.json`, `FALLBACK.json` and `CHIEF_VO_RULING_J6027.md`.

| Short | Syllables (v02) | v01 | v02 | v03 | Best legal fallback (pauses ≥0.30 s, atempo 1.06) |
|---|---:|---:|---:|---:|---:|
| S01 | 75 | 22.56 s | 24.32 s | 25.12 s | 20.383313 s FAIL |
| S02 | 69 | 21.92 s | 23.52 s | 22.08 s | 19.136313 s FAIL |

**Observed whole-take rate.** This is the take duration divided by syllables, so every pause, breath and lead or tail silence inside the file is already included:

| Short | v01 | v02 | v03 | Range |
|---|---:|---:|---:|---|
| S01 | 0.3008 | 0.3243 | 0.3349 | 0.3008–0.3349 s/syll |
| S02 | 0.3177 | 0.3409 | 0.3200 | 0.3177–0.3409 s/syll |

At these rates, 42 words would need 2.44 words/s. That is 23–37% faster than any take so far.

**Why another unchanged retake would not help:**
- Scribe word timings show 15.0–16.7 s of word-on time in every take, before any pause.
- The fallback already cut every pause to the floor the ruling allows and applied the maximum atempo, and it still failed.
- Speed 1.04 is the voice lock, and the API applied stability 0.5 on every call.
- The v03 trick of replacing sentence stops with commas made S01 *longer* (25.12 s against 24.32 s).

The word count is the problem, not the read.

## 2. Delivery budget for the corrected proposal

**One convention for every row below:**
- **Whole take** = syllables × observed whole-take rate. Rates already include pauses, so nothing is added to the take itself.
- **Picture-and-audio runtime** = whole take + the v02 spec's 0.4 s loop breath. The ≤0.3 s Frame-0 match-cut crossfade sits inside that breath and adds nothing.
- The breath is added to **every** case, at both ends of each range, never selectively.
- Margins are shown against 16.0–19.0 s for **both** quantities.
- J6027 judges the take's length at review, and the v02 spec judges total runtime. A take passes this budget only if both are inside the window, so in practice the whole take must land between 16.0 and 18.6 s.

**Per-sentence syllable counts.** "choir" counts as 2 (kwai-er), the same count used for the v02 totals of 75 and 69.

| Short | Sentence | Syllables |
|---|---|---:|
| S01 | One wrong resistor sparked modern battery pacemakers. | 14 |
| S01 | Greatbatch grabbed one hundred times the resistance. | 11 |
| S01 | His circuit pulsed, then paused one second, like a heartbeat. | 13 |
| S01 | In nineteen sixty, it was implanted, proving once again how… | 16 |
| **S01** | **Total (34 words)** | **54** |
| S02 | One failed glue invented Post-it Notes. | 9 |
| S02 | Silver's microscopic spheres peeled cleanly away. | 12 |
| S02 | In seventy-four, Art Fry put the glue on choir bookmarks. | 15 |
| S02 | By April nineteen eighty, the notes launched nationwide, showing how… | 16 |
| **S02** | **Total (32 words)** | **52** |

**Budget.** Margins are shown as "above 16.0 / below 19.0"; a negative number is a fail.

| Short | Case | Rate s/syll | Whole take | Take margins | Runtime (+0.4) | Runtime margins |
|---|---|---:|---:|---|---:|---|
| S01 (54) | Own fastest (v01) | 0.3008 | 16.24 s | +0.24 / +2.76 | 16.64 s | +0.64 / +2.36 |
| S01 (54) | Own slowest (v03) | 0.3349 | 18.09 s | +2.09 / +0.91 | 18.49 s | +2.49 / +0.51 |
| S01 (54) | Slowest of all six takes | 0.3409 | 18.41 s | +2.41 / +0.59 | 18.81 s | +2.81 / +0.19 |
| S01 (54) | **Sensitivity: own slowest +5%** | 0.3517 | 18.99 s | +2.99 / +0.01 | 19.39 s | +3.39 / **−0.39** |
| S02 (52) | Own fastest (v01) | 0.3177 | 16.52 s | +0.52 / +2.48 | 16.92 s | +0.92 / +2.08 |
| S02 (52) | Own slowest (v02) | 0.3409 | 17.73 s | +1.73 / +1.27 | 18.13 s | +2.13 / +0.87 |
| S02 (52) | Fastest of all six takes (S01 v01 pace) | 0.3008 | 15.64 s | **−0.36** / +3.36 | 16.04 s | +0.04 / +2.96 |
| S02 (52) | **Sensitivity: own slowest +5%** | 0.3579 | 18.61 s | +2.61 / +0.39 | 19.01 s | +3.01 / **−0.01** |

**What the budget shows:**
- Inside each Short's own observed range, both Shorts pass on both quantities. The tightest margins are S01 at +0.24 s on the take floor and S02 at +0.87 s on the runtime ceiling.
- **The read can be too slow.** A read 5% slower than the slowest take so far fails the runtime ceiling for S01 (19.39 s) and only just fails it for S02 (19.01 s).
- **The read can be too fast.** If S02 were read at S01's fastest pace, its take would fall under 16.0 s (15.64 s). The 0.4 s breath is not used to rescue that case, so it is reported as a fail.
- **No S01 syllable count covers all three cases.** 53 syllables fails the floor at the fastest observed pace (15.94 s). 55 syllables leaves only +0.18 s on the runtime ceiling at its own slowest pace. The +5% case needs a fast-to-slow spread of 1.169, but the usable take window (16.0–18.6 s) allows only 1.163. 54 is the most balanced choice.
- **These are estimates, not a bound.** They come from six observations of a different text. A future take can fall outside them. The approved take must be measured, and the 16.0–19.0 s check at review is the gate.
- **If a take still runs over 19.0 s:** see §6.4. Whether any pause-trim fallback applies to v03-script takes is for the commissioning Chief to state. This proposal does not assume it.

## 3. Before / after words

### S01: How Did One Wrong Resistor Invent the Pacemaker?

**Before (locked v02, 42 spoken words, 75 syllables, 299 characters):**
> One wrong resistor sparked modern battery pacemakers. Greatbatch accidentally grabbed one hundred times the resistance. His circuit pulsed one point eight milliseconds. Then it paused one second, matching a human heartbeat and launching implantable pacing in nineteen sixty — proving once again how…

**After (proposal, 34 words, 54 syllables, 229 characters):**
> One wrong resistor sparked modern battery pacemakers. Greatbatch grabbed one hundred times the resistance. His circuit pulsed, then paused one second, like a heartbeat. In nineteen sixty, it was implanted, proving once again how…

- **Opening fact:** unchanged word for word, including the locked Frame-0 caption `One wrong resistor was 100× TOO BIG`.
- **Loop:** unchanged: "…proving once again how / one wrong resistor sparked modern battery pacemakers."
- **Resistance is explicit (FIX 1):** row 2 is the locked v02 sentence with only "accidentally" removed ("wrong" already says it). It says *resistance*, so the oversized-resistor picture cannot be read as physical size.
- **Removed:**
  - the spoken `1.8 ms` pulse length;
  - "accidentally";
  - "matching a human", now "like a";
  - "launching implantable pacing", now "it was implanted".
- **Dropped from the J6169 draft:** the month "June". The year stays as locked v02 "nineteen sixty". Dropping it keeps S01 at 54 syllables after "resistance" came back.

### S02: How Did Failed Glue Accidentally Invent Post-it Notes?

**Before (locked v02, 42 spoken words, 69 syllables, 279 characters):**
> One failed glue invented Post-it Notes. Spencer Silver's microscopic spheres peeled cleanly away. In seventy-four, Art Fry anchored choir bookmarks. When free sample pads hit Boise offices, ninety percent wanted to buy more — launching nationwide in nineteen eighty, showing how…

**After (proposal, 32 words, 52 syllables, 217 characters; same words as the J6169 draft):**
> One failed glue invented Post-it Notes. Silver's microscopic spheres peeled cleanly away. In seventy-four, Art Fry put the glue on choir bookmarks. By April nineteen eighty, the notes launched nationwide, showing how…

- **Opening fact:** unchanged word for word, including the locked Frame-0 caption `Microscopic glue spheres PEEL CLEAN`.
- **Loop:** unchanged: "…showing how / one failed glue invented Post-it Notes."
- **Removed:**
  - the whole Boise Blitz sentence (free sample pads and ninety percent wanting to buy). Long Part 05 still tells it.
  - the first name "Spencer". The overlay is now dropped, so this is purely for length: it saves 2 syllables. Restoring it gives 54 syllables, which fails the +5% runtime case by 0.73 s.
- **Wording only:**
  - "anchored choir bookmarks" becomes "put the glue on choir bookmarks";
  - "launching nationwide in nineteen eighty" becomes "By April nineteen eighty, the notes launched nationwide".

## 4. Source mapping (existing evidence, carried forward)

This correction is **not** a fresh source verification. Every spoken claim maps to an existing row of `01_Script/FACT_NOTES_v02.md`, which was checked earlier in `GEMINI_FACTS_CHECK_v02.md`. Those rows are carried forward as existing evidence. The proposal adds no new factual claim. Any claim a later amendment introduces needs the normal Gemini source check.

| Spoken claim | FACT_NOTES_v02 row | Existing Gemini row | Source and quote (as recorded in FACT_NOTES_v02) |
|---|---|---|---|
| S01 one wrong resistor sparked modern battery pacemakers | 2, 7 | R02, R07 | PMC3232561 "misread the color coding and got a 1 MΩ resistor by mistake"; mercury-battery self-contained pacemaker (row 7) |
| S01 Greatbatch grabbed one hundred times the resistance | 2 | R02 | PMC3232561 "required a 10 KΩ resistor … got a 1 MΩ resistor"; 1,000,000 / 10,000 = 100× |
| S01 pulsed, then paused one second, like a heartbeat | 3 | R03 | NSTMF "pulsed for 1.8 milliseconds then stopped for 1 second and repeated — a rhythm that exactly mimics the human heart"; PMC3232561 "1 second interval" |
| S01 implanted in 1960 | 7 | R07 (also covers June 1960) | PMC3232561 "The procedure was completed in June 1960 on a 77-year old man"; VA "In 1960 … inserted" |
| S02 microscopic spheres (Silver) | 21 | R21 | US3691140A acrylate copolymer microspheres; NIHF Spencer Silver "high level of tack but a low degree of adhesion" |
| S02 peeled cleanly away | 21 | R21 | Same row: low-adhesion repositionable microspheres |
| S02 1974, Art Fry, glue on choir bookmarks | 22 | R22 | NIHF Fry "In 1974, while Fry was singing in a church choir … bookmarks … would consistently fall out"; Wikipedia Arthur Fry "using Silver's adhesive to anchor his … bookmark in his hymn book" |
| S02 launched nationwide by April 1980 | 23 | R23 (covers April 1980) | NIHF "introduced throughout the U.S. on April 6, 1980"; 3M "On April 6 … debuted in US stores as Post-it® Notes" |

The only spoken month left is S02's "April", which is existing row 23 / Gemini R23. S01 no longer speaks "June". If the Chief prefers no month in S02 either, removing "April" takes S02 to 50 syllables. That fails the take floor at its own fastest pace (15.89 s), so it would need another 2 syllables of existing wording, for example "Spencer".

## 5. Overlay timing (estimates only)

All times below are estimated from syllable position at each Short's own fastest and slowest rate. None is a measured word onset. The editor must place any overlay on the measured word onsets of the approved take. If the measured hold falls outside the house limits, the overlay is dropped: at most one overlay is allowed, and none is required.

**S01 rows (fast | slow):**

| Row | Syll | Fast | Slow | Spoken |
|---|---:|---|---|---|
| 1 | 14 | 0.00–4.21 | 0.00–4.69 | One wrong resistor sparked modern battery pacemakers. |
| 2 | 11 | 4.21–7.52 | 4.69–8.37 | Greatbatch grabbed one hundred times the resistance. |
| 3 | 13 | 7.52–11.43 | 8.37–12.73 | His circuit pulsed, then paused one second, like a heartbeat. |
| 4 | 16 | 11.43–16.24 | 12.73–18.09 | In nineteen sixty, it was implanted, proving once again how… |

- **Teach overlay, proposed:** `10kΩ → 1MΩ` (3 tokens), hand-inked per §2.6. `1.8 MS PULSE` is no longer spoken, so it cannot stay.
  - The values come from row 2 (10 kΩ intended, 1 MΩ fitted). The narration now says "resistance" by itself, so the overlay supports it rather than correcting it.
  - **Sync:** starts at the measured onset of "one hundred" and ends at the measured end of "resistance" + 0.3 s, never past 9.0 s.
  - **Estimate:** about 5.11–7.82 s fast (2.71 s) and 5.69–8.67 s slow (2.98 s). At the +5% sensitivity rate it is 5.98–9.0 s (capped, 3.02 s).
  - In every case the hold is inside 1.5–4.0 s and clear of 0–2 s and 9–14 s.
  - Row 3 cannot carry an overlay, because "paused one second" falls inside the long-title window at about 9.0–11.4 s.

**S02 rows (fast | slow):**

| Row | Syll | Fast | Slow | Spoken |
|---|---:|---|---|---|
| 1 | 9 | 0.00–2.86 | 0.00–3.07 | One failed glue invented Post-it Notes. |
| 2 | 12 | 2.86–6.67 | 3.07–7.16 | Silver's microscopic spheres peeled cleanly away. |
| 3 | 15 | 6.67–11.44 | 7.16–12.27 | In seventy-four, Art Fry put the glue on choir bookmarks. |
| 4 | 16 | 11.44–16.52 | 12.27–17.73 | By April nineteen eighty, the notes launched nationwide, showing how… |

- **Teach overlay: none (FIX 3).** The proposal drops the optional `1974 CHOIR BOOKMARK` overlay. Its planned window (6.67/7.16–8.9 s) ends before "choir bookmarks" is said, which is late in the same 6.67–11.44 / 7.16–12.27 s sentence, and no measured word onsets show it in sync. This proposal does not ask for any shorter-hold exception.

**Long title and R7 (unchanged windows):**
- The long-title banner stays at 9.0–14.0 s and is never spoken.
- The R7 lower-third runs from 14.0 s and fades out at (runtime − 0.3 s). The runtime here is the measured runtime of the approved take, by the §2 convention.
- Then comes the ≤0.3 s Frame-0 match-cut crossfade, as in v02.

**Unchanged from v02:** titles, Frame 0 plates, Frame-0 captions, the loop design and release slots.

**Proposed later picture change (not approved):**
- S02 row 4 no longer speaks of Boise offices. A later picture stage would need a 1980 launch plate (store shelf or office desk) in place of the Boise offices plate.
- This is a proposal for a later picture stage, not an approved board change. No picture prompt or board row changes now. S01 row 2 still shows Greatbatch picking the 1 MΩ resistor, as in v02.

## 6. What the independent Chief is asked to decide

1. **Script lock.** Accept, amend or reject the S01 and S02 wording above. If accepted, copy it as `SHORTS_SCRIPTS_v03.md` with a new hash. v02 stays as history.
2. **Bounded VO commission: an explicit new one.** J6027's two-takes-per-Short allowance is exhausted. Neither that allowance nor its pause-trim fallback automatically authorizes takes of new v03 words. The commission must state each of these:
   - **Takes:** the number per Short. Suggested: at most two.
   - **Exact submitted text:** the locked v03 strings exactly as written, with no audio tags, SSML or other text. That is 229 characters for S01 and 217 for S02, counted as Unicode code points as the generation ledger's `chars` field records them; the "…" counts as one.
   - **Character ceiling:** suggested hard ceiling **892 submitted characters** in total (2 × 229 + 2 × 217).
     - Every submitted call counts, including failed or repeated calls.
     - No call may be submitted that would take the running total above the ceiling.
     - Any amendment to the wording means recomputing the ceiling before generation.
     - The ceiling counts submitted characters. The provider's billed count may be lower (J3739 v02 billed 132 for 299 submitted), and the lower billed count does not raise the ceiling.
   - **Voice lock:** the unchanged house voice lock.
   - **Balance:** read the live balance first, with no overage.
3. **Over-19 s fallback.** State explicitly whether a pause-trim fallback (pauses ≥0.30 s, atempo ≤1.06, as in J6027) applies to v03-script takes. Without that statement, it does not apply.
4. **After takes:** vo_check (repaired), then J6033 native-audio review by Gemini (words, natural pauses, length 16.0–19.0 s), then an independent Chief's Shorts VO PASS.
5. **S01 overlay.** Accept or drop `10kΩ → 1MΩ` (§5). S02 has no overlay in this proposal.

Long J6027/J6032 conditions are separate and unchanged. No picture generation, upload, schedule or privacy change. No Ben action.
