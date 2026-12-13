# J5676 — replacement opening recorded; independent acceptance required

Codex covering, 13 December 2026. Producer report only; no VO PASS or film-stage approval. Published J5675 v06 lock and scope (HOS PR1042, bc3d69ee) verified. Dry-run: exactly 1,024 characters, Ben Orbit Narrator / eleven_v3, legacy settings speed1.04. Only one initial opening take, two Scribe calls (opening77.36s and combined523.28s), no corrective take and no full-film synthesis. Original script, WAV, J2659, source overrides and all originals remain unchanged.

## Results

Question ends4.50s (<=8); promise11.86s (<=15); patient pain20.74s and complete stakes/speed24.44s (<=25); sourced Liston fact33.00s (<45). These are Scribe word-end measurements, not listening. Answer-image<=5s is still a future picture gate. The generic vo_check question detector reports21.4s because it recognises the later question; the first ten Scribe words independently show the explicit opening question ending4.50s.

Opening77.36s, mean-23.6dB, peak-3.9dB, integrated-20.4LUFS; pace132wpm warning. Longest measured opening silence1.26s. Combined523.28s, mean-23.1dB, peak-3.6dB, pace134wpm warning. Duration exceeds the original approximate50–70s aim; no speed-up, trimming or padding was used. All measured opening milestones meet their limits.

**Required word check remains FAIL, unresolved.** Python3.12 faster-whisper small.en ran on both files. It flags missing “that” around9.22s; both paid Scribe transcripts include “that” (9.56–9.62s). This is conflicting machine evidence, not proof of either a real omission or a false alarm. Independent J5677 must resolve it under the applicable review rule before acceptance. No corrective take is spent on an unverified omission. Combined checker also flags Letheon/lithium around4:28.36 in the untouched original downstream PCM. Preserve the original downstream lock and review evidence; do not revoice it. The two original long pauses are retained and reported. Raw check FAILs are preserved; no checker was changed or gate waived. Scribe raw matches are92.94% opening /96.15% combined; all listed opening mismatches are numerals or anaesthesia/anesthesia.

## Source and derivative

SPLICE_AUDIT.json verifies original WAV d873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2, 48kHz stereo16-bit PCM, original boundary4,166,400 frames (86.80s). Tail[86.80,532.720) was copied byte-for-byte, retaining the inter-chapter gap. New opening77.36s shifts downstream by-9.44s. The combined file is an unapproved check derivative only, not an edit delivery. Original source hash rechecked unchanged. MEDIA_MANIFEST.json records SHA-256-verified NAS safety copies of opening WAV/MP3 and combined WAV; no media is committed.

## Guard and credit evidence

Preflight under el_guard one-recorder lock: live balance55,643, active subscription, paid extension disabled, TTS_PAUSE absent. Queue scan found only J3670/J3678 other open VO commitments, both not-before2January;46,846 credits retained for them. Local ledger showed no later spend than11December before this run. Each POST used existing guarded el_client and fresh subscription GET; local allowance was decremented before each request to cover lagging counters. No automatic paid retries. Published tariff checked at https://elevenlabs.io/pricing: v3 API1credit/character and conservative Scribe330credits/minute. Account TTS history/header records actual451credits for this1,024-character request; lower actual charge does not enlarge scope. Applied history only confirms stability0.5; sent settings remain recorded and other applied settings are unknown.

Conservative debit4,329 of6,008: TTS1,024 + opening Scribe426 + combined Scribe2,879. Retain this conservative debit until billing reconciles. Remaining maximum allowance1,679, with at most one corrective take and one opening Scribe call, subject to independent review and fresh preflight. No further combined Scribe call is authorised by the three-call cap. SPEND_STATE.json and sanitised guard ledger retain the receipts. No money, picture generation or live publishing changes.

## Handoff

J5677 independently accepts or returns a precise correction, including the conflicting “that” evidence, pace, downstream inherited checker flag and splice continuity. No audio or motion perception was demonstrated in this producer session; ASR and measurements are tools only. J5678 retiming waits for acceptance. J5669/J4643/J4644 and Ben’s final watch remain held. The producer cannot grant final VO PASS. Disk check found1.2GB internal free; required NAS offload launch reported another offload already running. Build/media remain on the external SSD with NAS safety copies.

Repository validation: check_all.sh on film011 ALL CHECKS PASS, including script90.8 and episode PASS. This validates repository contracts, not the failed audio word checks. Clean worktree reused installed node_modules via ignored symlink after the initial dependency/cache permission failure.
