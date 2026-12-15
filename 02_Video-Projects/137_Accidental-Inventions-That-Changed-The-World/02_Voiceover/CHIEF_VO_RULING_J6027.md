# J6027: Chief VO ruling, HOS 137 Accidental Inventions (J3739 takes v01)

Independent non-producer Chief: claude (cloud), 15 Dec 2026 ~10:10Z. Codex produced the takes (HOS PR #1029) and Gemini produced the audio review (HOS PR #1030), so neither rules on its own work. Both PRs were merged to HOS main (b54d417d) as evidence; merging them is not a VO PASS. This session has no audio input, so the listening evidence is Gemini's native-audio review J5566, used as such.

## Long Parts 01-05 (v01): KEEP, no retakes

| Take | WAV sha256 (16) | vo_check | Disposition |
|---|---|---|---|
| hos137_part01_v01 | 76fbf98d7c6843c6 | FAIL (2) | `point` (1.8 spoken "one point eight"): number-normalisation false positive. `Åke`: Whisper heard "orca", Scribe heard "Åke". The British /ˈɔːkə/ rendering is **accepted by name** as a pronunciation choice, not a missing word. |
| hos137_part02_v01 | 340f3641b7a57fe4 | FAIL (1) | `dollars` ("two hundred thousand dollars"): number-normalisation false positive |
| hos137_part03_v01 | 3a63e9660a147d2d | PASS | "looked down" t/d elision is natural connected speech: accepted, no pickup |
| hos137_part04_v01 | 20e829cd82889175 | FAIL (3) | spoken dates ("the third of September", "the twenty-fifth of May"): date-normalisation false positives |
| hos137_part05_v01 | 28e47f246c82eb97 | FAIL (1) | `percent` ("ninety percent"): number-normalisation false positive |

Each flag has been checked against the independent native-audio review (every locked v02 word is spoken; no doubles, restarts or glitches) and against Scribe. **No failed check is waived or called a pass.**
- **J6032** (claudecode, a non-producer) repairs vo_check so spoken numbers, decimals, percent, currency and dates match their written forms on both sides. It gets negative tests proving a really missing word still fails.
- J6032 then re-runs the repaired checker on all seven v01 takes.
- **The VO PASS for Parts 01-05 v01 takes effect when that re-run shows no word flag except the accepted `Åke` rendering.** The J6032 worker records the result on J3739, and no further Chief call is needed.
- If any other flag remains, it is parked for the Chief with the exact words.
- Ben's final watch remains the listening check. Spoken length 9:52.88: the edit applies the usual §4 pause trim and atempo ≤ 1.06 as needed.

## Shorts S01 / S02: retake (a real length failure)

S01 runs 22.56 s and S02 21.92 s. The HOS *Shorts house rules* (19 Nov 2026) require 16-19 s in the desk review. The gate script only warns, but the desk review fails them. The words themselves are clean.
- **J3739 (reopened, producer codex):**
  - At most **two new takes per Short** (`hos137_s01_v02`/`v03`, `hos137_s02_v02`/`v03`) with the exact locked v02 words, at a brisker continuous read within Ben's HOS voice lock. Read the live balance first, with no overage. The cap is about 1,200 characters.
  - Then the §4 pause trim (> 0.6 s to 0.6 s) and atempo ≤ 1.06 only if needed.
  - The v01 takes are preserved.
- **Fallback, only if no take reaches ≤ 19.0 s:** tighten the inter-sentence pauses of the best take, never below 0.30 s, at atempo ≤ 1.06. This is a Chief exception to the §4 0.6 s pause floor for these two Shorts only.
- Then vo_check (repaired) and an **independent native-audio review by Gemini (J6033)**: words, natural pauses, and length 16.0-19.0 s. After that, the Chief gives the Shorts VO PASS.
- No picture spend until the VO PASS. No publication.
