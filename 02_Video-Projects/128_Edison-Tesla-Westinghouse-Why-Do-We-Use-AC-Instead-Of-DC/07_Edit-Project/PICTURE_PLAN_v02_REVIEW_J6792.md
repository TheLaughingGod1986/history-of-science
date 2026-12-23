# HOS 128 — Independent Review of Picture Plan v02 (J6792)

- **Job:** `J6792` (non-maker specialist worker review; maker of `J6791` / PR `#1253` was `claude`)
- **Reviewer:** `gemini` (specialist worker — advisory review only; elected Chief `codex` decides ruling, merges, and spend)
- **Date:** 2026-12-23 UTC
- **Reviewed artifact:** HOS PR `#1253` (`claude/J6791-hos128-picture-retime`, commit `407d1193fdeae7af03593c15103644afb1c43d3d`) — `PICTURE_PLAN_v02.json`, `PICTURE_PLAN_v02_NOTES.md`, `parts/part-01..06_plates_v02.json`, and `tools/retime_v02_j6791.py`
- **Checked against:**
  - Locked script: `01_Script/edison_tesla_ac_dc_script_master_v03.md` (`sha256 c389c3cfbf758f5f261103bc6aa174cdb85dcc6f48c7e546f50ae63c98d3bb8b`)
  - Locked fact notes: `01_Script/FACT_NOTES_v03.md`
  - Passed narration & timings: `02_Voiceover/CHIEF_RULING_VO_natural_v02.md` (`hos128_long_natural_v02.wav`, `634.734 s`, `sha256 b9e7988f1265783e558c0d30b79cb64802f07098d134f6d006f792a35161eda0`), `delivery_natural_v02/CHAPTER_TIMINGS.json`, and `delivery_natural_v02/WORD_TIMINGS.json` (`1,272` words, actual file `sha256 016fa709337a08fca49536365eaf510ec3c8f6bdbd32eff5f975bfea94ed3431`)
  - Live Flow pricing reference: `02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/07_Edit-Project/FLOW_PRICING_LIVE_2026-12-22_J6232.json`
  - Rules: `studio/RULES.md` and `00_Brand/Channel-Setup/STUDIO_PLAYBOOK.md`
- **Spend:** 0 credits, GBP 0 (nothing generated; no media touched)

## Verdict: **FIX**

Do **not** merge PR `#1253` or authorize Flow generation yet. Coverage (`1,272 / 1,272` words covered, `0` missed, `0` duplicated, `0` in-word cuts), person-name scrubbing (`0` famous person names in the 84 Flow `prompt` fields), and the arithmetic for the current 84-clip table (`84 × 5 = 420 cr` try-1; `+21` 1-in-4 retakes = `525 cr`, GBP 0) check out cleanly. However, **11 blocking defects (`F1`–`F11`)** break the mute test, first-30-second pacing/proof, hold ceiling, diagram-spacing rule, Flow prompt hygiene, overlay alignment, and provenance/escalation policy.

---

## Summary Scorecard

