# Independent Non-Maker Offline Textual Review — J6046 (`P3:08b`)

- **Advisory Verdict:** **FIX** *(non-binding advisory only — NOT acceptance, NOT PASS; generation hold stays in place; only a separate Chief can resolve scope conflicts, accept fixes, or authorize any adapter/Create; no Ben action requested).*
- **Review Mode & Critical Limitation:** **Offline textual review only; zero tools used.** No files were read from disk or NAS, no hashes were independently recomputed, and **I have NO independent visual perception of any reference image** (`04_sunny_window_v01.jpg`, `10_mint_jar_v01.jpg`, `P3_08a_start_v02.png`), the removed blocking guide (`c010a113`), or any rejected candidate (`6d7e26f1...`). Consequently, I cannot visually verify Warren's actual coat/hair colour in Slot 3, the Ether Dome background or prominence of the patient/chair in Slot 3, or whether Slots 1–2 introduce unwanted palette/object bias. **A textual prompt review also never proves that a generated output will comply**; any future generated still must undergo independent visual QA.

---

## Exact File Hashes Covered (As Supplied; Not Re-Hashed from Disk)

| Item | Path / Identifier | SHA-256 (as supplied) |
|---|---|---|
| Script | `02_Video-Projects/011_Surgery-Before-Anaesthesia/01_Script/surgery_script_master_v06.md` | `22132052397dc2d31388b9bdf7f9b1b02086a2c1708cf3203c76732498191727` |
| Source window (`[0, 7.64]` s) | `source_sha256` | `266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19` |
| Proposed prompt | `PROMPT.txt` | `f2b8fe1c42edea2418c66e5d999ddacb3945bbca66903f2b650b224a1d7256e4` |
| Ref Slot 1 | `…/_style_refs/04_sunny_window_v01.jpg` | `cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45` |
| Ref Slot 2 | `…/_style_refs/10_mint_jar_v01.jpg` | `311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720` |
| Ref Slot 3 | `…/J5920_abbott_descendants_v02/P3_08a_start_v02.png` | `a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f` |
| Removed old blocking guide | `c010a113` | *(only 8-char prefix supplied — full 64-hex hash missing)* |
| Rejected v05 candidate | Predecessor output | `6d7e26f140f811f4e18d5f5fd5402fa698345031f9b90fa6d64c1b56a1911ddc` |
| Later committed attempt record | `J6115_EXEC_v03/P3_08b.attempt.json` | `2f81ac5c36ebfa46ff11994529e69bc2d3be9d4f79167e4ac2b61ec0c9077446` |

---

## Section-by-Section Assessment

### 1. Exact Announcement Beat & Historical/House Continuity — **Mostly Sound (Minor Fixes Needed)**
- **Script match:** `PROPOSAL.json` `spoken_line` matches the supplied script excerpt verbatim: *"When it was over, Warren is said to have turned to the packed room and told them: 'Gentlemen, this is no humbug.'"*
- **Beat & emotion:** Staging the opening still immediately after the operation, from behind Warren facing the packed Ether Dome gallery with quiet astonishment ("slightly raised brows, parted lips, subtle leaning forward"; no cheering, applause, or theatrical celebration), accurately fits the beat and avoids diegetic text/captions (`"no humbug"`, `"THE NEWS SPREAD"`).
- **Historical & channel fidelity:** 16 October 1846 Boston Ether Dome, curved rising wooden gallery, mature adult male physicians/students in dark 1846 frock coats/waistcoats/white collars/dark cravats, clear air (no theatrical vapour/smoke), no modern coats/masks/gloves/tubing/stethoscopes, no blood/gore, and History of Science 3D cartoon look (excluding Orbit mascot/text/UI) are directionally accurate.

