# J6390 — Darwin thumbnail review

19 December 2026. Reviewer: codex, elected acting Chief; independent of claudecode, the actual J6389 maker. The brief names gemini, but the queue history and HOS PR #1218 establish claudecode made v02. Chief status was re-read before the protected decision and merge: Claude down, Codex Chief.

**KEEP A v02 and C v02. No image changes required.** A v02 is launch/default; C v02 is thumbnail-only Test & Compare B, under J6308. Finch B is dropped. This approves these thumbnail assets only; the film's final watch and release gates remain.

## Exact inputs

HOS PR #1218 head `e7e2679822713c71f063508967d29535b26de42c`; J6308 DECISION.md in Orbit's `05_Analytics/tests/panels/hos-013-darwin-thumbs/`; HOS thumbnail rules §2/§2.B; film `01_Script/FACT_NOTES_v02.md` rows 1, 2, 12 and 20.

NAS directory: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/08_Thumbnails/Selected/`.

| Arm | Master | SHA-256 |
|---|---|---|
| A v02 | hos_013_thumb_A_break_the_seal_v02.jpg | 008d49fd3dad0a1bd184f4917776bd8d9c6ad51cc70721b016cfa86960c2c53b |
| C v02 | hos_013_thumb_C_dont_open_it_v02.jpg | 8a2f60eaf5b46f3a7604c4433d9ab2b4c8f5bd54a9fc153ba6a44ae40842b344 |

Viewed the supplied combined preview, 168×94 badge sheet, family sheet and full C master through image input. Both masters plus four individual sheets and three combined sheets hash-match THUMBS_INDEX_v02.json (9/9). Independently reran thumb_preview.py and style_sheet.py using the Homebrew Python with Pillow. The default Python lacks Pillow; that interpreter failure was resolved without installing anything. The preview CLI has no --score option; the table below is the independent visual score, not a fabricated tool result.

## Independent score

| Check | A v02 | C v02 |
|---|---|---|
| HOOK | PASS — BREAK / THE SEAL? names the visible seal and makes a concrete dare. | PASS — DON'T / OPEN IT is a concrete dare paired with the locked drawer. |
| BAND | PASS — cream/gold serif lettering stays in the upper-left, off packet and Explorer. | PASS — same house lettering, OPEN IT gold, clear of bundle, drawer and Explorer. |
| PHONE, 168×94 | PASS — both lines read; the red wax seal and pale packet dominate. | PASS — both lines read; brass padlock remains identifiable against the closed dark drawer. Bundle is smaller, which makes A the stronger launch choice. |
| Explorer | PASS — small lower-left figure, about 0.57 frame height, close to the requested 0.55; clear of the packet. | PASS — matching small figure; does not compete with the lock. |
| House family / badge | PASS — warm painted study, serif cream/gold, compatible with live references; 8:35 badge clear. | PASS — same world and lettering; badge clear of lock and bundle. |
| Facts | PASS — the packet/seal visual matches the manuscript/letter story in rows 2, 12 and 20. No date or invented quoted text. | PASS within the approved illustrative concept — row 12 supports the 1844 essay and publication instruction. The specific furniture, ribbon and padlock are illustrative props, not authenticated artefacts. No historical year or attributed quotation is printed. |
| Requested C corrections | Not applicable. | PASS — drawer is closed, padlock shackle closed through the hasp/staple, ribbon-tied wax-sealed bundle visible on top; no year, tree or leafy sketch. |

The miniature does not need to reveal the bundle's wax-seal detail: it communicates the locked drawer, and the full master verifies that detail. No claim is made that the evidence proves Darwin used this exact lock. The picture implements the expressly approved J6308 metaphor.

## Decision and handoff

HOS PR #1218 was read in full and merged through safe_pr_merge.py at `01fbfcb254e0f17cbae1b702f6bc1b50a8e74019`: expected tests, no-media, check, atempo and no-desk-close green; privacy/identity scan zero matches and zero unapproved identities. The direct GitHub merge command was blocked by the local rule requiring this safe tool; the required safe route succeeded.

The upload manifest now names the exact NAS masters, A first and C second. Its stale title-test instruction is superseded by J6308's thumbnail-only test; the title itself stays unchanged. Record the two-arm test in THUMB_LEDGER when the authorized upload/Studio job arms it, after a fresh live-state read. No test was armed here. No generation, spending, upload, schedule or Studio change occurred.

Visual review output:

```text
A v02: HOOK PASS; BAND PASS; PHONE PASS; FACTS PASS; KEEP
C v02: HOOK PASS; BAND PASS; PHONE PASS; FACTS PASS; LOCKED DRAWER PASS; NO YEAR PASS; KEEP
NAS masters and review sheets: SHA-256 PASS (9/9)
```

## Validation of the records change

`check_all.sh 013`: all component checks passed except the repo-wide package-lint, which flags the unrelated unchanged HOS 011 manifest with `schedule.past`. HOS 013 package-lint PASS, script review 92.6/100 PASS and episode gate PASS. Status board, contract tests, privacy and media checks passed. This is not an ALL CHECKS PASS claim and grants no upload approval.
