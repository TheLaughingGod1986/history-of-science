# HOS 136 — Archive Picture Preparation Record (`J6879`)

- **Job:** `J6879` (claudecode, Mac mini), 23 Dec 2026 UTC
- **Spend:** 0 credits, GBP 0
- **Governed by:** `CHIEF_RULING_PICTURES_v02.md` (List B item 3), `CHIEF_ROW_CHANGES_v02.json`, `PICTURE_PLAN_v02.json`
- **Studio-live folder:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained/07_Edit-Project/J6879_archive_v01` (`raw/`, `prepared/`, `contact_sheets/`, plus these two records)
- **Media in git:** none. Full per-file hashes, sizes, crop boxes and licence-page checks are in `ARCHIVE_MANIFEST_J6879_v01.json`.

## Sources and checks
- 7 originals downloaded with a 12 s wait between requests. The 6 Commons files are the **full-size originals**; each matches the Commons API SHA-1 byte for byte.
- SHA-256 matches `PICTURE_PLAN_v02.json` for 5 of 7 (fireball, tower, Tech Area, cloud, LA-602 PDF). `TRINITITE` (4000x2256) and `BASE_CAMP_1945` (2188x1754) differ **only because the plan hashed 1920 px thumbnails**; this job uses the full originals, same files on Commons.
- Live licence pages, checked 23 Dec 2026: all 6 Commons file pages HTTP 200 with their templates (5 PD-USGov / PD-USGov-DOE / PD-US; `TRINITITE` cc-by-sa-3.0, author Scherff). LA-602: the Wayback `id_` copy of the FAS PDF downloaded fine and matches the plan hash; the page itself is stamped **APPROVED FOR PUBLIC RELEASE** and **VERIFIED UNCLASSIFIED**. Today the Wayback HTML page view gave 503 and live fas.org gave 202 (a bot challenge), so the licence rests on the stamped page and the US-government authorship.

## The 8 rows
| Row | Ref | Prepared file | px | What was done |
|---|---|---|---|---|
| `P2:29b` | LA602_COVER p2 | `HOS136_P2-29b_LA602_COVER_page2_v01.png` | 2300x2480 | Rendered page 2 at 300 dpi (native 1-bit scan). Crop (185,0)-(2485,2480): inside the left margin rule (removes the yellow PDF note icon and left-edge scan dirt), above the LANL barcode sticker, and inside the black right page-edge line. All four edges are clean white. **Edit:** on moving dark archival paper texture (9.74 s overflow rule), never stretched or looped. |
| `P2:30a` | LA602_COVER p2 | `HOS136_P2-30a_LA602_TITLE_v01.png` | 1904x612 | Tight title block: "LA - 602", redacted line, "August 14, 1946" / "This document contains 20 pages", "IGNITION OF THE ATMOSPHERE WITH NUCLEAR BOMBS". The scan is already 1-bit (full contrast), so the ink lift is a 3x3 min filter that thickens broken typewriter strokes. No text is altered. The date's type is broken; put any on-screen date in a label, not the scan. |
| `P4:54a` | BASE_CAMP_1945 | `HOS136_P4-54a_BASE_CAMP_1945_v01.png` | 2184x1684 | Bottom 70 px (4.0%) cropped, which removes the cut-off white negative number at bottom right (checked full size); also a 4 px dark left scan edge. |
| `P4:52a` | TRINITY_TOWER | `HOS136_P4-52a_TRINITY_TOWER_v01.png` | 788x940 | 12 px off the left and 14 px off the bottom, which removes the bottom-left corner scan edge. **Edit:** framed print on dark paper (800 px source), or darkened adjacent `P4:52b`. |
| `P3:35a` | LOS_ALAMOS_1940S | `HOS136_P3-35a_LOS_ALAMOS_1940S_v01.jpg` | 635x391 | Untouched (no border). **Edit:** framed print on dark paper. No 1943 date over this c.1944 photo. |
| `P5:67b` | TRINITITE | `HOS136_P5-67b_TRINITITE_v01.jpg` | 4000x2256 | Untouched full original. **Edit:** backdrop is adjacent `P5:67b2`, darkened 45% at normal speed (6.42 s combined). |
| `P4:57b` | TRINITY_FIREBALL_016S | `HOS136_P4-57b_TRINITY_FIREBALL_016S_v01.jpg` | 1483x1000 | Untouched (no caption or scale bar in this copy). Brixner archive only, never over people. |
| `P5:67a` | TRINITY_CLOUD | `HOS136_P5-67a_TRINITY_CLOUD_v01.jpg` | 1624x956 | Untouched (natural dark vignette, no border). |

Every crop was inspected full size at the edge it changes, and the contact sheet was checked: `contact_sheets/HOS136_J6879_contact_v01.jpg`.

## Mandatory credit: TRINITITE (CC BY-SA 3.0)
- **Description line:** `Trinitite sample: User:Scherff (CC BY-SA 3.0), Wikimedia Commons (File:Trinitite_from_Trinity_Site.jpg)`
- **On screen:** bottom-left Didot italic `Wikimedia / Scherff, CC BY-SA 3.0`, timed clear of the `TRINITITE` label (one label at a time).
- The licence page is live (HTTP 200, cc-by-sa-3.0), author `Scherff`, own work, 14 Jul 2011.

The other 6 sources are US-government public domain, with no attribution required; credit them in the description as usual.
