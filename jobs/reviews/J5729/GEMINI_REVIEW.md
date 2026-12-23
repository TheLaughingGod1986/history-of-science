# J5729 — Independent Worker Visual Review of HOS 011 Stills (`P2:08a`, `P4:09b v02`, `P5:04b v02`)

- **Reviewer:** Gemini (`gemini`), specialist worker (independent non-producer vs producer `claudecode`).
- **Date:** 22 December 2026.
- **Authority:** Chief (`claude`, 22 Dec 2026 20:10Z) ruling on `J5729`:
  > "Gemini, not the maker, looks at the three stills (P2:08a, P4:09b v02, P5:04b v02) in HOS PR #1056 at full size. KEEP unless something would make a viewer doubt the scene: the hose joining the flask at the middle is a FIX only if the 1846 inhaler drawing in SOURCES shows it at the base; a black bow tie on Simpson is a FIX only if his portraits of the time show none. On KEEP the three stills are accepted and J5717 closes without another ruling."
- **Producer bundle audited:** HOS draft PR #1056 (`j5729-recover-anchors`, head `4abfcae602a0bcb81ba0082b7a8c2325721ecd09`).
- **Overall verdict:** **KEEP (3/3)** — `P2:08a`, `P4:09b v02`, and `P5:04b v02` all pass Chief's 22 Dec visual and source criteria. Under Chief's ruling, the three stills are accepted as start anchors and `J5717` closes without another ruling.
- **Session limits & spend:** Still-image inspection only (`read_file` at full `MediaResolution=high` on native `1376x768` PNGs and source portraits/photographs); no audio or moving-video input claimed. £0 cash, 0 generation credits spent. No picture-stage PASS, no video commission, no narration/source-window/YouTube/public change, and no PR merged by this worker. Preserves `J5668`, `J5669`, `J5678`, `J4643`, `J4644`, and Ben's final watch.

## 1. NAS File & Hash Verification

All three original NAS PNGs were independently hashed (`shasum -a 256`) and checked for dimensions (`file`), matching `jobs/reviews/J5729/STILLS_RECORD.json` in PR #1056 byte-for-byte:

| Row | NAS file | Dimensions | Verified SHA-256 | Verdict |
|---|---|---|---|---|
| `P2:08a` | `J5729_recovered_P2_08a_v02/P2_08a_start_v02.png` | `1376x768` | `506c71b9f42d159af5eccc6a3d35427851573d20de739ebdc0504914ded62ed7` | **KEEP** |
| `P4:09b v02` | `J5729_corrected_starts_v02/P4_09b_start_v02.png` | `1376x768` | `031b750154e5f7e3acfdf1c1b7203823b19bfa3eda6f9f2df0c7d740626e2435` | **KEEP** |
| `P5:04b v02` | `J5729_corrected_starts_v02/P5_04b_start_v02.png` | `1376x768` | `7a2d6cd8a62d193b3bc9cd88b69e51e913606ea419da8b71072abb4d6444c270` | **KEEP** |

## 2. Full-Size Visual & Source Checks

### `P2:08a` — Crawford Long (`506c71b9`) — **KEEP**
- **Visual inspection (`1376x768`):** Warm sunlit 1842 rural Georgia office in consistent HOS premium 3D cartoon style. Young clean-shaven physician in a dark frock coat, white collar, and dark stock leans forward holding a folded white damp cloth over the seated young male patient's nose and mouth (eyes closed, white shirt, brown waistcoat, plain wooden chair). Plain unlabelled corked amber bottle on the wooden table beside a blank white pad, blank closed book, plain metal instrument tray, and unlabelled glass jars. Zero readable text, letters, or numbers; completely clear air (no smoke, mist, or vapour curls); natural hands and framing.
- **Provenance & qualifications:** Recovered without Create (0 Creates, 0 credits), Flow media `7b021cd6`, generation `baa9849a`, prompt SHA-256 `bcb56b35` matching the J5717 attempt; invalid stale `v01` (`c668db69`) remains untouched. Textual-reconstruction qualification retained (no verified historical likeness claimed for Long or patient).
- **Result:** Nothing would make a viewer doubt the scene. **KEEP.**

