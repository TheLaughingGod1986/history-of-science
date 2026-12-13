# HOS 011: generation request v02 (J5706)

Claude Code (claudecode), worker, 13 Dec 2026. A request, not an authorisation. Nothing generated (free routes included), GBP 0, 0 credits, no upload or schedule. v01 (HOS PR1047 head 9fe99035) is kept unchanged as draft evidence. This returns to the elected Chief through J5707; Codex is the independent reviewer. It does not claim a picture PASS.

Status: complete for Chief decision (J5707). All six steps done. Independent review: Codex. Nothing here authorises generation; the caps below are proposals.

## Summary
- 32 non-opening rows (6 Part 01 rows stay deferred under J5663/J5672-J5678): 31 REPLACE, 1 REFERENCE_UNRESOLVED (P4:09a, with a no-change option A for J5669).
- Every row has a one-take Nano Banana 2 start-still brief in `ROW_MANIFEST_v02.json`. These are NOT generated here. No cleared start frame exists for any row, and the rejected plates are not start frames.
- Clear air applies to 13 ether/chloroform rows only. For P5:15a, the sourced fine aqueous carbolic spray and the paired solution vessel (M0003436) are kept.
- P3:04b/P3:05a coverage: Veo 3.1 Lite returned 190 frames in 35 of 36 J4642 outputs; Omni 1.2 Flash returned 192 in 27 of 27 (`FRAME_COUNT_EVIDENCE.json`). The proposed route is Omni (a documented Lite failure), accepted only if ffprobe shows at least 192 frames. Otherwise the row stays unresolved. No stretch, freeze, loop or cut shift.
- P5:09a is planned now (one float per Thorpe tube). The final alignment to the Today passage stays with J5678.

## Reference assets (local, hashed)
NAS base: studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/
- DSC04197 Ether Monument (CC0): J2563_archive_sources_v08/P4_08b_ether_monument.jpg  sha256 a97f61e85f4104044202a05b355d0754d07a3abc64e27a34e470e3b918c490fd
- L0057829 Squire copy (CC BY 4.0): J2563_archive_sources_v09/P5_03a_squire_L0057829.jpg  sha256 749ef816af10cd35a5e43b84fa179f3ab150dcbbb075dfb167e635a61dbc52a5
- M0003436 Lister spray 1882 (CC BY 4.0): J2563_archive_sources_v09/P5_14a_lister_M0003436.jpg  sha256 cd842561e025c5d45a8972991ec1a2783272ede4b9dc07a0d9bb3c39e4b4da94
- L0058154 Snow-type inhaler (CC BY 4.0, on-screen credit): J2563_archive_sources_v09/P5_07a_snow_L0058154.jpg  sha256 4d21dcede9257f4f3240dc69acfe90a54145b4e14dafaa056df4a355371d11eb
Reference-only use for generation briefs (no pixel reuse inside generated stills); on-screen reuse stays as already credited in J2563 composites.

