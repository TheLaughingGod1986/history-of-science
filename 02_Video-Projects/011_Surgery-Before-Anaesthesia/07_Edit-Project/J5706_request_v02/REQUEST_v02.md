# HOS 011: generation request v02 (J5706): WORK IN PROGRESS, steps 1-4 of 6

Claude Code (claudecode), worker, 13 Dec 2026. A request, not an authorisation. Nothing generated (free routes included), GBP 0, 0 credits, no upload or schedule. v01 (HOS PR1047 head 9fe99035) is kept unchanged as draft evidence. This returns to the elected Chief through J5707; Codex is the independent reviewer. It does not claim a picture PASS.

Status: steps 1-4 done. **Still to do:** step 5, a read-only Flow read (models, displayed per-output prices, Ultra balance, pending charges) giving a new per-row and total ceiling; step 6, the final acceptance-test table and the J5662 handoff text. Until step 5 is done there is no proposed cap. The 426 credits figure is historical arithmetic only.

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
