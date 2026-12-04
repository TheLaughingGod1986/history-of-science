# J4773 run 7 - HOS 003 Short v03 selection / prescription (claudecode, 4 Dec 2026)

Chief ruling 20:40Z (FIX) asked for an opening from existing locked VO that names the subject and surprise in ~1.5 s,
and loops naturally at 16-19 s. Part 04 cannot do this ("The proof needs a witness..." names nothing; "Bertha Röntgen
places her hand..." reaches the surprise only at ~3 s and keeps the wedding-ring / haunted-glow flags).

## Chosen: Part 03 locked take (no new words, no regeneration, zero spend)
Source: NAS 003 02_Voiceover/05_Master/hos_003_part03_vo_v02_draft.wav (101.68 s).
Word times: 10_Shorts/_s05_v03_part03_stt.json (faster_whisper small, local). Cut points from a 10 ms RMS scan (rms.py), -45 dB floor.

| # | Window (s) | Spoken (locked take) |
|---|---|---|
| A | 15.90-24.95 | You are looking at a living skeleton, no knife, no pain, just a new kind of light writing density onto a screen. |
| B | 28.83-31.85 | X-rays pass soft tissue more than bone. |
| D | 59.95-64.25 | Bright means more got through, dark means more was stopped. |
| C | 65.60-69.25 | What happens to medicine the day you can see a break before you cut? |

Raw 20.0 s; internal pauses in A (~1.3 s after "skeleton", ~0.6 s after "pain") and D (~1.0 s) trimmed to the
assembler's max pause brings it to about 17-18 s. Subject + surprise: "living skeleton" spoken at ~1.0-1.8 s.
Loop: "...before you cut?" -> "You are looking at a living skeleton".
Avoids every Part 04 flag (wedding ring, haunted glow, Bertha's motive). Not used by s04-s07 v01 (Parts 02, 04, 05, 01).
Note: the locked take differs from 02_Voiceover/part03 .txt (take is the v02 re-record); the take is what counts.

## Picture (NAS 003 04_Generated-Clips/part03, 1280x720, 8 s each; contact sheet run7/all.jpg)
- Frame 0 / loop: 06_living_skeleton_read_v02 from ~5.0 s (chest skeleton on screen, moving). Small baked label top-left
  ("NOXIE") - crop it out; "NO KNIFE" signs at 0-2 s: do not use 0-2.5 s.
- 02_hand_enters_path_v03 6-8 s (hand skeleton appears on screen) - clean, no lettering seen at 1 fps.
- 08_medicine_question_v02 - clean at 1 fps (beam + blank screen).
- DO NOT USE: 03_soft_fades_v01 ("SOFT TISSUE" label baked in), 04_bones_hold_v03 ("BONES" lettering baked in).
- Every used frame must be checked for lettering at full fps after the crop, not just the 1 fps sheet.

## Open checks before rendering
1. Gemini (agy, 01_Script/FACT_NOTES_s05_v03_J4773.md): URLs + quotes for each line, caption, date, title, and the visible violet beam.
   Sentence D: "bright = got through" is true for a fluorescent screen, the opposite of a photographic plate. Picture must
   show a glowing screen, not a film, while D plays.
2. Live title of the long (Data API read only) for the internal overlay.
3. Build v03 on a new branch (not the v02 PR #924 branch), six gates, park for Chief.

## Run 7 full-rate frame check (ls06.jpg, 2 fps from 4.5 s)
- 06_living_skeleton_read_v02: baked badge "NO KIIE"/"NO KNIFE" upper-left of the coil (approx x 140-450 of 1280 across
  frames) - 9:16 crop must sit at x >= ~470 (405 px wide, screen centred ~x 480-900). Verify every used frame.
- This plate shows BRIGHT bones on a dark screen (film/radiograph look). Sentence D says "bright means more got through",
  which on a glowing screen means bones should be DARK. So D must NOT play over 06; play D over
  02_hand_enters_path_v03 6-8 s (dark bones on a glowing green screen, consistent with D). Ask Gemini/Chief whether 06
  is acceptable under A at all (it reads as "a living skeleton" but with the opposite brightness convention).

## Gemini result (run 7, full text in 01_Script/FACT_NOTES_s05_v03_J4773.md; URLs + quotes for every item)
OK: A (sentence 1), B (sentence 2), date "Würzburg, 1895", caption line 1, H (sentence 4; Dartmouth wrist fracture 3 Feb 1896).
FLAG C: "Bright means more got through..." is right only for a fluorescent screen with DARK bones on a glowing screen
  -> play it over 02_hand_enters_path_v03 6-8 s only; 06_living_skeleton_read_v02 (bright bones) contradicts it.
FLAG F: title verb "See" -> draft changed to "How Do X-Rays Show Your Bones?" (Gemini suggested show/reveal).
FLAG G: the visible violet beam in room air is not literal (X-rays are invisible; Röntgen's tube was wrapped in black card).
  Almost every Part 03 plate draws that beam (02, 06 early frames, 08, 11). Options: cut around the beam frames, or
  accept it as house illustration. This is a Chief picture call - not decided here.
Caption line 1 wording, per Gemini note: "X-rays pass through soft tissue more easily than bone".

## Status
Spoken selection is NOT locked: per the 20:40Z ruling the script/review lane locks it before v03 is assembled.
Nothing rendered, spent or uploaded. Live long title (oEmbed read, 4 Dec): "How Did We Discover X-rays?".
