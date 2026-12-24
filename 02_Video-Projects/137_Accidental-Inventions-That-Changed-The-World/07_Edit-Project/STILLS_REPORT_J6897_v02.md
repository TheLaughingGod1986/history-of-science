# HOS 137 Accidental Inventions — J6897 Start Stills Report (`stills_v02`)

- **Job:** `J6897` (worker: `gemini`, completed `2026-12-24T05:44Z`)
- **Source prompt set:** `07_Edit-Project/CHIEF_ROW_CHANGES_v02.json` (HOS PR #1263, `d4dfebe4`)
- **Model & settings:** Google Flow `Nano Banana 2.1`, `x1`, `High`, `"Generating will use 0 credits"` (`16:9` -> `1376x768`, `9:16` -> `768x1376`)
- **Spend:** **0 Flow credits** (`balance_before == balance_after` on every row: `9955 -> 9955` on 23 Dec, `8775 -> 8775` on 24 Dec), **GBP 0 cash**. No video clips generated.
- **Studio-live output directory:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/04_Generated-Clips/stills_v02/`
- **Manifest:** `STILLS_MANIFEST_v02.json` (`sha256: 7c81f0e57aabbe2ccedc90d86848e9edee972799b0a9b634c6f0f2ab7d985165`) + `SHA256SUMS.txt` (136 entries)

## Summary

| Group | Ready | Policy Refused | Total Flow Rows | Contact Sheet (`stills_v02/sheets/`) | Sheet SHA-256 (12) |
|---|---:|---:|---:|---|---|
| `make_first` (`P1:01` + 4 Explorer) | 5 | 0 | 5 | `sheet_make_first_5rows.jpg` (`2640x904`) | `01d533390dd5` |
| Part 01 | 24 | 1 (`P1:06a.4`) | 25 | `sheet_part01_25rows.jpg` (`2640x2984`) | `75fa84ae8bcb` |
| Part 02 | 26 | 0 | 26 | `sheet_part02_26rows.jpg` (`2640x2984`) | `064f3cf8ef10` |
| Part 03 | 21 | 0 | 21 | `sheet_part03_21rows.jpg` (`2640x2568`) | `8f19d1501af9` |
| Part 04 | 25 | 0 | 25 | `sheet_part04_25rows.jpg` (`2640x2984`) | `8bcca32470db` |
| Part 05 | 25 | 0 | 25 | `sheet_part05_25rows.jpg` (`2640x2984`) | `09156fc5b451` |
| Short S01 (`9:16`) | 3 | 0 | 3 | `sheet_S01_3rows.jpg` (`964x661`) | `9775cd99adba` |
| Short S02 (`9:16`) | 3 | 0 | 3 | `sheet_S02_3rows.jpg` (`964x661`) | `7b0980168106` |
| **Total unique Flow rows** | **127** | **1** | **128** | 8 sheets (note: `make_first` rows also appear in Parts 01/02/05) | — |

4 rows (`P1:04b.2`, `P5:02c.3`, `S01:R2`, `S02:R2`) are code graphics (`J6899`, done), not Flow stills.

## Verification

- Bit-for-bit SHA-256 verification of all 128 manifest entries on studio-live: `ok=127`, `refused=1`, `bad=0`, `missing=0`, `dim_errors=0`, `ref_errors=0`, `credits_debited=0`.
- Style references attached and verified on every row: `001_how_did_we_discover_germs.jpg` (`4dab1c54...`) for all `16:9` rows; `hos_004_s01_how_small_cover_live_v06.jpg` (`4073a3b3...`) for all `9:16` Short rows.
- Explorer character reference (`01_Character/05_Generation-References/hos-explorer-reference-v01.jpg`, `24659dc1...`) attached strictly on the 4 Explorer rows (`P2:04.1`, `P2:04.2`, `P5:05.1`, `P5:05.2`) and on zero other rows.
- Prompt guardrail checks: no real person or institution names, no resistors or colour bands, clean instrument/dial faces enforced across every submitted prompt.

## Policy Refusal Requiring Chief Prompt Reword (`P1:06a.4`)

- **Row:** `P1:06a.4` (Part 01, `16:9`)
- **Takes used:** 2 of 2 max (`t1` interrupted 23 Dec 18:30Z before download; `t2` submitted 24 Dec 04:15Z -> `FAILED_POLICY` at 04:20Z, 0 credits `8775 -> 8775`)
- **Provider refusal text:** `"I can't generate the image that you requested at the moment due to interests of third-party content providers. Please edit your prompt and try again."`
- **Action needed:** Chief prompt reword (bundled with any `FIX` rows returned by non-maker QA `J6898`) and a bounded 0-credit retake before clip generation (`J6900`).

## Next

- `J6898` (independent non-maker QA) inspects all 127 ready stills and 8 contact sheets and writes `STILL_DECISIONS_v01.json` (plus notes `P1:06a.4` for Chief reword).
- No video clips generated in this job (`J6900` remains gated on `J6898` + Chief sign-off).
