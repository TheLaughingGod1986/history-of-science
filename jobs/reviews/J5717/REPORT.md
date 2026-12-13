# J5717: HOS 011 seven reference-bound character anchor starts (producer record)

Claude Code (claudecode), producer, 13 Dec 2026. Scope: J5713 (OWB jobs/reviews/J5713), seven rows only: P2:08a P3:03a P3:05a P4:04a P4:05b P4:09b P5:04b. Source: the accepted J5712 v03 supplement, HOS PR1053 head f6866ed434df5fee4dcf3e7cfe0635a8a1d26190 (`BINDINGS_v03.json`, copied unchanged; its sha256 is in PLAN.json). **Not an acceptance.** Codex reviews independently. No sibling row has been generated.

## Route and money
I reused the J5711 driver with these changes: row list, source manifest, output folder and evidence folder. It runs the HOS 013 pass-1 guarded still path unchanged on Flow Nano Banana 2.1, attaching the two house style refs only. Before each Create, under the shared writer lock, it read: Ultra, Nano Banana 2.1, x1, 16:9, High, the exact "Generating will use 0 credits" line, the live balance, pending charges and every active reservation. Those reads are in `<row>.create_evidence.json` and in `accounting_before_create` in each receipt. The balance was 10,050 before and after all seven Creates. Total: 0 credits, GBP 0, one Create per row, no retries, no video. reserve() still refuses cap 0, so there is no reservation event, as J5713 accepted narrowly for zero-price calls.

## Prompts
Each prompt is the exact v03 `prompt_v03` inside the house still wrapper. For the four bound-reference rows, a literal GEOMETRY clause follows (`GEOMETRY_v01.json`). I wrote those clauses after reading the cached references, with hashes checked first: wells 34e7183c, morton_M0010199 8ca6783f, liston_L0012831 21abd477, squire_L0057829 3adae8ba and simpson 55eb5c9b. They describe face, hair, whisker and costume shape, plus the Squire flask, chamber, cap, tap, tube and mouthpiece layout. No archive pixels were attached. P2:08a, P4:04a and P4:05b are textual reconstructions only, so they have no likeness clause. The full prompt and its sha256 for each row are in the attempt files and STILLS_RECORD.json.

## Outputs
NAS: `HOS 011/04_Generated-Clips/J5717_anchor_starts_v01/`. All files are 1376x768, sha256-verified against the receipts. The originals stay in MiniWork scratch.

| Row | sha256 | Status |
|---|---|---|
| P2:08a | c668db69... | **INVALID_STALE_DOWNLOAD**: see below |
| P3:03a | d01e0d65... | pending independent review |
| P3:05a | 2e79dd51... | pending independent review |
| P4:04a | 8bb49f89... | pending independent review |
| P4:05b | d1f31556... | pending independent review |
| P4:09b | 873c7ac5... | pending independent review |
| P5:04b | 6dbdca58... | pending independent review |

**P2:08a defect (producer finding, parked for Chief):** the saved file is byte-identical to J5711 `P5_15a_start_v01.png` (c668db69). On the first row, the still poller counted three tiles already in the Flow project as new ("still poll new=3 elapsed=4s") and saved the stale P5:15a tile, the Lister spray scene. The Create did run (0 credits), but its real output was never captured. This file is not a P2:08a still and must never be an anchor. Under zero retries I made no new Create and recovered no Flow tile. The Chief decides whether P2:08a gets one fresh zero-credit Create or a no-Create recovery of the existing tile. Rows 2 to 7 polled new=0 before their result arrived, and each shows its own scene. The fix for future runs: the driver should snapshot the tile set before the first Create, or refuse when new>0 at the first poll.

## Producer notes for the reviewer (not verdicts)
- P4:05b: Jackson's wire-rimmed spectacles are hard to see at thumbnail size. Please check them.
- P3:05a: Morton's jaw-line beard comes out light compared with M0010199.
- All four bound-reference rows are reconstructions, not verified likenesses (v03 FLAGs stand).

J5668 stays incomplete. Six opening rows, J5669, J4643/J4644 and Ben's watch remain. No upload, schedule or public change.
