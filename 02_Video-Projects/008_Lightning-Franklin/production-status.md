# Production status — 008 Lightning (Franklin)

| Field | Value |
|---|---|
| Slug | `008_Lightning-Franklin` |
| Channel | `@HistoryOfScienceYT` only |
| Topic | **Lightning** — Franklin's kite (June 1752 tradition) + lightning rod / pointed conductors (1750 proposal; French verification May 1752; Philadelphia how-to Oct 1752) |
| Stage | **FACT_NOTES sourced** (4 Oct 2026). Script master on main (PR #203 merged). FACT_NOTES_v01 covers every new-claims row (Claude 5982184384). |
| Neighbour gate | **PASS** (4 Oct 2026): 6 education ≥1M; TED-Ed yes. Evidence `11_Upload-Package/evidence_2026-10-04_neighbours.json` |
| Script review | script on main (`lightning_script_master_v01.md`); review 92.1 PASS; FACT_NOTES confirmed by Claude |
| Episode gate | **PASS** (4 Oct 2026) |
| VO | **allowed** (Claude confirmed FACT_NOTES 4 Oct 2026; Fischer line softened) |
| Picture | **All 101/101 Flow rows of boards v03 minted and KEEP (J1191, 29 Oct 2026):** 6/6 priority overlay moving plates (`P2:12`, `P3:07`, `P2:08`, `P4:02`, `P1:16`, `P5:06`) minted first · P1 22/22 · P2 17/17 · P3 25/25 · P4 16/16 · P5 21/21 = **101/101 Flow rows** (15 Quality + 86 Fast = **2,320 cr** vs 5,605 expected / 6,500 cap; live Flow `20,870 → 18,550 >= 3,000` buffer) + 11 £0 code graphics (`J0329`) = **112/112 rows**. Synced to NAS (`/Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/`). Parked for Chief picture PASS. |
| Runtime target | 7–9 min, 5 parts (house default) |
| Air | TBD after 007 calendar |
| Shorts | not outlined yet |

## STOP

- No Vertex/Veo/Flow minting on this film.
- No ElevenLabs VO until Claude confirms sourced FACT_NOTES + script.
- Do not merge or close desk PR #180 or #202 from this work.


## 16 October 2026 — J0329 code graphics (codex)

Eleven v01 code graphics rendered from the Chief-kept v03 boards; five moving-plate rows also have alpha MOVs and provisional paper MP4 previews. See `07_Edit-Project/CODE_GRAPHICS_v01_REVIEW.md` for paths, timing manifest, technical checks and review limitations. No stage PASS or final OK issued. Picture remains blocked for Chief review and the unchanged mint gate.

Repository check output (automated checks only):
```text
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- contract tests: PASS
-- package-lint: PASS
ALL CHECKS PASS
```

Full decode, 1080p/30fps and native alpha checks succeeded for all eleven rows. Review includes the seven-word P5:11 label against the four-word rule and schematic Atlantic geometry. No Flow/Vertex/ElevenLabs spend, YouTube changes or deletion.

NAS mirror pending: detached session `j0329-mirror-v2` is blocked in filesystem mkdir. No verified NAS copy yet; all local outputs retained. Resume from its log and exit marker listed in the review note.

## 24 October 2026 — J0909 (`J0899` Change 3): Pause-trim notes (`0:15–0:45` & `1:00–2:30`), 5 moving-plate overlay composite note & end-screen/description links to `GHZDsiH7L7A` + `AL_-qlWko_g` (Gemini covering)

- **Authority:** Chief PASS on `J0899` (`02_Video-Projects/_analytics/HOS_2026-10-24.md` §4 #3) and queue job `J0909`. `£0` spend, no live YouTube changes.
- **Applied to `11_Upload-Package/` and `07_Edit-Project/SHOT_LIST_v01.md`:**
  1. **Inter-sentence pause-trim notes (`0:15–0:45` and `1:00–2:30`) + 5 moving-plate alpha overlays (`J0329`):** Recorded in `07_Edit-Project/SHOT_LIST_v01.md`, `11_Upload-Package/PRE_BUILD_VIDIQ_AUDIT.md`, `11_Upload-Package/LAUNCH_PLAN.md`, and `11_Upload-Package/PACKAGE_MANIFEST.json` (`note`) to address `004`'s `51%→30%` and `002`'s `45%→23%` early retention drops and composite the 5 `J0329` alpha overlays once `J0329` passes.
  2. **Links to `004` (`GHZDsiH7L7A`) + `002` (`AL_-qlWko_g`):** Set `"relatedVideoId": "GHZDsiH7L7A"` in `PACKAGE_MANIFEST.json`, added `Watch next:` links (`https://youtu.be/GHZDsiH7L7A` and `https://youtu.be/AL_-qlWko_g`) in `Descriptions/lightning_long_description_v01.txt`, and documented the end-screen pairing (`GHZDsiH7L7A` + `AL_-qlWko_g` + Subscribe) in `LAUNCH_PLAN.md`.
- **Package lint (`npm run lint:package -- --film 008`):** `PASS  02_Video-Projects/008_Lightning-Franklin/11_Upload-Package/PACKAGE_MANIFEST.json`.

## 29 October 2026 — J1191 Flow v03 minting complete (101/101 rows KEEP, £0, Gemini covering)

- **Authority:** Acting Chief (Claude) price pass `J0863` PASS and queue job `J1191`.
- **Flow balance & spend gate:** Live Flow read before session `20,870` (`ai_spend.py` logged before and after every batch). All 101 Flow rows of `PICTURE_PLAN_v03.json` (15 Quality @ 100 cr + 86 Fast @ 10 cr) minted in 1st-try I2V from Nano Banana 2 16:9 start stills (`0 cr` per still, one un-charged retry on `12_notebook_list` and 50 cr UI re-sync between batches; total UI balance drop `20,870 → 18,550` = `2,320` credits vs `5,605` expected / `6,500` cap, leaving `18,550 >= 3,000` buffer).
- **Priority overlay moving plates minted first (6/6 KEEP):**
  - `P2:12_notebook_list` (`sha256: 35164fd4319c...`, 8.0 s, 0 freeze events)
  - `P3:07_slow_news` (`sha256: 775e6d72eeb9...`, 8.0 s, 0 freeze events)
  - `P2:08_jar_spark` (`sha256: 6a24bb548744...`, 8.0 s, 0 freeze events)
  - `P4:02_knuckle_spark` (`sha256: a4328f1bd850...`, 8.0 s, 0 freeze events)
  - `P1:16_question_sky` (`sha256: ab8b5da574dc...`, 8.0 s, 0 freeze events)
  - `P5:06_rod_fitting` (`sha256: d55e01ab2879...`, 8.0 s, 0 freeze events)
- **All 5 parts complete (101/101 Flow rows KEEP + 11 £0 code graphics from J0329 = 112/112 board rows):**
  - Part 01: `22/22` Flow rows KEEP (+ 2 code graphics = 24 rows)
  - Part 02: `17/17` Flow rows KEEP (+ 2 code graphics = 19 rows)
  - Part 03: `25/25` Flow rows KEEP (+ 1 code graphic = 26 rows)
  - Part 04: `16/16` Flow rows KEEP (+ 2 code graphics = 18 rows)
  - Part 05: `21/21` Flow rows KEEP (+ 4 code graphics = 25 rows)
- **Evidence & NAS backup (copy only):**
  - Full take ledger, SHA-256s, UAT notes, motion checks (`freeze_events_0p8s: 0` across all 101 clips), and balance reads recorded in `07_Edit-Project/FLOW_MINT_LOG_v03.json`.
  - Local clips, start stills, and UAT contact sheets in `/Users/benjaminoats/YouTube/hos-008-lightning/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/` (including composite part sheets `uat_summary/PART01..05_ALL_*_REVIEW_SHEETS.jpg`) copied to NAS `/Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/04_Generated-Clips/` and `07_Edit-Project/FLOW_MINT_LOG_v03.json`.
- **Status:** Parked for Chief `picture` PASS (`J1191`). No upload, no ElevenLabs, £0.
- **Repository check output (`check_all.sh 02_Video-Projects/008_Lightning-Franklin`):**
```text
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- contract tests: PASS
-- package-lint: PASS
-- review:script lightning_script_master_v01.md: PASS
-- gate:episode: PASS
ALL CHECKS PASS
```

## 30 October 2026 — J1265 Long description Chapters + Sources block (Chief h13 on J1261, £0, Gemini covering)

- **Authority:** Chief (Grok) ruling `h13` on `J1261` (30 Oct 2026, HOS `#180` re `6521114044`) and queue job `J1265`. Records only, `£0`, no YouTube/Studio change, no upload.
- **Provisional chapters status:** **re-verify chapters against the locked master at picture lock** (any later trim moves stamps; the picture-lock job must re-check them).
- **Chapters added to `11_Upload-Package/Descriptions/lightning_long_description_v01.txt` from Chief-reviewed rough `v08` (`hos_008_rough_v08.mp4`, master `sha256: c1f952a714c8758f66bf284b578873a449eb9bdecdff1782672983834be4d382`, `539.626 s`, `cuts_rough_v08.json`):**

| Stamp | Chapter title | VO part (`02_Voiceover/`) | `cuts_rough_v08.json` first row & `timeline_in` (24 fps frame) | First VO word onset in `v08` (`c1f952a7`) |
|---|---|---|---|---|
| `0:00` | `Fire from the sky` | `part01_fire_from_the_sky` (`hos_008_part01_fire_from_the_sky_v01b.mp3`) | `01_kite_open` · `0.0000 s` (frame `0`) | `"In"` at `0.050 s` (`0:00.05`, frame `1`) |
| `1:40` | `The sparks in a jar` | `part02_the_sparks_in_a_jar` (`hos_008_part02_the_sparks_in_a_jar_v01.mp3`) | `01_salon_tube` · `100.2510 s` (`1:40.25`, frame `2406`) | `"In"` at `100.5665 s` (`1:40.57`, frame `2414`) |
| `3:08` | `A kite in the storm` | `part03_a_kite_in_the_storm` (`hos_008_part03_a_kite_in_the_storm_v01.mp3`) | `01_points_desk` · `187.9520 s` (`3:07.95`, frame `4511`) | `"Franklin"` at `188.5227 s` (`3:08.52`, frame `4525`) |
| `5:19` | `The spark from the key` | `part04_the_spark_from_the_key` (`hos_008_part04_the_spark_from_the_key_v01.mp3`) | `01_knuckle_close` · `319.0037 s` (`5:19.00`, frame `7656`) | `"Slowly"` at `319.7680 s` (`5:19.77`, frame `7674`) |
| `6:49` | `The rod on every roof` | `part05_the_rod_on_every_roof` (`hos_008_part05_the_rod_on_every_roof_v01b.mp3`) | `01_house_rod` · `408.9640 s` (`6:48.96`, frame `9815`) | `"In"` at `409.9576 s` (`6:49.96`, frame `9839`) |

- **Sources block added under `Chapters` (7 plain citations from `01_Script/FACT_NOTES_v01.md` source column only; Founders Online / *Poor Richard Improved* (1753) cited for almanac wording, not NOAA):**
  - `Benjamin Franklin, Pennsylvania Gazette (19 October 1752)`
  - `Benjamin Franklin, Poor Richard Improved (1753), Founders Online`
  - `Benjamin Franklin, Experiments and Observations on Electricity (London, 1751)`
  - `Benjamin Franklin, Autobiography, Founders Online`
  - `Joseph Priestley, The History and Present State of Electricity (1767)`
  - `E. Philip Krider, "Benjamin Franklin and Lightning Rods", Physics Today (2006)`
  - `NOAA / National Weather Service, "Lightning Myths and Facts"`
- **Rest of description (`lightning_long_description_v01.txt`) and `PACKAGE_MANIFEST.json`:** opener, bullet list, `Watch next:` links, and sign-off kept byte-identical to `#383`; `PACKAGE_MANIFEST.json` `chaptersFile` left `null` (no `Chapters/` file for `008`).
- **Repository check output (`00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/008_Lightning-Franklin`):**
```text
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- contract tests: PASS
-- package-lint: PASS
-- review:script lightning_script_master_v01.md: PASS
-- gate:episode: PASS
ALL CHECKS PASS
```
- **Package lint on `main` and against PR `#387` (`origin/gemini/j1259-release-gate-chapters-sources` @ `592eaae7`, `checkChaptersAndSources`):**
```text
> content-ops@0.1.0 lint:package
> tsx scripts/package-lint.ts --film 008

PASS  02_Video-Projects/008_Lightning-Franklin/11_Upload-Package/PACKAGE_MANIFEST.json
   warn  [captions] no captionsFile (captions from the script)
```





## J1273 tracked-rod preflight — 30 Oct 2026, Codex worker

Candidate only, parked for Chief; no film/stage PASS. Evidence: `07_Edit-Project/_desk/008/J1273_tracked_preflight/REVIEW.md`. Durable media: `/Users/benjaminoats/_desk/j1273-candidate-v08/`. Alpha/composite 42 frames, 24 fps; source 109–150 exactly. Five required offsets: -4.5/-11/+3.5/+0.5/+1.5 px, limit 19.2 px. Retained source-hand/bracket occlusion and picture warning need Chief review.

Unmodified row tool output:
```
polish gate PASS: 0 of 1 rows failed, 0 to look at
picture QA PASS: 0 of 1 cuts fail, 1 to look at
WARN: kind of picture: no title in the pool, so nobody can tell what it is
```

J1267 remains held at 2/6; only Chief acceptance can resume it. No master splice, stage approval, spend, music, upload or Ben watch. Delivery code now uses verified copies and refuses conflicts instead of deleting folders.


## 3 November 2026 — J1868 Franklin v03 UAT triage (Codex acting Chief)

Live review confirmed six original notes at 2026-11-03T16:08:33.439Z. Exact notes and correction criteria: `07_Edit-Project/J1868_UAT_CORRECTIONS.md`; original JSON preserved beside it. J1880 owns no-spend source mapping and edit recipe; J1881 follows J1880 to review and scope correction assembly/media QA. Six notes remain unresolved. Historical h22/h35 approvals are retained, with no invented completion of undocumented stages. J1755 and open PR401 remain separate delivery work; its automatic-publication rejection stays intact. No media, credit, upload, scheduling or YouTube changes.

Repository validation (record-only; not corrected-media approval):

```text
-- durable desk handoffs: PASS
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- contract tests: PASS
-- package-lint: PASS
-- review:script lightning_script_master_v01.md: PASS
-- gate:episode: PASS
ALL CHECKS PASS
```

## J1881 — 4 November 2026

Recipe scope review: FIX, production held. J2163 queued to repair timing/preservation, truthful verification and teaching labels; J1881 resumes on that input. See `07_Edit-Project/J1881_SCOPE_REVIEW.md`. No media PASS, six notes unresolved, J1755 delivery hold separate.

Validation of review records (not media): `bash 00_Brand/Channel-Setup/tools/check_all.sh` output: **ALL CHECKS PASS**. `git diff --check` passed.



## 5 November 2026 — J2170 Short C paper hook resolution & conditional 2 Dec slot preflight (Gemini worker)

`£0` preparation only (`0` credits spent, no VO recording, no Flow/Vertex generation, no media modification, no upload/schedule/privacy/retitle or Buffer writes). Original `10_Shorts/SHORTS_SCRIPTS_v02.md`, `10_Shorts/SHORTS_PICTURE_PLAN_v02.json`, `10_Shorts/vo_v02/*`, and `J1004` / `J1273` / `J1868` / `J1881` / `J2163` rulings preserved unmodified.

- **Deliverables:**
  - `10_Shorts/J2170/SHORT_C_PAPER_PLAN.md`: complete paper plan, timing proof, source-checked 1-sentence hook options, whole-sentence re-indexing of unmodified `hos_008_short_C_v02.wav` (`w[13..61]`), and 8-cut approved Flow Veo plate mapping (`J1881`/`J2163` six-note overlap = 0).
  - `10_Shorts/J2170/INPUT_INVENTORY.json`: 47 verified local/NAS input rows with exact SHA-256 hashes (`all_rows_exist: true`).
- **Conditional 2 Dec 11:30Z slot status (`Ben watch by 29 Nov`):** **EXPLICITLY NOT ACHIEVABLE on existing audio alone; slot remains EMPTY / HELD.**
  - Re-confirmed `J1004` proof: `hos_008_short_C_v02.mp3` (`ba8ffec96f137ce14b71a192a49461a3c0332b010dfde5e4ddfb96985e5cf758`) Sentence 1 (`w[00..12]`, 13 words: *"That thin metal rod on top of tall buildings was Benjamin Franklin's idea."*) ends at `4.840 s` (`3.720 s` pure speech at `1.00x`, `3.509 s > 2.85 s` at `1.06x` cap with zero inter-word gaps). Excising `w[04..08]` (*"on top of tall buildings"*) leaves `3.240 s > 2.85 s` at `1.00x` and violates the `AGENTS.md` Never list.
  - Re-confirmed `02_Voiceover/hos_008_part05_the_rod_on_every_roof_v01b.mp3` (`e5e86140174f30164b9fd4856e982b0c2bfbb05b6d8858bf8d5c9bc491b4a6ae`): no contiguous `22–27 s` lightning-rod mechanism passage starts with a `<= 2.85 s` hook sentence naming both subject and surprise claim.
- **Paper hook resolution & source check (`01_Script/FACT_NOTES_v01.md` rows 25, 38, 39, 41, 42, 44):**
  - Primary 1-sentence pickup `C-Open-1` (7 words, 47 chars, 10 syllables): **`"That rooftop lightning rod was Franklin's idea."`** (est. `2.35–2.55 s <= 2.85 s` at `speed=1.04`, `1.00x`).
  - Alternative `C-Open-2` (6 words, 45 chars, 10 syllables): **`"Benjamin Franklin invented the lightning rod."`** (est. `2.15–2.35 s <= 2.85 s`).
  - Paired with unchanged `hos_008_short_C_v02.wav` (`0a25b6dab2ca193e9549c2463d5c03c05348b0e2eb2d28258749db3fbeb99f77`) slice `w[13..61]` (`5.720–24.400 s`, 49 words, `18.680 s`), total spoken words = `55–56` (`55–65` lock PASS) and total runtime = **`~22.35 s`** (`21.35 s` VO + `1.00 s` loop tail, `22–27 s` lock PASS). Both original sentence order (`Layout C-v03a`, scale payoff `w[52..61]` at `82.3% >= 70%`) and whole-sentence reordered `Layout C-v03b` (`w[52..61]` moved whole to `S02` so mechanism answer `w[40..51]` starts at `76.1% >= 70%`) are specified.
- **Plate inventory vs `J1881` / `J2163` six-note corrections:**
  - All 6 `J1881`/`J2163` UAT notes (`00:20` `P1:03_table_three`, `0:30` `P1:03b_town_safe -> P1:04_storm_mystery`, `1:49` `P2:02_salon_spark`, `2:20` `P2:07_foil_jar`, `3:31` `P3:04_letter_crosses`, `7:58` `P5:13_rods_spread`) are disjoint from `Short_C`. Defective `P5:13_rods_spread` (`d9fa5f13...`) is explicitly excluded.
  - `SHORTS_PICTURE_PLAN_v02.json` used 4 pre-labelled code graphics (`P5:08..P5:11`) that collide with the `9.0–14.0 s` promoted long title banner and violate the HOS Shorts 1-overlay cap, plus `P5:10` (`J1273` `composite_v08.mp4`, 42 clean frames / `1.75 s`) remains parked for Chief. Replaced on paper with 8 verified `J1191` KEEP moving Flow Veo plates (`P5:19_skyline_strike`, `P5:01_house_rod`, `P5:07_giant_spark`, `P1:12_steeple_fire`, `P5:18_rod_closeup`, `P5:06_rod_fitting_c1`, `P5:06_rod_fitting`, `P5:14_safe_towers`).
  - `Short_A` (`J0912`, target 24 Nov / watch 20 Nov) remains completely separate and untouched.
  - Separate bounded decision/pickup job queued for Chief/Claude (`J2023` does not authorize credit spend).

Repository check output (`bash 00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/008_Lightning-Franklin`):
```text
-- durable desk handoffs: PASS
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- atempo check tests: PASS
-- voice speed (atempo <= 1.06): PASS
-- contract tests: PASS
-- package-lint: PASS
-- review:script lightning_script_master_v01.md: PASS
-- gate:episode: PASS
ALL CHECKS PASS
```

## 5 November 2026 — J2175 Rule H Review of J2170 Short C Paper Hook Lock, `read_file` Clip Windows & 1-Sentence VO Pickup Scope (`gemini`, `audio_input` + `moving_video_input`)

- **Review Job / Verdict:** `J2175` (`ref: J2170`, `kind: review`, Rule H review lane) — **Verdict: `KEEP`** (with `C-Open-1` + `Layout C-v03a` locked, 4 `read_file`-verified clip-window/framing refinements applied to `10_Shorts/J2170/SHORT_C_PAPER_PLAN.md` and `10_Shorts/J2170/INPUT_INVENTORY.json`, and `source_qa_v03/` preflight verified at `£0` / `0` credits spent).
- **Direct Audio & Moving-Video Verification (`read_file`):**
  1. **Audio (`10_Shorts/vo_v02/hos_008_short_C_v02.mp3`, `sha256: ba8ffec9...`, and `hos_008_short_C_v02.wav`, `sha256: 0a25b6da...`):** Confirmed `w[00..12]` (*"That thin metal rod on top of tall buildings was Benjamin Franklin's idea."*, 13 words) spans `0.080–4.840 s` (`3.720 s` pure speech, `3.509 s > 2.850 s` at `atempo = 1.06x` cap), and no Long Part 05 sentence finishes `<= 2.850 s` with both subject and surprise claim. The conditional **Wed 2 Dec 2026 11:30Z** (Ben watch by **29 Nov**) slot is **explicitly not achievable on existing audio alone** and remains **HELD / EMPTY**.
  2. **Locked Sentence 1 & Body Order (`C-Open-1` + `Layout C-v03a`):**
     - **Sentence 1 (`S01`, `0.00–2.45 s`):** **`C-Open-1` — *"That rooftop lightning rod was Franklin's idea."*** (`7` words, `47` chars, `10` syllables; empirical word-duration sum from `hos_008_short_C_v02/stt_raw.json`: `2.300 s` pure speech, `~2.660 s <= 2.850 s` at `1.00x`, `2.453 s <= 2.850 s` at `1.06x`; 6-word zero-extra-spend trim fallback *"That lightning rod was Franklin's idea."* [`6` words, `39` chars, `8` syllables, `1.920 s` pure speech] pre-approved from the same single take if needed). Sourced to `01_Script/FACT_NOTES_v01.md` rows 25, 38, 39, 41, 42, 44.
     - **Body (`S02–S08`, `2.67–21.35 s`):** **`Layout C-v03a`** — preserves the unchanged contiguous 49-word body (`w[13..61]`, `5.720–24.400 s`, `18.680 s`) of `hos_008_short_C_v02.wav` (`0a25b6da...`) with zero internal audio splices (`56` words total / `55` with 6w fallback, `21.35 s` VO, `22.35 s` total duration with `1.00 s` `terminal_loop.py` v1 return; grounding completion at `70.3%–78.3%` and scale payoff at `82.3%–95.5%`, both `>= 70%`).
  3. **Direct Moving-Video (`read_file`) Clip-Window Refinements & `picture_qa.py` Preflight (`10_Shorts/J2170/source_qa_v03/`):**
     - Portrait framing locked to `crop = [438, 0, 405, 720]`, `output = [936, 1664]` (`936 * 16 == 1664 * 9 == 14976` exact 9:16 integer ratio required by `terminal_loop.py` v1, `upscale = 2.3111x <= 2.35x`).
     - `S01` (`0.00–2.45 s`) & `loop_tail` (`21.35–22.35 s`): `P5:19_skyline_strike` (`19_skyline_strike_t1.mp4`, `06caaeb6...`), `offset = 1.00 s` (`1.00–3.45 s` for `S01`, `1.00–2.00 s` for `loop_tail`; bolt strikes top rod on Frame 0 and channels down/extinguishes at `t = 2.00 s` = `+1.00 s` into `S01`).
     - `S05` (`11.15–13.95 s`): `P5:18_rod_closeup` (`18_rod_closeup_t1.mp4`, `9535c72f...`), locked to `offset = 0.00 s` (`0.00–2.80 s < 4.00 s`), excluding the `4.80–6.50 s` Veo white smoke/steam puff artifact identified via `read_file`.
     - `S06` (`13.95–16.75 s`) & `S07` (`16.75–19.45 s`): un-swapped so `S06` (*"The lightning runs down the rod, round the building"*) uses `P5:06_rod_fitting` (`06_rod_fitting_t1.mp4`, `73c43fc2...`, `1.50–4.30 s < 6.00 s`, workman on ladder fastening conductor down brick wall) and `S07` (*"and into the earth"*) uses `P5:06_rod_fitting_c1` (`06_rod_fitting_c1_t1.mp4`, `de605071...`, `1.50–4.20 s < 5.80 s`, workman driving grounding rod into damp earth).
     - `S08` (`19.45–21.35 s`): `P5:14_safe_towers` (`14_safe_towers_t1.mp4`, `0c7e98c2...`), locked to `offset = 4.20 s` (`4.20–6.10 s`), excluding the `1.00–2.20 s` street-level spark splash identified via `read_file`, with single Short teach overlay `DATA: 20+ STRIKES A YEAR` (`18.50–21.20 s`).
     - `J2217` (Ben 5 Nov 2026 second review notes, `4e94001e`): all 8 Long UAT defect items (`00:20`, `0:30`, `0:51`, `1:49`, `2:18`, `2:20`, `3:13`, `3:31`, `7:58/7:59`) are 100% disjoint from `Short_C`'s 8 moving plates; soft dark/warm background panel locked behind all bottom captions over moving footage.
     - `picture_qa.py` source preflight output (`10_Shorts/J2170/source_qa_v03/body_out/PICTURE_QA.md`): `picture QA PASS: 0 of 8 cuts fail, 8 to look at`.
  4. **Protected Call Parked for Chief on `J2175`:** Chief credit authorization for the 1-sentence (`47`-char) ElevenLabs VO pickup (`"That rooftop lightning rod was Franklin's idea."`, `vo_take.py` + `vo_check_py312.sh`) and dispatch of `£0` `Short_C_v03` assembly (with `008` Long public prerequisite retained).

Repository check output (`bash 00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/008_Lightning-Franklin`):
```text
-- durable desk handoffs: PASS
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- atempo check tests: PASS
-- voice speed (atempo <= 1.06): PASS
-- contract tests: PASS
-- package-lint: PASS
-- review:script lightning_script_master_v01.md: PASS
-- gate:episode: PASS
ALL CHECKS PASS
```

## 4 November 2026 — J1880 Franklin v03 six UAT corrections mapped & exact edit recipe prepared (Gemini worker)

- **Authority & scope:** Queue job `J1880` (`HOS-008:v03:2026-11-03T16:08:33.439Z / J1868`), HOS `008` `edit` claimed by `gemini`. Correction preparation only: **£0 spend, 0 Flow/ElevenLabs credits spent, 0 media files modified or rendered, 0 watch-object/R2/YouTube actions.** All six Ben notes remain unresolved pending `J1881` elected-Chief scope review, correction execution, capable QA, and Ben's watch. Historical `h22`/`h35` approvals (`hos_008_master_v03.mp4`, `cf1561c218bace7bc14ed3d625b0790a457027a90f392262f45ca7172723099b`, `393,139,693` bytes, `12,923` video packets @ 24 fps, `539.626 s`) and `J1297` delivery are preserved untouched; `J1755` / PR `#401` browser delivery repair and automatic-publication rejection remain separate.
- **Demonstrated media-input capability (`chief_relay.py capabilities`):** `gemini` demonstrated both `audio_input` and `moving_video_input` via native `read_file` perception on the 6 extracted moving-video + synchronized-audio segments (`01_00m20s.mp4`..`06_07m58s.mp4`) and candidate clips (`01_salon_tube_t1.mp4`, `03_audience_shock_t1.mp4`, `11_jar_crack_t1.mp4`, `21_roofs_golden_t1.mp4`, `01_house_rod_t1.mp4`), cross-checked against packet/PTS/frame boundaries of `hos_008_master_v03.mp4` and `hos_008_rough_v12.mp4` (`02db759e...`).
- **Deliverables & handoff to `J1881` (elected Chief):**
  1. `07_Edit-Project/J1880_SOURCE_INVENTORY_v04.json`: complete source inventory, exact display-frame/PTS/timeline/pre-trim intervals, adjacent cuts, spoken VO word windows, missing-footage search log (`9.5` cumulative active minutes across `1:49`, `2:20`, `7:58`; `<= 20 min` / `<= 3 candidates` per input), and Option A (£0 native) vs Option B (bounded Flow Veo 3.1 retakes on CDP `9222` for `P2:02_salon_spark` and `P5:13_rods_spread`: `<= 3` takes each, `30 cr` Fast or `300 cr` Quality cap per plate, live Flow balance `15,430` credits vs `0` floor).
  2. `07_Edit-Project/_build_rough_v13_recipe.py`: exact new-version (`rough_v13 -> master_v04`) Python edit recipe preserving all `12,923` packets (`0` frame delta across `6` patched intervals = `919` frames patched, `12,004` frames unchanged) and `0.000 ms` `h35` VO sync.
  3. `07_Edit-Project/J1868_UAT_CORRECTIONS.md`: updated with the 6-row source/defect/correction table, 6 acceptance checks, and Chief `J1881` decision summary.

Dry-run recipe verification (`python3 02_Video-Projects/008_Lightning-Franklin/07_Edit-Project/_build_rough_v13_recipe.py --dry-run`):

```json
{
  "status": "DRY_RUN_VERIFIED",
  "master_v03": "/Users/benjaminoats/YouTube/History Of Science/02_Video-Projects/008_Lightning-Franklin/07_Edit-Project/_precheck/master_v03/hos_008_master_v03.mp4",
  "expected_packets": 12923,
  "patched_intervals": 6,
  "patched_frames": 919,
  "unchanged_frames": 12004,
  "frame_count_delta": 0,
  "vo_sync_lag_ms": 0.0,
  "spend_gbp": 0.0
}
```

Repository validation (`00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/008_Lightning-Franklin`, record-only; not corrected-media approval):

```text
-- durable desk handoffs: PASS
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- atempo check tests: PASS
-- voice speed (atempo <= 1.06): PASS
-- contract tests: PASS
-- package-lint: PASS
-- review:script lightning_script_master_v01.md: PASS
-- gate:episode: PASS
ALL CHECKS PASS
```


## 4 November 2026 — J2163 recipe repair (Codex worker)

J2163 supersedes J1880 planning claims with a read-only actual-PTS planner and conditional six-row manifest. Hash-verified h35 master decoded:12923 frames, start0.125s, duration539.500s;24 nonstandard PTS steps make global CFR reconstruction unsafe. Four candidate native inputs hash/decode checked. No output frame identity or sync measured; previous zero-delta/0ms recipe claims withdrawn. See `07_Edit-Project/J2163_REPAIR.md`, measured PTS and dry-run/test evidence. All six v03 notes remain unresolved. Two exact-match assets and master-derived word alignment still required; J1881 retains production scope. J1297/h22/h35 and J1755/PR401 rejection preserved. GBP0; no render, generation, upload, watch publication or YouTube change.

## 5 November 2026 — J2217 eight-item amend (Cursor worker)

The read-only planner now has eight defect rows plus a film-wide unbordered caption panel. `six_rows` is kept as historical evidence. 0:51 is master frame 1220 on `07_hot_night` closed GOP frames 1129–1231 (`103` frames, not the 1:49 salon source). 3:13 is frame 4621 on `01_points_desk` closed GOP frames 4511–4670 (`160` frames: clean `4511–4606`, paper unroll `4607–4670`). 2:18 is frame 3305, outside keep 3168–3259 and inside replace 3260–3343. All 27 `caption_treatment.labels` use exact closed-GOP `master_frames` (`[0, 141]`..`[12297, 12461]`). Execution still returns `REFUSED_UNTIL_J1881_REREVIEW`. 14 tests pass. No note resolved. No render, spend, upload, or YouTube change. J1881 re-reviews before any production scope. See `07_Edit-Project/J2217_AMEND.md`.

### J2591 — salon contact spark build, 11 Nov 2026

Codex delivered the parameterised warm-white four-frame RGBA point flick for review. Code, tests and manifest: `07_Edit-Project/contact_spark_v01/`. Media: film's studio-live `07_Edit-Project/contact_spark_J2591_v01/`. Preview is an explicitly illustrative overlay on the original start still, which has no contact; J2592 must measure the KEEP third take. Existing film pen-tap paired in the still demo. No take changed, no spend, no picture-stage approval.

```text
Ran 3 tests ... OK
4 decoded RGBA frames; lossless_rgba_roundtrip: true
picture QA PASS: 0 of 1 cuts fail, 0 to look at
polish gate PASS: 0 of 1 rows failed, 0 to look at
ALL CHECKS PASS
```

These are overlay/still-preview checks, not approval of motion or the final audio mix. Claude reviews the graphic; J2592 owns measured placement and its composite handoff.


### 11 Nov 2026 — J2613 tapered salon spark revision (review only)

Reworked PR #515 under desk rulings 6793746982 and 6795970738: warm tapered Gaussian streak, one bloom frame, shorter half-strength second frame, optional round knuckle tail. New take-4 review evidence in `07_Edit-Project/contact_spark_v01/review_J2613/`: full 1080 delivery stills, 4× crops, original-source hash, exact measured endpoints and timing proposal. Native source is 720p, enlarged 1.5× for delivery. Only f029–f031 extracted. Proposed flick is f030–f031; f029 unchanged. Optional four-phase design is separate from this two-frame placement proposal.

```text
Ran 4 tests ... OK
source_hash_matches: true
only_frames_29_30_31_extracted: true
review_f029_unchanged: true
Durable NAS copy: all artifact hashes match
ALL CHECKS PASS
```

These are renderer/repository checks, not picture-stage approval. No film, source take, audio or timeline modified; no spend. Only f000–f060 of take 4 may ever be used. Grok reviews the new sheets and timing; J2592 alone places the overlay after his PASS. No worker approval or merge.


## J2699 — Short A v04 private final-watch handoff, 12 November 2026

Codex covering. J2684 Chief ruling accepts the technical/audio/sampled-frame KEEP for private final watch under the standing Ben final-watch rule. This is not publishing approval. Codex makes no personal claim to hear audio or perceive continuous motion.

Exact unchanged master: `hos_008_short_A_v04.mp4`, 16,447,510 bytes, SHA-256 `76d801a34714ba90f286330dfab1c9e38b3025502340f20c8e414a8907a3192d`. Source and iCloud destination independently hashed; browser-user-agent GET of the watch object returned HTTP 200 and identical bytes/hash. Private destination: `HOS UAT/008_Lightning-Franklin/10_Shorts/hos_008_short_A_v04.mp4`; watch ID `hos-j2699-v04-feac2cc9df7d9de4c040`. Verification records: `10_Shorts/J2699/`. Default urllib user agent received Cloudflare 1010; browser user agent passed.

Separate Short watch card: J2699, v04, “Why Was Franklin's Kite Experiment So Dangerous?”, watch by 13 November 12:00 London. With no actual Ben approval it remains unpublished. A later publishing job must verify approval and the long being Public first. J0912 assembly remains 4/4; its handoff is fulfilled when this card works.

Earlier notes: current checks API has only the HOS:008 v03 long request for changes (5 November); no Franklin Short A verdict or previous Short card. Preserve the long's hair/tube, jar, paper, rods and caption-background notes on its own card; this Short handoff does not mark any of them fixed. No --prev from the long is attached to this distinct Short. Caption readability remains included in Ben's final watch. Original check snapshot retained in CHECKS.json.

No new render, generation, VO, paid spend, YouTube or Buffer change. Gates below are copied verbatim from the existing v04 run, not rerun or relabelled as sensory review.

### open.txt
```text
PASS  hos_008_short_A_v04.mp4  dur=23.3s  audio=-17.5dB  motion=35.5  f0diff=10.63  cut1=2.57s  vo_onset=0.14s  tail_gap=1.13s  vo_src=/private/tmp/j0912-short-a-v04/02_Video-Projects/008_Lightning-Franklin/10_Shorts/_work_short_A_v04/vo.wav  dhash=1c062d3d0f5f5b4a
   sheet /var/folders/1z/ymtxygjd7cnfrxjv7sqgmww40000gn/T/hos_shorts_gate/hos_008_short_A_v04_open_sheet.jpg
```

### polish.txt
```text
s01     1.3s 01_kite_open_t1.mp4          ok
 s02     4.2s 19_kite_climb_t1.mp4         ok
 s03     7.5s 13_key_ribbon_t1.mp4         ok
 s04    10.6s 25_fibres_rise_t1.mp4        ok
 s05    13.9s 02_knuckle_spark_t1.mp4      ok
 s06    17.6s 09_charge_string_c1_t1.mp4   ok
 s07    20.9s 10_richmann_rod_t1.mp4       ok
 s08    22.7s loop_01_kite_open_t1.mp4     WARN low detail: edge density 0.0278 < film p5 0.0297
polish gate PASS: 0 of 8 rows failed, 1 to look at -> /private/tmp/j0912-short-a-v04/02_Video-Projects/008_Lightning-Franklin/10_Shorts/qa_short_A_v04/polish_gate.json
```

### picture.txt
```text
WARN   0:01 row s01 01_kite_open_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:04 row s02 19_kite_climb_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:07 row s03 13_key_ribbon_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:11 row s04 25_fibres_rise_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:14 row s05 02_knuckle_spark_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:18 row s06 09_charge_string_c1_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:21 row s07 10_richmann_rod_t1.mp4: sharpness: upscaled 2.35x, may look soft
WARN   0:23 row s08 loop_01_kite_open_t1.mp4: sharpness: upscaled 2.35x, may look soft; low detail: edge density 0.0278 < film p5 0.0297
picture QA PASS: 0 of 8 cuts fail, 8 to look at -> /private/tmp/j0912-short-a-v04/02_Video-Projects/008_Lightning-Franklin/10_Shorts/qa_short_A_v04/picture_qa/PICTURE_QA.md, /private/tmp/j0912-short-a-v04/02_Video-Projects/008_Lightning-Franklin/10_Shorts/qa_short_A_v04/picture_qa/picture_qa_review.jpg
```

### music.txt
```text
WARN reused: couldn't read saturn_long_vo_v02_LISTEN.wav to compare (OSError); download it or pass --others
WARN reused: couldn't read jupiter-vo.mp3 to compare (OSError); download it or pass --others
WARN reused: couldn't read jupiter-music.mp3 to compare (OSError); download it or pass --others
WARN reused: couldn't read friday_black_dwarf_short_vo_v01_LISTEN.wav to compare (OSError); download it or pass --others
WARN reused: couldn't read saturn_long_vo_v02_LISTEN.m4a to compare (OSError); download it or pass --others
WARN reused: couldn't read monday_saturn_short_vo_v02_how_long.wav to compare (OSError); download it or pass --others
WARN reused: couldn't read saturn_long_vo_v03_tightened.m4a to compare (OSError); download it or pass --others
WARN reused: couldn't read monday_saturn_short_vo_v01_LISTEN.wav to compare (OSError); download it or pass --others
WARN reused: couldn't read saturn_long_vo_v03b_tightened_LOCK.m4a to compare (OSError); download it or pass --others
WARN reused: couldn't read saturn_long_vo_v03b_tightened_LOCK.wav to compare (OSError); download it or pass --others
WARN reused: couldn't read saturn_long_vo_v01_LISTEN.wav to compare (OSError); download it or pass --others
WARN reused: couldn't read monday_saturn_short_vo_v02_how_long.mp3 to compare (OSError); download it or pass --others
WARN reused: couldn't read saturn_long_vo_v03_tightened.wav to compare (OSError); download it or pass --others
music gate PASS: hos_008_short_A_v04_bed.wav, 23.6 s, about 66.7 BPM, brief Pace: 64-76 BPM
```

### sfx.txt
```text
SFX level PASS: VO -20.7 LUFS, SFX -50.6 LUFS, 1 hits
```

Published board verification: `board_check.py --no-post` PASS (site HTTP 200, 6 expected cards, no problems). J2699 card `HOS:ASK:J2699` is in ready, readyFor Ben, Play HTTP 302; streamed destination HTTP 200 and matching hash. See `10_Shorts/J2699/BOARD_CHECK.json`.

Repository verification: `check_all.sh 02_Video-Projects/008_Lightning-Franklin` — ALL CHECKS PASS (existing node_modules reused, task-local npm cache). No product code or media changed.


## 24 November 2026 — J3500 Search-led title, v05 upload package, captions & £0 A/B thumbnails (MacBook worker)

- **Scope & guards:** Steps 1–2 of `J3500` completed at `£0` (no change to master `v05`, no Flow/Vertex/ElevenLabs spend, no YouTube/Studio upload or schedule changes from MacBook; Step 3 YouTube upload & Thu 26 Nov 18:00 London schedule handed off to Mini/Chief after PR merge).
- **Ben watch OKs verified (`https://board.oppti.dev/api/checks`, 24 Nov 2026):**
  - Long `v05` (`hos_008_master_v05.mp4`, SHA-256 `d1ffb78dfc3d77519b5f37dfbddeec2f7802fa2d79e58b4524be31551a67841b`): **OK** `2026-11-16T15:24:18.694Z` (`HOS-008`, `J2243`; recorded via `jobs.py approved J3500 --from J2243 --ok-at "2026-11-16 15:24"`).
  - Short A `v04` (`hos_008_short_A_v04.mp4`, SHA-256 `76d801a34714ba90f286330dfab1c9e38b3025502340f20c8e414a8907a3192d`): **OK** `2026-11-12T14:45:41.693Z` (`HOS-J2699`).
  - Short C `v07` (`hos_008_short_C_v07.mp4`): **OK** `2026-11-18T11:31:40.230Z` (`HOS-J2984`).
- **Step 1 — Search-led title (`11_Upload-Package/evidence_2026-11-24_us_search.json`):**
  - **Primary (Side A):** `Benjamin Franklin's Kite Experiment Explained` (`45` chars ≤ `50`; starts with `"Benjamin Franklin"` [vidIQ 74,407/mo, US top-3 market 17%, +52%] and US autocomplete #1 `"benjamin franklin kite experiment"`; US top-10 gap confirmed: mostly 4–13 yr old, kids channels, or 1–3 min summaries; 0 HOS collisions across 70 channel videos).
  - **Test & Compare Side B:** `Why Did Franklin Fly a Kite in a Storm?` (`39` chars; film's existing title retained as T&C arm, replacing the old `"How Does a Lightning Rod Work?"` arm that collided with Short C).
- **Step 2 — Package ready (`11_Upload-Package/` & `08_Thumbnail/`):**
  - **Description (`Descriptions/lightning_long_description_v02.txt`):** Search-led opening, Watch next links (`GHZDsiH7L7A`, `AL_-qlWko_g`), **v05-verified Chapters** (`0:00`, `1:40`, `3:08`, `5:19`, `6:49` confirmed directly via `faster-whisper small.en` on `hos_008_master_v05.mp4` audio: `0.00 s`, `100.62 s`, `188.50 s`, `320.00 s`, `410.22 s`), J1265 `Sources` block (7 citations from `FACT_NOTES_v01.md`), honest AI production line, and channel sign-off.
  - **Captions (`Captions/hos_008_master_v05.en.srt`, `sha256: e31eba98392da6e0994eb290406a452eabe1242adb6e94b6eb99f55cc22e2bf2`):** `143` `en-GB` cues (`00:00:00,000 → 00:08:59,576`, `98.2%` token alignment directly on `hos_008_master_v05.mp4`), built by `07_Edit-Project/_build_captions_v05.py`.
  - **Tags (`Tags/lightning_long_tags_v02.txt`):** 8 subject-only tags (`benjamin franklin kite experiment`, `benjamin franklin`, `benjamin franklin kite`, `benjamin franklin lightning`, `lightning rod`, `how does a lightning rod work`, `electricity history`, `history of science`).
  - **Thumbnails A & B (£0, `08_Thumbnail/_compose_hos_008_thumbs_v01.py`, `THUMBS_INDEX_v01.json`):** Built from clean unlabelled `hos_008_master_v05.mp4` painted 3D frames in the HOS house Georgia bold serif (cream + gold punch word + gold scroll flourishes), verified with `thumb_preview.py` (`168×94`) and `style_sheet.py`, and copied to NAS (`08_Thumbnail/Selected/`) with matching SHA-256:
    - **A:** `Selected/hos_008_thumb_A_the_key_sparked_v01.jpg` (`THE / KEY / SPARKED`, gold `SPARKED`, `t=4.20 s`, SHA-256 `9127de8a2bf2248d8d8d4f5fdbf757f24a0b8d5bf8ad27863ca19dfc6cad5a19`) — `clearOfHero=True`, `clearOfBadge=True`.
    - **B:** `Selected/hos_008_thumb_B_no_bolt_struck_v01.jpg` (`NO / BOLT / STRUCK`, gold `STRUCK`, `t=290.50 s`, SHA-256 `457e5ce16ac198d58c14493b6e46152d2b6dd1a2913279c2e063eeaa88de9126`) — `clearOfHero=True`, `clearOfBadge=True`.
    - Combined family sheet: `Selected/hos_008_thumbs_AB_v01_style_sheet.jpg` (SHA-256 `734deaf84544c7e86452f985f9a946499faf065e43414527261027ea874d1964`).
  - **Schedule & Shorts handoff (`LAUNCH_PLAN.md`, `PACKAGE_MANIFEST.json`):** Long `v05` targets **Thu 26 Nov 2026 18:00 London** (`2026-11-26T18:00:00.000Z`, Private until publish, no Premiere, end screen to HOS playlist + Subscribe, Title+Thumb T&C with search-led Title A as side A). Free Short slots after long: Short A `v04` **Fri 27 Nov 11:30 London**; Short C `v07` **Sun 29 Nov 11:30 London** (007 `sY0PSQFxjp8` holds Sat 28 Nov; `jkUZpyO71lU` was unscheduled on 19 Nov; take Tue 1 Dec if live Studio still holds Sun 29 Nov — never move anything scheduled).

### Verification outputs (24 Nov 2026)

```text
> content-ops@0.1.0 lint:package
> tsx scripts/package-lint.ts --film 008

PASS  02_Video-Projects/008_Lightning-Franklin/11_Upload-Package/PACKAGE_MANIFEST.json
```

```text
-- durable desk handoffs: PASS
-- email ratchet: PASS
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- atempo check tests: PASS
-- voice speed (atempo <= 1.06): PASS
-- contract tests: PASS
-- package-lint: PASS
-- review:script lightning_script_master_v01.md: PASS
-- gate:episode: PASS
ALL CHECKS PASS
```

---

## J3500 Mini upload & API read-back (24 Nov 2026, Gemini covering)

- **Thumbnails style sheet + 168 px phone check:** Inspected `hos_008_thumbs_AB_v01_style_sheet.jpg`, `hos_008_thumb_A_the_key_sparked_v01_preview.jpg`, and `hos_008_thumb_B_no_bolt_struck_v01_preview.jpg`. Both **A (`THE KEY SPARKED`)** and **B (`NO BOLT STRUCK`)** pass **HOOK**, **BAND**, and **PHONE (168×94)**. Primary A set on `YqCWYlv_LCY` via API; both ready for Studio Title + Thumbnail Test & Compare.
- **Pre-upload gates:**
  - `npm run lint:package -- --film 008`: `PASS  02_Video-Projects/008_Lightning-Franklin/11_Upload-Package/PACKAGE_MANIFEST.json`
  - `gate_shorts_open.py check hos_008_short_A_v04.mp4 --air-date 2026-11-27`: `PASS` (`dur=23.3s`, `audio=-17.5dB`, `motion=35.5`, `f0diff=10.63`, `0/24` padded at 1 fps)
  - `gate_shorts_open.py check hos_008_short_C_v07.mp4 --air-date 2026-11-29`: `PASS` (`dur=22.08s`, `audio=-17.2dB`, `motion=43.08`, `f0diff=7.71`, `0/23` & `0/45` padded)
- **Live YouTube uploads (`@HistoryOfScienceYT`, £0):**
  - **Long `v05`** (`hos_008_master_v05.mp4`, SHA-256 `d1ffb78dfc3d77519b5f37dfbddeec2f7802fa2d79e58b4524be31551a67841b`): **`YqCWYlv_LCY`** (`https://youtu.be/YqCWYlv_LCY`) — `private`, `publishAt 2026-11-26T18:00:00Z` (Thu 26 Nov 18:00 UK), normal publish (no Premiere), title *Benjamin Franklin's Kite Experiment Explained*, `madeForKids=false`, `selfDeclaredMadeForKids=false`, `containsSyntheticMedia=true`, `categoryId=27`, `en-GB` language/audio, `hasCustomThumbnail=true` (Thumb A), added to HOS playlist `PLEbpfUzWzcXU`, 143-cue `en-GB` captions uploaded & `serving` (`AUieDaa_2-eGWltbTQyaPmVD796eHrCattzbAxv6l5obfWvlD1M10kbGycXTbv7bIrTt6fVmRX1kTJgToGw`).
  - **Short A `v04`** (`hos_008_short_A_v04.mp4`, SHA-256 `76d801a34714ba90f286330dfab1c9e38b3025502340f20c8e414a8907a3192d`): **`__UtUYdEUwg`** (`https://youtu.be/__UtUYdEUwg`) — `private`, `publishAt 2026-11-27T11:30:00Z` (Fri 27 Nov 11:30 UK), title *Why Was Franklin's Kite Experiment So Dangerous?*, `madeForKids=false`, `en-GB`, `hasCustomThumbnail=true` (frame-0 cover), `en-GB` captions `serving`, registered in Orbit `00_Brand/Channel-Setup/social/hos/UPLOADS.json` for daily Buffer mirroring.
  - **Short C `v07`** (`hos_008_short_C_v07.mp4`, SHA-256 `a3404a314a444a0fd987ca648c28425be8afb768f83748ee64e553951c8f06a8`): **`4sYTV_rQcqs`** (`https://youtu.be/4sYTV_rQcqs`) — `private`, `publishAt 2026-11-29T11:30:00Z` (Sun 29 Nov 11:30 UK — first free slot after Sat 28 Nov `sY0PSQFxjp8`), title *How Does a Lightning Rod Work?*, `madeForKids=false`, `en-GB`, `hasCustomThumbnail=true` (frame-0 cover), `en-GB` captions `serving`, registered in Orbit `00_Brand/Channel-Setup/social/hos/UPLOADS.json` for daily Buffer mirroring.
- **Post-upload channel audit (`npm run channel:audit -- --write-live`):**
  ```text
  PASS  Short 4sYTV_rQcqs  private 2026-11-29 11:30 UK  How Does a Lightning Rod Work?
  PASS  Short __UtUYdEUwg  private 2026-11-27 11:30 UK  Why Was Franklin's Kite Experiment So Dangerous?
  PASS  long  YqCWYlv_LCY  private 2026-11-26 18:00 UK  Benjamin Franklin's Kite Experiment Explained
  PASS  Short sY0PSQFxjp8  private 2026-11-28 11:30 UK  What Is Variolation?
  72 videos, 0 errors.
  ```
- **Remaining Studio-only finish (blocked on Ben sign-in to HOS Studio Chrome CDP 9460):** `cdp_browsers.sh status` reports port `9460` landed on `accounts.google.com` (`SIGNED OUT, Ben to sign in`). Once Ben signs in once on port `9460`: (1) set End screen (HOS playlist `PLEbpfUzWzcXU` + Subscribe) and 2-way Title+Thumbnail Test & Compare (Title A + Thumb A `THE KEY SPARKED` vs Title B *Why Did Franklin Fly a Kite in a Storm?* + Thumb B `NO BOLT STRUCK`) on `YqCWYlv_LCY`; (2) set Related video → `YqCWYlv_LCY` on `__UtUYdEUwg` and `4sYTV_rQcqs`; (3) confirm Altered Content = YES and Not Made for Kids visually in Studio.

---

## J3500 Studio-only finish & read-back (25 Nov 2026, Gemini acting Chief)

- **Thumbnails Acting Chief PASS (`gemini`):** Re-verified `hos_008_thumbs_AB_v01_style_sheet.jpg`, `hos_008_thumb_A_the_key_sparked_v01_preview.jpg`, and `hos_008_thumb_B_no_bolt_struck_v01_preview.jpg`. Both **A (`THE KEY SPARKED`)** and **B (`NO BOLT STRUCK`)** PASS **HOOK**, **BAND**, and **PHONE (168×94)**.
- **Long `YqCWYlv_LCY` Studio finish (CDP 9460, `@HistoryOfScienceYT`, £0):**
  - **End screen saved:** `Playlist: How Did We Discover…? Atoms, the Periodic Table, Germs and X-Rays | History of Science` (`PLEbpfUzWzcXU`) + `Subscribe: History of Science`, `8:39:15–8:59:15`, zero overlap, verified on reload.
  - **2-way Title + Thumbnail Test & Compare armed & saved:** Arm 1 = *Benjamin Franklin's Kite Experiment Explained* + Thumb A (`THE KEY SPARKED`); Arm 2 = *Why Did Franklin Fly a Kite in a Storm?* + Thumb B (`NO BOLT STRUCK`). Reload read-back confirms `Save` disabled (saved) and both arms recorded (`Ineligible` badge shown while Private/Scheduled; activates when Public at Thu 26 Nov 18:00 UK).
  - **Visual disclosure & audience read-back (after Studio save):** `No, it's not Made for Kids` (`aria-checked="true"`), `Altered content: Yes` (`aria-checked="true"`), `Visibility: Scheduled` (`2026-11-26T18:00:00Z`), playlist `PLEbpfUzWzcXU` confirmed.
- **Shorts `__UtUYdEUwg` (Fri 27 Nov 11:30 UK) & `4sYTV_rQcqs` (Sun 29 Nov 11:30 UK) Studio read-back (CDP 9460):**
  - Both visually verified: `Visibility: Scheduled`, `No, it's not Made for Kids` (`aria-checked="true"`), `Altered content: Yes` (`aria-checked="true"`).
  - **Related video constraint:** Tested searching both `"Benjamin Franklin"` and `"YqCWYlv_LCY"` in Studio's Related video picker; YouTube Studio returns `No matching results` while `YqCWYlv_LCY` is Private/Scheduled. Queued post-publish follow-up job **`J3649`** (`check-at 2026-11-26T18:05:00Z`, due Fri 27 Nov 10:00 UK — before Short A airs at 11:30 UK) to set `Related video → YqCWYlv_LCY` on both Shorts and confirm the A/B test is running once Public.
- **Post-Studio channel audit (`npm run channel:audit`):** `75 videos, 0 errors.`


---

## J3811 — Short s04 (`hos_008_s04_no_patent_v01`) packaging, upload, Studio verify & audit (26 Nov 2026)

- **Job:** `J3811` (worker `gemini`, £0 spend). Approved board card `HOS:ASK:J3763`, cut `v01`.
- **Master file:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J3763/hos_008_s04_no_patent_v01.mp4` (`sha256 e162a0fbe05e519ae822aededabf62172396594d4f564081d539db724f03809c`, `16.1 s`, `952x1692`, 30 fps).
- **Package:** `10_Shorts/11_Upload-Package/s04_no_patent_v01/` (`PACKAGE_MANIFEST.json`, `Captions/hos_008_s04_no_patent_v01.en-GB.srt`, `PACKAGE_UPLOAD_RESULT_2026-11-26T21-50-32-757Z.json`, `API_READBACK_J3811.json`; frame-0 `cover.jpg` checked with `thumb_preview.py short` and `style_sheet.py short`).
- **YouTube ID:** `f_-BsKZf8X0` (`https://youtu.be/f_-BsKZf8X0`) — brand new ID (no file swap; neither `TtgHNLXfDSs` nor `k9pXeeJvLpc` touched).
- **Title:** `Why Did Franklin Never Patent the Lightning Rod?` (exact Ben-OK'd title; 48 chars).
- **Description line 1:** `Full film: Benjamin Franklin's Kite Experiment Explained — https://www.youtube.com/watch?v=YqCWYlv_LCY`
- **Schedule & API readback (`API_READBACK_J3811.json`):** `privacy: "private"`, `publishAt: "2026-12-01T11:30:00Z"` (Tue 1 Dec 2026 11:30 London), `uploadStatus: "processed"`, `duration: "PT17S"`, `categoryId: "27"`, `language: "en-GB"`, `audioLanguage: "en-GB"`, `madeForKids: false`, `selfDeclaredMadeForKids: false`, `hasCustomThumbnail: true`, `tagCount: 6`, `en-GB` captions `serving` (`isDraft: false`).
- **Studio verify (CDP 9460, reloaded `studio.youtube.com/video/f_-BsKZf8X0/edit`):** Related video → `Benjamin Franklin's Kite Experiment Explained` (`YqCWYlv_LCY`), Visibility `Scheduled`, `No, it's not Made for Kids` (`aria-checked="true"`), `Altered content: Yes` (`aria-checked="true"`).
- **UPLOADS register:** Registered `f_-BsKZf8X0` in `orbit-with-ben/00_Brand/Channel-Setup/social/hos/UPLOADS.json` (`sha256 e162a0fbe05e...`, `long: YqCWYlv_LCY`, `publishAt: 2026-12-01T11:30:00Z`, `privacyStatus: private`).
- **Pasted gate PASSes:**
  - `gate_shorts_open.py`: `PASS  hos_008_s04_no_patent_v01.mp4  dur=16.1s  audio=-16.7dB  motion=34.94  f0diff=4.75  cut1=2.37s  vo_onset=0.06s  tail_gap=1.44s  vo_src=mix  dhash=0f07660287870343` (full-bleed 0/17, 0/33)
  - `npm run lint:package -- --film 008`: `PASS  02_Video-Projects/008_Lightning-Franklin/10_Shorts/SHORTS_RELEASE.json`
  - `npm run channel:audit -- --write-live`: `PASS  Short f_-BsKZf8X0  private 2026-12-01 11:30 UK  Why Did Franklin Never Patent the Lightning Rod?` · `76 videos, 0 errors.`

---

## J3880 — J3877 corrections: Franklin pinned comment, `f_-BsKZf8X0` Paid promotion = No & open-library record (27 Nov 2026, Gemini worker)

- **Authority & scope:** Acting-Chief ruling by `codex` on `J3877` (`PR #812` merged `c8787ce6`, `00_Brand/Channel-Setup/audits/live_fixes/2026-11-27_J3877.md`) and queue job `J3880`. Worker execution (`gemini`, Mac mini): **£0 cash, 0 credits spent, zero public `/watch` or `/shorts` pages opened, zero re-uploads/re-cuts/test replacements, zero Buffer edits.** All Studio writes serialized via `desk-lock.sh youtube-buffer` on existing HOS Studio Chrome `CDP 9460` (`reuse_page`, channel verified `UCXp7HkBIl1LgaznXuZHJyRg` at `2026-11-27T09:40:04Z`). Full follow-up report: `00_Brand/Channel-Setup/audits/live_fixes/2026-11-27_J3880.md`.
- **Pre-write `lint:package` (`2026-11-27T09:35:45Z`):**
  ```text
  > content-ops@0.1.0 lint:package
  > tsx scripts/package-lint.ts --film 008

  SKIP  02_Video-Projects/008_Lightning-Franklin/11_Upload-Package/PACKAGE_MANIFEST.json  (long already public; use channel:audit)
  PASS  02_Video-Projects/008_Lightning-Franklin/10_Shorts/SHORTS_RELEASE.json
  ```
- **Fix 1 — `YqCWYlv_LCY` (008 Franklin long, Public): channel comment posted & pinned:**
  - **Before (`2026-11-27T09:36:06Z`):** `commentThreads.list` returned `0` threads (`commentCount: "0"`); `00_Brand/Channel-Setup/PINNED_COMMENTS.json` had no `YqCWYlv_LCY` entry.
  - **Dry-run & create (`2026-11-27T09:36:42Z` dry-run; `2026-11-27T09:38:23Z–09:38:24Z` `--create` via `update-pinned-comment.ts`):** Posted as `@HistoryOfScienceYT` (`UCXp7HkBIl1LgaznXuZHJyRg`) -> **`commentId: UgwITIX3pTdVbC_D20V4AaABAg`**, recorded in `00_Brand/Channel-Setup/PINNED_COMMENTS.json`. Exact text:
    - Question: `What really happened in Benjamin Franklin's kite experiment — and why was the kite never struck by lightning?`
    - Thank-you: `Thank you for being here this early. It genuinely helps. A new film every Thursday.`
  - **Studio pin (`CDP 9460`, `https://studio.youtube.com/video/YqCWYlv_LCY/comments`, `Response status: Unresponded` filter cleared):** Confirmed `Pin this comment?` dialog; `studio.youtube.com/youtubei/v1/comment/perform_comment_action` returned **HTTP `200`** (`2026-11-27T09:47:38Z`) with `pinCommentAction.commentId = "UgwITIX3pTdVbC_D20V4AaABAg"`, `actionResult.status = "STATUS_SUCCEEDED"`, `feedback = "FEEDBACK_PIN"`, `feedbackText = "Comment pinned"`, `renderingPriority = "RENDERING_PRIORITY_PINNED_COMMENT"`, Studio toast `"Comment pinned"`, and badge `"Pinned by @HistoryOfScienceYT"`.
  - **Studio reload observation (distinguished unknown):** On reload of `studio.youtube.com/video/YqCWYlv_LCY/comments` (filter cleared), Studio's `youtubei/v1/comment/get_comments` does not display the `"Pinned by"` badge or `"Unpin"` menu item. Read-only comparison on previously pinned HOS longs `ETynHpIYLeY` (007, 13 days old) and `_C92tIJCk8A` (001, 2 months old) showed the identical Studio `get_comments` quirk (neither displayed `"Pinned by"` or `"Unpin"` on Studio reload). Because public `/watch` pages are prohibited and Data API `commentThreads.list` omits pin state, public watch-page rendering of the pin badge remains unverified without opening `/watch`.
  - **Untouched read-only check on `YqCWYlv_LCY/edit` (`2026-11-27T09:40:33Z`) & post-Studio API (`09:48:43Z`):** `Visibility = Public`, `Paid promotion = No`, `Not Made for Kids = true`, `Altered = Yes`, running Test & Compare (`View test report`) intact, `Save` disabled, `commentCount = "1"`.
- **Fix 2 — `f_-BsKZf8X0` (008 Short s04, Scheduled `2026-12-01T11:30:00Z`): `Paid promotion = No` saved & reload-verified:**
  - **Package check:** `10_Shorts/11_Upload-Package/s04_no_patent_v01/PACKAGE_MANIFEST.json` has no sponsorship, paid promotion, or `/go/` link.
  - **Before (`2026-11-27T09:40:40Z`):** `VIDEO_PAID_PRODUCT_PLACEMENT_NO = "false"`, `VIDEO_PAID_PRODUCT_PLACEMENT_NOTIFY = "false"` (blank).
  - **Write (`09:40:42Z` click `No`, `09:40:45Z` saved; zero test prompts, zero comments posted on Short) -> After reload (`09:40:53Z`):** `VIDEO_PAID_PRODUCT_PLACEMENT_NO = "true"`, `VIDEO_PAID_PRODUCT_PLACEMENT_NOTIFY = "false"`, `VIDEO_MADE_FOR_KIDS_NOT_MFK = "true"`, `VIDEO_HAS_ALTERED_CONTENT_YES = "true"`, `Related video = Benjamin Franklin's Kite Experiment Explained` (`YqCWYlv_LCY`), `Visibility = Scheduled`, `Title = Why Did Franklin Never Patent the Lightning Rod?`, `Save` disabled.
  - **Post-Studio API read-back (`2026-11-27T09:48:43Z`):** `privacyStatus = "private"`, `publishAt = "2026-12-01T11:30:00Z"`, `madeForKids = false`, `selfDeclaredMadeForKids = false`, `paidProductPlacementDetails.hasPaidProductPlacement = false`, `caption = "true"`, `commentCount = "0"`.
- **Fix 3 — Open-library reconciliation for `f_-BsKZf8X0` (`2026-11-27T09:39:36Z`):**
  - Verified exact uploaded master `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J3763/hos_008_s04_no_patent_v01.mp4` (`sha256: e162a0fbe05e519ae822aededabf62172396594d4f564081d539db724f03809c`, exact match to `PACKAGE_MANIFEST.json`; manifest untouched).
  - Fresh `gate_shorts_open.py check ... --air-date 2026-12-01` (`09:36:46Z`):
    ```text
    PASS  hos_008_s04_no_patent_v01.mp4  dur=16.1s  audio=-16.7dB  motion=34.94  f0diff=4.75  cut1=2.37s  vo_onset=0.06s  tail_gap=1.44s  vo_src=mix  dhash=0f07660287870343
       full-bleed 0.00s  fills the frame  sharp above/middle/below=0.072/0.44/0.598  detail top/centre/bottom=4.9/14.38/6.09  spread top/bottom=38.88/53.36
       full-bleed 0.25s  fills the frame  sharp above/middle/below=None/0.451/None  detail top/centre/bottom=4.0/14.21/6.34  spread top/bottom=32.91/61.35
       full-bleed 0.50s  fills the frame  sharp above/middle/below=0.024/0.448/0.823  detail top/centre/bottom=4.43/14.09/7.04  spread top/bottom=36.3/57.38
       full-bleed whole Short  0/17 frames padded at one a second, 0/33 at two a second  padded stretches: none  no end card named in meta
    ```
  - Registered via `gate_shorts_open.py add --id f_-BsKZf8X0 --date 2026-12-01 --status scheduled` into `00_Brand/Channel-Setup/audits/shorts_open_library/library.json` + `frames/f_-BsKZf8X0.jpg`.
- **Post-Studio `npm run channel:audit` (`2026-11-27T09:48:42Z`):**
  ```text
  PASS  Short f_-BsKZf8X0  private 2026-12-01 11:30 UK  Why Did Franklin Never Patent the Lightning Rod?
  PASS  long  YqCWYlv_LCY  public  Benjamin Franklin's Kite Experiment Explained
  ...
  80 videos, 0 errors.
  Coverage notice: playlistItems.list returned 80 raw rows across 2 page(s) (totalResults=80) with 4 duplicate ID(s) (clV6E10NLPw, TbMMJSRKC3U, 29bpGAI0wb8, GHZDsiH7L7A) -> 76 unique playlist IDs.
  Direct videos.list recovery: 4 known HOS ID(s) omitted from playlistItems.list confirmed on channel via direct lookup: qOZgess30h0 (public), mTY67qet7cM (private), K0TQHg4XCHY (private), KIWJRl0dzjw (private).
  Coverage totals: 80 audited HOS video(s) (44 public; channel statistics.videoCount=44).
  ```
- **External evidence (outside git):** `/Users/benjaminoats/_desk/J3880/` (`studio_receipt.json`, `pin_receipt.json`, `pin_verify_receipt.json`, `pin_diag_receipt.json`, `get_comments_inspect.json`, `perform_pin_body.json`, `before/*.png`, `after/*.png`, `after/channel_audit_after.txt`, `after/api_readback_after.json`).

## J3649 Post-publish Shorts Related video links & Title+Thumb T&C read-back (26 Nov 2026, Gemini worker)

- **Authority & scope:** Queue job `J3649` (`ref: J3500`, `kind: studio`, £0, no spend, no upload/schedule/privacy/retitle changes). Completed at `2026-11-26T18:22Z` (after `YqCWYlv_LCY` went Public at Thu 26 Nov 18:00 UK, before Short A airs Fri 27 Nov 11:30 UK).
- **Long `YqCWYlv_LCY` (*Benjamin Franklin's Kite Experiment Explained*) Studio read-back (CDP 9460, `@HistoryOfScienceYT`):**
  - `Visibility: Public`; `No, it's not Made for Kids` (`aria-checked="true"`); `Altered content: Yes` (`aria-checked="true"`).
  - **2-way Title + Thumbnail Test & Compare (`A/B test report`):** confirmed switched from `Ineligible` to **`Test running…`** (`Estimated time remaining: 13 days 23 hours…`), visually verified with both arms intact:
    - Arm 1: *Benjamin Franklin's Kite Experiment Explained* + Thumb A (`THE KEY SPARKED`)
    - Arm 2: *Why Did Franklin Fly a Kite in a Storm?* + Thumb B (`NO BOLT STRUCK`)
- **Shorts Related video linking & post-save read-back (CDP 9460, reload-verified):**
  - **Short A v04 `__UtUYdEUwg`** (*Why Was Franklin's Kite Experiment So Dangerous?*, `Scheduled` Fri 27 Nov 11:30 UK): `Related video` changed from `None` → **`Benjamin Franklin's Kite Experiment Explained`** (`YqCWYlv_LCY`), saved (`Save` disabled on reload). Re-verified after save: `No, it's not Made for Kids` (`aria-checked="true"`), `Altered content: Yes` (`aria-checked="true"`), `Visibility: Scheduled`.
  - **Short C v07 `4sYTV_rQcqs`** (*How Does a Lightning Rod Work?*, `Scheduled` Sun 29 Nov 11:30 UK): `Related video` changed from `None` → **`Benjamin Franklin's Kite Experiment Explained`** (`YqCWYlv_LCY`), saved (`Save` disabled on reload). Re-verified after save: `No, it's not Made for Kids` (`aria-checked="true"`), `Altered content: Yes` (`aria-checked="true"`), `Visibility: Scheduled`.
- **Post-Studio channel audit (`npm run channel:audit -- --write-live`, `00_Brand/Channel-Setup/audits/LIVE_VIDEOS.json` refreshed):**
  ```text
  PASS  long  YqCWYlv_LCY  public  Benjamin Franklin's Kite Experiment Explained
  PASS  Short __UtUYdEUwg  private 2026-11-27 11:30 UK  Why Was Franklin's Kite Experiment So Dangerous?
  PASS  Short 4sYTV_rQcqs  private 2026-11-29 11:30 UK  How Does a Lightning Rod Work?
  75 videos, 0 errors.
  ```


## 28 Nov 2026 — J4053 end-screen update & verification (`YqCWYlv_LCY`, Gemini covering)

- **Authority:** Elected Acting Chief Codex ruling on `J4052` (PR #826, 28 Nov 2026) and queue job `J4053`. £0 spend, no public `/watch` or `/shorts` pages opened. Supersedes playlist-only end-screen plan only; upload manifest, title, description, captions, Info cards, visibility, Test & Compare, media, and Buffer untouched.
- **Studio change (CDP `9460`, `UCXp7HkBIl1LgaznXuZHJyRg`, `reuse_page`, `desk-lock studio`):**
  - **Before (`2026-11-28T22:15:44Z`):** `startMs 519625` (`8:39:15–8:59:15`, `20000 ms`), Playlist `PLEbpfUzWzcXU` (`17709380569483481576`, top-left) + Subscribe (`17709380569483481447`, top-right). Final-20s preview (`520s–538.5s`) confirmed zero cream-card text or teach labels.
  - **After (`savedUtc 22:23:09Z`, reload verified `22:23:16Z`/`22:23:20Z`):** Added fixed Video **`GHZDsiH7L7A`** (*What's Inside an Atom? Mostly Empty Space*, element `10641360598926817722`, `durationMs 20000`, `left 0.6544, top 0.5245`), preserving Playlist and Subscribe (`startMs 519625`, `20000 ms`).
  - **Post-reload Studio metadata (`22:23:16Z`):** `Visibility = Public`, `Not Made for Kids = true`, `Altered content = Yes`, `Paid promotion = No`, `View test report` (Test & Compare) intact; zero test-reset prompts.
- **Checks & evidence:** Pre-change `npm run lint:package` PASS; post-Studio `npm run channel:audit` PASS (`80 videos, 0 errors`). Full sanitized receipts and screenshots: `00_Brand/Channel-Setup/audits/live_fixes/2026-11-28_J4053.md`, `2026-11-28_J4053_receipts.json`, and `j4053_screenshots/`.

## J3814 — Short s04 cover archive (26 Nov 2026)

Reconstructed frame 0 archived on the NAS with separate `COVER_ARCHIVE_RECEIPT_J3814.json` and `COVER_ARCHIVE_J3814.md` in the s04 upload-package folder. The uploaded JPEG was unavailable; no byte-identity claim. Portrait and centre-crop previews reviewed; centre crop clips the caption. Uploaded manifest/master and the recorded 1 Dec 11:30Z schedule unchanged. No publishing hold or external state changes.

Validation output:
```text
PASS — all three durable artifact hashes verified against receipt
PASS — uploaded PACKAGE_MANIFEST.json hash unchanged
-- package-lint: PASS
ALL CHECKS PASS
```

Preview tools completed: `thumb_preview.py short`; `style_sheet.py short` (1 new vs 8 live short references). This is archival still evidence, not a new packaging or motion approval.


## J4408 — 2 December 2026 — separate Leyden-jar Short draft

Codex covering J4408 — HOS 008 Leyden-jar Short, draft v03.

Built **What Is a Leyden Jar?** from the locked HOS 008 long only. Separate 952×1692, 30 fps, 18.87 s draft with full-frame cartoon plates, fact caption, captions throughout, exact current long title at 9–13.8 s, and Franklin name/years card. Signed-out YouTube autocomplete returned both “what is a leyden jar” and “how does a leyden jar work”; title remains a draft.

Source choice: 004 and 005 each have eight distinct named Short subjects in their build records; 006 has five short-record subjects; 007 has more than four; 008 and 009 each have four released Shorts. 008 is first in film order among those tied ready longs. 010's long picture/edit is unfinished (two Shorts already built); 011/013 lack a finished approved long picture edit, and retain their existing production work. No unfinished long was promoted by this job.

VO is Part 02 v01, source interval 33.02–54.40 s. Every word is unchanged; 3.48 s of intervening pauses removed, atempo 1.00. Exact joins and remapped word timings are recorded. Loop text: “…It was like a tiny thunderstorm in a jar. It was a glass jar lined with metal foil…” The final 0.90 s of native jar footage precedes the opening source window. This establishes the recipe, not perceptual seamlessness.

Master: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4408/v03/hos_008_s06_leyden_jar_v03.mp4`
SHA-256: `b431bada66f3cafb9fcb6b5de822204814f85c324dae7ad2c8f4cc66e8e68f54`
Five NAS files (master, metadata and three stems) match their local SHA-256 values; see NAS_PARITY.json.

All six unmodified automated gates exit 0 on v03:
```
SFX level PASS: VO -20.6 LUFS, SFX -48.9 LUFS, 1 hits
PASS  hos_008_s06_leyden_jar_v03.mp4  dur=18.87s  audio=-16.5dB  motion=21.44  f0diff=3.12  cut1=2.8s  vo_onset=0.00s  tail_gap=1.07s  vo_src=/Volumes/MiniWork/scratch/J4408-output-v03/stems/vo.wav  dhash=04f023b819b0df57
picture QA PASS: 0 of 6 cuts fail, 6 to look at -> /Volumes/MiniWork/scratch/J4408-wt/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4408/v03/picture/PICTURE_QA.md, /Volumes/MiniWork/scratch/J4408-wt/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4408/v03/picture/picture_qa_review.jpg
polish gate PASS: 0 of 6 rows failed, 1 to look at -> /Volumes/MiniWork/scratch/J4408-wt/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4408/v03/polish.json
music gate PASS: lightning008_score_bed_v02.mp3, 539.6 s, about 66.7 BPM, brief Pace: 64-72 BPM
PASS  vo.wav  0:18.85  mean -23.5 dB  peak -4.0 dB  188 wpm
```

v01/v02 were superseded before approval: first-cut/loudness failures fixed; an initial word-check omission on the isolated “Leyden jar” fragment was fixed by using the complete glass-jar passage. Two early multi-PNG compositor attempts were SIGKILLed; the final builder feeds a single transparent overlay stream with bounded threads. No failed output was passed.

Next: independent reviewer with demonstrated audio_input and moving_video_input checks actual full playback and phone readability, shortened pause joins, native loop join, foil/metal depiction and spark/VO synchronization, WHO-card placement/timing (name occurs earlier in the passage), title/caption clarity, and all six picture warnings (2.35× upscale; foil-jar low-detail warning). Music gate passes but warns it could not compare two unavailable older zoo-of-stuff beds; do not claim that cross-library comparison ran. I inspected sampled stills only; no hearing or motion review is claimed. Chief decides Short PASS after that review; Ben's finished-cut phone watch still precedes any upload/schedule.

£0 / 0 credits. No upload, schedule, Buffer, live metadata or long-stage change. Claude is named Chief in the fresh relay read, so ordinary Chief review goes to Claude. J4408 is parked for Chief: Short PASS, as its brief requires. Nothing is requested from Ben now.

Operational: all three pulls succeeded after the initial git metadata sandbox restriction was cleared. Required scratch offload ran: no eligible folders, ~6 GB free. Worktree is /Volumes/MiniWork/scratch/J4408-wt, branch codex/j4408-leyden-short. Thread read to #7345735199.

Repository validation: `check_all.sh` → `ALL CHECKS PASS`; `git diff --check` clean. Worktree reused the installed dependencies through an ignored symlink and a task-local npm cache after the default cache was unwritable.

Publication handoff: automatic approval review rejected the direct GitHub push because this branch exports draft production records to a public/unverified remote. No retry or alternate push was attempted. Finished local branch `codex/j4408-leyden-short` in `/Volumes/MiniWork/scratch/J4408-wt` is ready for Claude Code to inspect for private content, push and open its review PR under Ben's 24 November standing instruction. Independent audio/motion review and Chief Short PASS remain required.


## J4413 Leyden-jar Short s07 v04 repair — 2 Dec 2026

Master: /Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4413/v04-final/hos_008_s07_leyden_jar_v04.mp4
SHA-256: e08bd1ded93bd7c25ef4d3bfaa591c44341c37e1b2fa4e70d878c72cd817f4ff
Five NAS files verified against local hashes (NAS_PARITY.json).

All six unmodified gates exit 0:
```
SFX level PASS: VO -20.6 LUFS, SFX -48.9 LUFS, 1 hits
PASS  hos_008_s07_leyden_jar_v04.mp4  dur=18.87s  audio=-16.6dB  motion=21.44  f0diff=3.12  cut1=2.8s  vo_onset=0.00s  tail_gap=1.07s  vo_src=/Volumes/MiniWork/scratch/J4413-output-v04/stems/vo.wav  dhash=04f023b819b0df57
picture QA PASS: 0 of 6 cuts fail, 6 to look at -> /Volumes/MiniWork/scratch/J4413-hos/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4413/v04/picture/PICTURE_QA.md, /Volumes/MiniWork/scratch/J4413-hos/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4413/v04/picture/picture_qa_review.jpg
polish gate PASS: 0 of 6 rows failed, 1 to look at -> /Volumes/MiniWork/scratch/J4413-hos/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4413/v04/polish.json
music gate PASS: lightning008_score_bed_v02.mp3, 539.6 s, about 66.7 BPM, brief Pace: 64-72 BPM
PASS  vo.wav  0:18.85  mean -23.5 dB  peak -4.0 dB  188 wpm
```

Separate draft for J4414 independent QA; no media approval or long-stage change. Full evidence: 10_Shorts/J4413/v04/REPORT.md.


## J4675 — 3 December 2026 — upload cover finish

Exact approved frame-zero cover saved through desktop Studio and reload-verified. API now returns portrait shortsAspectRatio showing the same approved jar/caption. Related video = Benjamin Franklin’s Kite Experiment Explained (YqCWYlv_LCY); Altered content Yes; Not Made for Kids; Private scheduled 15 Dec 2026 11:30 UTC. Listing and status unchanged. Immutable upload receipt/manifest preserved. No audiovisual PASS or final upload sign-off claimed. See s07_leyden_jar_v04/FINISH_J4675_2026-12-03.md and adjacent full check outputs.

Fresh check output:
```text

> content-ops@0.1.0 lint:package
> tsx scripts/package-lint.ts --film 008

SKIP  02_Video-Projects/008_Lightning-Franklin/11_Upload-Package/PACKAGE_MANIFEST.json  (long already public; use channel:audit)
PASS  02_Video-Projects/008_Lightning-Franklin/10_Shorts/SHORTS_RELEASE.json

PASS  Short WRbU25M0joY  private 2026-12-15 11:30 UK  What Is a Leyden Jar?
85 videos, 0 errors.
-- gate:episode: PASS
ALL CHECKS PASS
```

Studio-only checklist scope: this Short’s Related, Altered Yes, audience and schedule verified. Other films’ end screens, cards, tests and comments were not audited in this targeted session. Final review remains on J4589; #885 closes only after #911 merges.