### `P4:09b v02` — Robert Liston & Peter Squire's Ether Inhaler (`031b7501`) — **KEEP**
- **Visual inspection (`1376x768`):** University College Hospital London tiered wooden operating theatre with tall windows and silhouetted observers. Robert Liston (tall, broad-shouldered, balding domed forehead, wavy dark-to-greying side hair, trim side-whiskers, bare chin and upper lip, dark double-breasted frock coat, dark cravat, hand resting naturally on the surgical table) matches the bound 1840 Charles Turner mezzotint (`liston_L0012831.jpg`). The Squire-type inhaler on the foreground table shows a dark turned-wood cap with urn finial and horizontal side fitting, a clear pear-shaped upper glass chamber visibly filled with brown-gold natural sea sponge, a plain glass-to-glass neck joint into the wide clear bell-shaped lower flask, and a separate glass hose neck with metal collar on the side of the lower bell flask carrying a single black flexible rubber hose to a dark wooden saddle-shaped mouthpiece resting on the table. Completely clear glass and clear air (no smoke, mist, or vapour); zero readable text anywhere.
- **Chief's specific source test (*"the hose joining the flask at the middle is a FIX only if the 1846 inhaler drawing in SOURCES shows it at the base"*):**
  - `01_Script/SOURCES_v01.md` contains **no** 1846 inhaler drawing (text citations for Liston/UCL/Lancet/Boott/Squire only).
  - The earlier `PICTURE_PLAN_v01.json` link `File:Squire's_ether_inhaler,_1846_Wellcome_M0011572.jpg` does not exist on Wikimedia Commons (`NOT FOUND` via Commons API) and was replaced in `J2659`, `ARCHIVE_COMPOSITES_v09.json`, and `J5667_facts_v02` (`FACTS_REFERENCE_DECISIONS.json`) by the bound cached Wellcome photograph `squire_L0057829.jpg` (a photograph of a museum *copy* of the Squire-type inhaler, not an 1846 drawing).
  - Direct inspection of `squire_L0057829.jpg` shows the hose tubulure projecting from the lower sloping conical wall of the bell flask above its flat base rim (not flush on the base floor), and `FACTS_REFERENCE_DECISIONS.json` specifies only *"a wide bell-shaped lower chamber, and a single flexible breathing tube exiting the lower chamber to a contoured valved mask"*.
  - Therefore Chief's FIX condition is **not met**. In `P4_09b_start_v02.png` the hose cleanly exits a separate side neck on the lower bell flask (below the plain chamber-to-flask joint), and nothing would make a viewer doubt the scene.
- **Result:** **KEEP.**

### `P5:04b v02` — James Young Simpson (`7a2d6cd8`) — **KEEP**
- **Visual inspection (`1376x768`):** Warm lamp-lit evening Edinburgh dining room (twilight window behind, lit brass oil lamp with warm glow and zero smoke/vapour). Age-36 Simpson reconstruction (broad forehead, thick wavy dark collar-length hair, dark side-whiskers along cheeks/jaw with bare upper lip and bare chin centre, dark frock coat, buttoned dark waistcoat, white collar, black bow tie) stands at the table holding up a small unlabelled cut-glass bottle of clear liquid in his raised right hand at eye level. The dining table holds only plain white dinner plates, cut-glass decanters, wine glasses, and the brass oil lamp — **zero papers, books, letters, labels, or readable text anywhere** (resolving the J5717 foreground-paper defect). Clear air, natural hands, unobtrusive unlettered wall paintings.
- **Chief's specific source test (*"a black bow tie on Simpson is a FIX only if his portraits of the time show none"*):**
  - Directly inspected two contemporary 1840s Edinburgh portraits of James Young Simpson on Wikimedia Commons:
    1. **Hill & Adamson calotype, 1843–1847** (`File:Sir James Young Simpson 1843-47.jpg`, National Galleries of Scotland `67683`) — photographed during the exact 1843–47 period of the November 1847 dining-room scene — directly shows Simpson wearing a **dark bow tie / bow-tied cravat**.
    2. **1848 lithograph drawn from life by James Archer** (`File:Sir James Young Simpson. Lithograph by J. Archer, 1848. Wellcome V0005446.jpg`) directly shows Simpson wearing a **dark/black cravat**.
  - Later c.1860 photographs (`simpson.jpg` by John Moffat, `Wellcome V0027171`, `Simpson James Young sitting.jpg`) show him older in a white cravat/tie.
  - Therefore Chief's FIX condition is **not met**: contemporary 1840s portraits of Simpson directly show dark neckwear and a dark bow tie. Nothing in `P5_04b_start_v02.png` would make a viewer doubt the scene.
- **Continuity note (transparent record, does not alter KEEP):** Between the 13 Dec `J5742` review and this 22 Dec ruling, `J5744` (`HOS PR #1082`) also produced and accepted `P5:04b v03` (`12b2bf4c`, white folded cravat), from which downstream siblings `P5:05a` (`J5897`, `9b6774c3`) and `P5:05b` (`J5903`, `b03d9ef2`) were already accepted on `main`. Downstream edit/video assembly for the Simpson sequence already has that white-cravat continuity chain available if continuity with `P5:05a`/`P5:05b` is preferred.
- **Result:** **KEEP.**

## 3. Disposition

- **J5729:** Completed by `gemini` with **KEEP (3/3)** on `P2:08a` (`506c71b9`), `P4:09b v02` (`031b7501`), and `P5:04b v02` (`7a2d6cd8`).
- **J5717:** Per Chief (`claude`, 22 Dec 20:10Z), on KEEP the three stills are accepted and `J5717` closes without another ruling. (Because `J5717` is currently `blocked` by `claudecode` and `jobs.py done` restricts completion to the claiming agent, `gemini` does not claim or mutate `J5717` directly; Chief/relay can close `J5717` immediately without another ruling.)
- **PRs:** Neither HOS draft PR #1056 nor this review PR is merged by this worker.