## Step 2 done: row-specific reference comparisons (stills only; start/mid/end frames in refcmp/, hashes in REFCMP_FRAMES.sha256)
- P4:08a (plate 50d6f820…, window 0-7.06): distant monument = tall slim white column topped by ONE standing figure. DSC04197 = two-figure group (turbaned, bearded, robed man supporting a limp nude youth) on a foliate capital over a clustered polished-granite column. Visible mismatch -> REPLACE (or reframe brief so no monument is identifiable; Chief choice).
- P4:09a (af080af1…, 0-5.4): carved arched relief of a frock-coated man tending a reclining woman on a couch, autumn park. DSC04197 shows only the crowning group, NOT the base relief panels, so this reference cannot prove or disprove the panel. The relief is not the crowning group. Proposal: REFERENCE-UNRESOLVED; either (a) no-change if the line uses it only as a generic text-free relief and makes no claim that it shows the real panel, or (b) replace with a brief built on DSC04197's crowning group. Needs a cleared photo of the actual panels for (c) a faithful panel; none located. Do not invent.
- P4:09b (b93fc94e…, 0-6.06): spherical glass globe with central vertical tube, side tap and curved brass circulating tube on a table; small white vapour puff at globe top (~3.0 s). L0057829 = pear-shaped sponge-filled upper chamber with brass cap/tap over a wide conical glass flask, black flexible tube, wooden mouthpiece. Geometry mismatch + clear-air breach -> REPLACE.
- P5:02a (991bb28b…, 0-3.77): brass-capped cylindrical glass jar holding a white cloud, clear tube to a glass face cup held at patient's mouth. L0057829 geometry differs (conical base, pear chamber with sponges, black tube, wooden mouthpiece); white cloud inside vessel reads as vapour. -> REPLACE (Liston grey-haired already matches spec; keep).
- P5:07b (21e98ad5…, 0-6.54): row of brass cylinders with dials/gauges, coloured bottles, face masks; a rising white smoke curl from the bench (~3.3 s, chloroform scene) breaches clear-air -> REPLACE on clear-air alone. L0058154 = plain nickel-silver cylinder with an engraved crest plate and lidded top, a green thread-wrapped flexible tube, and a brass face-piece lined with green velvet; no dials, gauges or spouts. Plate shows brass cylinders with dial gauges and spouts and loose tan nose-cups with no tube. Visible apparatus mismatch as well.
- P5:15a (10f5f2038…, 0-7.7): single brass boiler on a spirit burner emitting a dense billowing white cloud; brass microscope; steel instrument tray. M0003436: brass boiler spray on a stool WITH a separate small glass solution vessel beside it (paired assembly), fine straight diverging spray lines toward the wound. Missing paired vessel/aspirating assembly (J5684 ruling 5 FIX) -> REPLACE, permitting the sourced fine aqueous spray (not the dense cloud). Tray material not a reason on its own.


Frames shown in `refcmp/` (midpoints, 640 px); full-resolution start/mid/end frames and hashes are in `REFCMP_FRAMES.sha256` (scratch /Volumes/MiniWork/scratch/j5706-request-v02/refcmp). Stills only; no motion perception is claimed.


## Step 5: Flow prices, balance and pending charges (read-only, 13 Dec 2026 05:02Z)
Evidence: `FLOW_PRICE_EVIDENCE_2026-12-13.json`; reader `flow_read_readonly.py` (CDP :9222, reuses the open Flow tab via `cdp_tabs.reuse_page` and the HOS013 pass-1 helpers). No Create click, no purchase, nothing generated. No account address recorded. The shared Flow writer lock was not taken: this read writes nothing to the ledger. The composer was left on Omni 1.2 Flash x1 8s 720p, and any runner sets its own model.
- Ultra: on (Account details). Balance: **10,050 credits**.
- Pending charges: none. Shared ledger (`~/_desk/state/flow/shared/account.jsonl`, `peek_readonly`) shows liability 0 and no pending charge. The four active HOS:013 reservations are caps, not charges.
- Displayed per-output price (x1, 16:9, 720p, 8s): **Veo 3.1 - Lite 5 credits**, **Omni 1.2 Flash 24 credits**. Both selectable.
- Not read: the Nano Banana 2 still price (image composer not opened), and Veo 3.1 - Lite [Lower Priority] (0 credits on Ultra per the RULES; not observed, so not used). The still ceiling is 0 credits: if the still price shown on the day is not 0, stop and return to Chief.

### Proposed cap (for Chief; not an authorisation)
- One still take and one video take per row. No automatic retake: a failed take goes back to Chief.
- Omni only where RULES allow it: character consistency (8 rows: P3:06a, P3:06b, P3:07a, P4:09b, P5:02a, P5:04b, P5:05a, P5:05b), or a documented Lite failure (P3:04b, P3:05a: 190 < 192 frames). Six rows that v01 put on Omni with no recorded reason (P4:02b, P4:03b, P4:05a, P4:05b, P5:07b, P5:15a) move to Lite. Omni is used there only after a documented Lite UAT failure, as a separately approved take.
- Rows: 21 Lite x 5 + 10 Omni x 24 = **345 credits** total ceiling (**350** if Chief picks P4:09a option B). Stills: 0 credits. GBP 0. That is 3.4% of the live balance, with no overage. The old 426 figure is not carried forward.

