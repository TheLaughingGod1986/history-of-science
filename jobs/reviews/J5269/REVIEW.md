# J5269: independent review of the 63 remaining HOS 011 start frames (J5268)

Reviewer: `claudecode` (Claude Code, Opus 5.5 on the Mac mini). Producer: `gemini` (J5268, PR #1018, head `e889fc6e`). Different agent family; I generated none of these stills.
Date: 9 December 2026. £0 cash, 0 Flow credits, 0 Create clicks by this review.

## Result

**58 rows PASS, 5 rows FAIL.** Approval: `02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5269_REFERENCES_APPROVAL_REMAINING_v01.json`
(`kind: references`, `status: PASS`, `references_sha256: 3066d59c97e14281027e6b936495014bbf3cf4e691e0591cb6419c6d7dadaf4d`, 58 rows). The 5 failed rows are left out of `rows` and listed under `excluded_rows`.

## Capability disclosure

I looked at the stills through image input: all six contact sheets, then full-resolution frames and upscaled crops of 25 text-prone rows (P1:02a, P1:03b, P1:06a, P1:09a, P1:09c, P2:02b, P2:07a, P3:03a, P3:07a, P3:10a, P4:02a, P4:02b, P4:04a, P4:04b, P4:05a, P4:05b, P4:07a, P4:07b, P4:09a, P5:04b, P5:07b, P5:08a, P5:09a, P5:11a, P5:11b, P5:13a, P5:15a, P5:16b). I checked P3:07a against `01_Character/01_Master-References/hos-explorer-character-sheet-v01.jpg`. Still images only: no motion or audio review is claimed.

## Audit (scripted, ~/_desk/J5269/audit.py)

- 63/63 `phase == remaining` scope rows match the manifest ids. `hybrid_runner_v02.references_for(...)` PASSES 63/63: every PNG re-hashed against `START_REFERENCES_REMAINING_v01.json` and passed `_probe_image_16x9_or_valid(require_16x9=True)` (1376x768). The house and Explorer refs are unchanged.
- Per row: receipt sha matches the manifest; `credits_before == credits_after` (22442 -> 22442) and `credits_spent 0`; create evidence `credits 0`, price "Generating will use 0 credits", Nano Banana 2.1, `create_count 1`, and the create-evidence sha matches the receipt. The Explorer ref is attached only to P3:07a. 0 failures.
- Production receipt: 63 still Creates, 0 video Creates, 0 retakes, £0. The 4 pilot rows were not touched.

## Failed rows (excluded; need a bounded 0-credit still replacement)

| Row | Defect |
|---|---|
| P3:03a | The framed wall certificate (upper right) carries readable blackletter text, "Certificate of Diplo[ma]", plus body lines. The producer called these "faint unreadable squiggles"; at full resolution they read. Also, the fellow dentist holds a spanner/wrench-shaped tool, not the steel dental forceps the prompt names. |
| P3:07a | Explorer is on-model (teal coat, tan waistcoat, brown cravat, round gold glasses, curly brown hair, leather satchel; no atom emblem visible, acceptable). But the open pocket-watch dial he holds shows **Roman numerals** (XII, III and others), against the prompt's "plain unnumbered tick marks ONLY" and the no-readable-numbers rule. The producer's "zero numerals" note is wrong. |
| P4:02a | The two amber bottles front right carry ornate labels with distinct two-line capital letterforms (pseudo-words). |
| P5:04b | Both foreground notebooks on the 1847 Edinburgh dining table are **spiral/wire-bound**, a 20th-century binding on a prominent prop, so the period check fails. |
| P5:13a | The far-left amber bottle label carries readable capitals ("MET..." over a second line), confirming the producer's flag. The watch dial is clean. |

Replacement guidance: same J5268 guarded route and prompt framing. For P3:07a, keep the Explorer ref and push the dial instruction harder, or frame the watch closed or edge-on. For P3:03a, ask for blank wall frames or botanical prints and name "steel dental forceps (pincer-style)". For P4:02a and P5:13a, ask for unlabelled bottles or plain blank labels. For P5:04b, ask for leather-bound or stitched notebooks, or none. Then a fresh independent references approval for those 5 rows only.

## Notes on passed rows (accepted, recorded for transparency)

- Pseudo-handwriting and blurred print that resolve to no readable letters or words were accepted (letters and pages in P1:06a, P1:09c, P2:02b, P4:02b, P4:04a, P4:04b, P4:05a, P4:05b, P4:07b; the newspaper mastheads in P4:07a and the journals in P3:10a are illegible blobs).
- P1:03b: the watch's 12 o'clock index is a doubled bar (a common index style, not a numeral). Accepted.
- P5:08a, P5:09a, P5:11a, P5:11b: modern finale beats as scripted. Monitors show waveforms and blurred blobs, and the dials show ticks only, with no readable numerals.
- P2:04b: the person shelving the book is cropped at the chin (the prompt's foreground is the tray). P2:10a: the porch sign is a pictorial mortar-and-pestle. P3:02a and P5:15a: small lit flames, which these rows' prompts don't forbid. P4:05a: a dark-gloved hand, as the prompt states.
- No blood, wounds or Orbit robot in any frame. All frames are in the house 3D cartoon style and are clean 16:9 single scenes.

## Merge / next

- I'm a worker, not the Chief: I don't merge PR #1018 (producer records) or this PR. The Chief merges #1018 first, then this PR (this branch is stacked on #1018's head, so it carries the manifest).
- `hybrid_runner_v02.reference_approval()` can only pass on `origin/main` once both are merged. Verified locally on this branch for the 58 rows (see the PR).
- A bounded replacement job for the 5 failed rows is queued (see the J5269 result).
