# J5669 independent review — FIX

Codex covering, 26 December 2026. Independent reviewer: codex, not a producer of the corrected media. Reviewed HOS main 4bd81be5 and published J5668 final 38-row record / J5678 v06b. Chief relay at 22:23 UTC elected Codex with Claude down. This is a failed acceptance review, not picture PASS. J4643 and J4644 remain held. No assembly, UAT, generation, spend, upload or scheduling is authorized.

## Required fixes

The seven bounded findings and repair requirements are in ROW_DECISIONS.json, with exact source hashes/windows and final timeline coordinates in INPUT_AUDIT.json.

| Finding | Location | Required change |
|---|---|---|
| F01 | P1:01, 0.00–4.20 | Reconcile the opening's moustached Morton and jacketed/reclined Abbott with the chosen later characters, while keeping the answer image by 5 s. |
| F02 | P1:06, 22.42–30.28 | Reconcile the named opening Liston with the later high-foreheaded, dark-cravat Liston. |
| F03 | P5:04b–05b, 388.04–406.58 | Keep Simpson's facial hair and cravat consistent through the same evening. Current black-bow/bare-chin shot changes to white-cravat/chin-bearded shots. |
| F04 | P4:08a, 328.52–335.58 | Replace or reframe the invented plain monument base. The approved facts require the actual Gothic fountain architecture, not this simple plinth. |
| F05 | P4:07a, native f128 at 5.333333 s | Remove the magenta spot on the lower-right paper. This frame is inside the used [0,5.35) window. Preserve duration without an unreviewed freeze/stretch. |
| F06 | No claimant named, 345.10–347.10 | End the monument label before the 346.28 cut to Liston; it currently mislabels the London shot for 0.82 s. Retain readable duration and spoken alignment. |
| F07 | MONUMENT, 338.94–340.44 | Move the label clear of the cream photo border. The full-size 339.69 composite confirms the collision. |

Use existing cleared material where possible. These are repair requirements, not new generation or credit authorization. The author of a correction must not accept that correction. P4:09a is treated as an illustrative top-sculpture cutaway, not proof of the inscriptions; the former invented bas-relief is absent. The visible wide architecture in P4:08a still fails the final facts record. Similarly P3:04b is an audience-response cutaway, not visual evidence of a patient reacting.

## Checks completed

- Independently hashed all 89 final sources and all plan-listed inputs: every expected hash matched. All 89 used windows decoded without errors; zero audio streams in picture sources. All 38 original source hashes remain unchanged.
- Original 93 rows map explicitly to 89: 18 old opening rows have dispositions, 14 new opening rows replace them, and all 75 downstream rows preserve order and duration with delta -13.92 s. Corrected bindings match all 32 delivered source hashes/windows. Preserved downstream source hashes match the preserved-set manifest. Dedicated closing source remains distinct; all 89 final file hashes are unique.
- Locked original WAV remains d873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2. New derivative remains abb6d94bf8ac8755418b96290a7883f84dfb815885046d8297431e6040c7fbad. Original PCM after 86.80 s equals derivative PCM after 72.88 s byte-for-byte; tail hash 12a4bb119b4f7e4bfea837ea662ebfb01ef81e587a1c1973a7f85bcec78dd5e4. Narration 518.80 s, film end 521.38 s.
- All 32 downstream repaired windows inspected with half-second sheets and full-resolution midpoint frames; the 14 replacement opening sheets were also inspected. The six obsolete scope rows remain retired, not newly accepted. ROW_DECISIONS.json distinguishes their original IDs from reused new IDs.
- Native consecutive frames 54–72 for P3:06a include f62/f63 around the former 2.605 s issue: no abrupt identity or composition switch appears in these frames. P3:04b now supplies 239 frames at 30 fps for 7.96 s; P3:05a supplies 192 at 24 fps for 8.00 s. All 32 repaired windows have longest identical decoded-frame run = 1 at 320×180; this rejects exact duplicate-frame freezes, not every perceptual freeze or generated-motion fault.
- Nine preserved/code rows fall short of decimal endpoints by 0.003333–0.013333 s, below one 30 fps output frame. These are explicitly listed in INPUT_AUDIT.json, not hidden as full native coverage. The final assembler must preserve the existing frame quantization; no time stretch approved.
- All 76 row/cue composite samples inspected, including baked labels, external overlays and archive credits. All unified event windows have zero overlap. The former old-time 149.10–149.60 Long/date collision is separated after retime: the name ends before the March 1842 label begins at 135.78. ETHER, PATENT and ANAESTHESIA are single labels in their sampled composites. Chapter text is readable in sampled cards, and credit intervals are separate from labels. F06/F07 remain despite the clean interval-overlap result.
- Snow credit visibly reads L0058154 / CC BY 4.0 and 1848–1870; Ether Dome credit visibly reads Southworth & Hawes (1847), Google Art Project / Public domain. The v04 description carries these and Paré, Morton replica, Squire, Board, Cheyne, Davy, Gillray, Long, patent, monument and Simpson credits. The Ether Dome photograph is identified as 1847, not an eyewitness photograph of the 1846 operation. No fresh rights clearance is inferred beyond the published source records.
- Independently read take02 Scribe words: question ends 3.88 (limit 8), promise 9.92 (15), speed/stakes 22.14 (25), Liston fact 29.88 (<45). Apparatus and patient are visible from the first opening shot (by 5), but F01 prevents acceptance of that image. Timing compliance does not waive continuity. October 1846 is readable in the sampled composite; check its contrast through the final transition on Ben's watch.

## Evidence and limits

INPUT_AUDIT.json contains exact final hashes, paths, used windows, frame coverage and decode results. BINDING_AND_FRAME_AUDIT.json records the independent mapping/duplicate-frame/word-end checks. ROW_DECISIONS.json records all 38 scope dispositions; CUE_DECISIONS.json records all 76 composite samples. KEEP means the bounded stills/tools finding only, never film-stage approval.

Review-only images live outside git at /Volumes/MiniWork/scratch/j5669-evidence, indexed by EVIDENCE_INDEX.json. P3_06a_consecutive.jpg and P4_07a_consecutive.jpg show the native adjacent-frame checks; P4_07a_f128.png shows the confirmed used-frame artifact. check_inputs.py, check_bindings_frames.py and make_evidence.py make the main checks reproducible. Half-second sampling labels are nominal sample positions; the adjacent-frame conclusions use native frame indices. No production media was modified.

Per the 10 December ruling, this session perceived still images and tool results only. No audio listening or live-motion viewing is claimed. A frame-hash test is not a substitute for that watch. Ben retains the final live-motion/sound watch after all existing gates.

Next: publish this FIX review, scope F01–F07 to a producer, then return changed exact windows and the whole combined cue schedule to an independent reviewer. Do not close J4643 or release J4644 based on a published report alone.
