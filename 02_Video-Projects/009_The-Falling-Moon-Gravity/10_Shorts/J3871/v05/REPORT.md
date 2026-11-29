Codex covering — J4141, HOS 009 apple Short v05, 29 November 2026.

Rebuilt only opening segment with fps=30:start_time=0,setpts=PTS-STARTPTS after the unchanged seek and spatial transform. Decoded seg0: exactly 24 frames, first PTS 0, last PTS 0.766667. Re-concatenated and ran the original final overlay/mix pass as v05, 17.10 s. v04 untouched. UNCHANGED_INPUTS.json proves later segments, VO, SFX and every caption/hook/title/WHO PNG byte-identical. Caption/VO times and source windows unchanged.

Unmodified J4126 diagnose.py executed on v05; DIAGNOSIS.json records decoded indexes and comparisons. Unmodified J4122 candidate terminal_loop code gives rendered_correspondence with no errors, MAEs [4.7596, 5.1643, 0.7488, 0.4795], all below the existing limit 8. Former failing opening sample was 59.4392. No threshold, sample or gate changes.

Formal picture/SAR gate: WAITING ON J4122. HOS #834 and OWB #1461 are unmerged at execution. Current main picture QA exits 1: square source pixels required (absent source SAR/DAR), and therefore terminal reuse fails. Candidate correspondence receipt is numerical evidence, not a production PASS. Re-run picture/SAR against merged policy before advancing.

Open/full-bleed, polish, music, SFX and VO gates exit 0. Five picture warnings remain (2.35x upscale, one low-detail warning); polish has one low-detail warning. Music retains two unreadable comparison files. Gate logs and JSON preserved. No claim to hear sound or perceive motion; this session has no demonstrated audio_input or moving_video_input. J3872 must perform watch-and-listen after gates pass, then Ben watches. No upload, spend, generation, schedule, privacy or metadata changes. No production PASS or UAT release.

Master and stems copied to the film NAS J3871/v05 folder and sha256 verified; HASHES.json names both master copies. v05 SHA256 f5b49520d63ed62af80329ec629e95c94669e1aa20dd689587747287bf9fc51a.

Next: J4122 policy merge and exact v05 picture recheck; retain J3871/J3872 holds and warnings. No Ben decision needed for this repair.

Thread read to #7261617577.

Repository check_all.sh: ALL CHECKS PASS. Private-network test: 5 tests OK.
