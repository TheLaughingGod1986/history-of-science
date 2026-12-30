# J7421 — HOS 136 duration diagnosis

Codex covering, 30 December 2026. Evidence only; no generation, audio editing, spend, provider contact or listening verdict.

## Finding

No demonstrated client duration omission. The actual OWB generator compose() supplies music_length_ms=length_ms, model_id=music_v2, force_instrumental=true to POST /v1/music; el_client.request serializes the dictionary using json.dumps(data).encode(), sets application/json, then reads the complete response. The HOS local generator uses a separate disabled flight and was not the tool named in the take receipt. Neither was executed here.

PR 1385 saved plan records 571015 ms, 3292726 bytes, a song identifier and HTTP-success-derived generated status. Receipt records 205.793 seconds. Bytes at 128 kbps are consistent with about 206 seconds, rather than merely an incorrect duration tag. Producer measurements report an ending fade after 195 seconds; those measurements are not independent listening. Full HTTP headers, request correlation ID and server composition plan were not retained. Therefore the exact server-side cause remains unresolved; HTTP success is insufficient duration validation.

Official compose documentation checked 30 December: https://elevenlabs.io/docs/api-reference/music/compose . Prompt requests accept 3000–600000 ms; omission lets the model select length. The explicit field is not documented as advisory. Composition plans are an alternative, not required for prompt duration. Section durations are enforced for music_v2 plans; respect_sections_durations applies only to v1. Adding that switch to this prompt request is not a supported fix. No fixed 205-second cap follows from two responses.

Comparison: J6861 current-main report and macbook/J7420 RECOVERY.md record 329282 ms requested, 213.838 seconds returned, 3421457 bytes, and reported 2940 credits. Both calls sent an explicit duration and returned substantially less. Different returns do not establish a cap or a verified composition-plan remedy. HOS 136 prompt intervals end at rounded 571 seconds; the 15 ms rounding cannot account for 365 seconds missing.

## Billing evidence and limits

Reviewed existing read-only account observations in PR 1385 TAKE_RECEIPT: unchanged subscription counter; history returned TTS rows without music. These observations do not reconcile the charge. No fresh account request was made in this run; no authenticated song-specific billing evidence is available in the reviewed records. Preserve the 7852 reservation, leaving 2148 under the 10000 film cap. Neither a zero delta nor a returned-duration estimate authorizes releasing it. Actual maximum debit remains unknown; the historical 825 credits/minute is an estimate, not an enforceable tariff bound.

## Exact conditional recovery geometry

Card starts recorded in PR 1385 are 84, 227, 366, 514 seconds. Existing music ends at 205.793, so a 3-second overlap centred at 227 requires existing audio through 228.5 and is impossible. The last usable earlier card is 84 seconds.

A card-only, gap-free proposal uses existing source 0–85.500 at cut 0–85.500; future B at cut 82.500–367.500 (285000 ms); future C at cut 364.500–571.015 (206515 ms). Overlaps are 82.500–85.500 and 364.500–367.500, each 3 seconds, centred on cards 84 and 366. Sum: 85.500+285.000+206.515−6.000 = 571.015 seconds. Existing tail after 85.5 is unused. B needs the internal 227-second pulse change at source 144.5; C needs the 514-second reflective change at source 149.5 and final fade only at cut 568.015–571.015. This requires a Chief exception to the one-piece rule for films under 600 seconds, plus verification of actual card positions and independently heard source suitability. No such exception or generation approval is granted here.

New audio totals 491.515 seconds. Even the historical 825/min estimate is ceil(491.515*825/60)=6759 credits, making 14611 including preserved reservation. At 900/min it is 7373, total 15225. Neither is a worst-case bound. The only admissible future debit under the current cap is an enforceable maximum of 2148 for all recovery pieces combined; that bound has not been established. Thus no recovery is currently feasible under ALL existing financial constraints. Do not invent a feasible plan by silently lowering the reservation or raising the cap. Chief must first obtain reconciled charge evidence and a bounded recovery tariff, or choose a new authorized production brief. No retry is authorized.

## Final acceptance gate

Before production resumes, Chief accepts duration diagnosis, exception, exact card geometry, actual account reconciliation and aggregate reservations. Any future request must retain sanitized request/response diagnostics, measure decoded duration before accepting or sending another piece, and stop on mismatch without retry. A composition plan may be investigated separately but its success cannot be assumed.

Final music_gate must use actual 571.015-second cut, joined bed, final mix and explicit prior-bed inventory. Start with J6861 EARLIER_BED_RECORDS (78 HOS, 63 OWB, 5 WW2 metadata records), resolve actual audio paths/checksums and record compared, excluded-with-reason and unreadable assets. PR 1385 skipped 13 OWB UAT files, including actual jupiter-music.mp3; metadata inventory and a no-match report with skips do not complete comparison. Resolve every earlier music bed or obtain an explicit Chief ruling on missing evidence. Independent demonstrated audio-capable reviewer must hear prior-bed comparisons, whole retained/new bed, chapter mood changes, joins under narration, endings, gaps and parity. This session has no demonstrated audio input and makes no listening claim. No music PASS.

Validation: documentation arithmetic checked; no executable change or music test warranted. Production remains held pending evidence, not Ben approval.
