# J6945 — HOS 011 P5:02b take 3 start still receipt (for J6946 non-maker check)

- **Film:** `011_Surgery-Before-Anaesthesia` (`HOS:011`)
- **Row:** `P5:02b` (take 3; stopped at take 3 per Chief ruling on J6943 — take 4 and hand-cover fallback not needed)
- **Maker:** `gemini` (claims no KEEP; non-maker visual check goes to **J6946**)
- **Route:** Flow `Nano Banana 2.1` (`/image`, `16:9`, `x1`, `High`, `"Generating will use 0 credits"`), CDP `:9222`, `cdp_tabs.reuse_page`, under `SharedFlowAccounting` writer lock
- **Spend:** **0 credits** (`balance_before: 8925`, `balance_after: 8925`, `credits_debited: 0`), **GBP 0**
- **Person names in prompt:** none (checked against banned list; zero historical/character names)
- **Completed (UTC):** `2026-12-24T01:36:26+00:00`

## Inputs (SHA-256 verified before attach)
1. **Base still (Image 1):** `P5_02b_start_t2.png` (`a0ea3e716af9292bba7a7976d26901c363a917c73bf595f794cbd131c0fb3d50`, 1376x768) — clean except mouthpiece
2. **Single new ref (Image 2):** `P4_09b_mouthpiece_crop_v01.png` (`f261d922692e72eb2a2fd7d03bf0206506eaacb903770bf9eab48c746f3fa776`, 680x512, 4x Lanczos tight crop `[445, 598, 615, 726]` of kept `P4_09b_start_v02.png` `031b750154e5f7e3acfdf1c1b7203823b19bfa3eda6f9f2df0c7d740626e2435`). Wide `P4_09b` image was **not** attached.

## Outputs on NAS (no earlier files overwritten)
Folder: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J6855_start_stills_v01/`

- **Candidate:** `P5_02b_start_t3.png` — `1376x768` PNG, sha256 `d2ebcf13f634972ef3c9f102df5a1100a659bd0b156e356baf8ac4d3408566ab`
- **Comparison contact sheet (full frames + 4-way mouthpiece zoom):** `J6945_contact_sheet_v01.jpg` — sha256 `86b5feca19bffadd52be625ef7e6d9777258e4efa626f3235220ba7b20ee4428`
- **Receipts & manifest:** `P5_02b_t3.intent.json`, `P5_02b_t3.create.json`, `P5_02b_t3.receipt.json`, `MANIFEST_J6945.json`, `run_j6945_p5_02b.py`
- **Integrity:** `shasum -a 256 -c SHA256SUMS` — **51/51 OK** (all 41 prior J6855 entries untouched + 10 new J6945 entries)

## Maker visual note (non-authoritative; J6946 decides KEEP)
- The flared funnel/trumpet cup from take 2 is replaced by a chunky dark walnut hourglass spool matching `P4_09b_start_v02.png` and `P5_02a_start_t2.png`: rounded top front lobe (no flared rim), deep pinched waist under the assistant's four fingers, rounded bottom back bulb with the short dark collar and continuous black rubber tube entering its centre.
- Pixel diff vs `P5_02b_start_t2.png` outside the mouthpiece box `[400..560, 380..540]`: mean abs diff `2.73`, fraction `>15` = `0.0022` (faces, hands, inhaler, tube, patient, surgeon, gallery, lighting preserved cleanly; zero text, zero smoke/vapour, zero gore).

No media in git.
