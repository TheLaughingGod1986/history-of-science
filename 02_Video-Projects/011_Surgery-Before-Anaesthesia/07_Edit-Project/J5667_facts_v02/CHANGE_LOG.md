# J5684 Change Log — Bounded Corrections from J5667 (`PR1038_FACTS_v01.json`) to `J5667_facts_v02`

- **Job:** J5684 (bounded correction of J5667 following Chief review `J5667_CHIEF_REVIEW.md` and `J5684_BRIEF.md`).
- **Baseline preserved unchanged:** `PR1038_FACTS_v01.json` (SHA-256 `e9741d91ed99e29dc77568fa0eb14e46c9f7a0eeffcae383ee50a0687289defd`).
- **Scope:** Strictly bounded to the five original unresolved groups, the Simpson factual correction, and the deduplicated live source/vapour audit. Zero media edits, zero narration rewrites, zero generation, GBP 0 spend, no git commit/push, no final PASS.
- **Row/Topic Preservation:** All **26** exact `row_id` / `source_sha256` / `used_window` / `timeline` mappings and all **37** topics preserved 1:1 from v01 (`FACTS_REFERENCE_DECISIONS.json`). Added `source_audit_ids` linking every topic to `SOURCE_VERIFICATION.json`.

---

## Summary of Bounded Corrections

### 1. Group 1 — Horace Wells (`P3:03a`, `P3:03b`, `P3:04b`)
- **What changed:** Directly inspected `packet/references/wells.jpg` (`34e7183c...`, `File:Horace_Wells_Portrait.jpg`, posthumous 1870s oil portrait by Charles Thomas Wells). Confirmed trim dark side-whiskers with a bare upper lip and bare chin, reconciling script v02 (`side whiskers`) with the bare-chin/lip portion of the J4643 `clean-shaven prompt` note.
- **Status & Output:** Remains `FLAG` because a posthumous 1870s portrait does not prove exact Dec 1844 / Jan 1845 likeness. Supplied one reconciled textual continuity specification in `CHARACTER_CONTINUITY.md` and aligned all three row entries.

### 2. Group 2 — William T. G. Morton (`P3:05a`, `P3:06a`, `P3:06b`)
- **What changed (major factual fix from direct pixel inspection):** Directly inspected BOTH named portraits (`Wellcome M0010199` and `File:WilliamMorton.jpg`). Retracted v01's erroneous description of `M0010199` as `"clean-shaven/with minimal sideburns"`: `M0010199` actually depicts a younger Morton with a **full jawline/chin-strap beard and bare upper lip (no moustache)**, whereas the later by-1868 `File:WilliamMorton.jpg` depicts an older Morton with a **thick walrus moustache, flared side-whiskers, and bare chin**.
- **Status & Output:** Recommended anchoring 1845–1846 (age 25–27) Morton on the younger `M0010199` portrait proportions/costume/jawline beard (without silently promoting rejected `P3:05a`/`P3:06a`), while explicitly keeping exact October 1846 facial hair `FLAG` for Chief acceptance.

