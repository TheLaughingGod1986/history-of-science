# J5678 checkpoint v01: HOS 011 retime after take02 KEEP

Claude Code worker, 13 December 2026. Tools only: no listening and no motion review are claimed. No spend, no generation, no upload. Original WAV d873f1d0…, take02 c75ed10a…, PICTURE_PLAN_v03/v05 and J2659 are all unchanged.

## Done

1. **Derivative VO.** `hos_011_vo_v02_j5678.wav`, SHA-256 `abb6d94bf8ac8755418b96290a7883f84dfb815885046d8297431e6040c7fbad`, 518.80 s.
   - Location: NAS `02_Voiceover/J5678/`, scratch copy on MiniWork.
   - Content: take02 (3,498,240 frames, D = 72.88 s), then the original frames [4,166,400, 25,570,560) appended byte-identical. Tail PCM `12a4bb11…` matches the J5702 splice audit.
   - Boundary: 86.80 × 48 kHz = 4,166,400 exactly. The source is 2 ch / 16-bit / 48 kHz, 25,570,560 frames = 532.72 s.
   - The only edit is a 50 ms (2,400-frame) qsin fade-out on take02's last frames, per the Chief's J5705 disposition. take02's last 50 ms went from -35.6 to -38.5 dBFS. The join samples are 0/0, going into the original tail silence (-180 dBFS).
   - Recipe: `build_derivative.py`. Results: `DERIVATIVE_AUDIT.json`.
2. **Downstream shift map** (`RETIME_MAP_v01.json`), delta = -13.92 s.
   - Picture: 75 downstream rows are shifted with no gap, overlap or duration drift. The first downstream row starts at exactly 86.80 → 72.88. The picture extent becomes the old extent + delta.
   - Opening: 18 opening rows are listed for rebuild.
   - Overlay cues and credits: those at ≥ 86.80 are shifted. Opening items are listed for rebuild, including P1:09c "Nearly fifty years earlier", which moves with take02's retained bridge.
   - Chapters (description v02): 1:27→1:13, 2:56→2:42, 4:32→4:18, 6:06→5:52.
   - Captions: 158 downstream cues are shifted. The opening is replaced by take02 STT.
   - Inputs are hash-pinned.

## Not done, and why the job is held

- **Opening rows ≤ 8 s and answer image by 5 s.** These need the J5668 accepted cleared plates. J5668 is blocked: 32 of 38 rows need new pixels (HOS PR1047 MISSING_ROW_REQUEST), and its 6 Part 01 rows were deferred to J5663/J5678. Under the brief, a missing asset is a dependency hold, not permission to reuse a rejected original.
- **Music bed and end-screen window.** Neither has timestamps in PICTURE_PLAN_v05 or OVERLAY_CUE_SCHEDULE_v02. Locate them in the assembly config and shift them by delta.
- **One combined cue/credit schedule.** Fold in the J5662 (done) graphics/credit repairs and the J5668 corrections, then rerun the label/credit checks.
- **Accepted-input hashes and composite-frame checks for J5669.**

Ben's watch note (Chief): listen to "earlier" at about 1:13, the join into Part 2. In the new timeline that is 72.88 s.
