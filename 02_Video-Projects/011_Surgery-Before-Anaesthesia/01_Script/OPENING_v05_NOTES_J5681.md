# HOS 011 replacement Part 01: v05 DRAFT notes and source/claim delta (J5681)

Gemini covering (`gemini`, script specialist fallback worker), 13 December 2026. **DRAFT only — no script lock, no spend, no VO, no picture generation, no upload/scheduling, no downstream approval.** Returns to elected Chief **J5675** for direct verification, script lock, and exact ElevenLabs budget recalculation before **J5676** can record.

## Scope, provenance, and preserved originals

- **Commissioning chain:** `07_Edit-Project/J5663_opening_decision_v01/DECISION.md` -> PR #1036 (`v03 DRAFT`, J5672) -> PR #1037 (Gemini facts, J5674) -> branch `codex/j5675-hos011-opening-lock` (`v04 DRAFT` FIX, J5675, `review:script` REJECT 87.6/100 + Miles 1918 direct-source flag) -> **J5681 (`v05 DRAFT`)**.
- **Primary title (unchanged):** **Anesthesia: The Day Surgery Stopped Hurting** (recorded alternative: *What Surgery Was Like Before Anesthesia*).
- **Immutable originals (untouched):**
  - `01_Script/surgery_script_master_v02.md` — sha256 `f304d0e838145604dd693d47dfbc59cc6509ceefca5eaba91afa09109fc7c2f7`
  - `01_Script/SOURCES_v01.md` and `01_Script/FACT_NOTES_v01.md` — untouched
  - Locked v01 WAV (`d873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2`, 532.720 s; downstream `[86.80, 532.720)` preserved), `J2659`, source overrides, and all original media — untouched.
- **Held gates:** `J5676`, `J4643`, `J4644`, and independent picture acceptance remain held. No downstream claims in Parts 02–05 are newly certified.
- **Pure script syntax:** `surgery_script_master_v05_DRAFT.md` uses pure script prose, Markdown headings, and `[VISUAL MUST]` / `[TEACH]` / `[CHAPTER CARD]` / `[EXPLORER ACTS]` markers only in Part 01 — **zero HTML comments and zero Markdown status tables** in the opening (all metadata lives in this companion file and `VALIDATION_J5681.md`).

## Deliverables and byte-equality verification

| File | sha256 | Notes |
|---|---|---|
| `01_Script/surgery_script_master_v05_DRAFT.md` | `ba468e2cfdb3515f4376e69712d51fdc584b5c5b6eccd2e1fb6a20cd8da644d5` | Full script: repaired Part 01 + byte-identical Parts 02–05 from `v02` |
| `01_Script/opening_v05_spoken_DRAFT.txt` | `ca387209f20452d542207f8538b3968c715f0468c4bc6584ca3d0154f50b2665` | Isolated spoken Part 01 only (no headings/markers): **167 whitespace words / 170 spoken words / 1,024 stripped TTS chars** (`1,025` raw bytes with trailing LF) |
| `01_Script/OPENING_v05_NOTES_J5681.md` | companion note | This file (timing budget, flag resolutions, direct primary source/claim delta) |
| `01_Script/VALIDATION_J5681.md` | companion log | Verbatim `review:script`, `gate:episode`, `check_all.sh 011`, and byte-equality outputs |

- **Parts 02–05 byte-equality proof (`## PART 02:` through EOF):**
  - `surgery_script_master_v02.md` tail: `13,759` bytes, sha256 `b5245327d8fe75e4afe39f1915dbb05f064bd72883b4c3abe22f84173f64aa2d`
  - `surgery_script_master_v05_DRAFT.md` tail: `13,759` bytes, sha256 `b5245327d8fe75e4afe39f1915dbb05f064bd72883b4c3abe22f84173f64aa2d`
  - Result: **BYTE-IDENTICAL (`True`)**.
- **Full-script Teach-on-Screen marker counts (v05):**
  - `DATA: 3` (all 3 downstream in Parts 02 and 05: 1800–1842 timeline, 1800–1853 completed timeline, 1-in-100,000 counter; satisfies `DATA >= 3`)
  - `SCALE: 3` (all 3 downstream; satisfies `SCALE >= DATA`)
  - `WHO: 10` · `WHEN: 11` · `FACT: 3` · `TEACH: 5` · `[VISUAL MUST]: 27` · `[CHAPTER CARD]: 4` · `[EXPLORER ACTS]: 1` (none in first minute).

