# HOS 011 J6997: non-maker check of the 4 J5668 recovery stills (3 KEEP, 1 FIX)

- **Film:** HOS `011_Surgery-Before-Anaesthesia`. **Job:** `J6997` (ref `J5668`, Step 1 of `CHIEF_RULING_RECOVERY_v01.md`)
- **Checker:** `claudecode` (did not make them; maker `gemini`, HOS PR #1325)
- **Receipts:** NAS `SHA256SUMS.txt` 10/10 OK. All 4 PNGs match the brief and manifest hashes, all `1376x768`. Every row shows `0` credits debited, balance `8010 -> 8010`, Flow price text "Generating will use 0 credits". GBP 0. This check cost nothing and generated nothing.
- **Method:** I viewed the full-resolution stills and the 5 comparison sheets, with 2-3x crops of the crowd tiers, faces, hands, book, tabletop and nozzle gap, plus mean-luma reads. These are stills only, so no motion or audio was involved. Crops are on the NAS in `04_Generated-Clips/J5668_recovery_step1_stills_v01/_qa_J6997/` (not in git).

| Row | Verdict | Finding |
|---|---|---|
| `P3:04b` t1 | **FIX** | The man, golden bundle, table and lecture hall all match, and his hands have five fingers. There are no papers, notebooks, writing, pointing or raised arms. **Faults:** (1) several spectators have lips parted or mouths open: the man beside the brass stand on the front-right tier, the man above the front rail in the mid-left tier, the front-left tier man and a few in the upper tiers. Per the ruling, "lips already parted become talking". (2) Upper-tier spectators look like they are standing behind the rails, upright to the waist with hands on the rail. (3) Most spectators grip the rails and lean forward instead of resting their hands in their laps. **One take left** (the ruling allows two). |
| `P4:05b` t1 | **KEEP** | The mouth is fully closed with lips together and no teeth showing, and he looks calm and focused. The book is still blank. Everything else matches side by side. The grade is very slightly cooler (luma 79.4 -> 77.9). |
| `P5:04b` t1 | **KEEP** | The bottom third is bare dark wood plus the lit brass lamp. All plates, glasses, decanters and cutlery are gone. The man, bottle, lamp and room are unchanged, with no new objects. It only looks darker side by side because the white plates are gone; the room's luma is 46.8 -> 45.7. |
| `P5:15a` t1 | **KEEP** | The spray cone is gone: no jet, cone or haze from the nozzle, and the wall and shelf show through the gap. The apparatus, tray, microscope, shelf and light are unchanged, with no new objects or writing. About 8 tiny ambient dust specks (2-3 px) remain in the sunbeam, the same specks the original has elsewhere. They are not a nozzle stream. This is the same class as the dust-speck caveat accepted on `P5:05a` in J6960. |

## Next
- **P3:04b take 2** (the last one, 0 credits): same reference and prompt, but every spectator sits low on the bench with lips together and empty hands in their laps, kept below the rail tops. It needs another non-maker check after that.
- **Step 2:** `P4:05b`, `P5:04b` and `P5:15a` are ready as start stills. `J5668` Step-2 `Veo 3.1 - Lite` Batch A (7 rows, 35 credits) can go after Chief merges PR #1325 and this PR. P3:04b either waits for its take 2 or moves to the second batch. That is the Chief's call.
- Per the ruling, no Step-2 prompt may name dust, particles, spray or any smoke-family word.
