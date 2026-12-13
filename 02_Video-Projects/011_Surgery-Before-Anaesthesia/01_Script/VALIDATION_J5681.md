# J5681 validation (`surgery_script_master_v05_DRAFT.md`)

Run on clean worktree `gemini/j5681-hos011-opening-v05` (based on `origin/main` `645900c3`), 13 December 2026. No tests or checkers were edited. No spend, no VO generation, no audio/moving-video perception claimed.

## 1. Byte-equality and spoken extraction verification

```text
v02 sha256: f304d0e838145604dd693d47dfbc59cc6509ceefca5eaba91afa09109fc7c2f7
v05 sha256: ba468e2cfdb3515f4376e69712d51fdc584b5c5b6eccd2e1fb6a20cd8da644d5
v02 tail sha256: b5245327d8fe75e4afe39f1915dbb05f064bd72883b4c3abe22f84173f64aa2d
v05 tail sha256: b5245327d8fe75e4afe39f1915dbb05f064bd72883b4c3abe22f84173f64aa2d
tail byte length: 13759 BYTE_IDENTICAL: True
spoken sha256: ca387209f20452d542207f8538b3968c715f0468c4bc6584ca3d0154f50b2665
Part 01 whitespace words: 167
Part 01 spoken words (hyphens split): 170
Part 01 TTS chars (stripped): 1024
Part 01 TTS chars (with trailing LF): 1025
HTML comments in Part 01: False
Markdown tables in Part 01: False
Markers full v05 -> DATA: 3 SCALE: 3 WHO: 10 WHEN: 11 FACT: 3 TEACH: 5 VISUAL MUST: 27 CHAPTER CARD: 4 EXPLORER ACTS: 1
```

## 2. `npm run review:script -- --file ../02_Video-Projects/011_Surgery-Before-Anaesthesia/01_Script/surgery_script_master_v05_DRAFT.md`

```text
# surgery_script_master_v05_DRAFT.md

**Decision:** PASS · **Score:** 90.8 / 100

| Dimension | Score |
|---|---:|
| hook | 9.5 |
| curiosity | 7.5 |
| storytelling | 8 |
| scientificAccuracy | 9.1 |
| emotion | 9.6 |
| escalation | 10 |
| retentionPotential | 8.9 |
| searchPotential | 9.1 |
| visualOpportunities | 9.5 |
| narrationFlow | 9.6 |

Words: 1190 · Est. min: 7.9 · Chapters: 4

## Cold open excerpt

> How did anaesthesia change surgery from a race against pain? Follow the gas, the country doctor, and the demonstration that made other surgeons take notice. Before eighteen forty-six, in Europe and America, you'd likely stay awake, held still, feeling the cut. What would you want

## Findings

- **[info] overall:** Structure gates 8/8 — applied +1.05 completeness boost to supporting dimensions.
- **[info] overall:** PASS 90.8/100 — proceed to VO after production checklist.

Pass threshold: 90
```

## 3. `npm run gate:episode -- --project ../02_Video-Projects/011_Surgery-Before-Anaesthesia --script ../02_Video-Projects/011_Surgery-Before-Anaesthesia/01_Script/surgery_script_master_v05_DRAFT.md`

```text
# Episode gate — 011_Surgery-Before-Anaesthesia

**Decision:** PASS — VO / Gemini Veo allowed

| Check | Status | Detail |
|---|---|---|
| project_dir | OK | Project: /Users/benjaminoats/_desk/wt-j5681-hos011/02_Video-Projects/011_Surgery-Before-Anaesthesia |
| prebuild_vidiq | OK | Pre-build vidIQ audit present and looks signed off. |
| script_file | OK | Script: 01_Script/surgery_script_master_v05_DRAFT.md |
| script_review | OK | Script reviewer PASS 90.8/90 (need ≥90). |
| explorer_acts | OK | [EXPLORER ACTS] beats 1 (need ≥1). |
| visual_must | OK | [VISUAL MUST] count 27 (need ≥4). |
| teach | OK | [TEACH] count 5 (need ≥4). |
| chapters | OK | [CHAPTER CARD] count 4 (aim 4–6 film acts). |
| production_checklist | OK | Checklist present: 11_Upload-Package/PRODUCTION_CHECKLIST_V2.md |
| gemini_env | WARN | No 07_Edit-Project/.env.example — ensure GEMINI_API_KEY before Veo spend. |

Script score: **90.8/100** · PASS

Cold open: How did anaesthesia change surgery from a race against pain? Follow the gas, the country doctor, and the demonstration that made other surgeons take notice. Before eighteen forty-six, in Europe and Am…
```

## 4. `00_Brand/Channel-Setup/tools/check_all.sh 011` summary

```text
-- durable desk handoffs: PASS
-- email ratchet: PASS
-- no media: PASS
-- status board in sync: PASS
-- ElevenLabs guard tests: PASS
-- vo_check word tests: PASS
-- atempo check tests: PASS
-- voice speed (atempo <= 1.06): PASS
-- contract tests: PASS
-- package-lint: PASS
-- review:script surgery_script_master_v05_DRAFT.md: PASS
-- gate:episode: PASS

ALL CHECKS PASS
```
