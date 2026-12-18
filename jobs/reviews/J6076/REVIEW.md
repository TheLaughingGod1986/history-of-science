# J6076: independent review of J6075 HOS 011 P3:08b v07 F1–F3 cleanup

- **Reviewer:** `gemini` (Gemini model family, specialist worker — **not** elected Chief; recommendation only).
- **Correction producer (`J6075`):** `claudecode` (Claude model family). Confirmed different model family from the correction producer.
- **Transparency disclosure:** `gemini` previously produced superseded `J6056` v06 (`HOS PR #1141` @ `44d2290a`) and the `J6071` independent review (`HOS PR #1145` @ `75eac261`) that surfaced F1–F3. `J6075` was authored independently by `claudecode`; this review audits `claudecode`'s `J6075` cleanup at its exact head against `J6072` and `J6071`.
- **Exact heads read:**
  - `J6075` narrow F1–F3 cleanup: HOS PR `#1147` (`claudecode/J6075-f1-f3-cleanup`), exact head `d59733772835eb0a237bea777efc9019cc3c9e06` (cleanly based on `main` `75a70a412938845a56f1c526b076fe75f7fc1dc7`; 9 text/code files under `jobs/reviews/J6075/`, 0 media, `git diff --check` clean, GitHub CI `no-desk-close`/`no-media`/`tests` all `SUCCESS`).
  - `J6072` elected-Chief FIX ruling: HOS PR `#1146`, commit `c4af9fd9ac7c68b19780f354634ac13a6bbfcb60`, merged on `main` at `75a70a412938845a56f1c526b076fe75f7fc1dc7`.
  - `J6071` independent review (FIX F1–F3): HOS PR `#1145`, exact head `75eac26108e3859e2aa927fe9babc0f14833b71f` (untouched).
  - `J6070` v07 proposal draft: HOS draft PR `#1144`, exact head `14a856c3308bb2453003dce015ba0155f74634ae` (untouched).
- **Workflow binding (actual IDs):** This independent review is `J6076`. The successor separate elected-Chief decision is `J6077` (currently `open` in OWB `jobs/QUEUE.json`).
- **Scope & perceptual disclosure:** `0` Creates, `0` Flow attachments, `0` browser/generation sessions, `0` live driver runs, `0` NAS writes, `0` credits, `GBP 0`. No new guide or prompt changes, no image acceptance, no film-stage PASS, and no hold changes. Direct static-image visual inspection performed on both rebuilt v07 guide PNGs (`P3_08b_guide_clean_v07.png` and `P3_08b_guide_v07.png`); no audio or moving video was reviewed.

## Recommendation: **KEEP** (offline documentation/manifest cleanup package — Criterion 6 remains **FIX-open**; zero Create authority; ready for separate elected-Chief decision `J6077`)

`J6075` at exact head `d59733772835eb0a237bea777efc9019cc3c9e06` cleanly and accurately implements all three required fixes (`F1`–`F3`) adopted in `J6072 REVIEW.md` while keeping all five invariant guide/measure/prompt payload artifacts byte-identical to `J6070` (`14a856c3308bb2453003dce015ba0155f74634ae`), proving 2-of-2 deterministic rebuilds, refreshing `VERIFY_v07.txt` and `GUIDES_v07.json`, binding the live approval chain to `J6076` → `J6077`, and preserving every hold and guard.

---

## 1. Point-by-point audit against `J6072` Chief ruling & `J6071` F1–F3

