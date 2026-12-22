# J3670 — six-part long narration, raw candidate v01

Recorded 22 Dec 2026; continuation checked all six parts. **FIX / not approved.** No listening or Chief VO PASS claimed. Picture, thumbnails and scheduling remain blocked on VO approval.

Locked master SHA-256 verified: `c389c3cfbf758f5f261103bc6aa174cdb85dcc6f48c7e546f50ae63c98d3bb8b`. Natural preset selected explicitly under J5533/J5550: Ben Orbit Narrator, eleven_v3, stability 0.5, similarity 0.78, style 0.30, speed 0.98. API history reports stability 0.5; other applied settings remain unconfirmed, not inferred from sent values. No atempo applied.

Existing detached J3670-record exited 0. Full raw duration 669.500 s. Six requests submitted 9,062 characters; summed API-history charge 3,987 credits (33,406 before / 29,419 after recording). Live shared-pool continuation read: 29,214 remaining of 128,179. No new TTS, top-up or overage in this continuation. The logger’s 9,062 amount is submitted text, not the settled history delta.

Media: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/02_Voiceover/`. All 15 MP3/WAV files SHA-256 verified against `AUDIO_HASHES_natural_v01.json`; local originals retained. Scribe word timings and raw take/call receipts are adjacent. No media in git.

| Part | Start in raw full (s) | Duration (s) | Mean dB | Peak dB | Required check |
|---|---:|---:|---:|---:|---|
| 01 | 0.000 | 99.360 | -23.9 | -4.0 | FAIL |
| 02 | 100.060 | 126.800 | -21.8 | -3.7 | FAIL |
| 03 | 227.560 | 98.880 | -23.8 | -3.8 | FAIL |
| 04 | 327.140 | 98.320 | -22.4 | -3.7 | FAIL |
| 05 | 426.160 | 103.840 | -22.9 | -3.8 | FAIL |
| 06 | 530.700 | 138.800 | -22.3 | -3.7 | FAIL |

## Required check results

Each command used the pinned `vo_check_py312.sh`, original locked master and `--part N --json`. All six ran faster-whisper small.en and exited 1. Exact JSON output is preserved in `checks_natural_v01/`; no failure was waived.

### Part 01: FAIL

```text
silence 1.56s at 0:16.25
```

### Part 02: FAIL

```text
delete at ~0:27.20: script 'voltage up for travel and safely down' / heard 'voltage up for and safely down' — listen, then regenerate that sentence alone if real
replace at ~1:31.44: script '500 volts up sixfold to 3000 volts' / heard '500 volts up 6 fold to 3000 volts' — number/date value differs — listen, then regenerate that sentence alone if real
```

### Part 03: FAIL

```text
replace at ~0:56.04: script 'sparks quiet relentless torque on the 18th' / heard 'sparks quiet relentless talk on the 18th' — listen, then regenerate that sentence alone if real
```

### Part 04: FAIL

```text
replace at ~0:54.20: script 'colluded to obtain secondhand westinghouse alternating current' / heard 'colluded to obtain 2nd hand westinghouse alternating current' — number/date value differs — listen, then regenerate that sentence alone if real
replace at ~1:36.58: script 'stage who would light the world's fair' / heard 'stage who would like the world's fair' — listen, then regenerate that sentence alone if real
```

### Part 05: FAIL

```text
silence 1.85s at 1:14.82
```

### Part 06: FAIL

```text
silence 1.71s at 2:17.09
delete at ~1:44.34: script 'the sky itself text draft metadata non spoken film hos 128 working title not final packaging pass revision v03 j3659' / heard 'the sky itself revision v03 blocking' — number/date value differs — listen, then regenerate that sentence alone if real
delete at ~1:47.00: script 'pass revision v03 j3659 2026 11 25 applying all 6 j3630 j3629 blocking fixes 3' / heard 'itself revision v03 blocking fixers word' — number/date value differs — listen, then regenerate that sentence alone if real
replace at ~1:47.84: script 'j3630 j3629 blocking fixes 3 minor alignment polishes from v02 timing caveat word counts and' / heard 'revision v03 blocking fixers word counts and' — number/date value differs — listen, then regenerate that sentence alone if real
insert at ~2:01.72: script 'cadence standing 4 6 s cuts' / heard 'cadence standing 4 to 6 seconds cuts' — listen, then regenerate that sentence alone if real
replace at ~2:02.66: script 'standing 4 6 s cuts broken out' / heard '4 to 6 seconds cuts broken out' — listen, then regenerate that sentence alone if real
delete at ~2:06.48: script 'after vo lock hos 2026 11 e2 applies only to 8 10 gate status awaits' / heard 'after vo lock gate status awaits' — number/date value differs — listen, then regenerate that sentence alone if real
```

## Repair and review handoff

Part 6 contains spoken non-spoken production metadata after the intended final sentence. The locked master ends in a fenced `Draft metadata (non-spoken)` block; the recorder’s extraction included it. Scribe places intended final `itself.` at full-file 635.828–636.508 s (part-6 local 105.128–105.808 s), followed by `Revision` at full-file 637.628 s. These are ASR anchors, not listening-verified cut points. Preserve raw media; make a new delivery version, ending in the quiet gap after the complete intended final word. Do not include the production notes in the delivery or in its spoken reference. Do not modify the locked master or claim a new lock.

Parts 1 and 5 have measured pauses over 1.5 s (1.56 s at 16.25 s; 1.85 s at 74.82 s). Trim these in a new delivery version under the playbook’s pause rule. Part 6’s 1.71 s tail pause is within the rejected metadata area.

Gemini must independently listen to the exact hashed raw audio, with demonstrated audio input, and classify the Part 2 `travel` / `sixfold`, Part 3 `torque`, and Part 4 `secondhand` / `light` flags. Scribe contains `travel`, `sixfold`, `torque`, `secondhand` and `light`, while Whisper disagrees; this is conflicting machine evidence, not proof that the audio is correct. Queue sentence-only pickups only for confirmed errors. No whole-part re-recording or changed spoken wording. Check first-minute timing from actual word timings; the checker’s `title_question: 92.98` heuristic selected a later question and is not verified opening evidence.

After repairs, run the unchanged required checker on every delivered part, using a traceable prose-only extraction of the locked script that excludes its explicitly non-spoken notes. Keep original check failures. A tool change, if needed, is a separate reviewed change, never an edited-to-pass check. Then seek a non-producer Chief VO decision. Air target remains Thu 7 Jan 2027; Ben watch Mon 4 Jan. No live state changed.

Independent Gemini listening and repair scope queued as **J6675**.

## Repository validation (22 Dec 2026)

`check_all.sh` on this evidence branch, with existing dependencies and a scratch npm cache:

```text
-- durable desk handoffs: PASS
-- email ratchet: PASS
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- vo_endpoint tests: PASS
-- atempo check tests: PASS
-- voice speed (atempo <= 1.06): PASS
-- contract tests: PASS
-- package-lint: PASS
-- review:script edison_tesla_ac_dc_script_master_v03.md: PASS
-- gate:episode: PASS
ALL CHECKS PASS
```

These checks validate the records and existing script/package; the six audio FAILs above remain unresolved.
