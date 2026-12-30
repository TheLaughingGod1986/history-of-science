# J6994 — rejected short music response

Codex covering. One authorised music_v2 take was made through OWB generate_music_bed.py compose / el_client, under the shared ElevenLabs lock. This deliverable is FIX, not a music PASS.

The exact cut_v03 is 596.180 s (SHA-256 6d6997a8de1d783fb87ac13914f63cb86b40ed1e0bd6fb6beaf1216a117aa7bf). The request included the required 3 s tail: 599180 ms. The provider returned only **255.268563 s**, leaving **340.911437 s** of the film uncovered. The original five-part plan has Pace: 64-82 BPM, timed mood transitions and the earlier-bed NOT list. The take and plan are preserved in this film's 05_Music on studio-live, with their SHA-256 in the receipt. No retry, split, looping, stretching, substitute score, Short extraction or lay-in was performed.

The immediate after-read lagged at zero debit. A later read under the same pool lock established **3510 included credits**, about **825.01 per returned minute**, leaving **113521**. Extensions stayed disabled and current_overage stayed zero: GBP 0 cash. Both the ElevenLabs ledger and shared AI-spend ledger record the take and later correction; original rows remain intact. RECONCILED_RECEIPT_J6994.json supersedes the initial zero-debit observation.

The gate was rerun with 65 explicit earlier HOS audio paths (local records plus current studio-live versions), not the NAS path's incorrectly inferred default channel. This includes available 001–013, 128 and 136 beds; COMPARISON_FILES_J6994.json is the exact list. No unreadable-comparison warnings and no reuse matches were reported. This does not claim missing historical audio was compared.

```text
FAIL length: the bed is 255.3 s, the cut 596.2 s
music gate FAIL: hos137_score_bed_v01.mp3, 255.3 s, about 66.7 BPM, brief Pace: 64-82 BPM
```

**Chief disposition:** reject this take for full-film use. Keep J6994 blocked on the provider duration failure and keep J6995's music lay-in held. The one-take authority is exhausted. A separately scoped no-spend diagnosis must establish why music_v2 returns substantially less than requested (also observed on HOS 128), the supported exact-duration request and bounded remedy before any further generation. No new spend is authorised by this record. Independent non-maker listening remains required after a future usable full-runtime bed; no listening or moving-picture review was claimed here.

Repository validation: check_all.sh ran; every check passed except the existing email ratchet entry in film 006 J2213_FLOW_MINT.json (unrelated to this change). Gate output and privacy checks on new records were inspected. No media is committed.

Disk preflight: mandated nas_offload.py was attempted; its direct run reported another offload already running. No duplicate offload was started and no NAS media was deleted.
