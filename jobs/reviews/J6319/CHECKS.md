# J6319 validation

Fresh review-branch check_all, 22 December 2026. Exit 1: unrelated existing HOS 011 past schedule; no waiver granted here.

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
-- contract tests: PASS
FAIL  02_Video-Projects/011_Surgery-Before-Anaesthesia/11_Upload-Package/PACKAGE_MANIFEST.json
   FAIL  [schedule.past] schedule is in the past
PASS  02_Video-Projects/013_Darwin-Wallace-Evolution/11_Upload-Package/PACKAGE_MANIFEST.json
-- package-lint: FAIL
-- review:script darwin_script_master_v02.md: PASS
-- gate:episode: PASS
SOME CHECKS FAILED
```

Independent full-master decode: exit 0. Black detections: 0. Audio gaps: 0. Integrated loudness: -14.3 LUFS; LRA 4.1 LU; true peak -1.1 dBFS.

Fresh picture_qa: raw FAIL with only J6303-waived P1:05b, P3:09b and P6:08a; five unchanged warnings. No unwaived failures. See EVIDENCE.json and REVIEW.md.