### 3. Group 3 — Edward Gilbert Abbott (`P3:06b`, `P3:07a`, `P3:08a`, `P3:08b`)
- **What changed:**
  - Verified from directly retrieved Europe PMC fullTextXML of `PMC10431558` (citing MGH Surgical Records 1846 Vol. 30) that Abbott (b. 2 Sept 1825) was **recently 21 years old** on 16 Oct 1846 (refining v01's "20–21"), and confirmed Boston printer role via Russell Museum (`SRC-15`).
  - Removed v01's exhaustive `"no verified historical portrait exists"` wording; replaced with accurate `"this investigation has not verified any historical portrait of Edward Gilbert Abbott"`.
  - Updated all four rows (`P3:06b`, `P3:07a`, `P3:08a`, `P3:08b`) character topics to `FLAG` with one consistent textual adult fictional reconstruction specification (`CHARACTER_CONTINUITY.md`) and upright red wooden operating chair, explicitly barring silent promotion of unaccepted `P3:06b`.

### 4. Group 4 — `P5:09a` Modern Flowmeters (`451.80–458.50 s`)
- **What changed:**
  - **Period context RESOLVED** using newly supplied `packet/references/locked_stt.json` (`f7abac2d...`): `"Today,"` sits at `452.72–453.22 s`, followed by `"for a healthy adult, deaths caused by an anesthetic are very rare,"` through `457.96 s`. Modern OR equipment is appropriate under current locked timing; explicit gate retained to **revalidate timing alignment after J5678 retime**.
  - **Single-float geometry RESOLVED** via live Europe PMC retrieval of `PMC3821265` (paired with `PMC3821264`): verbatim verification that each tapered Thorpe tube contains **one bobbin or one ball** and wide-range flow uses two separate tubes (low-flow and high-flow), never multiple stacked balls in one tube. Multi-ball plate defect remains OPEN / FIX.
  - Status updated from `FLAG` to `RESOLVED` (with explicit J5678 post-retime recheck gate preserved in `finding`, `permitted_visual_description`, `route_to_chief`, and `unresolved_for_chief`).

### 5. Group 5 — `P5:15a` Lister Carbolic Spray & Instrument Tray (`516.50–524.20 s`)
- **What changed:**
  - Directly inspected approved `packet/references/lister_M0003436.jpg` (`cd842561...`, 1882 Cheyne engraving) side by side with `packet/stills/P5_15a_mid.jpg` (`b10144ac...`). Confirmed M0003436 depicts a **paired spray assembly** (cylindrical boiler/lamp housing + separate vertical glass carbolic-acid solution bottle and aspirating tube), whereas `P5:15a` shows only a standalone heated canister without the paired solution vessel/aspirating assembly. **P5:15a stays FIX** using approved M0003436 as geometry constraint.
  - **Softened tray anachronism claim to `FLAG`:** Retracted v01's unqualified assertion that the shiny rectangular tray is `"20th-century stamped stainless-steel"`; specular shine alone cannot prove stainless-steel alloy composition or manufacturing date (tinned/silver-plated/nickel-plated trays existed in the late 19th century). Noted M0003436's oval instrument trough as reference preference only.

### 6. Simpson Factual Correction (`P5:04b`, `P5:05a`, `P5:05b`)
- **What changed:** Directly inspected `packet/references/simpson.jpg` (`55eb5c9b...`, `File:James_Young_Simpson.jpg`, John Moffat c.1860). Retracted v01's **false** `"clean-shaven face (no heavy mutton-chop sideburns)"` instruction — the cited c.1860 portrait visibly displays **prominent bushy side whiskers** with a bare upper lip and bare chin centre.
- **Status & Output:** Changed `P5:04b`, `P5:05a`, and `P5:05b` character topics from `RESOLVED` to `FLAG` because the c.1860 (~age 49) portrait cannot prove Simpson's exact 1847 age-36 facial hair or build; supplied one corrected age-adjusted textual reconstruction specification in `CHARACTER_CONTINUITY.md`.

### 7. Robert Liston Direct Portrait Inspection (`P5:02a`, `P5:02b`, `P5:03b`, `P4:09b`)
- **What changed:** Directly inspected cached raster of `Wellcome L0012831` (1840 C. Turner mezzotint). Refined v01's `"wavy side-parted hair"` wording to accurately reflect the observed **high balding/receding domed forehead with wavy dark hair at the temples/sides and trim dark side-whiskers**, while explicitly noting the 6-year 1840→1846 age gap and preserving mandatory J2659 credit `"Portrait: C. Turner (1840), Wellcome / CC BY 4.0"`.

### 8. Deduplicated Live Source & Vapour Audit (`SOURCE_VERIFICATION.json`)
- **Challenge pages honestly logged (never treated as verification):** Direct fetches of `pmc.ncbi.nlm.nih.gov` returned 21.5 KB `"Checking your browser - reCAPTCHA"` challenge pages on 6 PMCIDs (`PMC2606479`, `PMC12357732`, `PMC7428451`, `PMC6408918`, `PMC9373687`, `PMC9854334`) plus NCBI Bookshelf `NBK572060`. All affected quotes were verified instead through unchallenged **Europe PMC JATS fullTextXML** (`https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML`).
- **Broken v01 citation retracted & replaced:** `PMC5370959` returned *"The History of the College Library, 1879-99"* with 0 matches for William Squire / Liston / ether in machine-readable HTML/XML; marked `FLAG_UNVERIFIED_REPLACED` (`SRC-08`) and replaced by directly verified `PMC5271876` (*BMJ* 1911 via Europe PMC XML, CC BY 4.0, `SRC-09`).
- **Vapour claims calibrated (`P1:05b`, `P3:06b`, `P4:03b`, `P4:09b`, `P5:04b`, `P5:07b`):** Live PubChem PUG-View JSON + CDC/NIOSH Pocket Guide verified colourless liquid, boiling points (34.6 C / 61.12 C), and relative vapour densities (2.6 / 4.12). Explicitly recorded that colourless-liquid and density quotes alone do NOT exhaustively prove every visibility/direction claim under all cooling or airflow conditions; retained clear-air rendering as an explicit editorial constraint against combustion-smoke curls.
- **Ether Monument (`P4:08a`, `P4:09a`):** Directly inspected approved `DSC04197` (confirming it frames the upper two-figure Good Samaritan sculpture and red-granite shafts) and verified the four lower marble bas-reliefs, 1867 erection / 27 June 1868 dedication, and claimant-free inscriptions from live Internet Archive fulltext of City of Boston Document No. 101 (`b21479574`).
- **Image reuse rights separated from factual support:** Every source in `SOURCE_VERIFICATION.json` and every row's `rights_credit` explicitly distinguishes text/factual citation from image reuse rights (highlighting `CC BY-NC-ND 4.0` / `CC BY-NC-SA 3.0` / `CC BY-NC` restrictions on PMC figures vs J2659-approved Wellcome `CC BY 4.0`, `CC0 1.0`, and `Public domain` assets).

---

## Preserved Gates & Unresolved Items
- **Topic counts:** 26 rows, 37 topics (`24 RESOLVED`, `13 FLAG`).
- **Unresolved items routed to Chief:** Wells (`P3:03a`, `P3:03b`, `P3:04b`), Morton (`P3:05a`, `P3:06a`, `P3:06b`), Abbott (`P3:06b`, `P3:07a`, `P3:08a`, `P3:08b`), Simpson (`P5:04b`, `P5:05a`, `P5:05b`), `P5:15a` tray-material uncertainty (paired spray stays FIX), plus mandatory post-J5678 retime revalidation gate on `P5:09a` (multi-ball plate stays FIX).
- **Preserved production gates:** J2659 source overrides, Part 01 superseding opening chain, locked WAV `d873f1d0...`, immutable original v01 and media, J5668 wait on corrected facts acceptance, J4643/J4644 holds. **Facts resolution is not plate KEEP and grants no final PASS.**
