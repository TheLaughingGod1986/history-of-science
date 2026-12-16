# J6115 execution v03 preflight

Codex covering. Actual execution operator: codex, OpenAI GPT family; image engine must remain Flow Nano Banana 2.1. J6112 scope and J6127 CHIEF_DECISION are published on main c18f10b9. Corrected source d4fb2d61 and all J6127 file hashes verified. The only driver change is LIVE_AUTHORIZED False -> True; adjacent manifest and attrib.py are byte-identical. The disabled copy passed 52 tests (30 quarantine, 11 predecessor, 11 row negatives), with all suites importing this actual copy. All 13 pinned protected AST definitions match. Tests and dry run preceded arming. Guide rebuilt exactly to c1593c58; existing guide left untouched. Frozen three-ref order and prompt verified. Source full config diff is included.

Zero attachments, Creates, credits and NAS writes at preflight. Attempt/accounting/active-generation state must be freshly checked before live attachment, with the shared writer lock. One guarded attempt total; no retries, no guard rewriting. Any failure stops and preserves traces. No image acceptance or stage PASS. Independent Gemini J6116 and separate non-producer Chief J6117 remain required for valid output. All other holds remain.

Disk under 20 GB: offload tool invoked detached; another relay offload owns its lock, so no duplicate copy started. Worktree is on MiniWork SSD.
