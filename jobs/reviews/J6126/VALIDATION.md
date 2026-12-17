# Validation

Required repository check_all.sh completed with existing checkout dependencies linked locally and a writable scratch npm cache. Initial runs encountered sandbox npm-cache access and missing worktree dependencies; no check was modified.

```text
-- durable desk handoffs: PASS
-- email ratchet: PASS
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- vo_endpoint tests: PASS
-- atempo check tests: PASS
-- voice speed (atempo <= 1.06): PASS
      Tests  34 passed (34)
-- contract tests: PASS
-- package-lint: PASS
ALL CHECKS PASS
```

Direct evidence check: both complete style-reference hashes match; 22/22 protected AST definitions match accepted J6009; reviewed adapter remains disabled. The image adapter suites are not claimed here and remain mandatory next work.
