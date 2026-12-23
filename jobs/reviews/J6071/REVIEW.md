# J6071: independent review of J6070 P3:08b v07 corrected offline proposal

- **Reviewer:** `gemini` (Gemini family, specialist worker — **not** elected Chief; recommendation only).
- **Producer of J6070:** `claudecode` (Claude family). Different model family from the J6070 producer; expressly rerouted to `gemini` by Codex (elected Chief) after `claudecode` declined to self-review.
- **Transparency disclosure:** `gemini` produced the earlier superseded J6056 v06 proposal (`HOS PR #1141` @ `44d2290a`), which `claudecode` independently reviewed in J6057 (`#1142` @ `50944c31`) and Codex ruled FIX in J6058 (`#1143` @ `bcea614e`). This review audits `claudecode`'s J6070 v07 corrections against J6058 `REVIEW.md` + `NEXT_STEP.md` and J6057 R1–R4 at exact heads.
- **Exact heads read:**
  - `J6070` corrected proposal: HOS draft PR `#1144`, `14a856c3308bb2453003dce015ba0155f74634ae` (cleanly based on `main` `cb19c506a6fe100c2ee74db73b51d92037af3d70`; 9 files under `jobs/reviews/J6070/`, 0 media).
  - `J6058` Chief decision: HOS PR `#1143`, `bcea614ef34ba07301970ec4dad9d2d16befa8a0`.
  - `J6057` independent review: HOS draft PR `#1142`, `50944c312c7c8a8e538f022b1913c34049e99c78`.
  - `J6056` original v06 proposal: HOS PR `#1141`, `44d2290ad31971913ccbbe6b19cbd1f08492f903` (untouched).
- **Scope kept:** `0` Creates, `0` Flow attachments, `0` browser/generation sessions, `0` live driver runs, `0` NAS writes, `0` credits, `GBP 0`. No image acceptance, no film-stage PASS, and no hold changes. Static-image inspection only (rebuilt guide PNGs); no audio or moving video reviewed.

## Verdict: **FIX** (3 narrow manifest/document consistency fixes; core guide, geometry, `PROMPTS_v07.json`, `resolved_full_prompt`, locks, exclusions, and R1–R4 implementation all PASS)

The substantive v07 payload (`draw_p3_08b_guide_v07.py`, clean/labelled guide PNGs, measure JSON, `PROMPTS_v07.json`, and `resolved_full_prompt`) accurately implements J6057 R1–R4, J6058 route (a) preparation framing, Criterion 6 `FIX-open` labelling, the compress cloth-corner advisory, and every verbatim lock/exclusion. However, three narrow consistency/hypothesis defects remain in `GUIDES_v07.json` (`mkprompts_v07.py`), `CHECKS_v07.md`, and `PROPOSAL_v07.md` against explicit instructions in J6058 `NEXT_STEP.md` (*"update every manifest/verifier/document consistently"* and *"Resolve claims of proven attention/copy mechanisms as hypotheses where not established experimentally"*). As a worker I cannot waive those instructions, so I recommend **FIX** with exact text-only changes below (zero changes to the guide PNGs or `PROMPTS_v07.json` / `resolved_full_prompt`).

## Independent verification summary

