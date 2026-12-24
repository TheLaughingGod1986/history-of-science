# HOS 011 Anesthesia — J5668 Recovery Step 1: 4 Start Stills (`0` Flow credits)

- **Job:** `J5668` (Step 1 of `CHIEF_RULING_RECOVERY_v01.md`; maker: `gemini`, completed `2026-12-24T12:31Z`)
- **Source ruling:** `02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5668_clips_v01/CHIEF_RULING_RECOVERY_v01.md` (Chief `claude`, 24 Dec 2026)
- **Model & settings:** Google Flow `Nano Banana 2.1`, `16:9`, `x1`, `High`, `"Generating will use 0 credits"` (`1376x768`)
- **Spend:** **0 Flow credits** (`balance_before == balance_after` on all 4 rows: `8010 -> 8010`; `J5668` cumulative remains `150 / 450`), **GBP 0 cash**. No video clips generated.
- **Guardrails:** Executed under `studio-9222.lock` and `SharedFlowAccounting` writer lock (well clear of the `16:55–18:00Z` port-9222 blackout window). Single allow-listed kept/original reference PNG attached per row (`chips: 0 -> 1`, verified by full SHA-256). Zero forbidden words (no smoke/steam/mist/vapour/spray/mask/float/blink/gas/blood/pain), zero real person names, zero readable words/numbers.
- **NAS directory:** `NAS:studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5668_recovery_step1_stills_v01/`

## Minted Stills (4/4 — `PENDING_INDEPENDENT_REVIEW`)

| Row | Take | Output File | Dimensions | Bytes | Output SHA-256 | Reference SHA-256 | Flow Credits | Change Requested |
|---|---|---|---|---:|---|---|---|---|
| `P3:04b` | `t1` | `P3_04b_start_rec_t1.png` | `1376x768` | 1,080,439 | `70278ff93c38fd4a26ca3f05c691b31d40e9b3aed455e606f8ef23ad991e8fda` | `b6e2c84801ce3d1b` | `0` (`8010->8010`) | New start still (old still retired after two Flow video refusals): same man, table, golden cloth bundle, and lecture hall; all spectators seated calmly, hands in laps/on rails, mouths closed, no papers/pointing/shouting |
| `P4:05b` | `t1` | `P4_05b_start_rec_t1.png` | `1376x768` | 863,023 | `c256eb29c629b23cf96f3e698bd9bb537ee3b5154e1e5514597bd07b8ff21eb4` | `d1f315568e5e4eba` | `0` (`8010->8010`) | One-change edit: mouth fully closed, lips gently together (no teeth visible); everything else unchanged |
| `P5:04b` | `t1` | `P5_04b_start_rec_t1.png` | `1376x768` | 436,381 | `350389b341d3b7d99ffaa32f6eb96590ee67f9ceede8a15587438c68b9b0651e` | `7a2d6cd8a62d193b` | `0` (`8010->8010`) | One-change edit: all plates, cutlery, wine glasses, and decanters cleared across the entire tabletop so the near foreground is bare polished dark wood with only the lit brass oil lamp; everything else unchanged |
| `P5:15a` | `t1` | `P5_15a_start_rec_t1.png` | `1376x768` | 577,066 | `a71a5f5ee127759ee24f42d31437fbb2b5b040f6855d5b4ecf42732b572a904d` | `a7c33f143065b455` | `0` (`8010->8010`) | One-change edit: brass apparatus switched off and idle, space between nozzle and white tray completely clear showing plain wall and shelf behind; everything else unchanged |

## Comparison Sheets & Checksums (on NAS)

- **4-row overview (Original left vs New right):** `sheets/sheet_step1_4rows_orig_vs_t1.jpg` (`sha256: 59de5398f161b89a94d23db78a1d73da1d867714e80dec73509adcb5aaca6b7d`)
- **Full-width side-by-side sheets (Original 1280x720 left vs New 1280x720 right):**
  - `sheets/compare_P3_04b_orig_vs_t1.jpg` (`sha256: 327535a52f66985f3497c19fc9bf778504179d9ad781977715db78770afea571`)
  - `sheets/compare_P4_05b_orig_vs_t1.jpg` (`sha256: 2a57ca58a8049b92b5933efefad7b69887c1b6c4aa09fc9e7808fab6f656a9cb`)
  - `sheets/compare_P5_04b_orig_vs_t1.jpg` (`sha256: 3bb3ca58ce7272ee9b2255864a04bd8567cd75863b26c317918ef4e85d3640b0`)
  - `sheets/compare_P5_15a_orig_vs_t1.jpg` (`sha256: b181551bdd7ecaebe571df3457c2251cb0210c01c2ab0bb72256aa83cabac975`)
- **NAS `SHA256SUMS.txt`:** `shasum -a 256 -c SHA256SUMS.txt` verified **10/10 OK, 0 failed**.
- **Manifest:** `STEP1_STILLS_MANIFEST_v01.json` (in this directory and on NAS).

## Handoff

- **No KEEP or PASS claimed by maker (`gemini`).** All 4 rows remain `PENDING_INDEPENDENT_REVIEW` per `CHIEF_RULING_RECOVERY_v01.md` Step 1 ("A checker who did not make them looks at all four beside the originals").
- Independent non-maker QA (`claudecode`) compares all 4 new PNGs beside the originals using the NAS files and comparison sheets above, then records KEEP/FIX (`P3:04b` has 1 take left only if a stated fault is named).
- Step 2 (Veo 3.1 Lite, 14 rows in two batches of seven, 70 cr max) waits for that non-maker check to complete.
