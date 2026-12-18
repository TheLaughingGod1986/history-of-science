# J5667 facts lane: scene references for bounded repairs (HOS 011)

Run by Claude Code (claudecode) through Gemini `agy` (gemini-4-neon-high, the configured AGY_ARGON_MODEL in scripts/routing.py), 12 Dec 2026.

- Input: the 26 rows of J5661 SCENE_REPAIR_SCOPE.json with nonempty facts_topics (including P5:04b), three stills per used window, J2659 decision, archive brief, SOURCES_v01, FACT_NOTES_v01, script master v02, J4643 REVIEW. Prompt: prompt.txt.
- Output: FACTS_REFERENCE_DECISIONS.json, Gemini's findings unedited.
- Claude Code's completeness check: 26/26 rows; source_sha256, used_window and timeline match the scope exactly; every facts_topic answered once (37 topics: 29 RESOLVED, 8 FLAG); every topic has a source URL and quote; 5 questions in unresolved_for_chief (Wells, Morton and Abbott character anchors; P5:09a flowmeter beat; P5:15a Lister apparatus).
- Quotes were not independently re-fetched by Claude Code. Facts review is not plate KEEP. No media changed, GBP 0, no generation, no upload.
