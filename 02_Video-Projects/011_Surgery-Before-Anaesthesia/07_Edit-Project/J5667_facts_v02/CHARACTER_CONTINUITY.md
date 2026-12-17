# HOS 011 — Character Continuity Specifications (J5684 / J5667_facts_v02)

> **Status:** Bounded factual continuity specifications for independent Chief acceptance ONLY. Not image generation authorization, not character-sheet approval, and not plate KEEP. All specifications strictly separate **Historical Fact**, **Observed Portrait**, **Proposed Reconstruction**, and **Uncertainty (FLAG)**. Never invent or claim a verified exact likeness where dated contemporary evidence is absent.

---

## 1. Horace Wells (1815–1848) — Rows `P3:03a`, `P3:03b`, `P3:04b`
- **Status:** `FLAG` (posthumous portrait reference; exact Dec 1844 / Jan 1845 likeness unverified)
- **Historical Fact (`SRC-04`, `PMC2606479` via Europe PMC; `SOURCES_v01`):**
  - Born 21 January 1815; practising dentist in Hartford, Connecticut (No. 8 Asylum Street) in 1844.
  - Age **29** on 11 December 1844 (Hartford molar extraction by colleague John M. Riggs under nitrous oxide) and age **29–30** in January 1845 (Boston MGH demonstration).
- **Observed Portrait (`SRC-20` — directly inspected `packet/references/wells.jpg`, SHA-256 `34e7183c68009102da4f6091c4bf667a48c024937eb6fb268e4e2a13dfc502be`, `File:Horace_Wells_Portrait.jpg`):**
  - **Date & Creator:** Posthumous 1870s oil painting by his son Charles Thomas Wells (1839–1909).
  - **Image Reuse Rights:** Public domain (separate from factual text sources).
  - **Directly Observed Pixels:** High, receding forehead; wavy reddish-brown/dark-brown hair fuller over the ears; distinct **trim dark side-whiskers/sideburns** extending down the cheeks/jaw sides; **completely bare/clean-shaven upper lip and chin**; narrow dark-set eyes; straight medium nose; dark high-collared coat, crisp high white shirt collar, dark cravat.
- **Script vs Prompt Reconciliation:**
  - Script v02 calls for `"late twenties, side whiskers"`, whereas the J4643 audit noted a `"clean-shaven prompt"`. Direct inspection of `wells.jpg` reconciles both cues: **trim side-whiskers along the cheeks with a bare/clean-shaven upper lip and chin**.
- **Proposed Textual Reconstruction Specification (Hold Identical Across `P3:03a`, `P3:03b`, `P3:04b`):**
  - **Age & Build:** 29–30-year-old male of medium build.
  - **Hair & Facial Hair:** Medium-length wavy dark-brown hair fuller over the ears with a naturally high forehead; **trim dark side-whiskers along the upper/mid cheeks**; **bare/clean-shaven upper lip and chin** (no moustache, no chin beard).
  - **Costume:** Formal 1840s dark frock coat (kept ON in both Hartford dental surgery and Boston MGH lecture hall — never stripped to shirtsleeves as in `P3:03b`/`P3:04b`), dark waistcoat, high white shirt collar, dark cravat.
  - **Continuity Guard:** Must remain visually distinct from standing colleague John M. Riggs (`P3:03a`/`P3:03b`) and must NOT morph into Riggs in `P3:04b`.
