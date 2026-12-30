# J7470: HOS 128 — Timeline Detector Clear, Kept-Asset Audit & No-Spend Edit Proposal for `N2:SAFETYa` (2:02)

Date: 30 December 2026
Worker: `macbook-2` (MacBook Pro worker; £0 spent, 0 credits spent, no generation, no edits to `cut_v04` or `cut_v05`)
Status: **Parked for Chief ruling on the `N2:SAFETYa` replacement approach before building `cut_v06`.** No KEEP, no watch staging, no upload or scheduling.

---

## 1. Timeline-strip detector hits cleared (Chief-authorised)

Added the two narrowly scoped `split panel` entries authorised by Elected Chief (codex, 30 Dec 2026, J7470) in `07_Edit-Project/REVIEWED_OK_CUT_J7470_v02.json` (preserving `REVIEWED_OK_CUT_J6862_v01.json` untouched):

- `archive_p1_04a` (`split panel`): cites `evidence_J7467/v05_P1_04a_31.19.jpg` (`sha256: 0d2be720bc1b9e2f9cdd87616b4836cf0573e573ae611f89b40224c907467a50`) — framed archive plate above intentional house walnut timeline strip (`Pearl Street, 1882`).
- `archive_p5_04a` (`split panel`): cites `evidence_J7467/v05_P5_04a_471.31.jpg` (`sha256: 5321e38b9926335f817c9278004827ec5b74f4afe2511889d451ca8fba268abc`) — framed archive plate above intentional house walnut timeline strip (`Chicago Fair, 1893`).
- Both frames were directly inspected in this session; no reuse waiver was added.

### Verification on preserved `cut_v05` (`hos128_cut_v05_with_music.mp4`, `sha256: a44e5feaca7084543fd7eb32850bc8d408b7959dea85a30d1d394c1856afaaa3`)

Running only the gate commands against `cut_v05` with `REVIEWED_OK_CUT_J7470_v02.json`:

- **`polish_gate.py`: PASS** (`0 of 151 rows failed, 11 to look at` — same 11 low-detail warns as v04/v05; `P1:04a` and `P5:04a` report `ok (reviewed_ok: split panel: horizontal seam at 0.807)`).
- **`picture_qa.py`: FAIL (`1 of 151 cuts fail, 11 to look at`)** — the sole remaining failure is:
  `FAIL 2:02 row N2:SAFETYa flow_n2_safetya: reuse: same stretch as 0:21 (give it a new stretch, or a new render)`

---

## 2. Full kept-asset audit for `N2:SAFETYa` (119.572–125.152 s, 5.580 s)

**Spoken line at `N2:SAFETYa`:** *"The catch was safety. You cannot feed thousands of volts straight into a house lamp."*
**Preserved opening insert (`P1:03a2`, 19.900–22.172 s):** `flow_n2_safetya` (`N2_SAFETYa_lite8s_t01_silent.mp4`, `sha256: 8f7fdcf5a0797ea7f6578f68a3dca0b4c7286f01104605d419a177f38e36dfb1`), with `WAR OF CURRENTS` on `P1:03a` (16.812–19.900 s) only.

**Finding: No different existing kept, relevant safety picture exists in Film 128 or in the HOS film library.**