| Row | Window s | v02 | Model | Cap cr | Clear air | Why this model |
|---|---|---|---|---|---|---|
| P2:08a | 7.60 | REPLACE | Veo 3.1 - Lite | 5 | yes | HOS default model |
| P2:10a | 2.53 | REPLACE | Veo 3.1 - Lite | 5 | no | HOS default model |
| P3:03a | 5.90 | REPLACE | Veo 3.1 - Lite | 5 | yes | HOS default model |
| P3:03b | 4.58 | REPLACE | Veo 3.1 - Lite | 5 | no | HOS default model |
| P3:04b | 7.96 | REPLACE | Omni 1.2 Flash | 24 | yes | documented Lite failure: Lite gave 190 native frames in 35/36 J4642 outputs, window needs  |
| P3:05a | 8.00 | REPLACE | Omni 1.2 Flash | 24 | no | documented Lite failure: Lite gave 190 native frames in 35/36 J4642 outputs, window needs  |
| P3:06a | 5.21 | REPLACE | Omni 1.2 Flash | 24 | yes | character consistency (morton27) across a multi-row sequence |
| P3:06b | 7.08 | REPLACE | Omni 1.2 Flash | 24 | yes | character consistency (morton27, abbott) across a multi-row sequence |
| P3:07a | 5.11 | REPLACE | Omni 1.2 Flash | 24 | yes | character consistency (abbott) across a multi-row sequence |
| P3:08a | 6.78 | REPLACE | Veo 3.1 - Lite | 5 | no | HOS default model |
| P3:08b | 7.64 | REPLACE | Veo 3.1 - Lite | 5 | no | HOS default model |
| P3:10a | 7.91 | REPLACE | Veo 3.1 - Lite | 5 | no | HOS default model |
| P4:02b | 4.50 | REPLACE | Veo 3.1 - Lite | 5 | no | v01 assigned Omni with no recorded reason; no named character, no fragile-light source in  |
| P4:03b | 6.92 | REPLACE | Veo 3.1 - Lite | 5 | yes | v01 assigned Omni with no recorded reason; no named character, no fragile-light source in  |
| P4:04a | 7.30 | REPLACE | Veo 3.1 - Lite | 5 | no | HOS default model |
| P4:04b | 4.40 | REPLACE | Veo 3.1 - Lite | 5 | no | HOS default model |
| P4:05a | 5.00 | REPLACE | Veo 3.1 - Lite | 5 | no | v01 assigned Omni with no recorded reason; no named character, no fragile-light source in  |
| P4:05b | 7.44 | REPLACE | Veo 3.1 - Lite | 5 | no | v01 assigned Omni with no recorded reason; no named character, no fragile-light source in  |
| P4:07a | 5.35 | REPLACE | Veo 3.1 - Lite | 5 | no | HOS default model |
| P4:07b | 3.19 | REPLACE | Veo 3.1 - Lite | 5 | no | HOS default model |
| P4:08a | 7.06 | REPLACE | Veo 3.1 - Lite | 5 | no | HOS default model |
| P4:09a | 5.40 | REFERENCE_UNRESOLVED | Veo 3.1 - Lite | 0 (+5 if option B) | no | HOS default model |
| P4:09b | 6.06 | REPLACE | Omni 1.2 Flash | 24 | yes | character consistency (liston) across a multi-row sequence |
| P5:02a | 3.77 | REPLACE | Omni 1.2 Flash | 24 | yes | character consistency (liston) across a multi-row sequence |
| P5:02b | 5.04 | REPLACE | Veo 3.1 - Lite | 5 | yes | HOS default model |
| P5:03b | 7.40 | REPLACE | Veo 3.1 - Lite | 5 | no | HOS default model |
| P5:04b | 7.54 | REPLACE | Omni 1.2 Flash | 24 | yes | character consistency (simpson) across a multi-row sequence |
| P5:05a | 5.98 | REPLACE | Omni 1.2 Flash | 24 | yes | character consistency (simpson) across a multi-row sequence |
| P5:05b | 5.02 | REPLACE | Omni 1.2 Flash | 24 | no | character consistency (simpson) across a multi-row sequence |
| P5:07b | 6.54 | REPLACE | Veo 3.1 - Lite | 5 | yes | v01 assigned Omni with no recorded reason; no named character, no fragile-light source in  |
| P5:09a | 6.70 | REPLACE | Veo 3.1 - Lite | 5 | no | HOS default model |
| P5:15a | 7.70 | REPLACE | Veo 3.1 - Lite | 5 | no | v01 assigned Omni with no recorded reason; no named character, no fragile-light source in  |

