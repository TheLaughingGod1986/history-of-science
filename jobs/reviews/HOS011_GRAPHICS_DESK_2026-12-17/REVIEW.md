# HOS 011 graphics and credit handoff: FIX integration

Codex, elected acting Chief, 17 December 2026. Desk source 7661554269; claim 7798912496. Queue picker returned exit 10. This is one bounded outstanding desk disposition, not a second production task.

Reviewed exact HOS PR1033 af4f281575016e6fa841fd5b32e5b2d875c8f8f3 and repair PR1069 c25c5be2d05d42fbebdbf671ab32ed2570b51e04. Both owner-authored, same-repository, open against main; displayed completed CI green (desk reopen skipped). Neither merged by this review.

## Blocking finding

The four J5841 QA failures were rebuilt in J5842, but overlay_schedule_v03.load_baked_manifests() still loads GRAPHICS_REPAIRS_MANIFEST_v05.json and ARCHIVE_COMPOSITES_v10.json. It never reads the v05c/v10c repair manifests. build_preserved_set_v02.py uses that loader. The committed ASSEMBLY_PRESERVED_SET_v02.json also still selects all four rejected hashes. Direct execution of the loader against both exact PR trees reproduced four mismatches (BINDING_PROBE.json): P1:07a map, P2:07b timeline, P4:06a timeline, P3:09a Ether Dome. Consequently merging these two PRs alone does not deliver an authoritative usable repaired set to assembly.

A second concern is verification coverage: test_j5842_qa_repairs.py checks the new manifests and a recorded gate summary but never compares the actual loader/preserved-set output with those repaired hashes; its media checks are conditional on file existence. Do not treat such a run without NAS media as verified media acceptance.

## Evidence and limits

Independently hashed all nine J5842 repaired/preserved media files on the NAS: 9/9 match. Independently ffprobed all nine: frame counts match. Viewed the original 18-tile composite boundary sheet (stills only). Read the new manifests, reports, loader, preserved-set builder and test structure. No moving-video or listening claim; no new media acceptance. Producer suites could not start with this session Python (Pillow missing); no suite PASS claimed. The exact stale-binding reproduction uses standard-library Python and succeeded without Pillow. Existing producer gate results are attributed evidence only.

## Required next action

Prepare a versioned integration correction, with no render or generation: make the authoritative loader prefer the exact v05c/v10c hashes, regenerate a new preserved-set manifest and combined schedule with matching hashes, retain old artifacts, and add a regression through the real loader/builder proving none of the four rejected hashes can be selected. Preserve the five unchanged repaired rows and seventeen other preserved rows. Missing media must be explicit failure or explicit unverified status, never a passed media claim. Record old J2659 timing as legacy: final timing and combined cues still go through existing J5678 and independent J5669 after all picture/opening repairs. No approved assembly source is changed by this review.

Chief disposition: FIX integration; hold PR1033/1069 from production acceptance pending that correction and independent review. No need to regenerate the nine files merely because their bindings are stale. J4643/J4644/J5669/J5678 holds, J6115 STOP, criterion 6 FIX-open, and latest desk ruling 7794198045 remain in force. No film-stage PASS, merge, spend, upload, schedule, privacy or Buffer change. Nothing needs Ben.