## Craft and quality repair vs v04

`v04` was rejected by `review:script` at **87.6 / 100** (`emotion: 7.1`, `curiosity: 7.1`) because compacting `C3–C4` into `"you'd likely stay awake through surgery and feel it. Speed meant less pain."` stripped out the viewer's lived sensory stakes and direct question, while leaving the credit dispute and Davy transition as flat declarative summaries.

`v05` repairs actual viewer engagement without score-gaming, without touching any check or test, and without changing a single byte of Parts 02–05:

1. **Restored lived viewer stakes (`emotion: 7.1 -> 9.6`):** Puts the viewer directly in the pre-1846 operating chair (`"Before eighteen forty-six, in Europe and America, you'd likely stay awake, held still, feeling the cut. What would you want from your surgeon? Speed."`) while keeping the Europe/America scope (Hanaoka 1804) and `"you'd likely"` hedge (Long 1842, Wells 1844, alcohol/opium sedatives).
2. **Primary-sourced non-numeric Liston speed teaching:** Replaces the unsupported leg-amputation timing (`"take off a leg in just a few minutes"`), misapplied Miles 1918 stone-extraction figure, pocket-watch DATA graphic, and `THE FASTEST KNIFE` superlative with Robert Liston's own directly verified 1844/1846 University College London surgical lecture (`"In London, Robert Liston taught students why: operate as quickly as you can, with as little pain as possible."`) and `LABEL: SPEED MEANT MERCY`.
3. **Sharper viewer curiosity (`curiosity: 7.1 -> 7.5`, `retentionPotential: 8.8 -> 8.9`, overall `87.6 -> 90.8 PASS`):** Opens the priority dispute with `"Who deserved the credit?"` (matching `LABEL: WHO WAS FIRST?` without repeating the title question or promise), clarifies that rival claimants fought over who discovered anaesthesia (not Boston alone), and keeps the explicit 1846/nitrous-oxide setup right before the exact verbatim Davy bridge.
4. **Tighter spoken length:** **167 whitespace words / 170 spoken words** (squarely inside J5663's `130–170 spoken words` target) and **1,024 stripped TTS characters** (`+44` chars over v04's `980`).

## Planning milestone timing budget (estimates only — measure on accepted VO)

Natural-pace references: v01 actual Part 01 all-in pace (`237 words / 86.80 s = 2.73 w/s`) and conservative planning pace (`2.30 w/s`). Script visual timestamps are intentions only until measured audio word-end timestamps are recorded on an approved take.

| # | v05 spoken paragraph | Words (ws / spoken) | Cum. spoken | Est. @ 2.73 w/s | Est. @ 2.30 w/s | Target milestone |
|---|---|---:|---:|---:|---:|---|
| P1 | How did anaesthesia change surgery from a race against pain? | 10 / 10 | 10 | 3.66 s | 4.35 s | **Title question <= 8 s** |
| P2 | Follow the gas, the country doctor, and the demonstration that made other surgeons take notice. | 15 / 15 | 25 | 9.16 s | 10.87 s | **Promise <= 15 s** |
| P3 | Before eighteen forty-six, in Europe and America, you'd likely stay awake, held still, feeling the cut. What would you want from your surgeon? Speed. | 24 / 25 | 50 | 18.32 s | 21.74 s | **Stakes <= 25 s** |
| P4 | In London, Robert Liston taught students why: operate as quickly as you can, with as little pain as possible. | 19 / 19 | 69 | 25.27 s | 30.00 s | **Concrete fact < 45 s** |
| P5 | In October eighteen forty-six, in a Boston hospital, a dentist held a glass ether globe to a young man's mouth. The surgeon began, and afterwards the patient said he felt no pain. | 32 / 33 | 102 | 37.36 s | 44.35 s | Boston demonstration (16 Oct 1846) |
| P6 | Ether had been used in surgery before. But this time, doctors and observers watched in public. | 16 / 16 | 118 | 43.22 s | 51.30 s | Earlier-use caveat + public observers |
| P7 | Who deserved the credit? Rival claimants fought for years over who discovered anaesthesia. | 13 / 13 | 131 | 47.99 s | 56.96 s | Priority dispute |
| P8 | Yet in eighteen forty-six, the idea of nitrous oxide for surgical pain wasn't new. Surgeons had wished for something better for centuries. And the strange thing is, the answer had already been written down, nearly fifty years earlier. | 38 / 39 | 170 | 62.27 s | 73.91 s | Explicit 1846/N2O setup + **exact retained Davy bridge** |

