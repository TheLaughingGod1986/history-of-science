# J7472 v06 assembly checkpoint

Codex covering, 30 December 2026. Incomplete; film remains FIX.

Both approved picture repairs are prepared. Inspected actual composed full-size and 480×270 frames: the uncropped Broadway etching has a readable white Didot italic bottom-left credit, no competing label; the heat comparison sits on the right over the kept real-speed lamp/circuit plate. Source image and the existing Pearl Street and Chicago archive composites were directly inspected. This is still-frame inspection only; no audio or motion perception is claimed.

P2:02c stays unchanged. P2:02d (114.642–119.572 s) becomes a compact animated heat comparison over P2:04a's kept moving lamp circuit, preserving the comparison and locked narration. N2:SAFETYa (119.572–125.152 s) becomes the authorised contextual archive composite over the unused 2.15–7.75 s tail of kept P2:09a. Full physical-source appearances, including backgrounds, will be recorded by the runner; no new waiver is added. Source provenance is in SOURCE_AND_REPAIR_J7472.json.

## Running work

- tmux session: `J7472-v06`
- Driver: `/Volumes/MiniWork/scratch/J7472/run_v06.py`
- Log: `~/_desk/logs/J7472-v06.log`
- Completion: `~/_desk/logs/J7472-v06.done`
- Render log: `/Volumes/MiniWork/scratch/J7472/render.log`
- Isolated branch: `codex/J7472-v06`, worktree `/Volumes/MiniWork/scratch/J7472-hos`

Do not launch another copy. Missing completion file means still running. Read the completion code and all logs before doing anything else. Code 4 means at least one gate returned nonzero, even if copies finished. Other nonzero codes can indicate an assertion/error; inspect the driver log. Never rerun the whole driver over existing v06. Resume only the unfinished individual checks after inspecting its outputs.

The runner renders 18,981 frames at 30 fps, replaces only frame windows [3439,3587) and [3587,3755), copies v05 AAC packets, asserts audio-packet hash identity and frame count, then runs picture, polish, music with --video, SFX level, loudness and cut/VO timing. It extracts full-size/phone join evidence, records physical source use, and writes new studio-live/archive cut_v06 copies with every evidence file SHA256-verified. Existing v04/v05 remain untouched. The code in tools is a snapshot of the launched driver; inspect runtime outputs for actual results.

## Remaining work

1. Collect actual render/gate results, fix any failure within the brief, verify duration/audio identity, inspect all joins and warnings. Loudness output must be assessed, not inferred from its process exit code.
2. Inspect final frames of the heat reduction, not only its build midpoint. Verify new background reuse explicitly against PHYSICAL_SOURCE_USES_v06.json and whole-cut reuse report. If source-use export fails, fix and run that stage separately.
3. Verify source/final hashes and both NAS copies from actual files. Add reports and checks to production-status.md and a HOS PR; run required repository checks before publishing.
4. J6863 remains independent non-builder listening/motion and film scoring, including the 504–524 s audio dip, opening milestones, blind script second opinion and all warnings. No KEEP, PASS, watch staging, upload, scheduling or spend is claimed by this checkpoint.

Thread read to #8228882076.