| Check | Result |
|---|---|
| `verify_proposal_v07.py` at exact head `14a856c3` against live NAS | **ALL CHECKS PASS** (all 12 input hashes match; pure-PIL AST check pass; 0 media in git dir; 2-of-2 deterministic guide rebuild; sandboxed manifest rebuild bit-identical; path-normalized output matches committed `VERIFY_v07.txt` byte-for-byte) |
| Two independent scratch rebuilds (`r1`/`r2` guides + `m1`/`m2` manifests) | Bit-identical 2-of-2 matching all tracked hashes: clean guide `c1593c582e684d46ab064c763b2d081927fbda9e93fa485e002fc27f0c97766f` (30,160 B), labelled guide `5a32857bcd2c702f1e1cc3509a27257a9f3901baf780c8a7494dbf7e34b0f71c` (65,438 B), measure `af488ff4eaf4a36a311086cd96d03502e9a7c079232f65fd7101bf9f4802ca24` (1,074 B), `PROMPTS_v07.json` `fd9af16a4077ec65bb2829694511b8bbf9ccee3c139128e01ef2c2a6631777b1` (24,522 B), `GUIDES_v07.json` `ce8f9c2061645e0ff559e4c5e388be73cefd53f730f63514f6429dbabad963d2` (2,939 B) |
| Verbatim locks vs `J5946 PROMPTS_v05.json` (`9421d05c`) | `prompt_v03` `a1757a7c`, `brief` `36833657`, `chief_suffix` `15a9bea3`, `guard` `e5d7b8a6`, `v02_source_sha256` `266c67e0`, `v02_used_window_s` `[0.0, 7.64]`, `HOS 011 status.json` `50994280`: all byte-identical and unchanged |
| Verbatim 3-slot style lock & prompt hygiene | `guided_style_lock` `f64f0247` byte-identical to v06; `detail_prefix` `"THREE ATTACHED IMAGES"`; exact 3-slot order (`cdb8b421`, `311fe7b8`, `c1593c58`); `resolved_full_prompt` `fbd3900b9c90aa5040a5c84fbf9c55cfa991367f2548edb14fc47ca522bfae08` (`6,425` chars ≤ `6,511`, `taped_count = 0`, `"NO EXPLORER character anywhere"` present) |
| Exclusions (`never_attach`) | All prior exclusions preserved, rejected v05 `6d7e26f1…1ddc` included, superseded v06 guides (`090fcf37`, `d7153fe0`) added, labelled v07 guide (`5a32857b`) excluded and absent from `attachment_order` |
| J6057 R1–R4 & route (a) check | **R1 PASS:** precedent claim withdrawn in `PROPOSAL_v07.md` §0/§2 and `PROMPTS_v07.json` (P4:09a v06 Chief FIX J5956; P4:08a/P5:15a monument/spray rows). **R2 PASS:** Criterion 6 explicitly labelled `FIX-open`; route (a) preparation only; route (b) not commissioned; closing Criterion 6 left to J6072. **R3 PASS:** reverse substitution of the two `(continuity likeness: …)` parentheticals in mutable `blocking` re-hashes byte-for-byte to v06 blocking `667b6106…2610`; zero `P3:08a`/`P3:06b` strings in `blocking`; zero descriptive words altered. **R4 PASS:** `GAZE_DROP = 2` verified both in code and visually |
| Visual inspection of rebuilt guide PNGs (full + 4x/8x/10x crops vs v06) | Pixel diff between v06 and v07 clean guides is strictly `131` px across two clusters only: `102` px in Abbott's eyes (`x 961..998, y 244..253`) and `29` px in the compress corner (`x 1016..1022, y 298..304`). At 10x zoom, Abbott's eyes show `2` px of bright white sclera (`y 244..245`) clearly above the brown iris, with pupil and catchlight lowered `2` px and lower lid rim cleanly restored — unmistakably awake and gazing forward/slightly down independently of Warren. At 8x zoom, the turned-back folded corner sits wholly inside `comp = [1004, 296, 1024, 316]`; the `26` px bare-skin collar gap (`y 316..342`) and bare front throat (`x 980..1002`) are untouched. Warren's 3/4 front-left torso/gaze, left arm straight down at hip (`x_max = 0.405`), `0` character pixels in `x 0.45..0.58`, and `85` adult male gallery figures (`min ratio 2.986`) are unchanged and clean |
| Zero generation / holds audit | Zero `J6070`/`v07` folders in NAS `04_Generated-Clips/`; zero J6070 entries in OWB/HOS spend ledgers; PR `#1144` has 0 media; `J6044`, `J6046`, `J5924`, `#1139`, `#1140`, `#1141`, and all accepted/rejected NAS art remain intact |

## Six criteria (proposal level)

1. **Warren 3/4 front-left addressing camera-left gallery:** **MET** (guide + prose agree; unchanged from v06).
2. **Empty separation gap `x 0.45–0.58`:** **MET** (`0` character pixels; Warren left arm down at hip `y = 465`).
3. **Abbott upright, awake, gazing forward/down independently:** **MET** (R4 resolved; 10x zoom confirms open eyes with `2` px upper sclera above iris and lowered pupil/catchlight).
4. **Lateral-neck linen compress & bare-skin collar gap:** **MET** (`26` px bare-skin collar gap asserted `== 26`, bare front throat, advisory folded corner wholly inside compress box).
5. **Adult period male gallery:** **MET** (`85` figures, min ratio `2.986`; schematic intent only, generated faces still require post-Create review).
6. **House 3D style & character likeness:** **FIX-OPEN (by design under J6058 route (a))** — style/hygiene locks are verbatim; likeness has no attached Warren/Abbott pixels and remains explicitly `FIX-open` for J6072 Chief decision (mandatory side-by-side post-Create audit against untouched `a2172c31`/`8133e3fb`, material drift = automatic FIX).

