#!/usr/bin/env python3
"""HOS sessionStart — point new agent sessions at AGENTS.md, studio/RULES.md and the docs in force."""
from __future__ import annotations

import json
import sys

CONTEXT = """
# History of Science — session start (auto-injected)

Read `AGENTS.md` at the repo root first, then `studio/RULES.md` (this channel's own rules). Channel: `@HistoryOfScienceYT` only (not Orbit With Ben).
Docs in force, highest first:
1. `00_Brand/Channel-Setup/HOS_STRATEGY.md`
2. `THUMBNAIL_AND_TITLE_RULES.md`
3. `STUDIO_PLAYBOOK.md`
4. `YOUTUBE_GROWTH_AND_POLICY.md`
5. `CHANNEL_AUTHORITY.md`
6. `YOUTUBE_FRAME_SIZES.md`
Everything in `_archive/` is superseded — ignore it unless Ben asks.

- One new long film a month, on a Thursday at 18:00 UK; Shorts are paused on YouTube (social only). See `AGENTS.md`.
- Two scores before any film goes live, both 8 out of 10 (orbit-with-ben `05_Analytics/scorecard/README.md`).
- Before VO or picture spend: pre-build vidIQ audit, `npm run review:script` ≥90, `npm run gate:episode` PASS.
- Picture: Flow Veo 3.1 plate library (Quality for fragile light), UAT on continuous playback. The Explorer in 1–3 beats; never the Orbit robot.
- Every Short export: `gate_shorts_open.py check` PASS, then watch it once on a phone with sound on.
- Ben only watches finished cuts. Everything else is the Chief's call; real money and anything that can't be undone stay with Ben.
""".strip()


def main() -> None:
    try:
        json.load(sys.stdin)
    except Exception:
        pass
    out = {
        "env": {
            "HOS_PREBUILD_VIDIQ_REQUIRED": "1",
            "HOS_SCRIPT_REVIEW_MIN": "90",
            "HOS_LONGFORM_MINUTES": "7-9",
            "HOS_STUDIO_DOCS": "AGENTS.md",
            "HOS_CG_ENGINE": "flow-veo-3.1",
            "HOS_VO_ENGINE": "elevenlabs",
        },
        "additional_context": CONTEXT,
    }
    sys.stdout.write(json.dumps(out))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
