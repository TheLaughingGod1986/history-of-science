# HOS 011 (`8IbWOGqRPDA`) — Studio Finish Receipt (J7508)

Worker: `gemini` (`studio` lane), 31 December 2026. Target video: **`8IbWOGqRPDA`** (`@HistoryOfScienceYT`, `UCXp7HkBIl1LgaznXuZHJyRg`). No replacement upload, no title test, no date move, no spend (£0), no public watch-page playback, no Buffer cross-post.

Preserved untouched: `PACKAGE_MANIFEST.json`, `PACKAGE_UPLOAD_RESULT_2026-12-31T01-07-10-954Z.json`, `API_READBACK_J7443.json`, and `07_Edit-Project/J5678_retime_v02/captions_v02_j5678.srt`.

## Verified Checklist (Hard-Reload Readback + Data API)

1. **Processing, HD, Copyright, Metadata & Full Channel Slot Scan (`API_READBACK_J7508.json`):**
   - `status: VIDEO_STATUS_PROCESSED`, `processingStatus: succeeded`, `definition: hd` (`statusSd: DONE`, `statusHd: DONE`), duration `521.366 s` (`PT8M42S`).
   - `copyrightSummary: VIDEO_COPYRIGHT_SUMMARY_STATUS_NO_CLAIMS_FOUND`, `activeThirdPartyClaimsCount: 0`, `copyrightPrechecksDone: true`, `videoHasCommercialBlock: false`.
   - Exact locked title: `The Dentist Who Proved Anesthesia After Students Called It a Fake`.
   - Private + scheduled `2027-02-11T18:00:00Z` (`scheduledTimeSeconds: 1802368800`), `VIDEO_MADE_FOR_KIDS_NOT_MFK`, `descriptionMatchesFile: true` (`surgery_long_description_v05.txt`, 3,011 chars), all 8 exact tags verified (`surgery_long_tags_v01.txt`), 0 Ben hand edits.
   - Full channel uploads scan across all **2 pages** (`89` raw playlist rows -> `86` unique + `2` direct-lookup recovered = `88` HOS videos; `channel:audit` **88 videos, 0 errors**): **0 same-slot collisions**, **0 same-day clashes**, **0 duplicate anesthesia titles**. Only 2 scheduled videos on the channel (`bJkyjRru668` 2026-12-31T18:00Z and `8IbWOGqRPDA` 2027-02-11T18:00Z).
2. **Altered Content, Paid Promotion & Premiere (`STUDIO_READBACK_J7508_2026-12-31.json`):**
   - `alteredContentSettings.creatorDisclosedHasAlteredContent`: `VIDEO_HAS_ALTERED_CONTENT_YES`.
   - `paidProductPlacement`: updated from `UNSET` to `VIDEO_PAID_PRODUCT_PLACEMENT_NO` (`metadata_update` 200 `UPDATE_SUCCESS`), hard-reload verified (`channel:audit` `paid product placement: false`).
   - Premiere OFF (`SCHEDULED_PUBLISHING_ACTION_SET_PUBLIC`, `SCHEDULED_PUBLISHING_STATUS_SCHEDULED`).
3. **Aligned `en-GB` Captions (`CAPTIONS_ALIGNMENT_J7508.json`):**
   - Verified `master_v05` audio against `hos_011_vo_v02_j5678.wav` via cross-correlation across 6 checkpoints (`0s`, `68s`, `156s`, `252s`, `347s`, `500s`): **0.0000 s lag (0 samples)**, correlation `0.984–0.992`.
   - Audited `captions_v02_j5678.srt` (186 cues) against v05 chapter transitions (`72.87 s`, `161.73 s`, `257.97 s`, `352.33 s`, `518.80 s`): found Cue #126 (`00:05:51,660 --> 00:05:56,500`) straddled the P4->P5 transition at `352.333 s`.
   - Produced new aligned file `11_Upload-Package/Captions/hos_011_captions_en_GB_v05.srt` (187 cues, SHA-256 `4c24e6cb8e5b429beb43cabd71c9beae906c41fffcac7e863300fbd6b78a232d`, 0 straddles, 0 overlaps) using exact approved Scribe word timestamps (`351.660–352.300` `"himself."` and `353.140–356.500` `"On the 21st of December 1846 in"`), preserving `captions_v02_j5678.srt` untouched.
   - Uploaded `en-GB` standard track (`AUieDaZfPNQvNIdPBuqA5Gm1mYgFoBgj9ZAdau1PW1pmpQnv-HjALmRlkmXFSqTTZkk5USzZK6EnmRd6OPM`, `status: serving`, `isDraft: false`; Data API `caption: "true"`); preserved existing `en` ASR track.
4. **End Screen & Info Cards (Hard-Reload Verified):**
   - End Screen (`startMs: 501366`, duration `20000 ms`, `8:21:11–8:41:11`, final permitted 20 s interval): `Subscribe` (`isSubscribe: true`) + `_C92tIJCk8A` (`VIDEO_TYPE_FIXED`, *How Did We Discover Germs?*).
   - Info Card 1: `teaserStartMs: 355030` (`5:55` / 355 s) -> `_C92tIJCk8A` (*How Did We Discover Germs?*).
   - Info Card 2: `teaserStartMs: 488004` (`8:08` / 488 s) -> `ETynHpIYLeY` (*How Was the First Vaccine Made? (And Why It's Named After a Cow)*).
5. **Thumbnail-Only A/B Test (`T070`, No Title Test):**
   - Armed in HOS Studio CDP 9460 (`Experiments > A/B test > Thumbnail only`, `metadata_update` 200 `UPDATE_SUCCESS`), hard-reload verified: `experimentId: 1`, `state: CREATOR_EXPERIMENT_STATE_INITIALIZED`, `armCount: CREATOR_EXPERIMENT_ARM_COUNT_2`, `hasThumbnails: true`, `hasTitles: false`, `ineligibilityReasons: NOT_PUBLIC`.
   - Arm 1 (live lead): B `ETHER / 1846` (`hos_011_thumb_B_ether_1846_v01.jpg`, SHA-256 `66edaefe…`, maker `gemini` per `THUMBS_INDEX_v02.json`).
   - Arm 2: C v02 `PAIN / GONE?` (`hos_011_thumb_C_pain_gone_v02.jpg`, SHA-256 `e2232ddf…`, maker `codex` per `THUMBS_INDEX_v02.json`, lettering on J7375 art). Arm 3 empty.
   - Logged in OWB `05_Analytics/tests/THUMB_LEDGER.json` as **`T070`** (`status: "armed"`, `started: null`, `planned_start_date: "2027-02-11"`).
6. **Queued Follow-Up Jobs (Typed Holds):**
   - `J7510` (`date` auto, `2027-02-04T09:00:00Z`): 7-day pre-air lane check.
   - `J7511` (`date` auto, `2027-02-09T09:00:00Z`): 48-hour pre-air lane check.
   - `J7512` (`public`, `2027-02-11T18:10:00Z`): post and pin exact description viewer question only after `8IbWOGqRPDA` is verified Public.
   - `J7513` (`public`, `2027-02-11T18:10:00Z`): confirm `T070` (`experimentId: 1`) transitions to `STARTED` after Public and record actual start date.
   - `J7514` (`test`, `2027-02-25T18:10:00Z` provisional): 14-day `T070` watch-time share readback after observed start.

**Release status:** `releasePass` remains `false` pending Chief review and acceptance of this receipt and both PRs (HOS + OWB `T070`).
