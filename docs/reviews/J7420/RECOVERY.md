# J7420 — no-spend diagnosis and conditional recovery

MacBook worker, 30 December 2026. Advisory findings for Chief acceptance; no generation, editing, listening verdict or PASS. J6861/J6862 remain held.

Evidence: HOS PR #1386 diff (report, PIECES, saved plan and receipts), current OWB 04_Audio/tools/generate_music_bed.py compose/main, and official provider documentation checked today. PR records are evidence, not merged main state.

## Duration diagnosis

compose sends POST /v1/music with prompt, music_length_ms=length_ms, model_id=music_v2, force_instrumental=true and output_format=mp3_44100_128. main supplies the explicit CLI length and uses the explicit prompt without appending default cues. It accepts HTTP 200, writes the entire returned body, and records bytes and song-id. It does not measure duration or retain response content type, request identifier or detailed composition metadata. Thus status=generated means HTTP success, not duration acceptance.

Saved plan confirms 329282 ms, music_v2, 3421457 bytes and a song id. PR #1386 reports 213.838 seconds and 2940 credits. At 128 kbps those bytes are consistent with roughly 214 seconds, rather than a 329-second file with only a mistaken duration tag. That does not establish why it was short. The reported fade is a measurement by its producer, not independent listening or proof of a complete server response. No raw response diagnostics or server composition plan is saved in the reviewed PR.

Official compose docs describe music_length_ms as the requested length (3000–600000); model chooses length if omitted. They do not describe this explicit value as advisory. respect_sections_durations only applies to composition_plan on music_v1; it is ignored for v2, whose plan section durations are enforced. This prompt-only call omitted no documented required duration switch. Do not add that flag as a purported fix. MP3 44100/128 is explicitly selected rather than the v2 automatic default; no evidence ties that to shortening.

Prompt text agrees on 329.282 seconds and ends its third interval there; no numeric duration conflict found. Asking timed prose sections and no ending cannot guarantee that musical instructions are followed. The model has no access to the referenced earlier-bed inventory or piece 2. These are prompt limitations, not demonstrated causes of the duration mismatch. One response cannot prove a long-prompt limit or provider defect. No code change or mocked tests warranted without a demonstrated defect. A future separately authorized wrapper change could quarantine duration mismatches and preserve sanitized diagnostics; it must never auto-retry.

Sources:
- https://elevenlabs.io/docs/api-reference/music/compose
- https://elevenlabs.io/docs/changelog/2026/6/22
- https://elevenlabs.io/docs/api-reference/music/compose-detailed

## Exact conditional option B

Reference cut_v04 target 632.714 s (642.734 minus adopted 10.020 s removal); confirm actual assembled cut before authority or spend. Proposed reuse: existing source 0.000–199.500 placed at cut 0.000–199.500. First 3-second crossfade occupies cut 196.500–199.500, centre 198.000, inside Part 2. This is NOT an approved splice. A listener must first confirm the whole retained section and especially 190–199.500 remain useful before the reported fade near 200.

Proposed new piece B: cut 196.500–429.102, requested 232602 ms. Proposed new piece C: cut 426.102–632.714, requested 206612 ms. B/C overlap 426.102–429.102, centre 427.602: the Part 5 card spans 426.852–428.352 according to the card-centre timing in PR #1386. This preserves at least one card-centred mood transition: darker Part 4 uncertainty to warm Part 5 expansion. Specify that change in B/C mood instructions and verify audibly; a splice alone does not prove mood change. C also needs the Part 6 calm change at source 106.382 (cut 532.484). Final fade only cut 629.714–632.714. No looping, stretching, reconstruction or new audio made here.

Requested future audio totals 439.214 seconds, including overlaps. Planning at a rounded-up 900 credits/minute gives ceil(439.214/60*900)=6589, plus spent 2940 = 9529, leaving 471 under the 10000 film cap. Observed 824.9/minute is not a guaranteed tariff or upper bound. Therefore this estimate is NOT spend authority. Require a proven enforceable total new charge <=7060, extensions disabled, and current aggregate committed/reserved spend plus proposed reservation <=30000. Current aggregate headroom has not been established by this diagnosis. No retry allowance fits implicitly. If tariff cannot be bounded, return that constraint to Chief before generation.

## Acceptance and constraints

With card-only joins and existing source anchored at cut zero, reuse cannot reach the Part 3 card centre 227.402: the whole returned file ends at 213.838 and its useful tail may end earlier. The next permitted earlier card is Part 2 centre 99.102, which discards more existing audio and requires more newly generated coverage. The precise option-B constraint is Chief approval of the 198.000 off-card splice AND confirmation of usable existing music through 199.500; otherwise this proposal is unusable. Do not move the join automatically.

Before any future generation: Chief accepts diagnosis, exact cut, tariff/aggregate reservation and explicit piece lengths/prompts. Independent capable listener reviews source and retained tail, every chapter mood change, both joins under narration, no borrowed motifs, endings and gaps. Returned files must be measured before any next call; any mismatch stops. Joined bed and final mix require music_gate against actual final cut and prior comparison beds, plus independent listening and Chief acceptance before J6862 receives an approved bed. This job grants none of those authorities.