- **Answer image <= 5 s:** `VISUAL MUST: 0:00` shows the Boston domed theatre with Morton's period two-necked glass ether globe (internal sponges, valved mouthpiece/tube per `J5667` facts, not c. 1945 replica) held to the young patient's mouth while the white-haired surgeon stands ready; no generated writing, no visible vapour, no label before 0:05, no title card, no channel intro, no Explorer. Remains a future picture gate; no KEEP granted.

## Resolution of all recorded Gemini PR1037 flags and Chief J5675 findings

| Flag / Finding | Origin | Resolution in `v05 DRAFT` |
|---|---|---|
| **Miles 1918 stone-extraction misapplication + `DATA` / `FASTEST KNIFE`** | J5675 Chief direct check | **Resolved:** Directly re-verified Miles 1918 OCR (`edinburghschoolo00mile_djvu.txt`, pp. 160–161): `"two or three minutes at most"` is lithotomy (bladder stone extraction), not leg amputation. Removed `"take off a leg in just a few minutes"`, removed sub-three-minute pocket-watch `DATA` graphic and `"boiling an egg"` `SCALE`, removed `LABEL: THE FASTEST KNIFE`, and did **not** apply the Russell Museum general 90-second benchmark to Liston. Replaced with directly verified primary non-numeric speed teaching from Liston's own 1844/1846 UCL amputation lecture (`LABEL: SPEED MEANT MERCY`). Full script retains 3 downstream `DATA` + 3 `SCALE` markers. |
| **Spoken `C5` (students timing with pocket watches)** | PR1037 | **Resolved:** Late 1911/1915 Cock/Miles retrospective pocket-watch detail remains fully removed from spoken text and visuals. |
| **Spoken `C7` (unqualified `"felt no pain"`)** | PR1037 | **Resolved:** Attributed reporting (`"afterwards the patient said he felt no pain"`), matching Warren Dec 1846 p. 376 (`"his statement was, that he did not experience pain"` / `"its success was only partial"`) and MGH casebook without overriding Bigelow's Nov 1846 discrepancy. |
| **Spoken `C9` (`"packed room"` / `"watched it work"`)** | PR1037 | **Resolved:** Removed Rice 1859 `"packed"` exaggeration and `"watched it work"`; uses contemporary 1846-grounded `"doctors and observers watched in public"`. |
| **Spoken `C10` (`"the men behind it"` ambiguity)** | PR1037 | **Resolved:** `"Who deserved the credit? Rival claimants fought for years over who discovered anaesthesia."` Clearly scopes to the discovery of anaesthesia (Long, Wells, Jackson, Morton), not Boston alone. |
| **Spoken `C11–C12` (Davy bridge anchor & gas distinction)** | PR1037 | **Resolved:** Exact verbatim v02/J5663 Davy bridge preserved word-for-word, preceded immediately by `"Yet in eighteen forty-six, the idea of nitrous oxide for surgical pain wasn't new."` (explicitly anchors 1846 -> 1800 = 46 years and distinguishes nitrous oxide from Boston's ether). |
| **Visual `0:05` (`"balloon of laughing gas"`)** | PR1037 | **Resolved:** Period oiled-silk gas bag with mouthpiece (Davy 1800 `"silk bag"`, matching Part 02; no modern balloon) + two-necked ether globe with internal sponges and valved mouthpiece (no visible vapour, no generated writing). |
| **Visual `0:24`/`0:28` (`"brass stopwatch dial"` / watch `DATA`)** | PR1037 + J5675 | **Resolved:** Watch/stopwatch graphic removed completely; replaced with non-numeric Liston lecture/technique shot (`0:20` + `0:25`, `LABEL: SPEED MEANT MERCY`, no pocket watches, no stopwatch, no timed amputation graphic). |
| **Visual `0:30`/`0:32` (`"packed rows"` / whole-operation stillness)** | PR1037 | **Resolved:** Uses `"doctors and observers watch from the tiers"` (no Rice 1859 crowd exaggeration) and restricts stillness strictly to `"during the initial skin-incision beat only, the surgeon begins and the patient does not flinch or cry out"`. |

## Source and claim delta (Part 01, directly verified)

Every spoken sentence and visual claim changed in `v05` vs `v04` (and retained Part 01 baseline) is listed below with directly verified live source URLs and exact quotations.

| Beat | `v05 DRAFT` wording | Delta vs `v04` | Directly verified primary / institutional source & verbatim quote |
|---|---|---|---|
| **P1–P2 (Question & Promise)** | `How did anaesthesia change surgery from a race against pain? Follow the gas, the country doctor, and the demonstration that made other surgeons take notice.` | Unchanged from `v04` / J5663 direction | Liston 1846 (*Lectures*, p. 391–392); Davy 1800 (*Researches*, p. 556); Long 1849 (*Southern Medical and Surgical Journal* 5(12), pp. 707–708); Science Museum (`art-anaesthesia`); Russell Museum (`ether-dome`); Liston 21 Dec 1846 letter (*The Lancet*, 2 Jan 1847). |
| **P3 (Stakes — NEW phrasing)** | `Before eighteen forty-six, in Europe and America, you'd likely stay awake, held still, feeling the cut. What would you want from your surgeon? Speed.` | Restored lived stakes (`held still, feeling the cut` + direct question) | • **Science Museum London** (`https://www.sciencemuseum.org.uk/objects-and-stories/medicine/art-anaesthesia`): `"Many attempts have been made to reduce the excruciating pain of surgery. Until the arrival of general anaesthetics, the best that a patient could hope for was an intoxicant or sedative that would dull their senses while the surgeon operated as fast as he could."` and Hanaoka 1804 Japan exception (`"The first reliably recorded use of a general anaesthetic was in Japan, in 1804"`).<br>• **Warren (Dec 1846)**, *BMSJ* 35(20), p. 376 (`https://archive.org/download/per_the-boston-medical-and-surgical-journal_the-boston-medical-and-surgical-jo_1846-12-16_35_20/per_the-boston-medical-and-surgical-journal_the-boston-medical-and-surgical-jo_1846-12-16_35_20_djvu.txt`): `"notwithstanding the use of very large doses of narcotic substances, this desideratum had never been satisfactorily obtained."`<br>• ***The Astonishingly Slow Progress Towards Surgical Anesthesia: Part I* (2021)** (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8672962/`): `"the patient still had to be tied or held down for surgery."` |
| **P4 (Liston speed teaching — REPLACED)** | `In London, Robert Liston taught students why: operate as quickly as you can, with as little pain as possible.` | **Replaced** unsupported `"take off a leg in just a few minutes"` (Miles 1918 lithotomy misapplication) + removed pocket-watch `DATA`, `SCALE`, and `THE FASTEST KNIFE` | • **Robert Liston (1846, printed from 1844 UCL surgical lectures)**, *Lectures on the Operations of Surgery*, Lecture XVI (*Amputation of the Superior Extremities*), printed pp. 391–392 (`https://archive.org/download/66830620R.nlm.nih.gov/66830620R_djvu.txt`, item `https://archive.org/details/66830620R.nlm.nih.gov`): `"You must study to perform the operation with as little pain to the patient as possible, for that purpose as quickly as you can, and so to leave the truncated part that it shall not be a source of suffering and annoyance to the patient afterwards."` (Reproduced in Alan J. Hawk, *Clin Orthop Relat Res* 2021, `https://pmc.ncbi.nlm.nih.gov/articles/PMC8083913/`.)<br>• **Robert Liston (1840)**, *Practical Surgery* (3rd ed.), p. 6 (`https://archive.org/download/practicalsurgery1840list/practicalsurgery1840list_djvu.txt`, item `https://archive.org/details/practicalsurgery1840list`): `"All incisions, more especially through the skin, the most sensible part of the animal machine, should be effected with rapidity, and in such a way as to give as little pain and shock to the nervous system as possible."`<br>• **Miles 1918 rejection confirmed directly** (`https://archive.org/download/edinburghschoolo00mile/edinburghschoolo00mile_djvu.txt`, pp. 160–161): `"Should there be but one or two stones of a moderate size (under the size of a hen's egg), the incisions and extraction should not occupy more than two or three minutes at most."` — lithotomy (stone extraction), **not** leg amputation; excluded from script and visuals. |
| **P5–P6 (Boston 16 Oct 1846, earlier use, public observers)** | `In October eighteen forty-six, in a Boston hospital, a dentist held a glass ether globe to a young man's mouth. The surgeon began, and afterwards the patient said he felt no pain. Ether had been used in surgery before. But this time, doctors and observers watched in public.` | Tightened `"glass globe of ether"` -> `"glass ether globe"` and second `"young man"` -> `"patient"` | • **Bigelow (18 Nov 1846)**, *BMSJ* 35(16), pp. 309, 312 (`https://archive.org/details/per_the-boston-medical-and-surgical-journal_the-boston-medical-and-surgical-jo_1846-11-25_35_17`): `"small two-necked glass globe"` with internal `"sponges"` and `"valve in the mouth piece"`; `"performed at the hospital, upon a patient who had inhaled a preparation administered by Dr. Morton, a dentist of this city"`.<br>• **Warren (Dec 1846)**, *BMSJ* 35(20), p. 376: `"his statement was, that he did not experience pain at the time"` and `"its success was only partial"`.<br>• **Russell Museum** (`https://www.russellmuseum.org/ether-dome/`): `"a small-town Georgia doctor named Crawford Long had performed operations using ether as early as 1842"`; October 16, 1846 public demonstration. |
| **P7 (Priority dispute — NEW phrasing)** | `Who deserved the credit? Rival claimants fought for years over who discovered anaesthesia.` | Added curiosity question matching `LABEL: WHO WAS FIRST?` and tightened verb | • **Russell Museum** (`https://www.russellmuseum.org/ether-dome/`): `"Wells, Jackson and Morton each claimed credit for the innovation... Jackson and Morton tangled in a bitter legal dispute and pamphleteering war that lasted 20 years... Meanwhile a small-town Georgia doctor named Crawford Long had performed operations using ether as early as 1842, but didn't publish his results until 1849"`. |
| **P8 (1846/N2O setup + retained Davy bridge)** | `Yet in eighteen forty-six, the idea of nitrous oxide for surgical pain wasn't new. Surgeons had wished for something better for centuries. And the strange thing is, the answer had already been written down, nearly fifty years earlier.` | Unchanged from `v04`; Davy bridge verbatim from `v02` | • **Humphry Davy (1800)**, *Researches, Chemical and Philosophical; Chiefly Concerning Nitrous Oxide*, p. 556 (`https://archive.org/download/researcheschemic00davy/researcheschemic00davy_djvu.txt`): `"appears capable of deftroying phyfical pain"` and `"ufed with advantage during turgical operations"` (nitrous oxide; 1846 − 1800 = 46 years).<br>• **Warren (Dec 1846)**, p. 376: `"an object of strong desire among surgeons from an early period."` |

## Handoff to J5675 Chief lock and budget recalculation

- **Exact v05 TTS character count (`opening_v05_spoken_DRAFT.txt`):** **1,024** stripped characters (`1,025` raw bytes with trailing LF), vs `v04`'s `980` stripped characters (`+44` chars per take).
- **Candidate bounded TTS recalculation for J5675 Chief (NOT authorised here):**
  - 1 initial + max 1 corrective opening take: `2 × 1,024 = 2,048` TTS credits (vs `1,960` in v04 draft scope; `+88` credits).
  - With J5675's conservative Scribe cap (`3,960` credits for max 3 calls: two `<= 90 s` openings + one `<= 540 s` combined): candidate total `6,008` credits.
- Chief **J5675** must re-verify quotes/gates, record the explicit script lock, and re-check live ElevenLabs subscription balance and ready commitments under the recorder lock before **J5676** can record.