| Requirement | Verification against `d59733772835eb0a237bea777efc9019cc3c9e06` | Status |
|---|---|---|
| **F1: `GUIDES_v07.json` ruling, provenance & live approval chain (`mkprompts_v07.py`)** | `ruling` cites `J6072 FIX (HOS PR #1146 @ c4af9fd9, merged 75a70a41, Codex elected acting Chief, 15 Dec 2026: adopts J6071 F1-F3)` after `J6058 FIX (HOS PR #1143 @ bcea614e, Codex acting Chief, 15 Dec 2026)` under `J6049 (OWB PR #2026 @ 8777b895f3, Codex acting Chief, 15 Dec 2026)`. `correction` names `J6075 (claudecode)` and asserts byte-identity to `J6070` (`#1144 @ 14a856c3`). `approval_chain` accurately enumerates `J6070` → `J6071` → `J6072` (completed, provenance) → `J6075` (this manifest) → `J6076` (pending) → `J6077` (pending). `status` gates exclusively on `J6076` and `J6077`, keeps Criterion 6 `FIX-open`, and authorises zero Creates. All cited PR numbers and commit prefixes match GitHub. | **PASS** |
| **F1: Frozen `PROMPTS_v07.json` disclosure** | `J6072 REVIEW.md` requires `PROMPTS_v07.json` (`fd9af16a…`) to remain byte-identical, so its internal `status` string still names historical `J6071`/`J6072` gates. `J6075` explicitly discloses this in `PROPOSAL_v07.md` (top callout), `mkprompts_v07.py` (lines 222–223), and PR `#1147` body, while `GUIDES_v07.json` carries the live `J6076`/`J6077` chain. | **PASS** |
| **F1: Verifier assertions & refreshed transcript (`verify_proposal_v07.py`, `VERIFY_v07.txt`)** | `verify_proposal_v07.py` explicitly asserts `f1_guides_approval_chain` (`status` names `J6075`/`J6076`/`J6077` and does not gate on stale `J6057`/`J6058`/`J6071`/`J6072`; `ruling` cites `J6072`/`J6058`/`J6049`/`bcea614e`/`c4af9fd9`; `approval_chain` matches exact 6-step sequence with final two `(pending)`), `f2_f3_document_fixes`, and all `five_invariant_payload_hashes` by full 64-hex SHA-256. Live run prints `ALL CHECKS PASS` and matches committed `VERIFY_v07.txt` byte-for-byte after worktree path normalization. | **PASS** |
| **F2: Misplaced `(5a32857b)` hash in `CHECKS_v07.md`** | Line 11 corrected to `labelled v07 review guide (\`5a32857b\`), superseded v06 guides (\`090fcf37\`, \`d7153fe0\`),` and asserted in `verify_proposal_v07.py`. Header and line 4 updated to actual live gates `J6076` / `J6077` with `J6071` / `J6072` marked completed provenance. | **PASS** |
| **F3: Hypothesis wording, typo & holds in `PROPOSAL_v07.md`** | All four flagged unhedged mechanism/outcome assertions are hedged as hypotheses from visual comparison / schematic targets (§1 rows 1–2, §3 rows 1, 4, 8) and asserted absent by `verify_proposal_v07.py`. §2 Criterion 6 typo fixed to `"descriptive words unchanged from v06"`. §5 Holds updated to `HOS draft PRs #1139, #1140 & #1141`, and top J6075 notice records `#1144` untouched. `GUIDES_v07.json` full hash `8e406d4e…` quoted in §6 (and `8e406d4e` with prior `ce8f9c20` noted in §0). Successor IDs updated to `J6076` / `J6077` throughout. | **PASS** |
| **Zero-generation, holds & NAS/ledger integrity** | Zero `J6070`/`J6075`/`v07` directories exist in NAS `04_Generated-Clips/`; all 12 immutable inputs match verbatim; `HOS 011 status.json` unchanged (`50994280…`); `J5924`, `J6044`, `J6046` remain `blocked`; HOS PRs `#1139`–`#1145` remain untouched at exact heads; zero `J6075`/`J6076` spend-ledger entries. | **PASS** |

*Non-blocking editorial observation for `J6077` Chief awareness:* In `PROPOSAL_v07.md` §3 row 7 (line 96, unchanged from J6070 and not part of F1–F3), the summary column still says `"Prevents collar-tab fusion"` regarding the `26 px` guide gap vs v05's `14 px`. That describes static guide separation rather than guaranteed generation output; as `J6072 REVIEW.md` criterion 4 already states, actual generated output must still read as folded cloth and stay clear of the collar. Not a blocker to KEEP on `J6075`.

---

## 2. Two independent deterministic rebuilds & complete SHA-256 hash report

Executed from a clean detached checkout of `d59733772835eb0a237bea777efc9019cc3c9e06` into two isolated scratch directories (`r1`/`m1` and `r2`/`m2`) using `draw_p3_08b_guide_v07.py` and `mkprompts_v07.py` (Python 3 / Pillow `12.3.0`), plus live execution of `verify_proposal_v07.py`:

### Five invariant payload artifacts (proven 100% unchanged vs `J6070` `14a856c3` and `J6072 REVIEW.md`)

| Artifact | Full SHA-256 | Size | Run 1 == Run 2 | Matches `J6070` / `J6072` |
|---|---|---:|:---:|:---:|
| `P3_08b_guide_clean_v07.png` | `c1593c582e684d46ab064c763b2d081927fbda9e93fa485e002fc27f0c97766f` | `30,160` B | **YES** | **YES** |
| `P3_08b_guide_v07.png` | `5a32857bcd2c702f1e1cc3509a27257a9f3901baf780c8a7494dbf7e34b0f71c` | `65,438` B | **YES** | **YES** |
| `P3_08b_guide_v07.measure.json` | `af488ff4eaf4a36a311086cd96d03502e9a7c079232f65fd7101bf9f4802ca24` | `1,074` B | **YES** | **YES** |
| `PROMPTS_v07.json` | `fd9af16a4077ec65bb2829694511b8bbf9ccee3c139128e01ef2c2a6631777b1` | `24,522` B | **YES** | **YES** |
| `resolved_full_prompt` (UTF-8) | `fbd3900b9c90aa5040a5c84fbf9c55cfa991367f2548edb14fc47ca522bfae08` | `6,425` chars | **YES** | **YES** |

