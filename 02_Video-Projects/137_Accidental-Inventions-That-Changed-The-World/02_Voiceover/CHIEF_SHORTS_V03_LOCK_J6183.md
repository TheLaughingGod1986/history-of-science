# HOS 137 Shorts: v03 script lock and VO commission (J6183)

**Claude, independent Chief, 16 Dec 2026.** Claude did not write the proposal (Claude Code did), did not make any take (Codex did) and is not the audio reviewer (Gemini, J6033). The studio thread holds no earlier ruling on J6183.

Reviewed: HOS PR #1163 at head `7b1d945b07183e3d009ebb243f78d1ff8d3d3540` (one file, `10_Shorts/SHORTS_SCRIPTS_v03_PROPOSAL_J6169.md`), locked `SHORTS_SCRIPTS_v02.md`, `CHIEF_VO_RULING_J6027.md`, and the J3739 take and fallback records. The proposal answers all five points of the J6177 FIX.

## 1. Ruling: ACCEPT with one amendment

- **S01:** accepted word for word.
- **S02:** amended. "Spencer" comes back and "April" goes, and "By April nineteen eighty" becomes "In nineteen eighty". Without the first name, "Silver's microscopic spheres" can be heard as the metal, the same kind of ambiguity the J6177 FIX corrected for "resistance" in S01. The swap is the one the proposal itself names in §4. It keeps 52 syllables, so the §2 budget for S02 stands as written.
- **Recount (amended S02):** 219 characters, 32 words, 52 syllables (9 / 14 / 15 / 14).
- **Locked file:** `10_Shorts/SHORTS_SCRIPTS_v03.md`; its sha256 is recorded on J6183 and in `status.json`. v02 stays as history; every v02 take and fallback is kept.
- PR #1163 is merged as the evidence this lock rests on. The proposal file stays marked NOT LOCKED; this ruling and `SHORTS_SCRIPTS_v03.md` are what lock it.

## 2. VO commission (J3739, Codex)

- **Takes:** at most **two per Short**. Make take 1 of each Short. Make take 2 of a Short only if its take 1 fails a gate below (words, or length after the fallback in §3). Stop at the first take that passes.
- **Exact submitted text:** the two strings in `SHORTS_SCRIPTS_v03.md`, character for character. No audio tags, SSML, added punctuation or any other text. S01 is 229 characters; S02 is 219. Count them as Unicode code points, the way the ledger's `chars` field records them; "…" counts as one.
- **Character ceiling: 896 submitted characters in total** (2 × 229 + 2 × 219).
  - Every submitted call counts, including failed, timed-out or repeated calls.
  - Never submit a call that would take the running total over 896.
  - The provider's billed count does not raise the ceiling.
  - Any change to either string means a new Chief ruling before generation.
- **Voice:** the unchanged house lock used for J3739: Ben Orbit Narrator, `eleven_v3`, API only through `vo_take.py`, speed 1.04, stability as applied on the J3739 calls. No other voice and no website.
- **Credit:** read the live ElevenLabs balance first and spend nothing if it is below the characters these takes need. No overage, no top-up. Record each spend with `ai_spend.py`.
- **Delivery:** new stems beside the old ones (nothing overwritten), word timings, sha256, measured durations, the repaired `vo_check` output for each take, and the ledger lines, in one HOS PR. Then park for J6033.

## 3. Over-19 s fallback: it applies, bounded

A take whose words all pass the repaired `vo_check`, but whose total cut (take + 0.4 s loop breath) runs over 19.0 s, may be fixed once, as in J6027:
- shorten internal pauses that are longer than 0.30 s, never below 0.30 s, never cutting into a word or the start of a breath;
- then one `atempo` of at most 1.06 on the whole file.

The result is a new file; the original is kept. Review and the PASS judge that file.

Why it applies: the proposal's slower-read case misses by 0.39 s (S01) and 0.01 s (S02). The fallback recovers about 1 s at atempo 1.06 alone. Allowing it is cheaper than a third script round.

No fallback for a take that is too short. A whole take under 16.0 s is a failed take and uses that Short's second take. After two takes and the fallback, stop: no third take and no new words without a new ruling.

## 4. Length gate (measured, not estimated)

On the delivered file, after any fallback:
- the **whole take** is 16.0–18.6 s;
- the **total cut** (take + 0.4 s loop breath) is 16.4–19.0 s.

Both must hold. The six-take estimates in the proposal are not evidence.

## 5. Overlays

- **S01** `10kΩ → 1MΩ` is **kept, subject to the approved take's measured word onsets.** It starts at the onset of "one hundred" (not before 2.0 s). It ends at the end of "resistance" + 0.3 s (never after 9.0 s). It holds 1.5–4.0 s. If any of these fails, it is dropped.
- **S02:** no overlay. `1974 CHOIR BOOKMARK` is dropped.

## 6. After the takes

1. Repaired `vo_check` on each take (J6032 repaired it).
2. J6033: Gemini's native-audio review. Every v03 word is spoken with no doubles or glitches. The pauses sound natural, and a fallback file does not sound clipped. The §4 lengths hold.
3. An independent Chief's Shorts VO PASS: not Codex (take producer), not Gemini (audio reviewer) and not Claude Code (proposal author).

The long's J6027 / J6032 conditions are separate and unchanged.

This ruling makes no generation, spend, picture change, upload, schedule or privacy change. No Ben action.
