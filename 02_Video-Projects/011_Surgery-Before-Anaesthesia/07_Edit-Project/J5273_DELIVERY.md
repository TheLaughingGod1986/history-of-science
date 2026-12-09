# J5273 Delivery — HOS 011 Replacement Start Frames (5 J5269-Failed Rows, 0 Credits)

- **Job:** `J5273` (`ref: J4642`, film `HOS:011`, `011_Surgery-Before-Anaesthesia`)
- **Producer:** `gemini`
- **Status:** `PENDING_REVIEW` — independent non-producer `kind: "references"` review (different agent family from `gemini`) required before approval or merge. **No self-approval, no self-merge, no video generation.**
- **Scope:** Strictly the 5 remaining-phase rows that failed independent review `J5269` (HOS PR #1019, `jobs/reviews/J5269/REVIEW.md`): `P3:03a`, `P3:07a`, `P4:02a`, `P5:04b`, `P5:13a`. Zero edits or regenerations to the 58 `J5269`-approved rows or the 4 pilot rows (`P1:01a`, `P1:01b`, `P1:02b`, `P2:03a`).
- **Spend:** `£0` cash · `0` Flow credits (`22442 -> 22442` on every Create click) · `7` guarded Nano Banana 2.1 High 16:9 x1 still Create clicks (5 try-1 + 2 bounded try-2 retakes on `P4:02a` and `P5:13a`, within the 2-tries/row cap) · `0` video Create clicks.

## Route and Safeguards

- Executed via `~/_desk/scratch/j5273_mint_fix01_stills.py` and packaged via `~/_desk/scratch/j5273_package_fix01.py`, using `_mint_flow_v01_pass1.guarded_still_create` (`reservation="J5273"`) under `WriterLock` (`~/_desk/locks/j5273-stills.lock`) and `SharedFlowAccounting`.
- Every Create click verified live studio account + Ultra entitlement, `Nano Banana 2.1`, `High`, `16:9`, `x1`, `"Generating will use 0 credits"`, `unknown_controls == []`, exact pinned ingredient chips (`04_sunny_window_v01.jpg` + `10_mint_jar_v01.jpg` on every row; `hos-explorer-reference-v01.jpg` attached **only** on `P3:07a`), and strict `balance_before == balance_after` (`22442 -> 22442`).
- All media archived off-git under `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/_start_frames_remaining_v01_fix01/` (PNG + `.create.json` + `.receipt.json` per attempt, armed screenshots, and one labeled contact sheet).

## Selected Replacement Rows (5/5, 1376×768 PNG)

| Row | Selected Try | Downstream Model | Explorer Ref | File (`_start_frames_remaining_v01_fix01/`) | SHA-256 (prefix) | Producer Visual Inspection Notes (Full-Res + Crops) |
|---|---|---|---|---|---|---|
| `P3:03a` | `t1` | Veo 3.1 - Lite | No (2 refs) | `P3_03a_t1.png` | `ffa0be7bf23d` | Wall frames are botanical plant prints only (zero certificates/diplomas/text). Colleague holds hinged steel pincer-style dental forceps (not a wrench). Side/window bottles bare or blank-labelled. |
| `P3:07a` | `t1` | Omni 1.2 Flash | **Yes** (3 refs) | `P3_07a_t1.png` | `bb52e4544198` | Explorer on-model against character sheet (tousled brown hair, round gold glasses, teal coat, mustard waistcoat, brown cravat, brown satchel). Open brass pocket watch angled edge-on with zero numerals visible; sleeping patient in red plush chair. |
| `P4:02a` | `t2` | Veo 3.1 - Lite | No (2 refs) | `P4_02a_t2.png` | `213ea57db526` | Try 1 caught a spiral-bound notebook under the flask (rejected). Try 2 shows bare glass or pure blank cream labels on every bottle/vial (zero marks/letters) and a single closed stitched leather-bound 19th-century book (zero spiral notebooks). |
| `P5:04b` | `t1` | Omni 1.2 Flash | No (2 refs) | `P5_04b_t1.png` | `80372ccadea5` | Simpson holding cut-glass bottle toward chandelier light; 1847 Edinburgh dining table has period glassware, unlabelled cut-glass decanter, and one closed dark leather-bound stitched book (zero spiral notebooks, zero text). |
| `P5:13a` | `t2` | Veo 3.1 - Lite | No (2 refs) | `P5_13a_t2.png` | `950ad00037f8` | Try 1 watch dial had faint Arabic numerals on crop (rejected). Try 2 places a closed brushed-brass pocket watch on the foreground shelf (zero dial numerals) alongside bare unlabelled glass bottles and jars (zero labels/text). |

Rejected try-1 artifacts (`P4_02a_t1.png`, `P5_13a_t1.png`) and their Create receipts remain archived in `_start_frames_remaining_v01_fix01/` and recorded in `J5273_PRODUCTION_RECEIPT_v01.json` (`all_attempts`) and `J5273_CREATE_EVIDENCE_v01.json` (`all_attempts_by_plate`) for full auditability.

## Artifacts & Checksums

- **Runner-compatible manifest:** `02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/START_REFERENCES_REMAINING_FIX01_v01.json` (`sha256: 6a842459ae91e70d10c7e7e952e39fc783919c7a3e2296e46f4b3ad175b28fbc`)
- **Production receipt:** `02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5273_PRODUCTION_RECEIPT_v01.json` (`sha256: 8b78e1e65dadb5440fa5d338a143078918435396764e0f8dddf5abfd5f3cc852`)
- **Create evidence bundle:** `02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5273_CREATE_EVIDENCE_v01.json` (`sha256: f54400f97a73d89a9420595ee425597e4c96ff47222d1372f3d2d7d608fdd4a1`)
- **Contact sheet (studio-live, off-git):** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/_start_frames_remaining_v01_fix01/sheets/sheet_fix01_05rows.jpg` (`1976x894`, `sha256: 60e41066ccca3101f3923ef6238e98f19eb3eec1810bbb63016cefc4444103a0`)

## Validation Output

```text
SharedFlowAccounting: unposted=0, remaining_reservations=21, liability=0, pending=False
5/5 selected image hashes and 7/7 Create receipt hashes match
7/7 equal before/after balances; credits_spent=0; retakes=2
5/5 unique 16:9 PNGs verified; contact sheet built: /Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/_start_frames_remaining_v01_fix01/sheets/sheet_fix01_05rows.jpg (1976x894, sha256=60e41066ccca)
hybrid_runner_v02.references_for PASS: 5 rows verified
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
-- review:script surgery_script_master_v02.md: PASS
-- gate:episode: PASS
ALL CHECKS PASS
```

## Next

- Separate independent non-producer `kind: "references"` review (different agent family from `gemini`, e.g., `claudecode` or `codex`) of the 5 replacement rows via `sheet_fix01_05rows.jpg` and the 5 full-res PNGs, plus `J5273` audit records.
- No self-approval, no self-merge, no film-stage PASS, and no video generation granted by this delivery. Nothing needed from Ben.
