# J6604 integration checks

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
   FAIL  [schedule.past] schedule is in the past
PASS  02_Video-Projects/013_Darwin-Wallace-Evolution/11_Upload-Package/PACKAGE_MANIFEST.json
-- package-lint: FAIL
-- review:script darwin_script_master_v02.md: PASS
-- gate:episode: PASS

Only the existing unrelated HOS 011 past-schedule lint fails. No waiver is granted.

Four regression probes executed the actual assembler summary expression: the three waived failures produce no unwaived failures; an added near-black failure is retained; a new failure on a waived row is retained; a missing failed-list key raises KeyError. The historical report and accepted master are unchanged.