- **Uncertainty (`FLAG`):** Because `File:Horace_Wells_Portrait.jpg` was painted posthumously in the 1870s (~25+ years after Wells's death in 1848), it is a labelled visual reference only and does **not** prove Wells's exact December 1844 / January 1845 face, hairline, or side-whisker length.

---

## 2. William T. G. Morton (1819–1868) — Rows `P3:05a`, `P3:06a`, `P3:06b`
- **Status:** `FLAG` (exact Jan 1845 / 16 Oct 1846 facial hair unverified; portraits diverge)
- **Historical Fact (`SOURCES_v01`):**
  - Born 9 August 1819; Boston dentist and Wells's former business partner.
  - Age **25** at Wells's January 1845 Boston demonstration (`P3:05a`) and age **27** on Ether Day, 16 October 1846 (`P3:06a`, `P3:06b`).
- **Observed Portraits (Direct Pixel Comparison — Correcting v01's Misdescription of M0010199):**
  1. **Wellcome M0010199 (`SRC-21`, directly inspected cached raster `morton_M0010199.jpg`; `File:Portrait_of_William_T._G._Morton._Wellcome_M0010199.jpg` / Wellcome `bt6ygbx8`):**
     - **Date & Creator:** Lithograph on stone by J. H. Peirce (Sharp, Peirce & Co., Boston) after painting by William Hudson Jr. Original painting/print year is **undated** in Wellcome/Commons metadata (Wellcome glass-plate negative photographed 2 September 1947).
     - **Image Reuse Rights:** Wellcome Collection / CC BY 4.0.
     - **Directly Observed Pixels:** Clearly **younger** Morton; full, wavy dark hair parted on his left (viewer's right) and fuller over the ears; **COMPLETELY BARE UPPER LIP (no moustache)**; **full jawline / chin-strap beard (chin curtain)** framing his lower cheeks and chin; high white standing shirt collar, broad dark cravat/stock tied in a full bow, dark waistcoat, dark frock coat. *(Retracts v01's false claim that M0010199 was "clean-shaven/minimal sideburns".)*
  2. **`File:WilliamMorton.jpg` (`SRC-22`, directly inspected cached raster `morton_photo.jpg`):**
     - **Date & Creator:** Studio portrait photograph with facsimile signature `"Wm T G Morton"`, dated `"by 1868"`, unknown author.
     - **Image Reuse Rights:** Public domain (PD-old / PD-US).
     - **Directly Observed Pixels:** Clearly **older** Morton in three-quarter right profile; receding/thinning dark hair over high forehead; **thick prominent walrus moustache** and **long flared side-whiskers/mutton-chops** with a **bare/clean-shaven chin**; dark coat, white collar, dark bow tie.
- **Recommended Reconstruction Anchor (For Chief Acceptance; Do NOT Promote Rejected `P3:05a`/`P3:06a`):**
  - Recommend anchoring the 1845–1846 (age 25–27) reconstruction on the **younger M0010199 portrait** rather than the visibly older by-1868 `WilliamMorton.jpg` photograph or the unaccepted moustached generated takes.
- **Proposed Textual Reconstruction Specification (Hold Identical Across `P3:05a`, `P3:06a`, `P3:06b`):**
  - **Age & Build:** 25–27-year-old male, clean energetic posture.
  - **Hair & Facial Hair (Recommended Anchor — Subject to Chief Lock):** Full dark wavy hair parted cleanly on his left and curling near the ears; **bare upper lip (no moustache)** and **trim jawline/chin-strap beard** per younger M0010199.
  - **Costume:** Formal 1840s dark frock coat, dark waistcoat, high white shirt collar, broad dark cravat/stock — costume in `P3:06a` and `P3:06b` (same day, 16 Oct 1846) must be **100% identical**.
- **Uncertainty (`FLAG`):** Neither Wellcome M0010199 (original sitting date unverified in Wellcome/Commons metadata) nor `File:WilliamMorton.jpg` (dated only "by 1868") proves Morton's exact facial hair on 16 October 1846. Exact October 1846 facial hair remains explicitly `FLAG`.

---

## 3. Edward Gilbert Abbott (1825–1855) — Rows `P3:06b`, `P3:07a`, `P3:08a`, `P3:08b`
- **Status:** `FLAG` (no historical portrait verified in this investigation; permitted consistent adult fictional reconstruction)
- **Historical Fact (`SRC-03`, `PMC10431558` citing MGH Surgical Records 1846 Vol. 30; `SRC-15`, Russell Museum):**
  - Born 2 September 1825 (died 1855 at age 30). Recently **21 years old** on admission (25 Sept 1846) and on Ether Day (16 October 1846) — **an adult male, NEVER a child** (refuting `P3:07a`).
  - Occupation: **young Boston printer**.
  - Clinical condition & position: congenital vascular tumour on the **left side of his neck just beneath the lower jaw**; seated upright in the MGH amphitheatre's **operating chair** throughout the operation (refuting reclining cast-iron chair in `P3:08a` and horizontal bed in `P3:08b`).
- **Observed Portrait:**
  - **None.** *This investigation has not verified any historical portrait of Edward Gilbert Abbott.* (Explicitly avoids claiming exhaustively that no portrait exists anywhere.)
  - Unaccepted generated plate `P3:06b` is **NOT** an approved reference anchor.
- **Proposed Textual Reconstruction Specification (Permitted Consistent Adult Fictional Reconstruction Across `P3:06b`–`P3:08b`):**
  - **Age & Build:** Lean, 21-year-old working-class adult male (Boston printer).
  - **Hair & Facial Hair:** Medium-length natural messy brown hair, clean-shaven young adult face (clearly adult proportions, never juvenile/childlike).
  - **Costume:** Plain 1840s working-class **open-collared pale/off-white linen shirt** (collar open/unbuttoned to expose the left neck beneath the lower jaw for Warren's procedure, no coat/jacket during operation), dark period trousers.
  - **Chair & Staging Continuity:** Seated upright in the **same 1840s red-upholstered wooden MGH operating chair** across `P3:06b`, `P3:07a`, `P3:08a`, and `P3:08b` (in `P3:08b`, add only a small neat white linen neck dressing at the left jaw/neck; never switch to a mechanical recliner or hospital bed).
- **Uncertainty (`FLAG`):** Likeness is explicitly a **fictional adult reconstruction** grounded in sourced age (21), occupation (printer), neck tumour site, and MGH Ether Dome context (`SRC-27`, Southworth & Hawes 1847), not a verified historical portrait.

---

## 4. Robert Liston (1794–1847) — Rows `P5:02a`, `P5:02b`, `P5:03b` (and `P4:09b`)
- **Status:** `RESOLVED` (anchored on contemporary 1840 life mezzotint; 6-year 1840→1846 age gap explicitly noted)
- **Historical Fact (`SOURCES_v01`; `SRC-09`, `PMC5271876`):**
  - Born 28 October 1794, died 7 December 1847; renowned Scottish surgeon at University College Hospital, London.
  - Age **52** on 21 December 1846 when he amputated the thigh of 36-year-old butler Frederick Churchill under ether administered by medical student William Squire.
- **Observed Portrait (`SRC-23` — directly inspected cached raster `liston_L0012831.jpg`, `File:Portrait_of_Robert_Liston,_by_C._Turner,_1840._Wellcome_L0012831.jpg`):**
  - **Date & Creator:** 1840 mezzotint portrait drawn and engraved by Charles Turner (when Liston was ~45–46).
  - **Image Reuse Rights (J2659 Mandatory Credit):** `"Portrait: C. Turner (1840), Wellcome / CC BY 4.0"`. (Secondary reference `Wellcome M0005603` by Ernest Board is a c.1912 retrospective painting, CC BY 4.0, not a contemporary eyewitness.)
  - **Directly Observed Pixels:** Tall, broad-shouldered figure; **high balding/receding domed forehead** with dark wavy hair curling around the temples and sides above the ears (correcting v01's "wavy side-parted hair" wording); **trim dark side-whiskers/sideburns** extending along the cheeks; **completely bare/clean-shaven upper lip and chin**; double-breasted dark frock coat with wide velvet-textured lapels, high crisp white shirt collar, dark cravat/stock.
- **Proposed Textual Reconstruction Specification (Hold Identical Across `P4:09b`, `P5:02a`, `P5:02b`, `P5:03b`):**
  - **Age & Build:** 52-year-old tall, broad-shouldered commanding surgeon.
  - **Hair & Facial Hair:** High receding/balding forehead with dark-to-lightly-greying wavy hair curling around the sides/temples above the ears; trim dark/greying side-whiskers along the cheeks; bare/clean-shaven upper lip and chin.
  - **Costume:** Formal 1840s dark double-breasted frock coat (never stripped to shirtsleeves as in `P5:02b`), dark waistcoat, high white shirt collar, dark cravat.
  - **Supporting Continuity:** Distinct from young medical student William Squire (who operates the Squire inhaler) and consistent adult male patient Frederick Churchill (age 36, reconstructed — no verified portrait in this investigation).
- **Uncertainty:** L0012831 dates from 1840 (~6 years prior to December 1846); exact degree of hair greying at age 52 is an age-adjusted reconstruction choice, not directly proven by the 1840 print.

---

## 5. James Young Simpson (1811–1870) — Rows `P5:04b`, `P5:05a`, `P5:05b`
- **Status:** `FLAG` (corrects v01 clean-shaven factual error; exact Nov 1847 age-36 facial hair/build unverified)
- **Historical Fact (`SOURCES_v01`; `SRC-14`, `PMC5277679`; `SRC-18`, Gordon 1897):**
  - Born 7 June 1811, died 6 May 1870; Professor of Midwifery in Edinburgh.
  - Age **36** on the evening/night of **4 November 1847** when he and assistants Drs. George Keith and James Matthews Duncan tested chloroform from tumblers at his dining table at 52 Queen Street, Edinburgh.
- **Observed Portrait (`SRC-24` — directly inspected `packet/references/simpson.jpg`, SHA-256 `55eb5c9bccbc86965e09cf67e0dc1cc3a192be51f417c4ee61238fc936d80b35`, `File:James_Young_Simpson.jpg`):**
  - **Date & Creator:** Photograph by John Moffat, Edinburgh, **circa 1860** (when Simpson was ~48–49 — roughly 13 years after November 1847).
  - **Image Reuse Rights:** Public domain (`File:James_Young_Simpson.jpg`). Secondary Wellcome reproduction `M0001301` (`ybpyzpeu`): Wellcome Collection / CC BY 4.0.
  - **Directly Observed Pixels (Refuting v01's False Clean-Shaven Claim):** Older, stout/broad-shouldered man leaning on a tufted chair back; thick, shaggy, wavy, collar-length greying hair; **PROMINENT, FULL, BUSHY SIDE WHISKERS** extending down both cheeks and along the lower jaw; **bare upper lip and bare chin centre**; dark open frock coat, dark waistcoat, crisp white collar and white tie/cravat.
- **Proposed Textual Reconstruction Specification (Age-Adjusted 1847 Spec; Hold Identical Across `P5:04b`, `P5:05a`, `P5:05b`):**
  - **Age & Build:** 36-year-old broad-shouldered Scottish physician (slightly leaner and less greyed than his ~49-year-old c.1860 Moffat portrait).
  - **Hair & Facial Hair (Corrected — NEVER "clean-shaven cheeks"):** Broad forehead; thick, full, wavy **dark** hair falling to collar/nape length; **moderate period dark side-whiskers** along the cheeks/jaw sides (age-adjusted from the fuller c.1860 whiskers rather than inventing clean-shaven cheeks); **bare upper lip and bare chin centre**.
  - **Costume & Lighting:** Formal 1847 dark frock coat, dark waistcoat, crisp white collar and white cravat/tie; **evening candlelit/warm interior dining room** at 52 Queen Street (refuting bright daytime windows in `P5:04b`–`P5:05b`).
  - **Supporting Continuity:** Two younger colleagues (Dr. George Keith and Dr. James Matthews Duncan) in consistent 1847 dark coats/waistcoats/cravats held 100% identical between `P5:05a` (sniffing tumblers) and `P5:05b` (slumped on the dining-room rug).
- **Uncertainty (`FLAG`):** Because the cited Moffat photograph (`simpson.jpg`) dates to circa 1860 (~13 years after 1847), it **cannot** establish every feature of Simpson at age 36 in November 1847 (exact facial-hair fullness, hair length/greying, and build in 1847 remain `FLAG`).
