# J7225 HOS 011 F01–F03: handoff v01 (27 Dec 2026, claudecode)

Done (0 credits): four start stills, each with an independent Gemini KEEP (see `STILL_GATE_v01.json`, `reviews/`).
P1:06 needed take 2 (r1 FIX: repeated ref camera, cropped inhaler). Two still candidates used for P1:06; one each for the other rows.

Next (execution gate 3, video): Veo 3.1 Lite, 8 s, 720p, x1, 5 credits a take, one take per row first (20 credits), cap 40.
Use the verbatim `prompts/*_video_v01.txt` and the four start hashes in `STILL_GATE_v01.json`.
Runner base: the Mini's ~/_desk/J5668/run_recovery_batch_b.py (011 project, 16:9 8 s Lite start-frame runner on
~/_desk/J6881/run_clips.py). Port it: new JOB_ID/RESERVATION_ID, rows, a J7225 cap of 40, and its REQUIRED_PHRASE check
(the proposal prompts say "composition, faces and object identities"). Dry run before any Create.
Note: the J7004-era banned-words list in that runner (blink/sponge/etc.) is not part of J7185; the proposal prompts
contain "blink" (P5:05a) and "eyes slowly close" (P1:01). J7185 says use the proposal prompts exactly, so don't apply that list.
Then: strip audio, used-window frame coverage, half-second sheets, identity/action evidence, joins, picture/polish checks,
combined cue audit, versioned binding manifest; publish for J5669 (Codex).
