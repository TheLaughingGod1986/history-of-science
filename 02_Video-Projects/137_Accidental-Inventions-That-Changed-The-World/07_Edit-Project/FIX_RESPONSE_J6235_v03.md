# J6235 Fix-by-Fix Response to J6232 Chief Review (HOS 137 Picture Plan v03)

**Worker:** `gemini` · **Date:** 17 December 2026 · **Spend:** `0 credits` (`generation_authorized: false` on every board and row).
**Baseline:** J6232 acting-Chief review (`codex`) of HOS PR #1189 (`ff53a697859280ad485248167e4ab9a704f2585e`). PR #1189 remains open and unmerged; `v01` (on `main`) and `v02` (on PR #1189) are preserved untouched.

## Fix 1 — Time the teaching separately from the cut grid
- Created **`07_Edit-Project/OVERLAY_TIMELINE_v03.json`** covering all 5 long parts (`65` timed teaching overlays) and both Shorts (`7` overlays), with spoken word anchors, part-local & film timestamps, exact text, duration, animation, static-hold duration, placement, priority, `FACT_NOTES_v02` row refs, and explicit `crosses_cut` flags.
- **Zero stacking / zero overlap** verified mathematically (`TIMING_AUDIT_v03.json`: `long_overlay_overlaps: 0`, `long_static_overlays_over_4s: 0`). Every `WHO` card runs `3.00–3.80 s` at first mention only (`13/13` named people covered); all `4` locked `FACT` cards are `≤ 4` words.
- **Concrete J6232 failures resolved:**
  - `P2:03`: Removed premature `270°F/132°C` from `.1` (`71.32–76.12 s`). `.1` now carries only `LABEL: VULCANISATION CURE` (`72.50–75.70 s`); animated `DATA: 270°F (132°C)` runs `78.70–84.10 s` (on spoken `270°F` / `132°C` across `.2/.3`), followed by `SCALE: 270°F > boiling water (212°F)` (`84.50–88.40 s`), `LABEL: PATENT 3,633` (`93.70–97.50 s`), and `WHEN: June 1844` (`98.00–100.80 s`).
  - `P1:06`: Replaced stacked bundle on `.1`. Now `WHEN: Sweden, October 1958` (`85.50–88.10 s`, simplified from unsourced Stockholm per `FACT_NOTES_v02` Row 6), `WHO: Rune Elmqvist` (`88.25–91.25 s`, crosses cut at `89.73 s`), and `WHO: Åke Senning` (`91.35–94.55 s`, starts on spoken Senning).
  - `P4:04`: Replaced stacked 3-WHO bundle on `.1`. Now `LABEL: OXFORD TEAM 1940` (`57.40–60.30 s`), `WHO: Howard Florey` (`60.45–63.45 s`), `WHO: Ernst Chain` (`63.55–66.55 s`), and `WHO: Norman Heatley` (`66.65–70.25 s`, crosses cleanly into `P4:04a`).
  - `P1:05`: Resolved 3-overlay cram in `5.32 s`. `WHO: William Chardack` (`75.10–78.15 s`, `3.05 s`) → `WHO: Andrew Gage` (`78.25–81.35 s`, `3.10 s`, crosses into `P1:05b`) → `WHEN: Buffalo, May 1958` (`81.50–84.65 s`, `3.15 s`). `LABEL: BOW TIE TEAM` moves to `101.70–104.70 s` on the June 1960 second mention of Chardack, Gage, and Greatbatch.
  - **Additional v02 early-overlay bugs fixed in full audit:** `WOBURN 1839` moved from `P2:02` (`14.06 s`) to `33.50–37.40 s`; `Used in gas masks` moved from `P3:04b.1` (`74.93 s`) to `82.00–85.60 s`; `June 1929` moved from `P4:02c.1` (`29.82 s`) to `40.20–43.20 s`; `MICROSPHERES 1968` unstacked from `P5:02` (`0.00 s`) to `9.50–13.10 s`.

## Fix 2 — Resolve all seven drift rows explicitly (sentence-by-sentence alignment)
- Rebalanced adjacent 4–6 s silence-gap cuts across all 5 parts so **all 7 previously drifted rows drop from `2.03–3.31 s` down to `≤ 0.38 s`**, and **ZERO rows across the entire film exceed `2.00 s` drift** (`max_first_shot_drift_s = 1.27 s`, with every non-zero lead/lag > 0.50 s documented below).