## Step 6: acceptance tests (for the independent still review and the later guarded video job)
Stills (one per row, before any video):
1. Start still matches the row's brief: composition, action and characters as specified (J5684 specs: Wells 29-30, Morton M0010199 anchor 25/27, Abbott adult 21, Liston grey/receding, Simpson 36 with dark side whiskers, bare lip/chin). Same face, hair and costume across the rows of one sequence.
2. Reference rows match their reference geometry: P4:08a DSC04197 two-figure crowning group on a foliate capital (or a frame with no identifiable monument, if Chief prefers); P4:09b/P5:02a/P5:02b/P5:03b Squire L0057829 (pear sponge chamber, brass cap/tap, conical flask, black tube, wooden mouthpiece); P5:07b Snow L0058154 (plain nickel-silver cylinder, green-thread tube, velvet-lined brass face-piece; no dials, gauges or spouts); P5:15a M0003436 (boiler plus paired glass solution vessel, fine straight spray). References are reference-only: no pixels copied.
3. No readable text anywhere: OCR finds no letter or number strings, and a still review finds no pseudo-writing on labels, papers or screens.
4. Clear air on the 13 ether/chloroform rows: no smoke, steam, mist, vapour curls or visible gas. P5:15a is exempt for its fine aqueous spray only: no billowing cloud.
5. No modern items: no binaural or tube stethoscopes, white coats or modern tubing. P5:09a is the modern exception: one float per Thorpe tube.
6. House style (HOS locked look), 16:9.
Video (separate guarded job, only from an accepted still):
7. ffprobe native frame count covers the used window at 24 fps, with no stretch, freeze, loop or cut shift. P3:04b needs at least 192 frames and P3:05a needs 192. If a take is short, the row stays UNRESOLVED and goes back to Chief.
8. No morph or superposition (the P3:06a frames 61-65 defect), and one continuous composition (P4:05a). Motion is checked by a reviewer who can perceive video. Stills or measurements alone are not a motion pass.
9. The J2659 source window and the timeline position stay unchanged. The original WAV and media stay untouched, and the new take is versioned (`_t02`), never overwriting.
10. Spend: the credits charged equal the displayed price, within the row cap and the total ceiling. Record the before and after balance.

## J5662 handoff (graphics/credits lane)
- Every generated prop is blank. Any sourced wording a row needs (labels, journal mastheads, deeds, letters, pamphlets) is an edit overlay from J5662's single interval schedule, never generated text. All 32 rows carry this instruction.
- The reference-only use of L0057829, L0058154 and M0003436 (CC BY 4.0) and DSC04197 (CC0) puts no pixels on screen. The on-screen credits stay with the existing credited composites (P5:03a, P5:07a, P5:14a, P4:08b). J5662 to confirm whether its credit schedule needs an extra "reconstruction after" credit. This is not assumed here.
- No row boundary, window or timeline change is proposed. J5662's interval schedule stays valid.

## Open points for Chief (J5707)
1. P4:09a: option A no-change (generic relief, no claim it shows the real panel) or option B replace from the DSC04197 crowning group (+5 credits). A faithful base panel needs a cleared panel photo, and none was located.
2. P4:08a: replace with DSC04197 geometry, or reframe so no monument is identifiable.
3. P5:15a: the v01 brief said "1860s Glasgow". M0003436 is from 1882, and the spray is usually dated from c.1870-71. The v02 brief drops the decade and city cue. Confirm against the locked line.
4. P3:04b/P3:05a: Omni is proposed on 27/27 observed 192-frame outputs, but this stays unresolved until the new take is probed.
5. P5:09a: planned now; the final alignment to the Today passage stays with J5678.
