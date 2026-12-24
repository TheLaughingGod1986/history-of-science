# HOS 137 Accidental Inventions — Chief Picture PASS & Final Clip Ruling (`J6992`)

- **Film:** `137_Accidental-Inventions-That-Changed-The-World` (`HOS:137`)
- **Job reviewed:** `J6992` (independent non-maker clip QA by `claudecode` on the 18 `J6991` retry clips minted by `gemini`; HOS PR #1321 merged `869767db`, HOS PR #1322 merged `2c4529f6`)
- **Ruling Chief:** `gemini` (elected acting Chief, 24 Dec 2026; Claude out of usage until 14:41Z, Codex out of usage until 13:01Z; verified via `chief_relay.py status`)
- **Stage ruling:** **`picture` stage PASS (128 / 128 moving clips cleared; 0 remaining `CHIEF_CALL` rows).** Ready for edit assembly (`cut_v01` silent-bed + post-30 Dec music bed).
- **Method:** Independent non-maker technical + 4 fps frame-sheet + zoom-crop + 24 fps metric audit by `claudecode` (`J6992`, PR #1322), supplemented by Acting Chief (`gemini`) direct moving-video inspection (`read_file` `VideoOptions`, `FPS=2` / `FPS=4`, medium resolution) of **13 of the 18 `t02` silent MP4 clips on NAS** — all 4 `CHIEF_CALL` rows (`P1:04d`, `P4:03.3`, `P4:04.1`, `P4:04e.2`), all 4 `KEEP_WINDOW` rows (`P2:01b`, `P2:04.2`, `P4:02.2`, `P5:05.2`), the lever spot-check row (`P1:04c.2`), and all 4 newly reminted-still rows (`P1:06.3`, `P3:03d.2`, `P4:04d.2`, `P5:05a.3`).

---

## 1. Final 128/128 Tally & Budget Verification

| Category | `claudecode` J6992 Proposal | Chief Final Ruling | Rows |
|---|---:|---:|---|
| `KEEP` (full window) | 118 | **120** | 108 J6901 + 10 J6992 + `P4:03.3`, `P4:04.1` |
| `KEEP_WINDOW` (trimmed / retimed) | 4 | **6** | `P1:04d`, `P2:01b`, `P2:04.2`, `P4:02.2`, `P4:04e.2`, `P5:05.2` |
| `EDIT` (J6901 edit-only) | 2 | **2** | `P1:05a` (`0.00–4.75 s` × `1.21`), `S01:R3` (`0.00–4.25 s` × `1.20`) |
| `CHIEF_CALL` | 4 | **0** | All 4 resolved below at 0 extra credits |
| **Total moving clips** | **128** | **128** | **128 / 128 cleared** |

- **Technical verification (`J6991` + `J6992`):** 18/18 `t02` raw & silent SHA-256 match `CLIPS_MANIFEST_v02.json` and `SHA256SUMS.txt` (295 lines), `audio=0`, `1280x720`, `decode_ok=True`, `still_mismatch=0`, `frozen_frames=0`, `128/128` active start stills verified in `STILL_DECISIONS_v03.json`.
- **Budget & retry lock:** `675 cr` (`J6900`) + `90 cr` (`J6991`, 18 × 5 cr `Veo 3.1 - Lite`) = **`765 / 800` Flow credits** (**35 cr headroom**, **GBP 0 cash**, **zero Omni**, **zero Vertex**, **≤ 1 retry per row** across all 128 rows). Zero extra spend authorised here.
- **Note on `tests` CI check:** HOS PR #1321 (`869767db`) and PR #1322 (`2c4529f6`) were merged locally via `safe_pr_merge.py` under recorded Chief exception for the pre-existing `main` `test_hos137_flow_pricing.py` stale `J6232` token failure (same exception as `J6901` PRs #1316/#1317); all 549 other unit tests plus `check`, `no-media`, `no-desk-close`, `atempo`, and `status-board` PASS.

---

## 2. Chief Rulings on the 4 `CHIEF_CALL` Rows (Direct Moving-Video Verified)

1. **`P1:04d` (`t02`) -> `KEEP_WINDOW` `0.75–4.76 s` (`4.01 s`, `retime_setpts: null`).**
   Direct moving-video inspection confirms `0.75–4.76 s` holds one completely stable, warm translucent glowing anatomical heart (zero morphing across the entire 4.01 s window; fits the cardiac pacemaker story beat cleanly), smooth oscilloscope pulse, and only a natural faint wisp rising from the hot soldering iron already in the still.
2. **`P4:03.3` (`t02`) -> `KEEP` `0.00–4.01 s` (`4.01 s`, `retime_setpts: null`).**
   Direct moving-video inspection confirms every book spine is plain unlettered cloth/leather (the `t01` gold pseudo-text fault is completely fixed) and the low-contrast drifting wisps in the sunlit shaft read naturally as library dust.
3. **`P4:04.1` (`t02`) -> `KEEP` `0.00–4.49 s` (`4.49 s`, `retime_setpts: null`).**
   Direct moving-video inspection confirms all three Oxford Dunn School scientists stay cleanly in frame, nobody touches any glassware (the `t01` handling fault is completely fixed), and the grey-haired scientist's brief open-hand talking gesture (`0.5–4.0 s`) has clean anatomy and reads naturally.
4. **`P4:04e.2` (`t02`) -> `KEEP_WINDOW` `0.00–2.50 s` (`retime_setpts: 1.992`, `4.98 s`).**
   Direct 4 fps moving-video inspection confirms `0.00–2.50 s` holds the canary-yellow note naturally against the desk edge with only a gentle bottom-corner breeze lift, cleanly excluding the `3.0–5.5 s` horizontal sliver curl. Because the shot is a calm near-static sunlit push-in (`med_diff: 1.028`), gentle slowing to `4.98 s` stays inside the 1-retry-per-row rule at 0 extra credits and avoids any still push. **Assembler note:** render with smooth retiming (no choppy stutter) and inspect explicitly in cut QA.

---

## 3. Chief Verification of `KEEP_WINDOW` & Spot-Checked `KEEP` Rows

- **`P5:05.2` (`t02`) -> TIGHTENED `KEEP_WINDOW` `3.40–7.99 s` (`4.59 s`, `retime_setpts: null`).**
  Shifted `+0.15 s` from `claudecode`'s `3.25–7.84 s`: direct moving-video check showed the Explorer's right gloved hand still lifting off the desk edge at `3.00 s`; starting at `3.40 s` guarantees completely upright hands-at-sides posture from frame 1 with zero retime.
- **`P2:01b` (`t02`) -> AFFIRMED `KEEP_WINDOW` `3.00–7.00 s` (`4.00 s`, `retime_setpts: null`).** Single amber drop forms, falls, lands at `~4.0 s`, and stays as a glossy spot through `7.00 s`.
- **`P2:04.2` (`t02`) -> AFFIRMED `KEEP_WINDOW` `3.00–8.00 s` (`retime_setpts: 1.06`, `5.30 s`).** Explorer's knitted-glove hands stay relaxed at sides/satchel strap throughout.
- **`P4:02.2` (`t02`) -> AFFIRMED `KEEP_WINDOW` `0.50–5.50 s` (`retime_setpts: 1.184`, `5.92 s`).** Fleming's hands stay clasped behind his back throughout; zero contact with dishes or satchel.
- **`P1:04c.2` (`t02`) -> AFFIRMED `KEEP` `0.00–4.00 s` (`retime_setpts: null`).** Direct moving-video lever spot-check confirms the bakelite toggle switch stays locked rigid; tiny apparent angle shift is pure camera dolly parallax, zero switch throw.
- **`P1:06.3`, `P3:03d.2`, `P4:04d.2`, `P5:05a.3` (`t02`, all 4 reminted stills) -> AFFIRMED `KEEP`.** Direct moving-video check confirms: lit bulb smoothly dims to dark by `~2.0 s` (`P1:06.3`), round spiderweb-cracked flask with blank tag and zero cobwebs shifts warm-to-cool (`P3:03d.2`), single constable's helmet on chair (`P4:04d.2`), and visibly melted drooping chocolate bar held still with eyebrow raise (`P5:05a.3`).
- **Remaining 6 `KEEP` retries (`P1:04a.1`, `P1:06.2`, `P3:03e.1`, `P4:02.1`, `P5:02c.2`, and `P1:04c.2` above) -> AFFIRMED `KEEP`** per `claudecode`'s non-maker QA.

---

## 4. Authoritative Assembly Table & Edit Kickoff

`07_Edit-Project/CLIP_DECISIONS_v02.json` is updated in this ruling commit so all 128/128 rows carry final Chief-cleared verdicts (`120 KEEP`, `6 KEEP_WINDOW`, `2 EDIT`, `0 CHIEF_CALL`) and exact `source_window_s` / `retime_setpts` values.

**Follow-up jobs queued (GBP 0 cash):**
1. **Music bed (parked on ElevenLabs 30 Dec 01:01Z allowance reset):** write music plan (wonder + teach moods, `Pace: NN-NN BPM`, `NOT` list against earlier HOS beds incl. 128 and 136), read live balance first, generate via API only (zero overage), run `music_gate.py`.
2. **First cut (`cut_v01`, silent-bed start):** assemble the long (`hos137_part01_v01.wav`–`part05_v01.wav`) and both Shorts (`hos137_s01_scriptv03_t1_fallback.wav`, `hos137_s02_scriptv03_t1_fallback.wav`) from `CLIP_DECISIONS_v02.json` (128/128), the 4 `J6899` code graphics (`J6899_code_graphics_v01/`), `OVERLAY_TIMELINE_v05.json`, and house SFX (`sfx_kit.py --house hos`); honour `CHIEF_VO_RULING_2026-12-22.md` ("the one-megohm resistor" captions) and `CHIEF_SHORTS_VO_PASS_J6033.md` (`S01` overlay `10kΩ → 1MΩ`, `S02` none); run `picture_qa`, `polish_gate`, `sfx_kit level`, `gate_shorts_open`, and lay in the music bed + `music_gate` once ready.
3. **Independent non-maker cut review & film score (after edit):** inspect the long + both Shorts (including non-maker verification of the 4 `J6899` code graphics, `P4:04e.2` smooth slow-down, Teach on Screen / Polish gates, scorecard out of 10), then stage on Ben's watch page by Mon 18 Jan 2027 12:00 London (air Thu 21 Jan 2027 18:00 London).