| Asset pool checked | Total | Used in `cuts_v05` | Unused / extra | Why unsuitable as an existing kept safety replacement |
|---|---:|---:|---:|---|
| Film 128 kept Flow clips (`CLIP_DECISIONS_v02.json` / `CLIPS_MANIFEST_v01.json`) | 104 | 103 | 1 (`flow_n6_ac_waved`) | All 103 already-used clips are 8.0 s (`video: true`, `framing.offset: 0.0`). Because `SAME_STRETCH = 10.0 s` in `picture_qa.py`, reusing *any* of those 103 clips a second time produces the same `reuse: same stretch as m:ss` FAIL. The sole unused kept clip, `N6_AC_WAVEd_lite8s_t01_silent.mp4` (dropped when the repeated Part 6 sentence was deleted in v04), was visually inspected (`N6_AC_WAVEd_t1.png`): a calm modern wooden kitchen table with a loaf of bread, ceramic bowl, hanging dome lamp, and twilight window with distant power pylons — peaceful/modern, not 1880s high-voltage danger. |
| Film 128 superseded takes in `04_Generated-Clips/clips_v01/` | 3 | 0 | 3 (`N6_AC_WAVEa_t01`, `P4_04b_t01`, `P5_03f_t01`) | **Not kept.** All 3 were explicitly rejected (`decision: "FIX"`) in `CLIP_DECISIONS_v01.json`: speckled dust motes over modern wall socket (`N6:AC_WAVEa`); anachronistic 20th-century motor cars in 1888 New York (`P4:04b`); sawdust burst from a mould (`P5:03f`). |
| Film 128 kept archive plates (`ARCHIVE_MANIFEST_J6857_v01.json`) | 20 | 20 | 0 | All 20 are already used in `cuts_v05.json` (`video: true`, `framing.offset: 0.0`), and none depicts high voltage into a house lamp. |
| Film 128 code graphics (`DIAGRAMS_MANIFEST_v01_J6856.json`) | 28 | 20 (+6 cards) | 1 (`code_graphic_n6_ac_wavee`) | The sole unused graphic is `N6:AC_WAVEe` (`TWICE EVERY CYCLE`, dropped with the Part 6 repeat) — unrelated to safety. |
| Film 128 thumbnail plates (`08_Thumbnail/_assets_v01/`) | 3 | 0 | 3 static PNGs | Static stills, not kept moving film clips; HOS `studio/RULES.md` forbids Ken Burns / static still pushes on non-archive plates. `thumb_C_high_voltage` depicts the Explorer beside a glowing library ring transformer, not a house lamp. |
| Other HOS films (`008_Lightning-Franklin`, `136_Oppenheimer`, `137_Accidental-Inventions`, etc.) | Audited | — | — | `PICTURE_PLAN_v03.json` `library_reuse` records zero reusable Edison/Tesla/Westinghouse plates. Directly inspected `008_Lightning-Franklin` frames (`01_house_rod_t1.mp4`, `07_giant_spark_t1.mp4`, `02_salon_spark_j2241_t4.mp4`): 1750s colonial Philadelphia (tricorne hats, church steeples, natural lightning, glass-rod salon static) — wrong century and phenomenon. `137` (`P1:06.3` dimming bulb, `P2:03b.1` rubber on stove) and `136` (`P3:48a` rejected `FIX`) have no relevant kept clip. |
| Extending `N2:SAFETYb` across `N2:SAFETYa` + `N2:SAFETYb` | — | — | — | Combined span is 11.42 s (119.572–130.992 s), exceeding `N2_SAFETYb_lite8s_t01_silent.mp4`'s 8.0 s length, and `N2:SAFETYb` depicts a safe step-down box on a porch rather than high-voltage danger. |

Per J7470: *"If no suitable kept picture exists, return a concrete no-spend edit proposal to Chief; do not generate, spend, drop the opening change, mirror/crop to evade reuse, or waive reuse globally."* Accordingly, `cut_v06` was **not** built yet, `cut_v04` and `cut_v05` remain untouched, and no credit or money was spent.

---

## 3. Concrete No-Spend Edit Proposal for Chief

All proposals below preserve `P1:03a2` (`flow_n2_safetya` at 19.900–22.172 s), keep `WAR OF CURRENTS` on `P1:03a` (16.812–19.900 s) only, retain the v05 frame-accurate timing correction (`0` cuts on speech), keep the J6962 repeated-sentence deletion and byte-identical v04 audio (`hos128_vo_edit_v04.wav`, `hos128_sfx_v04.wav`, `bed_v04_laid.wav`), and produce a new version `cut_v06` without touching `cut_v04` or `cut_v05`.

### Proposal A (Recommended — £0 / 0 Flow credits, no generation): One new public-domain 1889/1890 Wikimedia Commons archive plate (`archive_n2_safetya`) in house walnut/gold framed style

Prepare one new historical archive plate for `N2:SAFETYa` (119.572–125.152 s, 5.580 s) using the exact same framed-archive-plate recipe as Film 128's existing 20 archive plates (dark warm backdrop with subtle motion/parallax, walnut/gold border, bottom-left white Didot italic source credit per Polish Pass §5, no timeline strip since no date is spoken on this line).

Two directly inspected, verified Public Domain Wikimedia Commons candidates (neither is in Film 128's existing 20 archive plates):

1. **Candidate A1 (period sepia engraving — closest match to HOS house documentary tone):**
   - Wikimedia Commons: `File:New York utility lines in 1890.jpg` (`https://commons.wikimedia.org/wiki/File:New_York_utility_lines_in_1890.jpg`)
   - Verified metadata: `774×960` JPEG, **Public domain** (1913 print depicting 1890 Broadway overhead electric/telegraph wire tangle).
   - Direct visual inspection: crisp sepia period etching of massive tangled overhead utility lines towering over 1890 Broadway (horse-drawn streetcar, pedestrians, dense spiderweb of wires). Matches the sepia engraving palette of `P1:04a` (Pearl Street) and `P1:05b` (Holborn Viaduct); zero macabre/graphic content; sits at ~0.8× inside a framed ~760 px plate (no upscaling).
2. **Candidate A2 (1889 colour satirical lithograph — literal bulb + high-voltage wire hazard):**
   - Wikimedia Commons: `File:The Unrestrained Demon (anti-electricity cartoon) 02.jpg` (`https://commons.wikimedia.org/wiki/File:The_Unrestrained_Demon_(anti-electricity_cartoon)_02.jpg`)
   - Verified metadata: `1112×1280` JPEG, **Public domain** (1889 *Judge* magazine artwork depicting the 1889 New York electric-wire panic).
   - Direct visual inspection: colour lithograph showing an incandescent lamp bulb mounted over a skull atop tangled `"ELECTRIC LIGHT"` pole wires with electrocuted lineman/horse below and `"AN UNRESTRAINED DEMON."` caption at bottom. Literally ties high-voltage wires to a lamp bulb, though Chief should weigh whether its macabre skull/dead-horse cartoon imagery suits Part 2's physics explanation (vs Candidate A1's straight documentary engraving).

