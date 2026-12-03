# J4518: finished repair of the row-63 take-4 runner, for independent re-review (J4516)

Claude Code, 3 December 2026. Producers of this code: Codex, macbook, macbook-2 and Claude Code, so the reviewer must be **Gemini or Grok**. Earlier notes in this folder are history; this file is current. No browser Create, generation, spend, board, prompt or media change. J4516 is not done and J4517 stays locked. This is not a runner PASS.

| Finding | Repair | Proof |
|---|---|---|
| B1 settings | The prompt popover is configured and read back (Video, Frames, 16:9, 8s, x1, Veo 3.1 - Quality; 720p from the settings pill). The validator opens the overlay before Frames is read. The prompt probe accepts Flow's real `role=textbox` editor as well as Slate; ambiguity refuses. | MINI_DOM_EVIDENCE.md; exact-settings and overlay-order tests |
| B2 image identity | `attached_identity`: exactly one image in the Start slot or ingredient composer, downloaded and compared by pixels with the approved file. It must match within 6/255 and be at least twice as far from every look-alike (earlier takes; the sunny-window ref). No look-alikes on disk refuses. Re-checked immediately before the click. Asset picking is opt-in exact: complete stem, one match, no newest/first/already-active/Animate fallback. Style ref is hash-pinned. | Real stills re-encoded as 320x180 JPEG: own file 1.3-1.5, other take 71.8. Style ref: own 3.0-4.0, sunny window 64-81. Identity, mismatch and ambiguity tests |
| B3 maker | Explicit `--maker`, receipt cross-check, family rule. A runner PASS from either producing family (Codex, Claude) refuses. | maker/family tests |
| B4 accounting | Proven no-click refusals resolve as not submitted and release only a reserve made by that attempt. New `abandon` mode: written Chief decision, refuses if any video was attempted, bars reuse before it releases. `recover` names the reserve: held for still review / uncertain / video attempted / abandoned. A reserve made before and since released no longer counts as held. | abandonment, pre-click and uncertain-click tests |
| B5 archive | Mounted parent verified, then mkdir, then verified. | archive test |
| B6 pins | All six in-repo files pinned; model env locked and restored. | Git fixture; run(video) starts from a Lite env |
| B7 recover | Torn records, raw download, screenshots, archive receipts. | recovery test |
| B8 integration | `run('still')` and `run('video')` execute the real adapter, attach, settings, prompt, guard, shared ledger, export, ffmpeg delivery and receipt. Only browser leaves, account lookup and NAS mount checks are synthetic. Failure runs: wrong start image, ambiguous asset, uncertain click, interrupted download, wrong balance, wrong-size download. | FINAL_TESTS.txt |
| N1-N4 | Prompt replaced not appended; diagnostics non-blocking; raw download untouched; charge audit/export survives later failure; single evidence read; naive datetime refuses. | tests |

Checks: 40 runner tests (one opt-in test runs the probe JavaScript in throwaway offline headless Chrome; default CI-style runs skip it), 55 base tests, 52 shared Flow tests, check_all ALL CHECKS PASS, dry-run zero submissions.

## Not proven, on purpose

The DOM of a **filled** Start slot and of a filled ingredient chip in live Flow was not observed: that needs an upload and a settings change, which this job does not allow. The probes expect one `aria-label="Start"` button holding one image. If live Flow differs, the runner refuses before any reserve or click, costs nothing, and needs a small probe fix and re-review before the 5 December cutoff. Technical delivery duration stays at the tighter 0.05 s.