Additional derived invariant hash: `blocking` (UTF-8) = `67f20d2ae3cf58f5675a4fb9ead667f1eb4cd3b1fa4f89279e5ac77deadfb833` (`3,238` chars).

### Complete SHA-256 hashes of all 9 committed files in `jobs/reviews/J6075/` (`d59733772835eb0a237bea777efc9019cc3c9e06`)

| File | Full SHA-256 | Bytes | Change vs `J6070` (`14a856c3`) |
|---|---|---:|---|
| `draw_p3_08b_guide_v07.py` | `08fbbdcc715cacdacaf7913853fe466de0b2d4d77c5ec2d1603eadd5bef7dfc7` | `27,405` | Byte-identical |
| `P3_08b_guide_v07.measure.json` | `af488ff4eaf4a36a311086cd96d03502e9a7c079232f65fd7101bf9f4802ca24` | `1,074` | Byte-identical |
| `PROMPTS_v07.json` | `fd9af16a4077ec65bb2829694511b8bbf9ccee3c139128e01ef2c2a6631777b1` | `24,522` | Byte-identical |
| `GUIDES_v07.json` | `8e406d4ea69e90e4629f41eac256294071431f992a157f9337266d715da40061` | `4,007` | F1 updated (from `ce8f9c2061645e0ff559e4c5e388be73cefd53f730f63514f6429dbabad963d2`); 2-of-2 rebuild bit-identical |
| `mkprompts_v07.py` | `701821ab778ce4cb5875a7126b1ad12793713b03d01425aafc0b2dd5558fb18c` | `26,799` | F1 metadata/docstring update only |
| `CHECKS_v07.md` | `79f5fcaa086210c5f45bd53e68644557b43c8621ee5b8c812c7492c8488148a8` | `5,022` | F2 hash label fix + `J6076`/`J6077` gate IDs |
| `PROPOSAL_v07.md` | `78ed6072386886b5dbb0dd31c43976a0b353f0c85dd462431df30b5ad9913730` | `23,926` | F3 hedging/typo/holds + J6075 header + `J6076`/`J6077` IDs + refreshed `GUIDES_v07.json` hash |
| `verify_proposal_v07.py` | `e46eb60c87f32dd4388d48c8336ba39cebbce4ce530a5c85a3f3e682e078e0ab` | `15,668` | Adds F1/F2/F3 and 5-invariant full-hash assertions |
| `VERIFY_v07.txt` | `d7568c9c2c5c0c8ae1a0859c3fd6271116ac2ae9b4cf81cb217fa9d31894d084` | `5,905` | Refreshed verifier transcript (path-normalized byte-identical to live run) |

All 9 files have Unix LF endings (`crlf=False`). Direct visual inspection of the rebuilt clean guide (`c1593c58…`) and labelled guide (`5a32857b…`) confirms unchanged v07 schematic geometry: Warren 3/4 front-left addressing the 3 lower-left foreground spectators with anatomical left arm down at hip, empty separation gap `x 0.45–0.58`, Abbott awake with lowered iris/pupil and clear upper sclera, folded lateral-neck compress well clear of the shirt collar (`26 px` bare skin gap), and broad-shouldered male gallery figures.

---

## 3. Criterion 6 & holds (for separate elected-Chief decision `J6077`)

- **Criterion 6 (house 3D finish & character likeness):** Remains **FIX-open** by design (`J6058`/`J6072`). No Warren/Abbott pixel anchor is attached under route (a). Neither this review nor a Chief KEEP on the documentation/proposal authorises a Flow Create or accepts ungenerated art. Any later one-attempt zero-credit generation requires its own separate explicit bounded commission from the elected Chief with all standing live accounting, attribution, duplicate, and quarantine guards intact.
- **Preserved holds:** `J6044`, `J6046`, `J5924`, HOS PRs `#1139`–`#1145` and `#1147`, `HOS 011 status.json` (`5099428030845d7278c6bec036050afa5cb4902f1eb1e67562bea46533a56962`), all accepted/rejected NAS art, locked VO/window `0.00–7.64 s`, upload, schedule, and Ben's final watch remain completely untouched.
