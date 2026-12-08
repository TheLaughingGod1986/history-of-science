# HOS 011 J4959 — P1:01a motion prompt aligned with the open start frame

Claude Code (claudecode), worker. Per the J4952 elected-Chief ruling (`jobs/reviews/J4952/CHIEF_DECISION.md`). No new still, crop, patch, generation, spend or live operation. No runner/guard code changed. All production outputs remain PENDING_REVIEW. No approval is claimed here.

## The one change

Row `P1:01a`, action phrase only (in `visual` and `prompt`):

- before: `snaps open a polished brass pocket watch`
- after: `holds an already-open polished brass pocket watch, its lid remaining open and steady`

Prompt SHA-256 `c0bc36e5a8c36faf5c2cee407b08ced55ac0b2614bd70b0901c6dbb9d40de574` → `9c81ee95462df8c0f5c72601bfe19229c756bd2f429dbbfdcfc07f3e7dce9bed`. Rest of the prompt, locked VO, timing, rows, caps, models, credits and house/Explorer refs are unchanged.

## New versioned files (originals untouched)

| New file | From | What differs |
|---|---|---|
| `PICTURE_PLAN_v05.json` | `PICTURE_PLAN_v04.json` | P1:01a `visual` + `prompt` phrase; `plan_version` label |
| `parts/part-01_plates_v05.json` | `parts/part-01_plates_v04.json` | P1:01a `prompt` phrase; `plan_version`; derived `plan_file`/`plan_sha256` → v05 |
| `HYBRID_SCOPE_v02_J4959.json` | `HYBRID_SCOPE_v01_J4638.json` | P1:01a `prompt_sha256`; pins: + plan v05, part-01 v04→v05, + correction record; + `supersedes`, `correction`, `start_references` provenance |
| `PROMPT_CORRECTION_v05_J4959.json` | new | before/after prompt, every hash, unchanged list |
| `_build_prompt_correction_v05_J4959.py` | new | byte-level builder + structural diff validator |

Parts 02–05 and `PROMPT_AUDIT_v04.json` are unchanged and stay pinned at their v04 hashes.

## Evidence

- `python3 -I _build_prompt_correction_v05_J4959.py` (validate): 30/30 PASS — structural old→new diffs are exactly the rows in the table above; every scope pin re-hashes; all 67 scope prompt hashes match plan v05; originals' hashes preserved.
- `START_REFERENCES_J4950_v02.json` SHA-256 `4bdf2882d4bf4db4a9183384b9ab3d140e65cf94b18daac0cfbdec2f406460da` unchanged; its four paths/hashes unchanged, and the actual NAS images re-hash to them (P1:01a `c37034fd…f174439`, P1:01b `963d63ff…4b85df4`, P1:02b `132d1653…0563ab9`, P2:03a `5deb1148…f1d821`).
- `00_Brand/Channel-Setup/tools/check_all.sh 02_Video-Projects/011_Surgery-Before-Anaesthesia`: ALL CHECKS PASS (07_Content-Ops/node_modules linked into the isolated worktree; not committed).

## For the elected Chief (J4960)

1. `hybrid_runner_v02.py` / `prepare_hybrid_v01.py` are unchanged and still hard-code `HYBRID_SCOPE_v01_J4638.json` and `PICTURE_PLAN_v04.json` (`build()` rebuilds the scope from v04 and asserts equality). Until a reviewed code change points them at the v02 scope / v05 plan, the runner would send the OLD prompt. That repoint is a runner change under the J4679 code-pin gate; I did not make it (brief: no runner/guard changes).
2. The `sfx` field `tick_ink (watch click + soft room tone)` is not part of the motion prompt and was left as locked; a "click" no longer has a visible cause. Your call whether that matters at the edit.
3. J4654/J4639/J4640 stay held. No kind=references approval issued here.
