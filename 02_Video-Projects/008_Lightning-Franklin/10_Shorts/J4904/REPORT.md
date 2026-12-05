[MacBook] J4904 — HOS 008 opening-voice audit (5 Dec 2026)

Local assembly work only, by macbook. £0 / 0 credits. No upload, YouTube, scheduling, Buffer or release-record changes. Park for the elected Chief: decide whether any replacement is warranted; these are review drafts, not approved releases.

| Scheduled id | First word (existing alignment) | Word gaps crossing the opening 6 s | Continuous VO silence at −40 dB |
|---|---:|---|---|
| G0IcPkqhDCg, Bells | “In”, 0.05 s | 2.03–2.57 (0.54 s); 5.47–5.99 (0.52 s) | 2.078–2.506 (0.428 s); 5.487–6.010 (0.523 s) |
| Q06JznmpgyE, Marly | “sparks”, 0.28 s | 1.90–2.56 (0.66 s); 5.42–5.88 (0.46 s) | 1.909–2.524 (0.615 s); 5.488–5.859 (0.371 s) |
| WRbU25M0joY, Leyden jar | “It”, 0.04 s | None over 0.4 s | None over 0.4 s |

Word timestamps come from the existing aligned words for the exact VO, not a new ASR run. Acoustic onset is different: 0.042 s Bells, 0.088 s Marly (initial sound/breath precedes the aligned word), and no ≥40 ms initial silence for Leyden. Thus Marly's 0.28 s first-word measurement remains a warning; it is not presented as a 0.28 s silent lead-in. This is signal/timing evidence, not a claim to have listened.

All three NAS masters match the hashes recorded for the uploaded files. The three masters, their manifests and release entries remain untouched. MEASUREMENTS.json records source/VO/word hashes, all measured opening silences, removed intervals, output locations and SHA-256 readbacks.

Two local gap-closed drafts were made from the existing picture and mix. Whole-frame AV ripple cuts remove only intervals confirmed inside VO silence, without removing or stretching spoken samples; burned captions advance with the speech. Revised word files are included. Bells removes 0.366667 s; Marly removes 0.466667 s. Their remaining aligned word pauses are 0.340/0.353 s and 0.327/0.327 s respectively; no acoustic or aligned gap over 0.4 s remains in their new opening six seconds. Leyden needs no re-render.

**Packaging limitation:** the AV cuts also advance the existing date card, title and subsequent picture edits. The exact long-title overlay now begins at 8.633 s (Bells) and 8.533 s (Marly), rather than the house 9.00 s. If Chief wants replacements, the title needs recompositing into the 9–14 s window, sidecar captions need retiming, and the changed cuts/terminal-loop evidence and every release gate need fresh verification. No original QA approval is inherited. No ready-to-upload claim is made.

Bells' first draft failed the unmodified opening gate (true peak −0.4 dBTP). A separate single-pass loudnorm attempt also failed (+2.4 dBTP). Both are retained and explicitly marked failed in MEASUREMENTS.json. Further local limiter/clipping experiments also failed (−15.4 LUFS/−0.5 dBTP and −13.7 LUFS/+1.7 dBTP). All attempts are unapproved. The failed experiments are retained under /Users/ben/_desk and the final report points back to the original ripple draft. NAS additions remain five files. Bells has no passing audio finish; do not upload it. Marly's candidate and both gap-edited VO stems are on the NAS under the film's 10_Shorts/J4904 folder. No existing NAS file was moved, deleted or replaced.

Verification:

- Every cut lies inside −40 dB VO silence; after-cut acoustic and aligned opening-gap assertions pass.
- Full ffmpeg decode of both ripple-cut drafts succeeded; all original master hashes read back unchanged.
- Repository checks: `bash 00_Brand/Channel-Setup/tools/check_all.sh` → `ALL CHECKS PASS` (full local log: /Users/ben/_desk/J4904-check-all.txt).
- Opening-gate output, including failed attempts, is preserved beside this report. Full picture/polish/music/VO release QA has not been rerun for these review drafts.

Opening-gate results: Marly PASS (16.13 s); Bells FAIL (true peak −0.4 dBTP). No failing check is waived.

Chief decision requested: keep the scheduled originals, or scope packaging repair and full exact-file QA of the gap-closed versions before considering a swap. Any eventual swap must also handle Buffer/UPLOADS records in the same job. No swap is authorised by this report.

Thread read to #7442538716.