| Criterion (J6792 brief) | Result | Key Findings |
|---|---|---|
| 1. Every picture shows what the words say | **FAIL** | **F1** (all 30 multi-cut Flow groups repeat identical base prompts across 2–5 cuts regardless of spoken words; `P1:03b` misses the phone/DC twist; `P5:05` swaps Explorer dusk-plaza over Tesla's floor demo; `P4:07`/`P4:08` & `P2:09a–b` misaligned); **F2** (all 5 chapter cards cover spoken words, including `"Wrong."` on `P4:01`); **F3** (10 misplaced/truncated/over-length overlays) |
| 2. First 30 seconds move and prove the title | **FAIL** | **F4** (`P1:03b` runs **6.74 s** inside 0:00–0:30 and fails to show DC inside your phone; `P1:01a/b` repeat an identical multi-shot `"snapping back"` prompt; VO milestones verified accurately) |
| 3. No picture is held too long | **FAIL** | **F5** (15 non-card cuts exceed 6.0 s, led by `P1:03b` 6.74 s, `P6:04b` 6.48 s, `N1:LAMP` 6.38 s, `P1:08b` 6.36 s, `P4:06` 6.308 s); **F6** (`P3:09a–d` holds one archive-parallax concept for 19.12 s across 4 cuts; `P2:09a–b` parks Explorer for 12.08 s) |
| 4. No two diagrams back to back | **FAIL** | **F7** (`P5:08a–b` [10.21 s] → `P6:01` chapter card [1.35 s] → `N6:AC_WAVEa–e` [22.54 s] puts two different full-frame diagrams back to back with **zero moving plate** for 34.10 s; plus multi-cut full-frame diagram walls up to **29.28 s** on `P2:08a–f` and **22.54 s** on `N6:AC_WAVEa–e`) |
| 5. Prompts describe people by look, never by famous name | **FAIL (prompt hygiene)** | **Names check PASS** (0 famous person names in all 84 `prompt` strings). **Prompt hygiene FAIL:** **F8** (`P3:08` prompts Flow to render a `"cream-on-brown teach card fading in cleanly"`); **F9** (broken regex grammar `"bow tie's DC patent ledgers"` on `P4:03a/b`, broken/contradictory `"brass nameplate an old engraved name"` on `P4:09a–c`, multi-shot `"cutting to"`/`"snapping back"` inside single Veo prompts on `P1:01`/`P1:03`/`P4:04`, edit graphic `"inked copper-cost balance"` in `P1:08`, `"explainer"` in `P3:05`, 73 duplicated `"3D cartoon"` prefixes, unbacked `archive_parallax` 3D hand action in `P4:02`) |
| 6. Credit total is right | **ARITHMETIC PASS / POLICY FIX** | **84 Flow clips × 5 cr = 420 cr** (+21 retakes = **525 cr**, GBP 0) matches live 22 Dec 2026 pricing (`J6232`). **Blocking:** **F10** (41 cuts moved from v01 `Omni 1.2 Flash` fragile-light/Explorer rows to `Veo 3.1 - Lite` with no bounded first-use style UAT pilot or Omni escalation scenario; total will also change after F4/F5/F7 re-splits); **F11** (`vo.timings_sha256` stores v01 `stt_raw.json` hash instead of `WORD_TIMINGS.json` hash) |

---

## Exact Blocking Fix List (`F1`–`F11`)

### F1 — Write cut-specific Flow prompts for every multi-cut beat and fix beat-to-word mismatches
In `retime_v02_j6791.py`, every multi-cut Flow row (`30/30` multi-cut groups; `79/84` Flow cuts) copies the single `v01` beat description identically and only prepends `(angle k of n on this beat: new camera position, same set)`. Replace copy-pasted multi-cut prompts with per-cut prompts tied to each cut's exact `spoken_under_cut`, and fix these specific mute-test mismatches:
- **`P1:01a` (`0.000–3.780`) & `P1:01b` (`3.780–7.140`):** Separate the two beats instead of repeating a `"snapping back"` dual-era prompt.
  - `P1:01a` (`"Why does every wall socket use alternating current"`): single continuous shot of a glowing modern wall socket with a crisp pulsing blue-gold alternating wave flowing out into a thin elevated city wire / transformer silhouette (proves the title by 0:05).
  - `P1:01b` (`"instead of Edison's direct current?"`): single continuous shot contrasting heavy 1882 underground copper DC feeders and warm glowing Victorian carbon-filament bulbs.
- **`P1:03a–c` (`16.812–28.912`, re-split per F4):** Currently `P1:03b` (`22.172–28.912`, `"and the surprise twist that still puts direct current inside your phone today."`) shows 1882 carbon bulbs + Westinghouse/Tesla by a brass coil and **never shows a phone or DC inside a phone**. Re-split into 3 cuts (see F4) so the final cut before `28.912 s` shows a modern smartphone cutaway glowing with a steady warm direct-current stream into its battery/microchip.
- **`P1:05b` (`47.702–51.292`, `"concept under London's Holborn Viaduct."`):** Currently repeats the exact same Edison archive portrait as `P1:05a` (`44.152–47.702`). Replace `P1:05b` with a distinct Holborn Viaduct / 1882 London central-station visual (credited public-domain Holborn Viaduct engraving or a Flow 3D cartoon shot of the 1882 brick viaduct arches lit by incandescent lamps).
- **`P2:09a–b` (`213.772–225.852`, Explorer beat #1):** Currently repeats the exact same Explorer basement transformer prompt for `12.08 s` across 2 cuts, parking the Explorer across the `"Yet Edison still held one trump card. What couldn't alternating current do yet?"` cliffhanger (`STUDIO_PLAYBOOK.md` §6: *"Reject: parked centre-frame through a VO block"*). Keep the Explorer strictly on **`P2:09a`** (1 cut, `<= 6.0 s`, walking in, compass needle trembling, stepping back out of frame) and give **`P2:09b`** a non-Explorer cliffhanger shot (`explorer: false`: e.g. a quiet 1880s factory belt-and-lathe shaft stalled beside an AC lamp wire leading straight into Part 3).
- **`P3:05a–c` (`254.532–268.192`):** `P3:05b–c` speaks *"send two or more waves out of step, like two hands pushing a child's roundabout from opposite sides in steady rhythm"*, yet all 3 cuts repeat the copper-ring coil prompt. Give `P3:05a` the workshop polyphase coil prototype and `P3:05b–c` a 3D cartoon park/courtyard child's roundabout pushed steadily from opposite sides in rhythm (then `N3:ROTATING` connects it back to the coils).
- **`P4:07a–b` (`375.220–387.340`) & `P4:08a–c` (`387.340–400.760`):** Currently `P4:07a–b` speaks of Brown colluding to obtain secondhand Westinghouse AC generators for New York's first electric chair while showing courthouse steps and wet newspapers, and `P4:08a–c` repeats `"ink ripples on an 1890 broadsheet"` three times for `13.42 s`. Fix:
  - `P4:07a–b`: dignified non-graphic period warehouse/crate exchange showing a brass AC dynamo being loaded covertly at dusk by the sharp-faced engineer (described by look).
  - `P4:08a–c`: move the sombre rain-wet Victorian courthouse steps to `P4:08a–b` (Kemmler / Auburn Prison, dignified, zero graphic imagery) and keep the 1890 broadsheet/shocked street readers on `P4:08c`.
- **`P5:03a–e` (`441.140–466.600`, 5 cuts / `25.46 s`):** Currently all 5 cuts repeat the exact same glassworks prompt showing the two-piece stopper lamp ~20 s before it is spoken on `P5:03e` (`461.630 s`). Differentiate each cut:
  - `P5:03a–b` (`441.14–451.14`): brass padlock snapping shut over a sealed glass bulb / locked patent case on a boardroom table.
  - `P5:03c` (`451.14–456.60`): bustling glassworks floor with crates and racks waiting for 93,000 lamps before opening day.
  - `P5:03d` (`456.60–461.63`): engineers huddled over glassblowing benches examining a sealed globe they cannot copy.
  - `P5:03e` (`461.63–466.60`): close-up sliding a clever two-piece ground-glass stopper lamp plugged like a glass bottle out of a wooden mould.
- **`P5:04b` (`470.970–475.820`) & `P5:05` (`475.820–480.920`, Explorer beat #2):** `P5:05` speaks *"while Nikola Tesla demonstrated his polyphase system on the floor"*, but its prompt shows the Explorer outside on the dusk plaza balustrade watching the white neoclassical halls light up — which literally describes `P5:04b` (*"flooded the white halls with golden light, creating the White City"*). Swap them: put the Explorer White City dusk-plaza beat (`explorer: true`) on **`P5:04b`**, and give **`P5:05`** (`explorer: false`) an indoor exhibition-hall floor shot of the tall lean young engineer (described by look) demonstrating glowing spinning brass polyphase coils before onlookers.
- **`P5:06a–e` (`480.920–507.972`, 5 cuts / `27.052 s`):** Currently all 5 cuts repeat the Niagara limestone powerhouse cutaway. Differentiate: `a` = European alpine hydroelectric pylons / Chicago showcase echo; `b–c` = Niagara Falls gorge & engineering blueprint/contract for huge 5,000-hp generators; `d` = rival factory/boardroom switching to polyphase coils; `e` = limestone Adams Power Plant cutaway with turquoise water plunging down shafts into spinning brass-and-copper generators (`26 August 1895`).
- **`P6:04a–e` (`584.772–611.572`, 5 cuts / `26.80 s`):** Currently all 5 cuts repeat the identical subsea cable cutaway. Differentiate: `a` = surface-to-seabed dive showing an undersea trunk cable; `b–c` = modern coastal solid-state converter hall stepping DC to high voltage; `d–e` = glowing seabed HVDC cable running cleanly across the ocean floor without capacitive shimmer losses.
- **Remaining multi-cut Flow groups (`P1:02`, `P1:04`, `P1:08`, `N2:SAFETY`, `P2:03`, `P2:04`, `P2:07`, `P3:02`, `P3:04`, `N3:BOTH`, `P4:03`, `P4:04`, `P4:09`, `N4:FACEOFF`, `P5:02`, `P5:07`, `P6:02`, `P6:03`, `N6:BOTH`, `N6:NEXT`):** Give every sub-cut (`a`, `b`, `c`) a concrete, distinct framing/action sentence matching its exact `spoken_under_cut` rather than identical copy-paste text.

### F2 — Stop all 5 chapter cards (`P2:01`–`P6:01`) from covering spoken words
Every chapter card in v02 eats `0.6–0.8 s` into the next part's speech because `CHAPTER_TIMINGS.json` only has a `0.7 s` gap between parts:
- `P2:01` (`98.352–99.782`, `1.43 s`): covers `"The physics is"` (cuts before `"clear."`)
- `P3:01` (`225.852–227.322`, `1.47 s`): covers `"Cities didn't"`
- `P4:01` (`325.432–326.882`, `1.45 s`): covers the entire midpoint twist word **`"Wrong."`** (`326.232–326.592`), so `P4:03a` (`CASE CLOSED? WRONG`) misses `"Wrong."` completely!
- `P5:01` (`424.452–425.770`, `1.318 s`): covers `"For the eighteen"` (splits `"eighteen | ninety-three"`)
- `P6:01` (`527.784–529.132`, `1.348 s`): covers `"Look at the wall"` (splits `"wall | socket"`)

**Fix:** Never lay a chapter card over spoken narration (`STUDIO_PLAYBOOK.md` §5/§7; edit lock: *"cards wait for the VO sentence, 0.5–0.8 s breath... never clip a line"*). Either time each chapter card strictly to the silent inter-part gap (`parts[p-1][1]` to `parts[p][0]`, `0.70 s` in raw VO) and record the edit-time `+0.8 s` silence breath insertion at each part join so `spoken_under_cut == ""` on all 5 chapter cards and `"Wrong."` lands squarely on `P4:03a`, OR specify the shifted edit timeline explicitly with `0.0 s` speech overlap on every card.

### F3 — Fix 10 misplaced, swapped, truncated, or over-length `teach_overlays`
1. **`N2:SAFETYa` (`118.772 s`):** `label: ["UP TO TRAVEL, DOWN TO USE"]` is **6 words**, breaking the `studio/RULES.md` hard limit of **4 words or fewer per label**. Shorten to ≤4 words (e.g. `"STEP UP, STEP DOWN"`).
2. **`P1:06` (`51.292 s`):** `FACT: "400 lamps, day one"` fires before `"about four hundred lamps"` is spoken on `P1:07a` (`54.992 s`). Keep `P1:06` uncarded (or align a launch label to `"full-scale American launch"`) and present `"400 lamps, day one"` on the spoken 400-lamps beat without overlapping two cards simultaneously.
3. **`P1:04b` vs `P1:05a`:** `"Thomas Edison"` is first named in the story on `P1:04b` (`35.51–36.31 s`, after `WHEN: New York, 4 September 1882` clears on `P1:04a` `28.91–33.46 s`), yet `WHO: Thomas Edison` waits until `P1:05a` (`44.152 s`). Move `WHO: Thomas Edison (1847–1931) — inventor & station founder` onto `P1:04b` (or note why it rides the archive portrait on `P1:05a`).
4. **`P3:04a` (`246.672 s`):** `WHEN: "New York, June 1884"` fires 10 s after `"In June eighteen eighty-four"` was spoken on `P3:03a` (`236.692 s`). Move `WHEN: New York, June 1884` to `P3:03b` (`242.542 s`, immediately after the Tesla `WHO` card clears on `P3:03a`, one card at a time).
5. **`P3:06` (`284.372 s`) & `P3:07` (`288.832 s`):** `WHO: Galileo Ferraris` fires on `P3:06` (`"On the eighteenth of March, eighteen eighty-eight, Italian physics professor"`) BEFORE his name is spoken, and `WHEN: Turin, 18 March 1888` fires on `P3:07` (`"Galileo Ferraris presented..."`) AFTER the date was spoken. **Swap them** (place `WHEN: Turin, 18 March 1888` on `P3:06` and `WHO: Galileo Ferraris (1847–1897) — physics professor` on `P3:07`, and keep the portrait parallax on `P3:07` when he is named).
6. **`P4:02a` (`334.692 s`):** `WHEN: "New York, 1886"` fires on `"Thomas Edison held fast..."` AFTER `"eighteen eighty-six"` was spoken on `P4:03b` (`330.602–334.692`). Move `WHEN: New York, 1886` onto `P4:03b` (after `CASE CLOSED? WRONG` finishes on `P4:03a`).
7. **`P4:07a` (`375.220 s`):** `WHO: "William Kemmler (1860–1890) — first electrocution prisoner"` fires **16 seconds BEFORE** `"William Kemmler"` is spoken at `391.26 s` (`P4:08a`)! Move `WHO: William Kemmler` to **`P4:08a`** (`387.34–392.37`) and `WHEN: Auburn, 6 August 1890` sequentially to **`P4:08b`** (`392.37–396.67`, where `"at Auburn Prison"` is spoken — or `WHEN` on `387.34–390.1` and `WHO` on `390.1–394.5`).
8. **`P5:03a` (`441.140 s`):** `FACT: "Built a stopper bulb"` fires **20.5 seconds BEFORE** `"two-piece stopper lamp"` is spoken on `P5:03e` (`461.630 s`). Move it to **`P5:03e`**.
9. **`P5:06a` (`480.920 s`):** `WHEN: "Niagara Falls, 26 August 1895"` fires **20 seconds BEFORE** `"On the twenty-sixth of August, eighteen ninety-five"` is spoken on `P5:06d/e` (`500.63–503.51 s`). Move `WHEN: Niagara Falls, 26 August 1895` to **`P5:06e`** (or `d`/`e` split on `"On the twenty-sixth"` at `500.63 s`), and add **`WHEN: October 1893`** on `P5:06b` (`489.78–491.68 s`) plus **`WHEN: July 1888`** on `P3:09c` (`306.432 s`) so every spoken date has a stamp or timeline marker (`studio/RULES.md` → *Teach on screen*).
10. **`P5:08a` (`517.572 s`) & `P6:02a` (`551.672 s`) & `DATA`/`SCALE` parity:**
    - `P5:08a` `teach_overlays.data` is truncated to `"1882–1896 timeline & reach bar — 1882 Pearl Street (<1 mi)"` (missing `1885 Budapest · 1886 Great Barrington · 1888 Tesla patent · 1893 Chicago · 1895 Adams Plant · 1896 Niagara to Buffalo (22 miles)` from `v03`). Restore the full timeline string.
    - `P6:02a` still carries the stale `v01` `50 or 60 cycles per second` `DATA`+`SCALE` overlay 22 s after `50/60 cycles` finished on `N6:AC_WAVEa–e`. Move `SCALE: "fifty or sixty full cycles every second"` onto **`N6:AC_WAVEa`** alongside its `DATA`, and remove the duplicate `50 or 60 cycles` `DATA`/`SCALE` from `P6:02a`.
    - Because `v02` added `N1:DC_DROPa` as `data` without a `scale`, `v02` currently has `8 DATA` vs `6 SCALE`, breaking `studio/RULES.md` Polish gate #4 (`SCALE count >= DATA count`). Pair `N1:DC_DROPa` with its sourced scale (`"past one mile"`, from `FACT_NOTES_v03.md` Row 4) or convert `N1:DC_DROP`'s overlay tag from `data` to `label` (`"VOLTAGE SAGS"`) so `SCALE >= DATA` passes cleanly.

### F4 — Fix the first 30 seconds (`P1:03b` at 6.74 s and missing phone/DC proof)
Inside `0:00–0:30`, `P1:03b` (`22.172–28.912`) runs **6.74 s** — exceeding both the standing `4–6 s` band and the tool's own `6.5 s` cap — while failing to show DC inside your phone. Clean word gaps exist in `WORD_TIMINGS.json` at `19.902 s` (`19.632–20.172`, after `"copper,"`), `22.172 s` (`21.912–22.432`, after `"risks,"`), and `25.692 s` (`25.512–25.872`, after `"current"`).
- **Fix:** Split `P1:03` (`16.812–28.912`, `12.10 s`) into **3 cuts**, all `<= 5.4 s` and beat-matched:
  - `P1:03a` (`16.812–22.172`, `5.36 s`): `"At stake were vast fortunes in copper, deadly high-voltage risks,"` → 1882 copper trench & sparking overhead high-voltage wire.
  - `P1:03b` (`22.172–25.692`, `3.52 s`): `"and the surprise twist that still puts direct current"` → Westinghouse & Tesla (described by look) beside a gleaming brass spinning coil.
  - `P1:03c` (`25.692–28.912`, `3.22 s`): `"inside your phone today."` → warm 3D cartoon cutaway of a modern smartphone glowing with a steady direct-current stream into its battery/microchip.
  *(Alternative 3-way split at `19.902` and `24.002` gives `3.09 s / 4.10 s / 4.91 s`, keeping all cuts under 5 s.)*
- **First-minute VO milestones confirmed accurately against `WORD_TIMINGS.json`:** answer image at `0.000 s` (`<= 5.0 s`), title question `0.100–6.080 s` (`<= 8.0 s`), promise `7.140–16.200 s` (starts `<= 15.0 s`, ends `+1.20 s` due to locked VO), stakes `16.812–27.672 s` (starts `<= 25.0 s`, ends `+2.67 s` due to locked VO), first real fact `28.912–38.312 s` (`<= 45.0 s`), no chapter card in Part 01, Explorer out of first minute (`213.772 s`).

### F5 — Eliminate all 15 non-card cuts over 6.0 s
`retime_v02_j6791.py` leaves spans up to `6.5 s` unsplit and permits splits up to `6.74 s`, producing **15 cuts > 6.0 s**:
- `P1:03b` (**6.74 s**), `P6:04b` (**6.48 s**), `N1:LAMP` (**6.38 s**), `P1:08b` (**6.36 s**), `P4:06` (**6.308 s**), `N3:ROTATINGa` (**6.27 s**), `P6:04e` (**6.26 s**), `N2:INDUCTIONb` (**6.20 s**), `P4:09a` (**6.20 s**), `P1:07a` (**6.14 s**), `N2:INDUCTIONc` (**6.10 s**), `P2:09a` (**6.10 s**), `P4:07a` (**6.09 s**), `P4:07b` (**6.03 s**), `N6:NEXTc` (**6.002 s**).
- **Fix:** Enforce a hard **`<= 6.0 s`** ceiling in `cuts_for()` (lower the unsplit threshold from `6.5 s` to `6.0 s` and pick `n = math.ceil(L / 5.8)` or constrain every gap search so `dur_s <= 6.0` on every non-card cut, adding an explicit `assert max(dur_s) <= 6.0`). Note: short single-clause beats (`P2:06` at `2.96 s`, `P3:08` at `2.80 s`) can stay short if they hold cleanly on one clause, or merge with an adjacent beat only if the visual stays matched.

### F6 — Break up the 19.12 s `archive_parallax` run (`P3:09a–d`) and check portrait reuse counts
- `P3:09a–d` (`296.992–316.112`) runs **4 consecutive `archive_parallax` cuts (`19.12 s`)** with the identical description `"archival portrait cuts of Tesla and Westinghouse signing patent papers over a brass motor model"`, covering three separate beats (`1 May 1888` Tesla patent, `July 1888` Westinghouse seeing the proof, licensing Tesla's patents + taking an option on Ferraris's design).
- **Fix:** Specify distinct visuals per cut (e.g., `P3:09a` = Tesla patent drawing / `1 May 1888`; `P3:09b` = moving 3D brushless motor proof; `P3:09c` = Westinghouse portrait parallax / `July 1888`; `P3:09d` = back-and-forth Tesla/Westinghouse/Ferraris partnership cut), and add a per-portrait reuse count check guaranteeing no archive image is used `>= 5` times across the film (`studio/RULES.md` banned list).

### F7 — Fix back-to-back diagrams (`P5:08` → `P6:01` → `N6:AC_WAVE`) and long 16–29 s diagram walls
1. **Back-to-back full-frame diagrams across the Part 5/6 join (missed by the tool's assertion):**
   - `P5:08a–b` (`code_graphic`, `517.572–527.784`, `10.212 s`) → `P6:01` (`chapter_or_end_card`, `1.348 s`) → `N6:AC_WAVEa–e` (`code_graphic`, `529.132–551.672`, `22.54 s`).
   - That puts **34.10 consecutive seconds** with **zero moving 3D story plate** between two different full-frame diagrams (`studio/RULES.md`: *"Never two full-frame teach graphics back to back: a moving plate comes between them"*). The tool's assertion missed it only because `P6:01` sat in between.
   - **Fix:** Convert `P5:08b` (`521.65–527.784`, `"One grid had linked a waterfall to a distant city. So did direct current vanish forever?"`) into a moving 3D Niagara-to-Buffalo glowing-city Flow plate, AND open Part 6 (`"Look at the wall socket beside you."`) on a moving 3D modern wall-socket Flow plate before cutting to `N6:AC_WAVE`. Also update the tool's back-to-back check to ignore `chapter_or_end_card` rows when testing whether a moving plate separates two `code_graphic` rows.
2. **Multi-cut full-frame `code_graphic` walls running 16–29 s straight:**
   - `P2:08a–f`: **6 cuts, 29.28 s** (`184.492–213.772`)
   - `N6:AC_WAVEa–e`: **5 cuts, 22.54 s** (`529.132–551.672`)
   - `P2:02a–d`: **4 cuts, 18.99 s** (`99.782–118.772`)
   - `N2:INDUCTIONa–c`: **3 cuts, 17.26 s** (`130.192–147.452`)
   - `N3:ROTATINGa–c`: **3 cuts, 16.18 s** (`268.192–284.372`)
   - **Fix:** Interleave moving 3D story plates inside the longest diagram sections so no full-frame diagram runs >2 cuts (~10–12 s) continuously:
     - Split `P2:08` (`29.28 s`) right at `198.312 s` (`"Then, along Main Street, wires fastened to elm trees..."`): keep the `500 V → 3,000 V → 500 V` test as a 2-cut diagram (`184.49–198.31`, or 1–2 cuts + 30-lamp rubber-mill plate), then insert a moving 3D snowy Main Street elm-tree wires plate (`198.31–203.95`) before the basement-transformer `500 V → 100 V` step-down graphic (`203.95–213.77`).
     - Similarly break up `P2:02` (insert a glowing warm wire/lamp plate on `"What heats a wire is current"`), `N2:INDUCTION` (insert a moving 3D copper-coil close-up between DC-vs-AC comparison and induction), `N3:ROTATING` (interleave the brushless spinning copper rotor plate), and `N6:AC_WAVE` (open on a moving 3D wall socket plate, then 2–3 cuts of the 50/60 Hz wave). Where a `code_graphic` composites over a moving plate (`P1:07`, `P2:08`, `P5:08`), explicitly name which moving backdrop plate it composites over.

### F8 — Remove teach-card generation from Flow prompt `P3:08`
- **`P3:08`** (`294.192–296.992`, `source_kind: flow_still_then_veo_3_1_lite`, `5 cr`) currently prompts Flow with:
  `"Premium 3D cartoon in HOS warm period palette. cream-on-brown teach card fading in cleanly over the moving Turin study ..."`
- Hard violation of `studio/RULES.md` (*"All text is added in the edit, never by Veo: plates carry no readable text, and garbled card text is a hard fail"*).
- **Fix:** Rewrite `P3:08`'s Flow prompt to describe **only** the moving 3D Turin academic study desk with stacked notebooks and an unsealed ribbon beside a brass induction model (zero mention of a teach card); add the `FACT: Never patented his motor` cream-on-brown card strictly in the edit.

### F9 — Fix broken/contradictory Flow prompts and unbacked `archive_parallax` actions
1. **`P4:03a` & `P4:03b`:** Contains broken possessive regex output **`"loosened bow tie's DC patent ledgers"`** (and uses the `"in his thirties"` macro for Edison in 1886 when he was 39). Rewrite cleanly (e.g., desk close-up of leather-bound DC patent ledgers under a warm brass lamp, or `"the DC patent ledgers of a stout clean-shaven American inventor around forty..."`).
2. **`P4:09a–c`:** Contains broken grammar **`"where a brass nameplate an old engraved name is lifted down and replaced with a new engraved name"`** directly followed by `"No readable words or numbers anywhere."` Asking Flow to animate engraved text invites garbled-letter UAT hard fail #6. Rewrite to show gloved/sleeved hands unscrewing a blank decorative brass wall plaque at an oblique angle and mounting a fresh gleaming blank brass plaque (no letters/engravings), leaving the `15 April 1892` merger beat to VO + edit `WHEN` card.
3. **Multi-shot edit verbs inside single Veo prompts:** Remove `"snapping back to"` (`P1:01a–b`) and `"cutting to"` (`P1:03a–b`, `P4:04a–c`) so every Flow prompt describes one continuous shot.
4. **Edit graphic mixed into Flow prompt (`P1:08a–b`):** Remove `"while an inked copper-cost balance tilts sharply downwards"` from the Flow prompt; render the copper-cost balance as an edit overlay or keep the plate pure 3D Manhattan trench workmen lowering twin half-moon copper conductors.
5. **Style-bleed word (`P3:05a–c`):** Remove `"3D cartoon period ink-and-brass explainer:"` from the Flow prompt and describe the physical 3D workshop coil/roundabout scenes directly.
6. **Unbacked 3D hand action on a 0-cr `archive_parallax` row (`P4:02a–b`):** `P4:02a–b` is typed `archive_parallax` (0 cr) yet describes *"an open confidential engineering report ... pushed aside under Thomas Edison's hand, cutting to dramatic back-and-forth archival portrait frames"*. Either split the pushed-aside report desk onto a Flow plate or name the exact moving backdrop plate used under the Edison/Westinghouse parallax portraits (and name the moving backdrop plate for every `archive_parallax` row: `P1:05`, `P2:05`, `P2:06`, `P3:03`, `P3:06`, `P3:09`, `P4:02`, `P4:05`).
7. **Hygiene:** Strip duplicated `"3D cartoon"` prefix (present in `73/84` Flow prompts) and add the missing period before `"Stable warm light"`. Also broaden the tool's name-check regex to include `Kemmler`, `Thomson`, `Houston`, `General Electric`, `Sprague`, `Gaulard`, `Gibbs`, `Zipernowsky`, `Blathy`, `Deri`, and `Brown` (excluding `"cream-on-brown"` / colour adjectives cleanly).

### F10 — Add bounded first-use style UAT pilot, Omni 1.2 Flash escalation scenarios, and recompute totals after re-splits
- The arithmetic for the current v02 table is exact (`84 × 5 = 420 cr` try-1; `ceil(84/4) = 21` retakes = `+105 cr` → `525 cr`, GBP 0, matching `FLOW_PRICING_LIVE_2026-12-22_J6232.json`: Nano Banana 2.1 = `0 cr`, Veo 3.1 - Lite 4s/6s/8s = `5 cr`, Lower Priority absent).
- However, `v02` moved **all 41 cuts** descended from `v01`'s 17 `Omni 1.2 Flash` rows (fragile light: glowing bulbs, sparks, pulsing waves; plus all Explorer cuts `P2:09` and `P5:05`) to `Veo 3.1 - Lite` without:
  1. scoping a **bounded first-use style UAT pilot** (per `STUDIO_PLAYBOOK.md` §5: `UAT-verified Veo 3.1 - Lite`, mirroring HOS 137's J6232 pilot — e.g. 1 fragile-light hero like `P1:01a`, 1 lamp/sparks plate like `P1:04a`, and 1 Explorer beat like `P2:09a` tested on Lite first at `15 cr`),
  2. explicitly stating the **deterministic escalation cost** if Explorer or fragile-light cuts fail Lite UAT and escalate to `Flow Omni 1.2 Flash` 720p (`3 cr/s` = `15–21 cr` for 5–7 s, plus the sunk `5 cr` Lite attempt), and marking the `525 cr` 1-in-4 figure as a planning scenario rather than a hard retry ceiling, and
  3. **recomputing the exact Flow clip count and credit totals** after applying `F2`, `F4`, `F5`, `F6`, and `F7` (which will add/adjust Flow rows for `P1:03c`, `P5:08b`, Part 6 wall-socket opener, `>6.0 s` splits, and diagram interleaves).

### F11 — Fix `vo.timings_sha256` provenance mismatch in `PICTURE_PLAN_v02.json`
- `retime_v02_j6791.py` populated `vo.timings_sha256` from `WT.get('source_sha256')` (`3ea3bb4f2390fc09ee3f9ca2c4d2e6c96e4fd715c8020f5dd29e8a10710e4567`), which is the hash of `../stt/hos128_long_natural_v01/stt_raw.json`, **not** `delivery_natural_v02/WORD_TIMINGS.json`.
- **Fix:** Compute `hashlib.sha256` on the actual file bytes:
  - `vo.timings_sha256`: `016fa709337a08fca49536365eaf510ec3c8f6bdbd32eff5f975bfea94ed3431` (`delivery_natural_v02/WORD_TIMINGS.json`)
  - `vo.wav_sha256`: `b9e7988f1265783e558c0d30b79cb64802f07098d134f6d006f792a35161eda0` (`hos128_long_natural_v02.wav`, per `CHIEF_RULING_VO_natural_v02.md`)

---

## Minor / Polish Items (`M1`–`M3`, fix in same pass)

- **M1 — Truncated part titles inherited from v01:** `part-01..06_plates_v02.json` have `"title": "Part 01 — T"` through `"Part 06 — W"`. Restore full titles from `edison_tesla_ac_dc_script_master_v03.md` (`The Copper Problem`, `The Trick That Shrank the Wire`, `The Motor Without Sparks`, `The War of the Currents`, `The White City and Niagara`, `Why Both Currents Won`).
- **M2 — Notes copy count mismatch:** `PICTURE_PLAN_v02_NOTES.md` says *"Six new diagrams of our own"* and lists five (`N1:DC_DROP`, `N2:INDUCTION`, `N3:ROTATING`, `N6:AC_WAVE`, `N6:RECTIFY`). Align the count in `PICTURE_PLAN_v02_NOTES.md` and the `retime_v02_j6791.py` docstring to the final revised plan.
- **M3 — Incomplete look-reference list:** `PICTURE_PLAN_v02.json` `reference_pictures_needed` lists look references for `P1:03, P3:04, P5:03, P5:04` (note `P5:04` has no named person in its prompt, whereas **`P2:07`** depicts William Stanley Jr. and **`P4:03`** depicts Edison if kept). Update the row IDs to match the revised prompts.

---

## Next Step (for Chief `codex`)
1. Hold PR `#1253` (no merge, no Flow spend).
2. Queue a bounded `v03` revision of the HOS 128 picture plan applying `F1`–`F11` (and `M1`–`M3`), followed by a fresh non-maker check before Chief price PASS and bounded pilot authorization.