| Board Row | v02 Drift | v03 Row & VO Window | Anchor | v03 Drift | Sentence-by-Sentence Picture Alignment |
|---|---:|---|---:|---:|---|
| `P3:03` | `+3.31 s` | `P3:03.1` (`12.48–17.78 s`) | `12.38 s` | **`+0.10 s`** | Imagine hearing glass crash beside your boots and bracing for razor shards. |
| `P3:03d` | `+2.23 s` | `P3:03d.1` (`43.48–47.50 s`) | `43.86 s` | **`-0.38 s`** | He labeled the cracked flask and set it on a shelf, |
| `P3:04a` | `+2.17 s` | `P3:04a` (`68.51–74.51 s`) | `68.16 s` | **`+0.35 s`** | He filed his French patent in August 1909 and founded his company in 1911. |
| `P4:02b` | `+2.48 s` | `P4:02b` (`23.54–29.54 s`) | `23.19 s` | **`+0.35 s`** | Around the mold stretched a clear halo where every nearby bacterium had dissolved. |
| `P4:04d` | `+2.03 s` | `P4:04d.1` (`93.00–97.10 s`) | `92.83 s` | **`+0.17 s`** | Published in The Lancet in August 1940, |
| `P5:03c` | `+2.38 s` | `P5:03c` (`70.98–76.84 s`) | `70.98 s` | **`+0.00 s`** | Ninety percent of testers, nine out of every ten offices said they would |
| `P5:05a` | `+2.29 s` | `P5:05a.1` (`104.16–108.23 s`) | `104.38 s` | **`-0.22 s`** | And in nineteen forty-five, another engineer standing |

- **Remaining natural leads/lags (`0.50–1.27 s`, zero rows > 2.00 s; every row keeps the matching subject/action on screen):**
  - `P3:03a` (`21.88–27.86 s`, anchor `20.61 s`, drift `+1.27 s`): starts on clean inter-word pause right into "fractured into a dense spiderweb, yet every piece stayed glued neatly in place." while keeping all adjacent holds in `[4.00, 6.00] s`.
  - `P3:03e.1` (`51.50–56.73 s`, anchor `50.66 s`, drift `+0.84 s`): starts on clean inter-word pause right into "in 1909, after reading about motorists grievously cut by shattering" while keeping all adjacent holds in `[4.00, 6.00] s`.
  - `P3:04` (`62.56–68.51 s`, anchor `61.80 s`, drift `+0.76 s`): starts on clean inter-word pause right into "a celluloid sheet between two glass panes, naming the sandwich triplex." while keeping all adjacent holds in `[4.00, 6.00] s`.
  - `P5:02a.1` (`5.63–9.64 s`, anchor `6.58 s`, drift `-0.95 s`): starts on clean inter-word pause right into "adhesive. Instead, he made microscopic elastic" while keeping all adjacent holds in `[4.00, 6.00] s`.
  - `P5:02c.1` (`17.70–23.16 s`, anchor `17.18 s`, drift `+0.52 s`): starts on clean inter-word pause right into "is wrong because the spheres kept their round shape instead of flattening into a permanent" while keeping all adjacent holds in `[4.00, 6.00] s`.
  - `P5:03d.1` (`76.84–80.85 s`, anchor `77.81 s`, drift `-0.97 s`): starts on clean inter-word pause right into "buy them. In April nineteen eighty, canary yellow" while keeping all adjacent holds in `[4.00, 6.00] s`.
  - `P5:04` (`84.94–90.94 s`, anchor `84.35 s`, drift `+0.59 s`): starts on clean inter-word pause right into "Look across one hundred and thirty-five years from Goodyear's stove to Fry's hymnal." while keeping all adjacent holds in `[4.00, 6.00] s`.

## Fix 3 — Replace generic coverage instructions with buildable shots
- Eliminated all `coverage k of ...` boilerplate: **`132/132` unique bespoke Flow prompts**, each with its own camera angle, action, explicit continuity set reference, separate `edit_notes`, and `fact_notes_rows` mapping.
- **`P2:03.1–.6` completely rebuilt** as 6 distinct proof shots (testing trays → brick oven & climbing brass dial → boiling copper kettle vs curing chamber → raw rubber melting vs vulcanised strip holding firm → flexing tough cured strip → wax-sealed patent scroll).
- **`P2:05.1–.4` completely rebuilt** as 4 clean live scenes (lawsuit bundles/scales → dusk study & closed ledger → autumn bridge to 1898 factory → sunlit black tyres on wooden rack), removing the contradictory parchment-timeline-card text request from Flow.
- **Editorial / meta / typography stripping verified automatically (`forbidden_prompt_pattern_hits: 0`):** zero row IDs, zero `ANSWER IMAGE`/`STAKES`/`FRAME 0`/`match-cut`/`once.`, zero exact numbers or text diagrams in any Flow prompt, zero `"same DNA"`/`"lab DNA"`.
- **FACT_NOTES_v02 visual simplifications:** replaced unsourced `Stockholm` (`P1:06`) with `Swedish` (`Row 6`: Solna, Sweden); replaced unsourced `ceramic culture vessels` (`P4:04`/`P4:04a`) with `glass culture flasks and back-extraction columns` (`Row 18`).

