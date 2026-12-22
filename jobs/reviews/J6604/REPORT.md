# J6604 — HOS 013 integration and watch staging

Codex covering, elected Chief, 22 December 2026. J6319 acceptance remains for Ben's watch only.

Integrated the exact accepted PR heads locally: #1214 at 73b168e9b6b881084acd0183c9d5f3003d27fae9, #1226 at 66f60b4f015427b5775c3f1cb831cef2bfa0074e, and #1228 at 3b2ae5b1d166fcecc911657f9e49f1075a0f69e3. Each is owner-authored, from this repository to main; applicable checks pass. Rechecked remote heads unchanged. Local merge commits use the studio role identity. The sole conflict was the film summary; newer thumbnail-panel records were preserved. All 40 changed files were scanned in full for home paths, emails, private network addresses and credential patterns: no flags. Production code, provenance, review and ruling were inspected.

The assembler now reads the required picture QA `failed` list rather than a nonexistent `cuts` key. Four actual-expression regression probes passed (see CHECKS.md). No render ran; historical gate outputs and master are unchanged. HOS 013 checks pass; the pre-existing unrelated HOS 011 past-schedule failure remains, with no waiver.

The NAS v02 master was independently hashed, copied to the existing watch store, fetched through the signed Watch endpoint and hashed again. Both equal 64eaed393789f0b49eafd63ffef52e13f3d1da64d73605b0b6b07aa828d67201, 396688843 bytes. HTTP 200 video/mp4 and Range 206 verified. The exact source path is registered for the board, with no transcoding. WATCH_STAGING.json retains the receipt without signed URLs or credentials.

Ben's watch target is 22 December; hard cutoff 28 December; intended air 31 December at 18:00 London. If no OK by cutoff, publication stays held. Watch notes: the accepted original synth score still needs Ben's judgement of fit; the faint map-ink mark on the globe at 4:30 is accepted as-is and highlighted for his watch. Only J6303's three exact plate/window waivers remain. No new audio listening or moving-video perception is claimed by this integration session.

No YouTube upload, schedule, privacy or other live state changed. No generation, credits or money spent. Ben's final watch remains required; thumbnail-panel work stays separate.