**Why Proposal A is the cleanest £0 path:**
- **0 reuse failures, 0 reuse waivers:** brand-new unique source `archive_n2_safetya` verified against all 151 cuts.
- **Respects HOS Teach-on-Screen rules:** immediately before `N2:SAFETYa` are two consecutive parchment code graphics (`P2:02c` 109.832–114.642 s and `P2:02d` 114.642–119.572 s). Placing a dark-backdrop framed archive plate at `N2:SAFETYa` breaks that graphic run cleanly before `N2:SAFETYb`'s 3D cartoon porch shot.
- **Zero spend, zero generation:** only requires Chief pick (Candidate A1 vs A2), archive prep + `ARCHIVE_MANIFEST` / `11_Upload-Package` credit update, and `cut_v06` splice + full gate rerun (`picture_qa`, `polish_gate`, `music_gate --video`, `sfx_kit level`, `ebur128`, `cut_verify`, frame inspection, SHA-verified studio-live + Mini archive copies).

### Proposal B (£0 / 0 Flow credits, no generation — NOT recommended unless Chief waives back-to-back teach graphics): New house-style animated code graphic (`code_graphic_n2_safetya`)

- Render a new 5.580 s house parchment diagram (`THOUSANDS OF VOLTS → HOUSE LAMP` hazard comparison) matching Film 128's `J6856_diagrams_v01` kit.
- **Trade-off flagged transparently:** `P2:02c` (109.832–114.642 s) and `P2:02d` (114.642–119.572 s) are already back-to-back parchment code graphics immediately preceding `N2:SAFETYa`. Adding a third code graphic at `N2:SAFETYa` creates **15.32 s of three consecutive full-frame code graphics**, conflicting with HOS `studio/RULES.md` (*"Never two full-frame teach graphics back to back: a moving plate comes between them"*).

### Proposal C (Optional Flow generation — NOT no-spend; listed only if Chief prefers 3D cartoon continuity over an archive plate)

- Requires a separate explicit Chief generation scope (J7470 forbids generation): mint one 0-cr Nano Banana still depicting an indoor 1880s parlour house lamp / wall entry crackling with pale-blue high-voltage sparks (distinct from `N2:SAFETYa`'s exterior dusk pole-to-eaves shot) + one Flow `Veo 3.1 - Lite [Lower Priority]` (0 cr on Ultra 20x) or `Veo 3.1 - Lite` (5 cr) 8 s clip on the Mini, non-maker KEEP, then assemble `cut_v06`.

---

## 4. Next step once Chief rules

1. Chief selects **Proposal A (Candidate A1 or A2)** — or Proposal B / scoped Proposal C — and merges/accepts `REVIEWED_OK_CUT_J7470_v02.json`.
2. Assembly builds **`cut_v06`** from `cut_v05` (preserving `v04`/`v05`, `P1:03a` split + `WAR OF CURRENTS` first-half only, v05 frame timing, repeated-sentence deletion, and byte-identical v04 audio), runs `picture_qa.py` (with `REVIEWED_OK_CUT_J7470_v02.json`), `polish_gate.py`, `music_gate.py --video`, `sfx_kit.py level`, `ebur128`, and `cut_verify`, inspects the actual replacement frames at full/phone size, and verifies SHA-256 copies on `studio-live` and (from the Mini) `mac-mini-archive`.
3. Return clean `cut_v06` evidence to **J7467** and **J6863** independent final review (review due 1 Jan 18:00Z; Ben watch due 4 Jan 12:00 London).

*Perception disclosure: still-image inspection only in this session (`v05_P1_04a_31.19.jpg`, `v05_P5_04a_471.31.jpg`, `sheet_504_700_phone.jpg`, `N2_SAFETYa_t1.png`, `N2_SAFETYb_t1.png`, `N6_AC_WAVEd_t1.png`, `hos_128_thumb_C_high_voltage_plate01.png`, `008` sample frames, and both Wikimedia Commons candidates). No audio or moving-video playback performed.*
