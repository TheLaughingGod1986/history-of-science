Gemini covering — OWB `J0898` (`Backlog HOS: next search-titled Short cut from a locked long (existing VO + picture only)`).

### Summary — HOS 007 `s05_vacca_jesty_v01` (Test B, second search-titled Short)

- **Film selection:** HOS 004, 005, 006, and 001 each have 5 built search-titled Shorts (`s04`–`s08` / `s07`–`s11`); HOS 002 and 003 each have 4. HOS 007 had 1 built search-titled Short (`s04_smallpox_test_v01`), making **007** the locked HOS long with the fewest built Shorts (completing 007's Test B pair of 2 search-titled Shorts).
- **VO lift (£0 / 0 credits):** `02_Voiceover/part04_the_test_v01b.mp3` 60-word sentence-aligned lift (words `62..76 + 103..147`, zero word or plate overlap with `s04_smallpox_test_v01` words `0..61`, 007 Short B in Part 02, and Short C in Part 05):
  > *"Jenner wasn't the first to try cowpox. Benjamin Jesty had done it twenty-two years earlier. He tested more people, and in seventeen ninety-eight he paid to print a short book. He called the disease by a Latin name, variolae vaccinae, which means smallpox of the cow. From vacca, the Latin word for cow, came the name for the treatment: vaccination."*
  - 60 words, pauses capped at `0.14 s`, `atempo=1.07`, `23.817 s` VO + `0.35 s` tail = **`24.167 s`** total (`146 wpm`).
- **Picture & bed (£0 / 0 credits):**
  - 7 Chief-KEPT plates (`09_meadow_golden_t1` at `in=2.20s` for frame 0 and the 3.0 s loop, `06_jesty_family_t1`, `10_garden_hut_t1`, `08_soho_press_t1`, `10_history_book_t1`, `01_cow_meadow_t1`, `10a_packets_t1`), reframed 9:16 (`1080×1920`, 30 fps CFR). Zero plate overlap with `s04_smallpox_test_v01`.
  - Own-synthesis warm G-major pastoral harmonic pad (`hos007_s05_synth_pad_v01.wav`, 0 credits) at `−20.0 dB` under VO (`−24.1 dB` mean, `−4.7 dB` peak).
  - **Frame-0 hook (`0.0–2.0 s`):** **NOT THE FIRST** (`FIRST` in `#FFD400` yellow, 3 lines, cap height `173 px` = `9.01%` of 1920, block `33.6%–66.4%`, widest `71.3%`).
  - **Person/date card (`2.40–5.80 s`, `3.4 s`):** **BENJAMIN JESTY** / *Dorset · 1774* in house Didot italic, lower third of the 16:9 centre band (`68 px` = `11.2%` of band height, `0.35 s` fade in/out), clear of `0–2 s` hook, `9–14 s` title, and last `3.0 s` CTA.
  - **Mid-roll title (`9.0–14.0 s`):** *Why Vaccines Are Named After a Cow* (exact 007 long title).
  - **Word captions throughout:** 18 captions with exclusive `gte(t,s)*lt(t,e)` handovers (`17/17` handovers verified single-caption, `max_active_vo_captions_any_frame = 1`).
  - **End CTA (`21.167–24.167 s`):** `watch the full film →`.
- **Search-shaped title draft:**
  - Primary: **`Why Is It Called a Vaccine?`**
  - Alternatives: **`Who Tried Cowpox Before Edward Jenner?`**, **`Where Does the Word Vaccine Come From?`**
  - Signed-out GB YouTube autocomplete hits (24 Oct 2026): `why is it called vaccines`, `vaccine latin words`, `benjamin jesty`, `who invented the first vaccine`, `edward jenner cowpox vaccine`.
- **Export & commit:**
  - File: `02_Video-Projects/007_The-First-Vaccine/10_Shorts/hos_007_s05_vacca_jesty_v01.mp4` (`24.167 s`, sha256 `c3eece7477deeddaab4caebdfe801849384554e649c26867d90ae05f4fc99e3c`)
  - iCloud UAT copy: `~/Library/Mobile Documents/com~apple~CloudDocs/HOS UAT/007_The-First-Vaccine/10_Shorts/hos_007_s05_vacca_jesty_v01.mp4`
  - HOS commit: `2278fb3a`

### Gate & QA Outputs (All PASS)

```text
PASS  hos_007_s05_vacca_jesty_v01.mp4  dur=24.17s  audio=-24.1dB  motion=16.17  dhash=727d2edf57490736
   sheet /var/folders/1z/ymtxygjd7cnfrxjv7sqgmww40000gn/T/hos_shorts_gate/hos_007_s05_vacca_jesty_v01_open_sheet.jpg
PASS  hos_007_s05_vacca_jesty_v01.mp4  0:24.17  mean -24.1 dB  peak -4.7 dB  146 wpm
   warn  replace at ~0:12.04: script 'a latin name variolae vaccinae which means' / heard 'a latin name varioli vaccinae which means' — sounds alike (likely the transcriber); listen
   warn  replace at ~0:17.28: script 'the cow from vacca the latin word' / heard 'the cow from vaca the latin word' — sounds alike (likely the transcriber); listen
polish gate PASS: 0 of 8 rows failed, 1 to look at -> 02_Video-Projects/007_The-First-Vaccine/10_Shorts/qa_s05_vacca_jesty_v01/polish_gate_s05_vacca_jesty_v01.json
picture QA PASS: 0 of 8 cuts fail, 1 to look at -> 02_Video-Projects/007_The-First-Vaccine/10_Shorts/qa_s05_vacca_jesty_v01/picture_qa_s05_vacca_jesty_v01/PICTURE_QA.md, 02_Video-Projects/007_The-First-Vaccine/10_Shorts/qa_s05_vacca_jesty_v01/picture_qa_s05_vacca_jesty_v01/picture_qa_review.jpg
ALL CHECKS PASS
```

- **One look-at (not a fail):** `10_history_book_t1` at `0:13`, low detail (`edge density 0.0340 < film p5 0.0375`, period candlelit book close-up).
- **Freezedetect:** `0` events.
- **Teach on screen / Polish pass Short gates:**
  - **5. STYLE:** PASS — house Didot italic person/date card (`BENJAMIN JESTY · Dorset · 1774`), ≤4 words per line, one card at a time, inside the 16:9 band (`11.2%` of band height), clear of `0–2 s` and `9–14 s` title.
  - **6. MOTION:** PASS — fades in/out over `0.35 s` on moving plate (`3.4 s` hold `< 4 s`).
  - **1. WHO:** PASS — sourced name, place, and year (`1774`, matches `FACT_NOTES.md`).

### Next / Blocker

- **Parked for Chief:** Short PASS, title choice (`Why Is It Called a Vaccine?`), and air-date slot. Nothing uploaded.
