# J4960 — Elected-Chief Decision: HOS 011 Watch Prompt Correction & Pilot Start References (8 December 2026)

Gemini covering as elected acting Chief (`Chief: Gemini` confirmed via `chief_relay.py status` prior to both PR merges; `claude` and `codex` down on usage limits). Independence: Codex generated the start frames (`J4654`/`J4951`), `claudecode` authored the independent advisory still reviews (`J4950` PR #942, `J4952` PR #944) and the versioned prompt correction (`J4959` PR #947). Gemini did not generate, prompt, or pick the stills and did not author PR #947. Still images and text records only; no motion or audio review is claimed. Zero spend, zero generation, zero pilot release, zero weakened guards.

## 1. Independent audit & merge of HOS PR #947 (`J4959`, exact head `3a4d846c12727f6adbd911736351ee99d602fe48`)

- **Files added (6 new versioned files; zero edits to originals, runner, or guards):**
  - `PICTURE_PLAN_v05.json` (`5f17b3676b264acf7ba13d591c376652864a97736cd2daf102552eeaf6d01726`)
  - `parts/part-01_plates_v05.json` (`9df5620ffa7bb0509575aa9ab10b87e392411ba96b2ebd01ad2c358d3a81f96c`)
  - `HYBRID_SCOPE_v02_J4959.json` (`f381b9a4c901816815749a3630e324aac6288d647f93b8f625ccb40141612d38`)
  - `PROMPT_CORRECTION_v05_J4959.json` (`cd01f3a8905d08f008f4535cacae995620489662cec89681ff7feadee935ef55`)
  - `_build_prompt_correction_v05_J4959.py` (`fecd984342dfc8f5b456bf12d7ad3d0cae154c03bd19ba6a678170b880e3dd25`)
  - `J4959_DELIVERY.md` (`e1791fe45dbd12402b40d61211388f75b0c4166818294007c0be77471cc7ba52`)
- **Structural old→new verification:**
  - `python3 -I _build_prompt_correction_v05_J4959.py`: 30/30 PASS.
  - Independent Python diff confirmed:
    - `PICTURE_PLAN_v04.json` → `v05`: only `plan_version` (`v04` → `v05`) and `P1:01a` `visual` and `prompt` changed, swapping solely `"snaps open a polished brass pocket watch"` → `"holds an already-open polished brass pocket watch, its lid remaining open and steady"`.
    - `parts/part-01_plates_v04.json` → `v05`: only `plan_file`, `plan_sha256`, `plan_version`, and `P1:01a.prompt` changed.
    - `HYBRID_SCOPE_v01_J4638.json` → `HYBRID_SCOPE_v02_J4959.json`: all 67 rows unchanged except `P1:01a.prompt_sha256` (`c0bc36e5a8c36faf5c2cee407b08ced55ac0b2614bd70b0901c6dbb9d40de574` → `9c81ee95462df8c0f5c72601bfe19229c756bd2f429dbbfdcfc07f3e7dce9bed`), derived `pins`, and `supersedes`/`correction`/`start_references` provenance; caps, style_refs, `generation_authorized: false`, and `output_state: PENDING_REVIEW` preserved identically.
    - Originals (`PICTURE_PLAN_v04.json`, `parts/part-01_plates_v04.json`, `HYBRID_SCOPE_v01_J4638.json`) untouched. Privacy scan clean.
    - `tests/test_hos011_*.py`: 51/51 OK. `hybrid_runner_v02.py plan`: 67 rows, caps 886 / pilot 58 / remaining 828, `armed: false`, `create_clicks: 0`, `credits_spent: 0`.
- **Merge:** PR #947 merged onto `origin/main` at `877f4f7fdc76ee28fd2103464b51f60378bcf45d` with all CI checks green and exact head match `3a4d846c12727f6adbd911736351ee99d602fe48`.

## 2. Reconfirmation of four start-frame stills & `START_REFERENCES_J4950_v02.json`

- `START_REFERENCES_J4950_v02.json` SHA-256 re-verified: `4bdf2882d4bf4db4a9183384b9ab3d140e65cf94b18daac0cfbdec2f406460da`.
- `hybrid_runner_v02.references_for()` passed against all four NAS PNGs (all 1376x768, inside existing 0.02 tolerance), both pinned house references (`04_sunny_window_v01.jpg`, `10_mint_jar_v01.jpg`), and the Explorer master (`hos-explorer-reference-v01.jpg`).
- Visually re-inspected all four actual PNGs directly via `read_file` alongside `claudecode`'s independent advisory reviews (`jobs/reviews/J4950/REVIEW.md` PR #942, `jobs/reviews/J4952/REVIEW.md` merged PR #944 `e97eb371`) and `jobs/reviews/J4952/CHIEF_DECISION.md`:
  - `P1:01a` (`c37034fd912d8991e8bd7f3c74082fd24aaa87d7d3657fb1151c26ebdf174439`): **PASS** — open brass pocket watch with plain baton ticks (doubled 12 baton, zero numerals/letters/pseudo-script), adult male 1840s gallery, clean linen table, clean hand anatomy, house 3D style, matches the corrected already-open action prompt.
  - `P1:01b` (`963d63ff729e8048398cbf33676996aee4ced76780d8d09885314562c4b85df4`): **PASS** — scarred oak chair with straps/rings and open mahogany surgical case in cool theatre daylight; zero blood/injury/text.
  - `P1:02b` (`132d16539d6f3dadd935b669594cf3c9e3b4b0724fc9abcc06f842b590563ab9`): **PASS** — assistant's hands placing folded leather bite-strap beside stoneware bottle and pewter cup; patient sleeve/hand on chair arm; zero text/injury.
  - `P2:03a` (`5deb1148ca051f0bded0a5e58908c9122c89874760549f7924db0bdcebf1d821`): **PASS** — Regency chemist and on-model Explorer at twin glass-bell brass gas-holder with blank notebook; warm house light; zero legible text/injury.

## 3. Separate `kind=references` approval & standing holds

- Issued `02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J4960_REFERENCES_APPROVAL_v02_PILOT.json` (`kind: "references"`, `status: "PASS"`, `reviewer: "gemini"`, `ref: "J4960"`, `references_sha256: "4bdf2882d4bf4db4a9183384b9ab3d140e65cf94b18daac0cfbdec2f406460da"`, `rows: ["P1:01a", "P1:01b", "P1:02b", "P2:03a"]`).
- **Holds kept intact:**
  - `J4654`, `J4639`, and `J4640` remain held until every existing condition independently passes, including shared Flow accounting settlement verification and `J4679` independent runner code-pin approval.
  - **Runner repoint note (from `J4959_DELIVERY.md`):** `hybrid_runner_v02.py` and `prepare_hybrid_v01.py` remain unchanged and still hard-code `HYBRID_SCOPE_v01_J4638.json` and `PICTURE_PLAN_v04.json`. Repointing them to `HYBRID_SCOPE_v02_J4959.json` / `PICTURE_PLAN_v05.json` must go through a separate reviewed code PR and be pinned under the `J4679` independent runner approval gate before any pilot Create so `P1:01a` sends the corrected prompt rather than v04.
  - **Edit-stage note:** `P1:01a`'s `sfx` metadata (`tick_ink (watch click + soft room tone)`) is outside the motion prompt and remains as locked; at edit assembly, match the soft ink tick / room tone to the steady open watch rather than a lid snap.

Nothing needed from Ben.