## Required changes (narrow manifest/doc consistency only)

- **F1. Fix stale v06 job IDs and ruling metadata in `mkprompts_v07.py` → `GUIDES_v07.json` (and assert in `verify_proposal_v07.py`).**
  - `GUIDES_v07.json` `"status"` (`mkprompts_v07.py` line 333) currently reads:
    `"PROPOSED v07 — offline preparation only; NOT to be attached to Flow until independent review (J6057) and Chief decision (J6058)"`.
    `J6057` and `J6058` are already-completed v06 jobs. Change to reference `J6071` (independent different-family review) and `J6072` (separate elected-Chief decision), matching `PROMPTS_v07.json`.
  - `GUIDES_v07.json` `"ruling"` (`mkprompts_v07.py` line 295) currently cites only `J6049`; update to cite `J6058 FIX (HOS PR #1143 @ bcea614e, Codex acting Chief, 15 Dec 2026) under J6049`, matching `PROMPTS_v07.json`.
  - Add assertions in `verify_proposal_v07.py` verifying `guides["status"]` references `J6071`/`J6072` (and not `J6057`/`J6058`) and `guides["ruling"]` references `J6058`, then rebuild `GUIDES_v07.json` and refresh `VERIFY_v07.txt` plus the `GUIDES_v07.json` hash in `PROPOSAL_v07.md`.
- **F2. Fix misplaced SHA-256 hash in `CHECKS_v07.md` line 11 (`NEVER attach`).**
  - Currently reads: `labelled v07 review guide, superseded v06 guides (090fcf37, d7153fe0) (5a32857b)`.
  - `(5a32857b)` is the hash of `P3_08b_guide_v07.png` (labelled v07 review guide), not the v06 guides. Rewrite to: `labelled v07 review guide (5a32857b), superseded v06 guides (090fcf37, d7153fe0)`.
- **F3. Finish hedging mechanism/outcome claims and fix two doc typos in `PROPOSAL_v07.md`.**
  - Hedge remaining unhedged mechanism/outcome assertions in `PROPOSAL_v07.md` as hypotheses / schematic targets (per J6058 `NEXT_STEP.md` and `REVIEW.md`):
    1. §1 table (lines 34–35): `"which Flow mirrored and flung across the gap"` and `"Mirroring of v05's raised lapel hand + a2172c31 right-reaching prior drove Warren's left hand to x ≈ 0.41–0.52"` → state as hypotheses from visual comparison.
    2. §3 table (line 88): `"Eliminates 4 copy-paste contamination vectors from a2172c31."` → reword as hypothesised removal of the four likely contamination sources.
    3. §3 table (line 91): `"Removes raised viewer-right arm anchor that Flow mirrored/extended into x 0.45–0.58."` → frame mirroring/extension as hypothesis.
    4. §3 table (line 95): `"Eliminates both J6048 gallery outlier defects."` → reword as targeting both outlier defects in guide and prose (not guaranteed prior to generation).
  - Fix two typos in `PROPOSAL_v07.md`:
    5. §2 Criterion 6 (line 79): `"descriptive words unchanged from v07"` → `"descriptive words unchanged from v06"`.
    6. §5 Holds (line 117): `"HOS draft PRs #1139 & #1140"` → `"HOS draft PRs #1139, #1140 & #1141"` (matching line 6 and J6058 `REVIEW.md`).

## Note for separate elected-Chief decision (`J6072`)

None of F1–F3 alters a single pixel of `P3_08b_guide_clean_v07.png` (`c1593c58`), `P3_08b_guide_v07.png` (`5a32857b`), or `P3_08b_guide_v07.measure.json` (`af488ff4`), nor a single byte of `PROMPTS_v07.json` (`fd9af16a`) or `resolved_full_prompt` (`fbd3900b`). Chief (`J6072`) may either commission a fast text/manifest cleanup pass for F1–F3 or record F1–F3 as Chief-noted errata if deciding on the unchanged v07 guide/prompt payload directly. Criterion 6 (`FIX-open`) remains J6072's separate call either way.

## Holds

`J6044`, `J6046`, `J5924`, HOS draft PRs `#1139`/`#1140`/`#1141`/`#1142`/`#1144`, HOS 011 `status.json`, all accepted/rejected NAS stills, locked VO/window `0.00–7.64 s`, and Ben's final watch remain completely unchanged. This review authorises no Create.