### 2. New Rear Camera & Framing (`PROMPT.txt`) — **FIX Required**
- **Anatomical contradiction:** Paragraph 2 puts Warren's *"back, shoulder, high white collar and back of his thin brushed-back grey-white hair"* in frame at the extreme left edge, then states *"His arms and hands are entirely below frame."* If his shoulder is visible in frame, the top of his upper arm/sleeve attached to that shoulder cannot be "entirely below frame." This invites distorted cropping or floating-shoulder artifacts.
- **Unhelpful `dark cravat` cue on Warren:** Paragraph 1 instructs the model to extract *"Warren's … dark cravat"* from Image 3, even though Warren faces strictly away from the camera in this shot. Asking the model to transfer a front-neck garment from Image 3 pulls the generation toward turning Warren's head/torso into a side or three-quarter front view.
- **Missing positive camera geometry / over-reliance on negative framing:** Saying the patient and chair are *"entirely BELOW the bottom frame edge"* does not establish the camera pitch. The prompt should explicitly define a **standing shoulder-height camera pitched gently upward** across Warren's upper-right shoulder/back and the gallery's timber front rail toward the rising tiered benches, tall windows, and dome daylight—making the operating floor naturally excluded by lens geometry rather than by negative bans.
- **High negative-token / "pink-elephant" bleed risk:** Roughly 40–45% of `PROMPT.txt` consists of negative clauses, and forbidden operating-scene nouns (`patient`, `chair` / `operating chair`, `patient's neck`, `dressing`, `eyes` / `closed eyes`, `instruments`, `operating pose`) are repeated across Paragraphs 1 and 2 while Slot 3 (`P3_08a_start_v02.png`) visibly contains those exact elements. Over-specifying excluded body parts and surgical props can prime the model to render them.
- **Minor coat-colour inconsistency:** Paragraph 1 says *"dark frock coat"* while Paragraph 2 says *"dark charcoal 1840s frock coat."* Verify against Image 3 visually and use one consistent description.

### 3. Proposed References & Removal of Old Guide — **FIX / Visual Verification Required**
- **Removal of `c010a113`:** **KEEP removal.** An old blocking guide made for the superseded visible-patient framing is incompatible with the rear gallery view and must remain excluded.
- **Slot 3 (`P3_08a_start_v02.png`) bleed hazard:** Because `c010a113` is removed with no replacement rear-view layout guide, Slot 3 is the *only* scene/character reference attached—and by the proposal's own description, it depicts the exact camera angle, patient, chair, instruments, operating pose, and closed/sleeping eyes that must NOT appear. Without independent visual inspection of `P3_08a_start_v02.png`, I cannot verify (a) whether Slot 3 even contains usable Ether Dome gallery/wood/daylight cues, (b) how strongly its foreground operating scene will hijack a 3-ref generation, or (c) whether Warren's coat/hair description matches its pixels.
- **Slots 1–2 (`04_sunny_window_v01.jpg`, `10_mint_jar_v01.jpg`):** Filenames imply strong domestic/botanical foreground props (sunny window, mint jar) that require negative disclaimers ("never copy jars, plants or layout"). Visually verify before execution that they do not inject green/botanical cast or side-table clutter into the amphitheatre.
- **Wording mismatch (`PROPOSAL.json` vs `PROMPT.txt`):** Slot 3's role says `camera` and `sleeping eyes`, while `PROMPT.txt` says `composition` and `closed eyes`. Keep them aligned.

