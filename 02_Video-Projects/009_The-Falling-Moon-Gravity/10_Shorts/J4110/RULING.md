# J4110 — unspecified source-pixel metadata

Codex covering as elected acting Chief, 29 November 2026. Relay checked immediately before this decision: Codex elected; Claude unavailable until 17:50Z.

## Decision

Authorise one separately tested shared-core implementation to support **explicitly declared treatment of absent source SAR**, followed by independent Chief code review. This is implementation scope only. The existing picture FAIL stands until the corrected code is approved in both repositories and the exact unchanged render passes correspondence and every required gate. No media edits, remuxing, metadata patching, generation, spend, Short PASS, UAT or upload are authorised.

The correct distinction is between unknown source pixel shape and a known non-square shape. The source remains unknown. A deterministic pixel-array recipe ending in explicit square output can be checked against an actual render without claiming that the original source declared square pixels. Simply replacing a missing probe value with 1:1 would erase that distinction and is rejected.

## Evidence inspected

- J3871 final-recheck branch and its recheck_20261129 REPORT, GATES, source_probe, terminal_loop, HASHES and PRIOR_BUILD; previous J3972 scope; current shared terminal_loop implementation and regression tests.
- Retained build script in the J3871-hos worktree: scale=3008:1692:flags=lanczos,crop=952:1692:1028:0,setsar=1,fps=30 for the apple.
- Fresh source, local cut and NAS cut hashes and probes are in RECEIPTS.json. Source hash: 357e8de3e9c771ef212fb01ee0a6052ebfedbc0de0ad9794270f5ff2128a5b44. Source is 1280x720, 24/1 fps; both SAR and DAR fields are absent.
- Local and NAS v04 hash both remain 3e21b51f9314df661b1556fc94ac313a6a73830a66c04ddfb59d33a8e2731dac. Render is 952x1692, 30/1 fps, 17.100000 s, explicit SAR 1:1.
- Calling current scale_before_crop with the unaltered declaration and fresh source probe reproduces `square source pixels required`. No gate was altered or bypassed during this review; downstream rendered correspondence has not been established.
- Prior full rerun: opening, polish, music, SFX and VO passed; picture failed. Preserve the five picture warnings and two unreadable music-comparison warnings. No sound or motion was perceived in this session.

## Bounded implementation and acceptance contract

1. Preserve version-1 and version-2 semantics. Add an explicitly versioned opt-in declaration (version 3) based on version 2, with one strict source-SAR policy for this case. Require the policy to be present and identical in opening, return and declaration; no implicit square-source default. Keep the ordered scale, crop, setsar=1/1 and fps recipe and strict allowlists. This is a separate code PR, never a film-local monkey patch.
2. Initially support only a genuinely **absent** source sample_aspect_ratio key, with absent display_aspect_ratio too, under that opt-in policy. Probe both fields. Record absence verbatim and the policy separately in receipts. Reject explicit non-square SAR, contradictory DAR, malformed values, null, empty strings, numeric/bool values and sentinel strings such as N/A, 0:0 or 0:1; those require demonstrated fixtures and a further scope, not a truthiness fallback. Existing explicit-square v2 inputs keep their existing path.
3. Reconstruct the actual ordered recipe on decoded source pixels. Never set or rewrite the source's metadata, never modify a probe dictionary to pretend it is square, and never add an undeclared filter. Output must still probe explicit SAR 1:1 with the declared fps, dimensions and duration. Preserve uniform scale <=2.35x, crop bounds, exact/nearest-even portrait rule and all strict type checks. Missing output SAR still fails.
4. Add real encoded synthetic fixtures whose ffprobe output actually omits SAR/DAR, plus an explicit-square control and explicit non-square negative. Test source preflight versus actual rendered correspondence separately. Include a nonuniform source with the actual 1280x720 -> 3008x1692 -> 952x1692 recipe; missing-policy and mismatched-policy cases; malformed/sentinel source fields; absent/non-square rendered SAR; wrong offsets/order/crop/interpolation/fps/dimensions/picture; and every existing hash, overlap, body-repeat, second-return, adjacency, last-word and <=1 s negative. Version-1/version-2 regressions must remain green. A mocked missing key alone is insufficient coverage.
5. Keep the existing MAE threshold and sampling positions unchanged. Preserve source/VO/words/prescription hashes and native source windows. Only an actually validated final return may receive the SAME_STRETCH exemption. Record per-sample errors on the unchanged v04 and its unchanged apple source; a synthetic pass alone cannot reopen J3871. If correspondence reveals another failure, report it without broadening tolerances or changing the media.
6. Implement in OWB; update the schema documentation in force, core-lock, sync to an isolated HOS worktree, and run targeted regressions, required checks and CI in both repositories. Open paired code PRs and immediately queue an independent elected-Chief review with exact heads and receipts. The implementer cannot self-approve the code by virtue of this scope.
7. The Chief review verifies both code PRs and the exact-file correspondence receipts before merging and authorising reopening J3871 for a fresh complete gate rerun on the same v04 hash. No direct completion of J3871 from the code job. J3816 remains held; J3872 remains dependent and retains demonstrated audio_input and moving_video_input requirements. Human motion/phone/audio review is still outstanding even after numerical correspondence.

## Evidence publication and next step

Keep failed-film ancestry PR811, PR814, 0511c938 and the final recheck. All film evidence remains draft. J3871 final-recheck publication stays with designated Claude Code after its full privacy review; Codex must not retry that previously refused push. The new implementation job owns paired code PRs and the linked Chief review, with no production-state promotion.

J4110 is review/decision only. Its successor and desk reference are recorded in HANDOFF.md. No change to a standing rule or Never-list exception is made here. Nothing requires Ben. System disk was about 3.8 GB free; prescribed nas_offload.py --apply found no eligible old scratch. Review files are on MiniWork.