## Fix 4 — Make Shorts overlay/loop timing unambiguous
- Preserved exact J6033 locks: `S01` `18.34 s + 0.40 s = 18.74 s`, `S02` `18.25 s + 0.40 s = 18.65 s`, zero word or beat changes.
- **Cross-cut overlays explicit:** `S01:OV02` (`10kΩ → 1MΩ`, `6.32–8.59 s`) explicitly crosses the `8.46 s` `R2→R3` cut (`0.13 s` fade-out tail over `R3`, clear of `9.00 s` title banner by `0.41 s`); `9.00–14.00 s` long-title banner explicitly crosses `R3→R4` in both `S01` (`13.56 s`) and `S02` (`13.38 s`); R7 lower-third runs `14.00 → total - 0.30 s` (`18.44 s` / `18.35 s`) and exits cleanly before the loop dissolve.
- **Unambiguous `0.40 s` loop edit recipe (no Flow match-cut prompt):** `0.10 s` post-VO breath on `R4` (`[4.78–4.88 s]` in S01, `[4.87–4.97 s]` in S02) followed by a `0.30 s` crossfade (`≤ 0.30 s` rule) from `R4` tail (`[4.88–5.18 s]` / `[4.97–5.27 s]`) into moving `R1` Frame-0 lead-in `[0.00–0.30 s]` (zero freeze, zero extra mint).

## Fix 5 — Finish the asset manifest and price the whole build
- Delivered **`07_Edit-Project/ASSET_MANIFEST_v03.json`** (139 rows) and **`07_Edit-Project/COST_MANIFEST_v03.md`**: every generated video row (`132`) specifies its own new Flow start still (`132` total: `124` 16:9 + `8` 9:16), approved repo style/Explorer references with live SHA-256s, predecessor continuity refs, model, duration, aspect, and separate video vs still cost.
- **Scope decisions honoured:** `Veo 3.1 - Lite [Lower Priority]` (`0 cr`) is the planning default (`99` rows); Standard Lite (`5 cr`) is NOT an automatic fallback; `Omni 1.2 Flash` (`720p`, `33` rows: `26` × 6 s + `7` × 8 s) is restricted to justified fragile-light and Explorer rows with bounded first-use style UAT required; every coverage row budgeted as a separate generation; zero Vertex route.
- **Unknowns remain unknown & accounting honest:** Omni 6 s/8 s live UI pricing and 9:16 Nano Banana 2.1 still pricing are explicitly flagged `UNCONFIRMED_LIVE_UI` pending pre-commission verification. Posted `ai_spend` ledger (`9,954 cr`, 14 Dec) vs attributed 17 Dec UI readings (`9,980 cr`, `+26 cr` unreconciled delta) and pending shared liabilities (`J6044`/`J6046`, `J4659`) are documented without dirtying shared `main`.

## Fix 6 — Use one timing source throughout
- Replaced all old draft chapter labels (`1:40`, `3:25`, `4:55`, `6:40`) with derived values: **`0:00`**, **`2:02`**, **`4:13`**, **`5:56`**, **`8:02`** (`PICTURE_PLAN_v03.json`, `SHOT_LIST_v03.md`, `part-02..05_plates_v03.json`).
- Pinned `0.60 s` pre-card breaths, `1.50 s` chapter cards, `0.60 s` end breath, and `3.50 s` cream end card → **`605.38 s` (`10:05.38`)** full long runtime under an explicit **1.00× no-speed-change assumption**.
- Included all **7 exact WAV SHA-256s**, all **7 word-file SHA-256s**, locked script/fact/Shorts SHA-256s, and exact **PR #1136 (`fe40a47fcfbc1b1399796d3405cb1319233294a2`) prerequisite VO rerun evidence** without merging or waiving PR #1136.
