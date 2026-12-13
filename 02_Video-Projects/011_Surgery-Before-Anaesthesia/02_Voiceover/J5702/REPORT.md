# J5702 — corrective opening take02 evidence

Codex covering, 13 December 2026. Producer report: **FIX remains required.** The single authorized corrective take is recorded; it fails the explicit natural endpoint-decay condition. This is not producer acceptance, VO PASS, picture PASS or assembly release. No more generation is authorized by this scope.

The exact locked opening (1,024 characters, SHA-256 ca387209f20452d542207f8538b3968c715f0468c4bc6584ca3d0154f50b2665) was sent unchanged to Ben Orbit Narrator / eleven_v3 with the legacy settings. The API history reports applied stability 0.5 despite sent stability 0.34; both are retained in TAKE02_API_RECEIPT.json. One guarded TTS call and one opening Scribe call ran, without retry. No combined paid transcription, sentence repair, speed change, fade or padding occurred. All originals and take01 are preserved.

## Tool findings

- Opening 72.88 s; required local vo_check word/loudness/pace check PASS, including “that”. Opening mean -22.8 dB, peak -3.9 dB, integrated -19.6 LUFS; pace warning 140 wpm. Scribe differences are spelling and rendered year digits; raw output retained.
- Explicit Scribe word-end milestones: question 3.88 s (<=8), promise 9.92 s (<=15), stakes 22.14 s (<=25), first Liston fact 29.88 s (<45). The generic checker's first_minute heuristic is not the explicit milestone measurement.
- **FAIL: raw MP3 and decoded WAV each have 0.00 s trailing decay below -45 dB, against required >=0.15 s.** Last 10 ms RMS is -37.08 dB; final sample -0.004913 full scale. Scribe places final “earlier” at 72.46–72.84 s, 40 ms before EOF. Its transcription cannot establish an acoustically complete final word; independent review must retain this uncertainty. No silence or fade was manufactured.
- Join step is -46.17 dBFS, below the -39 dB comparison limit, but this does not cure the failed natural-decay gate.
- Combined derivative 518.80 s; local vo_check PASS with pace 135 wpm and retained warnings. Downstream Letheon and other ASR spelling warnings concern unchanged source PCM and authorize no revoice.
- Original hash d873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2 reverified. Source PCM [86.80,532.720), starting frame 4,166,400 at 48 kHz, is byte-identical in the derivative. Tail PCM hash 12a4bb119b4f7e4bfea837ea662ebfb01ef81e587a1c1973a7f85bcec78dd5e4. SPLICE_AUDIT.json records boundaries and file hashes.

## Spend and preservation

Fresh balance/active status/disabled overage/pause/pending-ledger checks ran under the recorder lock before each POST. Prior protected commitments remain 46,846; the two future long jobs retain January not-before dates and prior held jobs remain blocked, with no newly runnable obligation. Prior conservative debit 4,329 plus 1,024 TTS plus 401 Scribe = 5,754 of 6,008, leaving 254 credits but **zero takes/calls**. Actual TTS history charge is 451; live balance moved 55,008 to 54,535 (473 total observed debit). Scribe has no itemized charge in its response; billing lag remains covered by conservative reserve. Lower billing expands nothing. GBP 0, no overage/top-up.

Three media files (raw MP3, decoded WAV, combined WAV) were copied to the existing NAS film J5702 folder and SHA-256 checked on both sides. MEDIA_MANIFEST.json records both paths, sizes and hashes. No media is in git. Required repository check_all.sh 011 passed in this clean worktree; its output is retained separately from the failed audio endpoint evidence.

The internal disk had about 563 MB free; external scratch SSD had 44 GiB. Required detached nas_offload.py --apply was attempted (tmux j5702-offload); it exited without duplicating the relay's already-running offload. Log: /Users/benjaminoats/_desk/logs/j5702-offload.log; done file alongside. Worktree/media remained on external scratch.

## Independent handoff

Request a non-producer re-review under J5677 of this exact evidence and failure. Codex produced both takes and does not accept them. J5677 stays held; J5678 remains after J5677; J5669/J4643/J4644 remain gated. A Chief decision must resolve the exhausted scope and endpoint defect before any further recording or downstream release. Ben retains final sound/motion watch. This session demonstrated no audio or moving-video perception; all findings are tool evidence only.
