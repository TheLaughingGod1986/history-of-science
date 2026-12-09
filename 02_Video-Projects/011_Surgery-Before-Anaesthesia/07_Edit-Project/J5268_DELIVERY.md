# J5268: 63 remaining free start frames delivered for independent review

Gemini covering (`gemini`), 9 December 2026. All **63 `phase == "remaining"` rows** (36 `Veo 3.1 - Lite` + 27 `Omni 1.2 Flash`) in `02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/HYBRID_SCOPE_v02_J4959.json` were generated once each using the guarded zero-credit Flow **Nano Banana 2.1 High 16:9 x1** still route (`_mint_flow_v01_pass1.py`). The 4 already-approved pilot rows (`P1:01a`, `P1:01b`, `P1:02b`, `P2:03a`) were never touched or regenerated. Every delivered row is `status: PENDING_REVIEW`. Zero video Create clicks, zero retakes, **0 Flow credits spent**, **£0 cash**.

## Safeguards verified on every row (63/63)

- Before every trusted Create: shared `WriterLock` + `SharedFlowAccounting` clean (`pending: false`, `unposted: 0`, `liability: 0`), studio account verified (`account_sha256` scrubbed, no raw emails), Ultra entitlement confirmed, `Nano Banana 2.1`, `High`, `16:9`, `x1`, live `"Generating will use 0 credits"`, `unknown_controls: []`.
- After every Create: `credits_before == credits_after` (`22442 -> 22442` on all 63 rows; `credits_spent: 0`).
- Attached both scope-pinned house style references (`04_sunny_window_v01.jpg` `cdb8b421...`, `10_mint_jar_v01.jpg` `311fe7b8...`) to every row (`style_refs_count: 2` on 62 rows).
- Attached the canonical Explorer identity reference (`01_Character/05_Generation-References/hos-explorer-reference-v01.jpg` `24659dc1...`) **only** to `P3:07a` (`explorer_ref_attached: true`, `style_refs_count: 3`), verified via exact Flow `/asb/` chip prefixes before Create.
- Every PNG verified 16:9 (`1376x768`), unique SHA-256 across all 63 rows, and zero hash collision with the 4 pilot stills.

## Archive, contact sheets & records

All 63 PNGs (`<tag>_t1.png`), per-row scrubbed Create evidence JSONs (`<tag>_t1.create.json`), and per-row receipts (`<tag>_t1.receipt.json`) are archived on studio-live under:
`/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/_start_frames_remaining_v01/`

Six labeled contact sheets (max 12 tiles per sheet) are built under `_start_frames_remaining_v01/sheets/` for fast independent review (`J5269`):

- `sheet_part01_12rows.jpg` (12 rows, `2630x1306`, sha256 `d488d763f7df...`)
- `sheet_part02_09rows.jpg` (9 rows, `1976x1306`, sha256 `67697542f831...`)
- `sheet_part03_12rows.jpg` (12 rows, incl. Explorer `P3:07a`, `2630x1306`, sha256 `2fa1ad4470ac...`)
- `sheet_part04_12rows.jpg` (12 rows, `2630x1306`, sha256 `325bd7dcb073...`)
- `sheet_part05a_09rows.jpg` (9 rows, `1976x1306`, sha256 `abc276ba17c9...`)
- `sheet_part05b_09rows.jpg` (9 rows, `1976x1306`, sha256 `d946f3b0ba6a...`)

Records committed here (zero media in git, byte-identical copies archived beside the PNGs on studio-live):

- `START_REFERENCES_REMAINING_v01.json` (`sha256: 3066d59c97e14281027e6b936495014bbf3cf4e691e0591cb6419c6d7dadaf4d`) — runner-compatible `{row_id: {path, sha256}}` verified directly via `hybrid_runner_v02.references_for(...)` (63/63 PASS).
- `J5268_CREATE_EVIDENCE_v01.json` (`sha256: fb609e75355baa04800c458f6ce57ba7bac6cbc619d8012e0c3a0c3386b3a5e5`) — scrubbed zero-price/account/settings Create evidence for all 63 rows.
- `J5268_PRODUCTION_RECEIPT_v01.json` (`sha256: 0af7e1285f24498b071e963f80a90cbfd9c50e9e456dbb65ac1d07437f4c701a`) — `PENDING_REVIEW` production receipt with per-row hashes, dimensions, prompts, and sheet hashes.

## Producer observations for independent review (`J5269`)

Producer visually inspected all 6 contact sheets plus full-resolution PNGs for `P3:07a`, `P5:13a`, and `P5:16b_closing_watch_and_globe` (`image_input` only; no moving-video or audio claims; no self-approval or retakes). Flagged items for `J5269` to adjudicate:

1. **`P5:13a` (`2092ab7a...`, full-res checked):** The foreground pocket watch dial is clean (plain ticks, zero numerals), **but the amber bottle paper label on the far left edge carries partial readable letters (`MET...`)**. Flagged for `J5269` against the no-readable-text constraint.
2. **`P3:07a` (`432a40aa...`, sole Explorer row, full-res checked):** Explorer matches the canonical reference (teal coat, tan waistcoat, round glasses, brown curly hair, brown leather satchel); held pocket watch dial has plain unnumbered ticks and zero numerals/text.
3. **`P1:03b` (`921d00ce...`) & `P5:16b_closing_watch_and_globe` (`1e712f4e...`, full-res checked):** Watch dials show slender hands and plain unnumbered tick marks with zero Roman or Arabic numerals.
4. **Minor pictorial/emissive details for `J5269` to check against each row's prompt:**
   - `P2:10a` (`66c24236...`): small hanging wooden sign on the right porch pillar with a mortar-and-pestle icon (pictorial only, no readable letters).
   - `P3:02a` (`ce643395...`) & `P3:10a` (`894ddc02...`): small warm glowing floor/hanging brass lantern; `P3:03a` (`0bda5370...`) framed wall certificates show faint unreadable squiggles.
   - `P5:04b` (`799fee69...`, Omni fragile-light): lit overhead chandelier and dining-table candles; `P5:15a` (`db6ceea6...`, Omni fragile-light): small spirit-lamp flame under Lister's carbolic steam sprayer.
   - `P5:08a`, `P5:09a`, `P5:11a`, `P5:11b`: modern-era hospital finale beats (per Part 05 script); monitor screens and anesthesia dials show waveform lines and plain tick marks with zero readable numerals or text.

## Validation output

```text
63/63 image hashes and Create receipt hashes match
63/63 equal before/after balances; credits_spent=0
63/63 unique 16:9 PNGs verified; 6 contact sheets built under /Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/_start_frames_remaining_v01/sheets
hybrid_runner_v02.references_for PASS: 63 rows verified
SharedFlowAccounting: unposted=0, remaining_reservations=0, liability=0, pending=False
-- durable desk handoffs: PASS
-- email ratchet: PASS
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- atempo check tests: PASS
-- package-lint: PASS
-- review:script surgery_script_master_v02.md: PASS (91.1/100)
-- gate:episode: PASS
ALL CHECKS PASS
```

## Next

- **`J5269`** (independent non-producer reviewer, non-`gemini`) reviews all 63 start frames via the 6 contact sheets and full-res PNGs, resolves any flagged defects (notably the `P5:13a` bottle label), and issues a separate merged `kind: "references"` approval only for acceptable rows.
- No self-approval, no merge, no film-stage PASS, and no video generation granted by this delivery. Nothing needed from Ben.
