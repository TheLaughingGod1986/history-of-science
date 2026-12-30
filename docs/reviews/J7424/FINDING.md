# J7424 — short music_v2 responses

30 December 2026, macbook-2. No generation, account read/mutation, provider contact or spend. Advisory finding for Chief acceptance, no production approval.

## Evidence and diagnosis

Read HOS PRs [1389](https://github.com/TheLaughingGod1986/history-of-science/pull/1389) and [1386](https://github.com/TheLaughingGod1986/history-of-science/pull/1386), their preserved plans/receipts, local J6861 preparation and J7400 FINDING/CHIEF_RULING. Main's HOS128 plan predates the split attempt; do not confuse its 632714-ms target with piece one's actual 329282-ms request.

| Attempt | Requested seconds | Returned seconds | Shortfall seconds |
|---|---:|---:|---:|
| HOS137 J6994 | 599.180 | 255.268563 | 343.911437 |
| HOS128 J6861 piece one | 329.282 | 213.838 | 115.444 |

HOS137's preserved output hash is 25990670f0c32bab631d25a884958f707a32ba1846f6f29efb4d28adb6362d10. Its 4,084,341 bytes approximately match 255 seconds at 128 kbps; this supports the measured duration rather than a mere wrong duration tag. PR1386 reports a natural fade near 200–214 seconds, supporting an early finished composition rather than simple transport truncation. Neither observation proves the provider-side cause. No new acoustic inspection was performed.

OWB 04_Audio/tools/generate_music_bed.py compose sends POST /v1/music, output_format=mp3_44100_128, with prompt, music_length_ms, model_id=music_v2 and force_instrumental=true. It writes the body on HTTP 200 and records bytes/song id; it does not enforce decoded duration. The local JSON 'plan' is a client receipt/prompt record, not a submitted composition_plan. Timestamp prose in that prompt is not a structured section-duration contract.

HOS137's first account delta was zero but the later reconciled receipt records 3510 included credits. HOS128 records 2940. These are consistent with approximately 825 credits per returned minute, not evidence of fulfilled requested runtime. A zero immediate delta is not a free or unbilled take. Preserve both original and reconciled receipts.

## Documented contract (checked 30 December 2026)

[Compose reference](https://elevenlabs.io/docs/api-reference/music/compose) documents POST https://api.elevenlabs.io/v1/music. Prompt and composition_plan are mutually exclusive. music_length_ms applies only to prompt and accepts 3000–600000. Thus both failed requests fit the documented prompt range; an unsupported >600-second request is not their explanation.

The reference describes prompt duration as the requested song length, but gives no sample-exact output tolerance or remedy for an early ending. It explicitly says section durations are enforced for music_v2 composition plans; respect_sections_durations is ignored for v2, and changing that flag on a prompt cannot fix these attempts. force_instrumental applies only to prompt mode. The [22 June changelog](https://elevenlabs.io/docs/changelog/2026/6/22) confirms the section flag's model distinction. Detailed/streaming endpoints change delivery/metadata, not demonstrated duration reliability.

Do not claim that v2 ignores all duration controls, or that a structured plan guarantees successful decoded coverage in practice. The public schema supports that route in principle; these attempts never tested it. Exact sample count, encoding delay tolerance, total structured-plan ceiling and instrumental behavior require resolution in the future scoped implementation. No new endpoint or model/provider substitution is approved here.

## Bounded remedy proposal — not permission to execute

1. Keep J6994/J6995 held and the one-take authority exhausted. Preserve rejected audio, hashes, plans, comparisons, gates and ledgers. Listening cannot waive length. Do not automatically reopen either job.
2. Chief may separately commission an offline repair: validate the current provider composition_plan union/schema, create a manually reviewed instrumental section plan with integer durations summing to the remeasured cut plus approved tail, and submit only model_id plus composition_plan and supported query options. Omit prompt, prompt-only music_length_ms and force_instrumental. Use the documented structured variant, not this local receipt JSON. Empty lyric fields and instrumental style instructions need explicit validation; do not assume prompt-mode's instrumental guarantee carries over. No plan-generation API request is authorized.
3. Independently review offline transport-fake tests before activation: exact payload/schema and section sum, response truncation, short decoded audio, invalid media, timeout after send, lagging balance, exhausted limits and concurrent callers. Record response byte count/hash and decoded samples/duration; require full real-cut coverage and agreed codec tolerance, with no padding, looping, stretching or synthetic replacement.
4. Any new real request needs separate Chief scope and acceptance, on the Mini, one take per authorized piece. Preserve J7400's one-piece rule for <=600-second films and two pieces for longer films; this is no authority to add pieces to compensate for short results. New scope must count earlier spent credits against the 10000-per-film and 30000-three-film caps, not reset them.
5. Hold the shared ElevenLabs recorder lock, honor pause and FOH narration priority, and reserve a conservative authorized debit before POST in durable common pending state. Under the lock, read live balance immediately before sending: >60000 included credits, zero extra usage, funding/extension controls consistent with no cash fallback, sufficient unreserved credits and remaining film/project caps. Historical 825/min is an observation, not a server-enforced worst-case bound; if the zero-cash bound is unproven, stop. Never enable billing controls or top-up.
6. After the one POST, preserve response and reconcile live account usage, allowing bounded read-only reconciliation for known lag while keeping the reservation. Any ambiguity, short output, debit above 1000 credits per returned minute, cap breach or extra usage stops the operation before another piece. No POST retry, including SDK/transport retries. Unknown spend stays pending until account history and Chief disposition resolve it. Log reconciled spend in both ledgers.
7. Only a newly accepted full-runtime candidate proceeds to music_gate against the actual cut and every earlier bed, then independent non-maker listening and existing film release gates. No current stage passes from this report.

Validation: documentation-only change; source/receipt arithmetic and diff checked. No executable change or production request. Full repository checks recorded separately in validation.txt.
