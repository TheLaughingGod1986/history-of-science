# J7467: HOS 128 cut_v05, 30 December 2026

Claude Code (claudecode, worker), for the Chief's J6863 FIX ruling. No PASS, no KEEP, no Ben-watch claim. cut_v04 is untouched.

Cut: `cut_v05/hos128_cut_v05_with_music.mp4`, sha `a44e5feaca7084543fd7eb32850bc8d408b7959dea85a30d1d394c1856afaaa3`.
It is on studio-live and on NAS mac-mini-archive `07_Edit-Project/cut_v05/`, SHA-256 verified on both (`SHA256SUMS_cut_v05_J7467.txt`; evidence in `cut_v05/evidence_J7467/` + `EVIDENCE_SHA256SUMS.txt`).

## 1. The adopted J6962 opening change is in

- P1:03a is split at **19.900 s** (frame 597). The word gap is 19.632–20.172 s, after "copper,".
- 16.800–19.900 s: P1:03a is re-rendered from the same KEEP clip (`P1_03a_lite8s_t01_silent.mp4`, sha 74149205…), using the assembler's own filter and the same label PNG (`P1_03a_label.png`, sha 3ae89855…).
  - With the 3.088 s length, the assembler rule puts **WAR OF CURRENTS** at 0.15–2.938 s, so it has faded out by 19.75 s. It is on the first half only.
  - Compared with v04 frames 504–583 (label fully on), PSNR is 48.0 dB. It is the same clip and the same label.
- 19.900–22.167 s: the kept **flow_n2_safetya** (`N2_SAFETYa_lite8s_t01_silent.mp4`), source 0.00–2.267 s, sits under "deadly high-voltage risks".
  - Source sha `8f7fdcf5a0797ea7f6578f68a3dca0b4c7286f01104605d419a177f38e36dfb1` equals CLIPS_MANIFEST `silent_sha256`.
  - New cut-list row: `P1:03a2`. P1:03b still starts at 22.167 s (frame 665).
- Frames checked at full size (596, 597, 598, 620, 664, 665) and on a phone-size sheet (504–700). The lightning-into-house shot reads clearly at phone size, and no label crosses the cut.
- The J6962 repeated-sentence deletion is kept (the audio stems are byte-identical to v04).

## 2. The late-film picture lead: demonstrated, and fixed with timing only

**Evidence on v04** (`CUT_VERIFY_v04_J7467.json`, and `LEAD_CHECK_v04` in `evidence_J7467/`). I measured where the picture actually cuts: the largest 96×54 luma jump within ±12 frames of each row start. The same result comes out of the v03 keyframe list.

- The picture ran **0 to 9 frames early**: 0.30 s at the end, 7–8 frames through Parts 5 and 6.
- **19 cuts that the cut list puts in VO silence (≤ −45 dBFS) land on speech** in v04 (−23 to −43 dBFS at the real cut). Some examples:
  - P4:09c at 409.36 s (actual 409.13 s, −23.4 dB);
  - P6:04f at 601.33 s (actual 601.03 s, −25.8 dB);
  - N6:NEXTb at 617.11 s (actual 616.80 s, −28.9 dB).
- In each of these, the picture changes before the previous sentence has finished.

**Fix (no new narration, no new picture).** `tools/build_v05_j7467.py` re-times the v04 frames so that every cut-list row starts at frame `round(timeline_in × 30)` again.

- Each row is resampled to its cut-list length using the nearest frame. Per row that is 120 rows unchanged, 19 rows +1 frame and 11 rows −1 frame; no row changes by more than one frame (`FRAME_MAP_v05_J7467.json`).
- Total: 18981 frames = 632.700 s. The audio is 632.714 s, so the picture is no longer 0.28 s short.
- The picture is encoded once (x264 crf 14, bt709, 30 fps CFR).

**Result on v05** (`CUT_VERIFY_v05_J7467.json`): 148 of 149 clear cuts land exactly on their cut-list frame, and **0 cuts land on speech**.
- The one outlier, P2:02a, is a low-contrast diagram cut (jump 6.2); the frame map places it at frame 2996.
- N6:AC_WAVEc has no clear jump in either version, because it is the same diagram plate.

## 3. Checks on cut_v05

- **music_gate --video: PASS.** Accepted bed `hos128_joined_score_bed_v03.wav`, 632.7 s, 75 BPM, brief Pace 62–78. The iCloud comparison files are unreadable, the same as J6861 and J6862.
- **sfx_kit level: PASS.** VO −19.5 LUFS, SFX −48.1 LUFS, 13 hits.
- **ebur128:** I −19.1 LUFS, LRA 5.0 LU, TP −2.8 dBFS. Identical to v04.
- 1920×1080 h264 bt709, 30/1. Video 632.700 s, container 632.714 s.
- **picture_qa: FAIL, 3 of 151 (11 warns, the same 11 low-detail warns as v04). polish_gate: FAIL, 2 of 151.** All three need a Chief ruling. I cannot waive them as a worker:
  1. **N2:SAFETYa at 2:02, "reuse: same stretch as 0:21".** picture_qa counts footage starting within `SAME_STRETCH` = 10 s of a stretch already shown as the same stretch. The clip is only 8 s, so *any* second use of flow_n2_safetya fails this rule, whatever offset is chosen. The adopted J6962 edit cannot pass without a ruling. Two ways to clear it:
     - add a reviewed-OK entry, e.g. `"flow_n2_safetya": {"kinds": ["reuse"], ...}`, which waives the reuse check for that source;
     - or rule the split out.
     I did not shift, mirror or crop the clip to dodge the gate.
  2. **P1:04a at 0:31 and P5:04a at 7:51, "split panel: horizontal seam at 0.807".** In both, y≈872 px is the top edge of the house walnut timeline strip ("Pearl Street, 1882" and "Chicago Fair, 1893") below the framed archive plate. The frames are in `evidence_J7467/v05_P1_04a_31.19.jpg` and `v05_P5_04a_471.31.jpg`.
     - It is the same design as v04. v04 did not flag them. Most likely its mid-row sample frame was one frame different (the plate floats and the strip fades in). I have not proved this.
     - This is the same kind of hit as the existing archive_p1_05b and archive_p3_09a rulings in REVIEWED_OK_CUT_J6862_v01.json.
     - Needs: a `split panel` reviewed-OK entry for archive_p1_04a and archive_p5_04a, or a Chief call.

Once the rulings are in REVIEWED_OK, rerun picture_qa and polish_gate with the recipe in `tools/post_v05_j7467.sh` (gate lines only). Nothing needs re-rendering.

## Audio

The audio is unchanged: the same VO, SFX and laid-bed stems as v04, SHA-checked against cut_v04/SHA256SUMS.txt before the mux. The optional 3 dB dip at 504–524 s was not applied. Only an independent listener can call for it, and I cannot hear audio in this session.

## Recipe

`tools/build_v05_j7467.py` builds the picture. `tools/run_v05_j7467.sh` runs the build, the mux and the gates. `tools/post_v05_j7467.sh` reruns the gates and copies the files; it was rerun under nohup because NAS writes failed with EPERM from tmux. `tools/cut_verify_j7467.py` and `tools/lead_check_j7467.py` hold the evidence measurements.

Next: the Chief rules on the 3 gate hits. Then J6863 does the independent final review (opening subjectSeen ≤3 s / subjectNamed ≤10 s, film score ≥8 with no zero, blind script second opinion). Film-review deadline 1 Jan 18:00Z.