### 4. Exclusions, Predecessors & Governance (`PROPOSAL.json`) — **FIX Required**
- **Missing machine-checkable exclusion hash list:** `never_attach_source` is prose pointing to `J6044 BRIEFS_v05.json`, even though `REVIEW_REQUEST.md` notes the original home-directory J6044/J6046 kits are absent. Even the hashes already known in `REVIEW_REQUEST.md`—rejected v05 (`6d7e26f140f811f4e18d5f5fd5402fa698345031f9b90fa6d64c1b56a1911ddc`) and old blocking guide (`c010a113`, still truncated to 8 chars)—are not stored as full 64-character SHA-256 entries in a structured `never_attach_sha256` list inside `PROPOSAL.json`.
- **Unresolved `J6115_EXEC_v03` predecessor outputs:** `REVIEW_REQUEST.md` cites committed `J6115_EXEC_v03/P3_08b.attempt.json` (`2f81ac5c36ebfa46ff11994529e69bc2d3be9d4f79167e4ac2b61ec0c9077446`), yet `PROPOSAL.json` neither enumerates any candidate/output hashes from `J6115_EXEC_v03` in its exclusions nor reconciles its status.
- **Ambiguous `cap` fields:** `PROPOSAL.json` pairs `"live_submission_allowed": false` with `"cap": {"creates": 1, "retries": 0, "credits": 0, "gbp": 0}`. Mixing a proposed live cap (`creates: 1`) with `credits: 0` is ambiguous unless `0` is explicitly documented as an expected zero-credit Flow Create (vs. an offline-only spend guard).
- **Chief-only scope conflicts (correctly flagged, remain open):** Original job rules specify `claudecode`-only production, 4 references, and config-only edits, whereas this proposal uses Codex as producer, 3 references, and a fresh guarded adapter. These require an explicit Chief ruling before any adapter work or Create.

---

## Required Fixes Before Chief Sign-Off / Adapter Work

1. **Fix Warren's framing & anatomy in `PROMPT.txt`:**
   - Replace *"His arms and hands are entirely below frame"* with anatomically valid phrasing (e.g., only the back of his head, neck, high white collar, and upper-right shoulder/back of his coat enter at the lower-left edge; his **lower arms and hands** are out of frame below the bottom edge).
   - Remove `dark cravat` from Image 3's Warren-extraction clause so the generator is not pulled toward a front/profile view of Warren.
2. **Add positive upward rear-camera geometry & trim redundant negative surgical tokens in `PROMPT.txt`:**
   - Specify a standing shoulder-height camera **pitched gently upward** past Warren's upper-right shoulder and over the front timber gallery rail toward the rising packed benches, tall windows, and dome daylight, so the lower floor and operating area sit naturally below the bottom frame edge.
   - Consolidate repeated negative mentions of `patient's neck`, `dressing`, `closed eyes`, `instruments`, and `operating pose` into a tighter, non-repetitive exclusion line to reduce pink-elephant bleed from Slot 3.
   - Reconcile `"dark frock coat"` vs `"dark charcoal 1840s frock coat"` (and `sleeping eyes` vs `closed eyes` between `PROPOSAL.json` and `PROMPT.txt`), then update `prompt_sha256` in `PROPOSAL.json`.
3. **Perform independent visual inspection of the 3 proposed reference images:**
   - Because this review had no visual perception of the files, a reviewer with image access must inspect `04_sunny_window_v01.jpg`, `10_mint_jar_v01.jpg`, and `P3_08a_start_v02.png` to verify coat/hair match, Ether Dome wood/light match, and whether Slot 3's foreground operating scene creates unacceptable bleed risk without a clean crop or new rear-view blocking guide.
4. **Populate a full 64-hex `never_attach_sha256` exclusion inventory in `PROPOSAL.json`:**
   - Recover and list exact full SHA-256 hashes from preserved worktree/NAS evidence, explicitly including the full hash of `c010a113`, rejected v05 (`6d7e26f140f811f4e18d5f5fd5402fa698345031f9b90fa6d64c1b56a1911ddc`), and any candidates/outputs referenced by `J6115_EXEC_v03/P3_08b.attempt.json` (`2f81ac5c...`).
5. **Clarify `cap` and obtain Chief scope reconciliation:**
   - Clarify `cap.credits: 0` alongside `creates: 1` (offline zero-spend guard vs. expected live credit cost).
   - Keep `live_submission_allowed: false` and the generation hold until a separate Chief rules on the 3-ref / fresh-adapter / non-`claudecode` scope conflicts and reconciles predecessor attempts, account balance, reservations, and active-generation state under the shared writer lock.
