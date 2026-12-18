# J6289 — Independent Review of HOS 013 Evolution First Cut v01 (`J6288`)

- **Date:** 2026-12-17
- **Film:** `HOS:013` (`013_Darwin-Wallace-Evolution` — *Evolution: The Letter That Forced Darwin to Publish*)
- **Schedule:** Air Thu 31 Dec 2026 18:00 London · Ben's watch target Tue 22 Dec · Hard cutoff Mon 28 Dec
- **Producer (`J6288`):** `claudecode` (HOS PR #1209 merged as `d5e35efb`; HOS PR #1210 open/unmerged for cut v01 pack)
- **Independent Reviewer (`J6289`):** `macbook-2` (Gemini 4 Neon on Ben's MacBook Pro — explicitly re-pinned by Chief `claude` at 17 Dec 19:41 UTC as non-producer with media input)
  - *Provenance transparency note:* HOS PR #1210 attributes `_assemble_cut_v01.py` (`4dceb105`) to an earlier Gemini draft executed and patched by `claudecode` in `J6288`. All audit checks below were run independently from scratch on the MacBook directly against the rendered NAS master, stems, receipts, and raw video/audio frames.
- **Spend:** £0 cash, 0 Flow credits, 0 Create clicks. Read-only on NAS media; no media committed to git.
- **Overall Verdict:** **FIX LIST (bounded £0 edit-only polish pass: 2 small edit fixes + 4 Chief waivers/sign-offs; zero remints, £0 / 0 credits — parked for Chief)**
  - Cut v01 is technically solid (exact +0.00 ms VO sync, 66/66 KEEP hashes verified, zero black frames, zero audio dropouts, clean Route A row 64 dissolve, clean row 3 unreviewed tail). Two quick £0 edit fixes clear the only genuine visual/rule gaps before Ben's watch (`P3:07a_darwin_afraid_window` near-black shadow lift + missing bottom-left archive credit on Row 64 portrait tail), while the other 3 gate FAILs are verified false positives requiring Chief waiver. Ben's early watch target (**Tue 22 Dec**) and hard cutoff (**Mon 28 Dec**) remain comfortably reachable.

---

## 1. Input Capability Disclosure

- **Demonstrated capabilities used:**
  1. **`image_input`** via `read_file` directly inspecting:
     - NAS `picture_qa_review_v01.jpg` (all 4 FAIL + 5 WARN frames)
     - All 6 NAS contact sheets (`contact_sheet_v01_01.jpg` through `contact_sheet_v01_06.jpg`, covering all 104 beats)
     - Independently decoded full-res frames & strips extracted from `hos_013_cut_v01.mp4` into local scratch:
       - `row3_tail_6fps.jpg` (`P1:03a_unlabelled_birds` unreviewed tail `3.70–5.68 s`)
       - `row64_transitions_sheet.jpg` (`490.60, 490.80, 493.60, 493.80, 493.95, 496.45, 496.65 s` — Row 63 -> Row 64 desk -> dissolve -> portrait -> Row 65)
       - Full-res 1920×1080 frames: `row64_desk_who.jpg` (`492.5 s`), `row64_portrait_who.jpg` (`494.5 s`), `row64_portrait_post_who.jpg` (`495.9 s`), `row39_globe_fullres.jpg` (`270.0 s`), `overlay_darwin_55s.jpg` (`55.5 s`), `overlay_gould_126_9s.jpg` (`126.90 s`), `overlay_jenkin_453_2s.jpg` (`453.20 s`), `overlay_230pages_240_9s.jpg` (`240.90 s`), `b90_jenkin_451_5s.jpg` (`451.5 s`), `b49_230pages_239s.jpg` (`239.0 s`), `b64_sameidea_316s.jpg` (`316.0 s`), `b95_mendel_478_5s.jpg` (`478.5 s`).
  2. **`audio_input`** via `read_file` directly listening to 4 extracted MP3 segments from `hos_013_cut_v01.mp4` and `stem_music_v01.wav`:
     - `mix_part1_open.mp3` (`0:00–0:20` full mix)
     - `mix_p2_to_p3_card.mp3` (`2:48–3:08` full mix across Part III chapter card)
     - `music_only_p2_to_p3.mp3` (`2:48–3:08` isolated music stem across Part II wonder -> Part III teach transition)
     - `mix_p6_row64_to_end.mp3` (`8:06–8:35` full mix across Row 63 -> Row 64 Spencer -> Row 65 Key in Lock -> Row 66 -> end card)
  3. **Programmatic verification:** `ffprobe`, `ffmpeg` (`blackdetect`, `freezedetect`, `silencedetect`, `ebur128`), Python SHA-256 hashing on all 66 KEEP plates + 35 code graphics + master/stems, and waveform cross-correlation VO sync check.
- **Not claimed:** No continuous full-length 50 fps live video playback of all 8 min 35 s (`moving_video_input`) is claimed; Ben's final phone watch covers full continuous motion playback end-to-end.

---

## 2. Master, Stems & Manifest Verification (Re-hashed from NAS)

All paths under `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/`:

| File | Size (B) | SHA-256 (independently verified from disk) | Match |
|---|---|---|---|
| `08_Master-Cut/cut_v01/hos_013_cut_v01.mp4` | `397,166,412` | `2ca6c4e699659f0dfcd0ba8fde027457114e2b749afb9ccf98d4703543d0b5cb` | Exact match vs J6288 / PR #1210 |
| `08_Master-Cut/cut_v01/stem_vo_v01.wav` | `98,880,044` | `1904cbf3457c9be041b8a838db412254e0278b1027283cf463ec0aa707f8e4e5` | Exact match |
| `08_Master-Cut/cut_v01/stem_music_v01.wav` | `98,880,044` | `86b984605b58397840dce6e2809e60adff8d2c6f434394fb965df4f4713a7f3b` | Exact match vs `05_Music/hos_013_score_v01_synth.wav` |
| `08_Master-Cut/cut_v01/stem_sfx_v01.wav` | `98,880,044` | `be5ebbaaf8fef772ebc30d5da9f2a26d38bbef907981cf7f2999204c2bc04135` | Exact match |
| `08_Master-Cut/cut_v01/CUT_MANIFEST_v01.json` | `86,605` | `8563eb9910b5b4a04d1890beeae1a74f84f87c39fc9ee2c13263c22396c9f571` | Byte-identical to PR #1210 copy |
| `02_Voiceover/hos_013_vo_v03a.wav` | `98,396,204` | `837178125a72fb250d255f1039c5cb7f8630bbb313cf23801a1155f257d796e0` | Exact match vs `CUT_MANIFEST_v01.json` `vo_sha256` |

- **Container & CFR (`ffprobe`):** `h264`, `1920×1080`, `yuv420p`, exact CFR `50/1 fps` (`avg_frame_rate=50/1`, `nb_frames=25,750`, `duration=515.000000 s`), audio `aac 48000 Hz stereo` (`515.000000 s`). **PASS.**

---

## 3. KEEP Manifest vs Receipts & Chief Rulings (66/66 Rows) — **PASS** (1 tail for Chief window extension)

Independently re-hashed every NAS file referenced by `jobs/reviews/J6288/KEEP_MANIFEST.json` (`keep_manifest_sha256` exact match in `CUT_MANIFEST_v01.json`) and cross-checked every receipt and Chief ruling:

- **66/66 rows present (`1..66` exact, `0` missing files, `0` SHA-256 mismatches on disk, `0` manifest errors).**
- **104/104 beats in `CUT_MANIFEST_v01.json` verified:** `69` plate beats (covering `62` unique KEEP plates; unused KEEP rows `[5, 6, 36, 59]` match `KEEP_MANIFEST.json`) + `35` `v03f_r4` code-graphic/archive renders (all `35/35` exist on NAS and match SHA-256). Continuous timeline `0.000 s -> 515.000 s` with `0` gaps or overlaps.
- **Receipt & Chief ruling cross-check:**
  - **48 pass-1 rows** (including row 56 `t2` per J6191) + **6 J3178 pass-1 rows** (`56, 57, 59, 60, 62, 66`, Chief `claude` 5 Dec): verified.
  - **`jobs/reviews/J3747/RETAKE1_RECEIPT.json` (J3756 Chief `claude` 6 Dec, PR #936):** rows `3, 24, 28, 47, 54` (`t2`) properly set `status=KEEP`, `keep=true`, SHA-256s match `KEEP_MANIFEST.json`; rows `10, 49, 63` properly marked `RETAKE` pointing to later kept takes; top-level `keep=false`.
  - **`jobs/reviews/J3760/RETAKE2_RECEIPT.json` (J4513 / J5230):** row `49` (`t3`, `0.00–5.36 s`, `b0b6c361d4e9`) matches `KEEP_MANIFEST.json`.
  - **`jobs/reviews/J5202/KEEP.json` (Chief `codex`, 13 Dec):** row `63` (`t8`, `0.00–5.16 s`, `15dfde2ce61a`) matches `KEEP_MANIFEST.json` and `CUT_MANIFEST_v01.json` (`485.56–490.72 s`, `window=[0.0, 5.16]`).
  - **`jobs/reviews/J6285/CHIEF_DECISION.md` (Acting Chief `gemini`, 17 Dec):** rows `10` (`t3`, `0fb292fd`, `0.00–7.90 s`), `58` (`t2`, `a4754fdb`, `0.00–7.00 s`), `61` (`t2`, `b7f4cd8f`, `0.00–3.02 s`), `65` (`t2`, `ca782403`, `0.00–7.68 s`) all match hashes and exact cut windows.
  - **`jobs/reviews/J6287/REVIEW.md` (Acting Chief `gemini`, 17 Dec):** row `64` Route A (`P06_06b_spencer_coined_t2_routeA_v01.mp4`, `05bc1012fa83`, `0.00–5.82 s`) matches hash and exact cut window (`490.72–496.54 s`).
- **Window rulings & flagged tails:**
  - **Row 22 (`P2:11_island_split_vision`):** Chief `#6822411223` retime (`x1.0168`) applied cleanly across `beat1` + `beat2` (`153.48–161.48 s`, no freeze).
  - **Row 25 (`P3:02b_notebook_d_open`):** Chief `#6822305911/#6822411223` shifted in-point applied (`3.82–7.90 s`).
  - **Row 28 (`P3:05a_chicks_deep_beaks`):** Kept strictly inside J3756-reviewed `0.00–4.54 s` via gentle `x1.0220` retime (`201.96–206.60 s`). **PASS.**
  - **Row 3 (`P1:03a_unlabelled_birds`, beat 2, `7.90–13.58 s`, plate `0.00–5.68 s` vs J3756-reviewed `0.00–4.00 s`):** Independently inspected 6 fps strip `row3_tail_6fps.jpg` across the full `3.70–5.68 s` tail. All three tagged bird specimens remain stable on the wooden desk; Darwin's right hand lifts smoothly from the inkwell and reaches toward the glass jar while his left hand settles onto the desk edge; natural fingers, consistent window light, zero morph/spawn/vanish/text faults. **Tail `4.00–5.68 s` is CLEAN — recommend Chief extend row 3's approved KEEP window to `0.00–5.68 s` (no trim/retime needed).**
- **`status.json` check:** `picture` stage correctly shows `done`, `66/66 plates KEEP (Chief)`. `edit` stage still shows `doing` ("J6288 assembling cut v01...") — Chief/next edit commit should advance `edit` note once PR #1210 / FIX pass lands.

---

## 4. VO Sync, Gaps, Black Frames, Freeze Frames & Loudness — **PASS**

- **Locked VO sync (waveform cross-correlation vs `hos_013_vo_v03a.wav`, 512.480 s):**
  - Tested 7 checkpoints across the full runtime (`5 s, 80 s, 175 s, 275 s, 360 s, 455 s, 500 s`):
    - `locked_vo -> stem_vo_v01.wav`: **`+0.00 ms` lag** (`r = 1.0000`) at every checkpoint (`2.52 s` clean silence pad at tail for end card to `515.000 s`).
    - `locked_vo -> hos_013_cut_v01.mp4` audio: **`+0.00 ms` lag** (`r = 0.9601–0.9850`) at every checkpoint.
  - Zero drift, zero slip. **PASS.**
- **Black frames (`blackdetect=d=0.1:pix_th=0.10`):** **0 detected.** **PASS.**
- **Audio dropouts (`silencedetect=n=-50dB:d=1.5`):** **0 detected.** **PASS.**
- **Freeze frames (`freezedetect=n=0.003:d=1.0`):** **0 on any video plate.** Only 5 short `1.02–1.12 s` static-endpoint holds inside `v03f_r4` code graphics (`beat 49 P3:09a_essay_1844_sealed` `239.28–240.30 s`, `beat 81 P5:04b_bell_report_1859` `399.10–400.14 s` & `402.34–403.38 s`, `beat 92 P6:03_cg_blending_beaks_beat1` `460.54–461.66 s` & `464.00–465.08 s`) — all well under the `4.0 s` card hold cap. **PASS.**
- **Integrated loudness (`ebur128`):** **`-14.3 LUFS`**, `LRA 4.1 LU`, True Peak **`-1.1 dBFS`**. Clean YouTube spec. **PASS.**

---

## 5. Overlays, Labels, Spelling & Teach-on-Screen Audit — **PASS with 1 FIX + 2 minor plan-locked nits**

- **All 11 named historical figures (`WHO` cards) verified against `FACT_NOTES_v02.md` (0 spelling or date errors):**
  - `Charles Darwin (1809–1882) — naturalist`
  - `Nicholas Lawson — Galápagos vice-governor` (correct accent on `Galápagos`; appropriately no portrait medallion)
  - `John Gould (1804–1881) — bird expert`
  - `Thomas Malthus (1766–1834) — economist`
  - `Emma Darwin (1808–1896) — Darwin's wife`
  - `Alfred Russel Wallace (1823–1913) — naturalist` (correct single-`l` `Russel`)
  - `Charles Lyell (1797–1875) — geologist`
  - `Joseph Hooker (1817–1911) — botanist`
  - `Fleeming Jenkin (1833–1885) — engineer` (correct double-`e` `Fleeming`)
  - `Gregor Mendel (1822–1884) — friar`
  - `Herbert Spencer (1820–1903) — philosopher`
- **Chapter cards & all 34 plate overlays + code-graphic labels:** Verified visually across all 6 contact sheets and targeted full-res frames. **0 spelling errors.** Part I has no chapter card; Parts II–VI titles (`The Birds He Forgot to Label`, `The Engine and the Barnacles`, `Fever in the Islands`, `The Night Nobody Noticed`, `The Missing Piece`) are crisp and typo-free.
- **Cross-beat overlay continuity verified:** Inspected `_assemble_cut_v01.py` (`compute_beat_cues`) and rendered frames at CG/plate boundaries (`b49 -> b50` `230 PAGES · IF I DIE`, `b63 -> b64` `THE SAME IDEA`, `b75 -> b76` `Joseph Hooker`, `b90 -> b91` `Fleeming Jenkin`). All cross-cut overlays maintain continuous visibility without double-fade flicker, strictly one label at a time, max hold `3.80 s` (`<= 4.0 s`).
- **Explorer first-minute rule:** First Explorer appearance is `P1:11_beagle_cabin_explorer` at `67.30 s` (`> 60.0 s`). **PASS.**
- **Issues found:**
  1. **FIX 2 (below):** Missing bottom-left archive credit line (`Wikimedia Commons · Public domain`) on Row 64 (`P6:06b_spencer_coined` Route A) after the Spencer WHO card fades out (`495.54–496.54 s`). All other archive plates (`P2:09`, `P2:12a`, `P3:10a`, `P4:06b`, `P5:05b`, `P5:09`) display clean white Didot italic bottom-left credits.
  2. *Advisory / minor word-count nit (plan-locked in `PICTURE_PLAN_v03f.json`):* Two labels have 5 tokens vs the `studio/RULES.md` 4-word guideline: `TWENTY YEARS IN A DRAWER` (`0:54.50–0:57.06`, visually sharp in `overlay_darwin_55s.jpg`) and `230 PAGES · IF I DIE` (`3:57.76–4:01.26`, visually sharp in `b49_230pages_239s.jpg` + `overlay_230pages_240_9s.jpg`). Chief may waive as plan-locked or optionally shorten `TWENTY YEARS IN A DRAWER` (e.g. `20 YEARS LOCKED AWAY`) during the FIX pass.

---

## 6. Row 64 (`P6:06b_spencer_coined` Route A) In Context — **CLEAN PLATE / 1 OVERLAY FIX**

Inspected `row64_transitions_sheet.jpg` (`490.60, 490.80, 493.60, 493.80, 493.95, 496.45, 496.65 s`) and full-res frames (`492.5, 494.5, 495.9 s`):
- **Entry (`490.72 s`):** Clean hard cut from Row 63 (`P6:06a_origin_fifth_edition`) to Spencer writing at his desk with one quill in right hand, left hand flat on desk, unlit candle, zero fault.
- **Dissolve (`493.60–493.95 s`, `f069–f076`):** Smooth linear crossfade into the framed public-domain Herbert Spencer portrait on the dark astrolabe parchment canvas; zero pixels from `f077+` (zero second quill, zero left-hand lift).
- **WHO card (`491.74–495.54 s`):** `Herbert Spencer / (1820–1903) — philosopher` sits cleanly lower-left, clear of Spencer's face, and **`show_portrait=False` is honoured** (zero duplicate circular portrait medallion over the portrait half).
- **Exit (`496.54 s`):** Clean hard cut into Row 65 (`P6:07_key_in_lock_beat1`).
- **Gap to fix (FIX 2):** In `495.54–496.54 s` (after the WHO card fades out), the bottom-left archive credit (`Wikimedia Commons · Public domain`) requested by `J6285 §2.4`, `J6287 §3.2`, and `studio/RULES.md` §5 is absent. Easy £0 addition in the edit pass.

---

## 7. Automated Gates & Audio Ear-Check Audit

| Gate | PR #1210 Result | Independent Review Assessment |
|---|---|---|
| `check_all` | PASS (shared checkout) | Valid (PR #1210 + main checked; `status_board.py --check` green). |
| `sfx_level` | PASS (`VO -19.5`, `SFX -38.4 LUFS`, 47 hits) | **CONFIRMED PASS** + ear-checked: clean soft desk thud on chapter card, gentle ink ticks on overlays, zero harshness. |
| `music_gate` | PASS (`515.0 s`, ~41.4 BPM vs brief 62–72) | **EAR-CHECKED (see below):** Clean, unobtrusive, genuinely shifts mood across chapter cards, clearly simple synth. Usable at £0 for Ben's watch. |
| `polish_gate` | FAIL (3 rows) | 2 false positives (`P1:05b`, `P3:09b`) + **1 genuine fix (`P3:07a` near-black -> FIX 1)**. |
| `picture_qa` | FAIL (4 cuts, 5 WARNs) | 3 false positives (`P1:05b`, `P3:09b`, `P6:08a`) + **1 genuine fix (`P3:07a` -> FIX 1)**. All 5 WARNs inspected full-size (see below). |

### Detailed Visual Audit of All 4 `picture_qa` FAILs & 5 `low detail` WARNs (`picture_qa_review_v01.jpg` + full-res)
1. **`0:26` `P1:05b_museum_plaques` (`FAIL split panel: seam at 0.653`):** **FALSE POSITIVE (recommend Chief waiver).** Vertical edge is the natural dark wooden corner/door stile of the glass museum cabinet.
2. **`3:42` `P3:07a_darwin_afraid_window` (`FAIL near-black: mean 26.38, p95 88.0`):** **GENUINE FIX (FIX 1).** Visually dark/crushed around Darwin's black suit and shelves; will crush on a dim phone screen. A gentle shadow/midtone lift in the edit clears both the gate and phone legibility at £0.
3. **`4:04` `P3:09b_emma_letter_cupboard` (`FAIL split panel: seam at 0.416`):** **FALSE POSITIVE (recommend Chief waiver).** Vertical edge is the natural wooden edge of the open cupboard cabinet beside the door.
4. **`8:26` `P6:08a_reuse_study_beaks_callback` (`FAIL reuse: same stretch as 0:02`):** **FALSE POSITIVE (recommend Chief waiver).** Uses `3.82–7.38 s` (`offset=3.82`) vs `0.00–3.82 s` (`offset=0.0`) at `0:00` — **0 overlapping frames**; tripped solely because `picture_qa`'s `same_stretch=10.0 s` threshold is wider than an 8 s Flow plate. Planned opening/closing visual bookend.
5. **5 `low detail` WARNs (all inspected full-size):**
   - `0:31` `P1:06_padlock_shut` — **CLEAN** (shallow DOF on smooth chest wood/wall; sharp padlock & label).
   - `5:58` `P4:11_down_house_grief` — **CLEAN** (soft twilight sky/foliage around crisp ivy-covered Down House).
   - `7:24` `P5:10_darwin_worried_shelf_beat1` — **CLEAN** (soft background wallpaper; crisp Darwin & bookshelf).
   - `8:08` `P6:06a_origin_fifth_edition` — **CLEAN** (smooth mahogany desk surface; Codex J5202 KEEP).
   - `4:30` `P3:13b_brass_globe_turn` — **ADVISORY NOTE (already pass-1 Chief KEEP):** Full-res frame (`row39_globe_fullres.jpg`) shows a small faint garbled map-ink smudge on Australia (`I e - h`). Subtle at phone scale and already Chief-KEEP'd in pass 1; flagged transparently for Chief awareness (no remint recommended unless Ben calls it out on watch).

### Direct Audio Ear-Check (`audio_input`) of Mix & £0 NumPy Synth Score
Directly listened to `mix_part1_open.mp3` (`0:00–0:20`), `mix_p2_to_p3_card.mp3` (`2:48–3:08`), `music_only_p2_to_p3.mp3` (`2:48–3:08`), and `mix_p6_row64_to_end.mp3` (`8:06–8:35`):
- **Narration & ducking:** Ben's narration is crystal clear, natural, and well-foregrounded throughout; music ducks cleanly underneath with zero pumping, clicks, or distortion.
- **Music-by-part rule (`studio/RULES.md` Polish §2):** Verified audibly across `music_only_p2_to_p3.mp3` and `mix_p2_to_p3_card.mp3` — Part II's sustained warm ambient wonder pad crossfades smoothly across the Part III chapter card (accented by a soft wooden desk thud) into Part III's gently pulsing, plucked low-harmonic teach bed. End card (`mix_p6_row64_to_end.mp3`) holds a clean resolved chord that fades smoothly to silence over the final 2.5 s.
- **Honest aesthetic note for Chief / Ben:** The NumPy score is audibly a simple, warm electronic synth (sine/triangle pads + soft muted electronic pluck) rather than acoustic chamber strings/harpsichord, and its gentle harmonic rhythm measures ~41.4 BPM (half-time feel vs the 62–72 BPM brief). It is completely pleasant, unobtrusive, and fit for Ben's £0 cut watch; Chief can either ship it as-is for Ben's ear check or swap in an acoustic/generated bed later if Ben prefers richer instrumentation.

---

## 8. Actionable FIX List & Chief Sign-Off Checklist (Parked for Chief)

### Bounded £0 Edit Fixes (`cut_v02`, ~2–3 min, £0 cash, 0 credits)
1. **FIX 1 (`P3:07a_darwin_afraid_window`, `3:42`, beat 46):** Apply a gentle shadow/midtone grade lift in `_assemble_cut_v01.py` (e.g. `eq=gamma=1.18:brightness=0.04` targeting mean luma ~35–42 while preserving the warm oil-lamp mood) so `polish_gate` / `picture_qa` clear `near-black` and the shot reads cleanly on Ben's phone.
2. **FIX 2 (`P6:06b_spencer_coined` Route A, `8:10.72–8:16.54`, beat 98):** Render the bottom-left white Didot italic archive credit line (`Wikimedia Commons · Public domain`) during `495.54–496.54 s` (`local_s 4.82–5.82`, with 0.25 s fade-in/out after the Spencer WHO card exits) per `J6285 §2.4`, `J6287 §3.2`, and `studio/RULES.md` §5.
3. *(Optional, Chief's call)* Optionally shorten `TWENTY YEARS IN A DRAWER` (`0:54.50`) to `<= 4` words (e.g. `20 YEARS LOCKED AWAY`) if Chief wants strict 4-word compliance rather than waiving the two plan-locked 5-token labels.

### Chief Decisions Needed Before Staging for Ben's Watch
- [ ] **Approve FIX 1 + FIX 2** (quick £0 `cut_v02` re-render of beats 46 & 98 + re-mux + gate rerun; OR stage `cut_v01` directly for Ben if Chief prefers to waive FIX 1/2 until after Ben's watch — not recommended since FIX 1+2 take ~3 min at £0 and clear the only genuine gate fail).
- [ ] **Extend Row 3 KEEP window** (`P1:03a_unlabelled_birds` take 2) from `0.00–4.00 s` to `0.00–5.68 s` based on this review's clean 6 fps inspection of `4.00–5.68 s`.
- [ ] **Record waivers** for the 3 verified tool false-positives: `P1:05b_museum_plaques` (`seam 0.653` = cabinet corner), `P3:09b_emma_letter_cupboard` (`seam 0.416` = cupboard frame), and `P6:08a_reuse_study_beaks_callback` (`3.82–7.38 s` = 0 overlapping frames, planned bookend).
- [ ] **Accept or flag `hos_013_score_v01_synth.wav`** (ear-checked clean/unobtrusive synth, passes `music_gate`, mood shifts cleanly at chapter cards) and note pass-1 KEEP `P3:13b_brass_globe_turn` minor map-ink smudge on Australia.
- [ ] **Merge HOS PR #1210** (or supersede with the `cut_v02` pack PR) and stage the finished cut for **Ben's watch** (target Tue 22 Dec, hard cutoff Mon 28 Dec; thumbnails still `todo`).
