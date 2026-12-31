# J7596 — HOS 128 louder cut v09 upload (`PZO2oYYhAcE`) & schedule move from `7RvT6IZTVcA` (31 December 2026)

Gemini covering as specialist Studio worker under Chief (Claude) ruling `orbit-with-ben/jobs/reviews/J7541/CHIEF_RULING_2.md`. New Private upload of the louder cut v09 (`-14.9 LUFS`, `-1.9 dBTP`, same film as Ben-approved v08) before anything has aired; quiet v08 (`7RvT6IZTVcA`, `-19.1 LUFS`) remains Private and unscheduled, never deleted, with its test untouched. GBP 0. No play of any public video.

## Verified Steps 1–5 (hard-reload readback `2026-12-31T18:24:34Z`)

1. **Channel & live `7RvT6IZTVcA` readback:**
   - Confirmed History of Science channel `UCXp7HkBIl1LgaznXuZHJyRg` (`@historyofscienceyt`) on Studio CDP 9460 and Data API v3.
   - Reloaded `7RvT6IZTVcA`: no Ben hand edits; title, description (`Descriptions/edison_tesla_long_description_v03.txt`), 8 tags, playlist `PLEbpfUzWzcXU`, and all Studio settings matched `STUDIO_FINISH_J7578.md`.
2. **v09 master verification & NAS safety copy:**
   - File: `/Volumes/data/studio-live/History Of Science/02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/07_Edit-Project/cut_v09/hos128_cut_v09_with_music.mp4` (`8,754,282,347` bytes).
   - SHA-256: `fc14bf3024b1aa8fd420c90f0fd202a39ca04974c70f3a371a9f238a4e41aa0c` (exact match).
   - `sfx_kit.py mix`: `Mix level PASS: -14.9 LUFS, true peak -1.9 dBTP`.
3. **New Private upload (`PZO2oYYhAcE`, `https://youtu.be/PZO2oYYhAcE`) — DO NOT UPLOAD AGAIN:**
   - Uploaded Private with no go-public time (`publishAt: null`) via `youtube:package` at `2026-12-31T17:53:21Z` (`PACKAGE_UPLOAD_RESULT_2026-12-31T17-53-21-248Z.json`).
   - Verified processed in HD: Data API `uploadStatus: "processed"`, `processingStatus: "succeeded"`, `duration: "PT10M23S"`, `definition: "hd"`, and Studio UI displays solid `SD` and `HD` badges (`test_reloaded.png`); 0 copyright claims (`VIDEO_COPYRIGHT_SUMMARY_STATUS_NO_CLAIMS_FOUND`).
   - Exact title, description (`edison_tesla_long_description_v03.txt`), 8 tags, playlist `PLEbpfUzWzcXU`, custom Thumbnail A (`hos_128_thumb_A_wasted_as_heat_v01.jpg`, `c0bdc655...`), and `en-GB` standard captions (`AUieDaZn0hRvXaysZSCQ1B4iAGJyatsaj-FpmBgephSSJn9B`, `status: "serving"`, `caption: "true"`, `en` ASR track `AUieDaazRv3o_z_OP24vqLOBuIfVMZfegNtL7zgYqTW-XH7UxsM` preserved).
4. **Full Studio finish on `PZO2oYYhAcE` (hard-reload verified before Step 5):**
   - Altered or synthetic content: **Yes** (`VIDEO_HAS_ALTERED_CONTENT_YES`).
   - Audience: **No, it's not Made for Kids** (`VIDEO_MADE_FOR_KIDS_NOT_MFK`, age restriction none).
   - Paid promotion: **No** (`VIDEO_PAID_PRODUCT_PLACEMENT_NO`).
   - Automatic places: **Off** (`creatorOptOut: true`); automatic chapters & concepts: **On**; comments **On** with **Basic** moderation (`VIDEO_COMMENT_FILTER_AUTO_MODERATE`).
   - Audio & metadata languages: **en-GB**; caption certification: **Never aired on US TV** (`VIDEO_UNCAPTIONED_REASON_NO_US_TV_CONTENT`); category: **Education** (`Concept overview`, `England`, `Key stage 4`).
   - End screen (imported from `7RvT6IZTVcA`, last 20 s `10:02:21`–`10:22:21`, `startMs: 602700`, `durationMs: 20000`, reload-verified): `YqCWYlv_LCY` (*Benjamin Franklin's Kite Experiment Explained*, lower-left) + `Subscribe` (`History of Science`, lower-right).
   - Two Info Cards (both verified public HOS videos, reload-verified via `list_creator_info_cards` & screenshot):
     - `3773085518222243763.PZO2oYYhAcE`: `frP_YrNShsU` (*How Did We Discover X-rays?*) at `2:08` (`teaserStartMs: 128008`).
     - `3773085518222243608.PZO2oYYhAcE`: `YqCWYlv_LCY` (*Benjamin Franklin's Kite Experiment Explained*) at `5:35` (`teaserStartMs: 335034`).
   - Thumbnail-only Test & Compare (no title arms, reload-verified, registered as OWB `THUMB_LEDGER.json` row `T075`):
     - `experimentId: 1`, `state: CREATOR_EXPERIMENT_STATE_INITIALIZED`, `armCount: CREATOR_EXPERIMENT_ARM_COUNT_2`, `hasThumbnails: true`, `hasTitles: false`, `NOT_PUBLIC`.
     - Arm 1: `hos_128_thumb_A_wasted_as_heat_v01.jpg` (`WASTED AS / HEAT`, `c0bdc655...`).
     - Arm 2: `hos_128_thumb_C_high_voltage_v01.jpg` (`HIGH / VOLTAGE`, `f51c21ea...`). Arm 3 empty.
5. **Atomic schedule swap (after Step 4 hard-reload verification):**
   - `7RvT6IZTVcA`: Private scheduled `2027-01-07T18:00:00Z` -> **Private unscheduled (`publishAt: null`)**; never deleted, its `experimentId: 1` test left untouched.
   - `PZO2oYYhAcE`: Private unscheduled (`publishAt: null`) -> **Private scheduled `2027-01-07T18:00:00Z`** (Thu 7 Jan 2027 18:00 London, `scheduledTimeSeconds: 1799344800`, Premiere off).
   - Channel-wide Data API slot check (`API_READBACK_J7596.json`): `PZO2oYYhAcE` is the **sole** video in the `2027-01-07T18:00:00Z` slot.

## Receipts & Follow-ups for Chief

- Sanitized receipts: `11_Upload-Package/API_READBACK_J7596.json`, `11_Upload-Package/STUDIO_READBACK_J7596.json`, `11_Upload-Package/PACKAGE_UPLOAD_RESULT_2026-12-31T17-53-21-248Z.json`.
- Screenshots stored off-git on NAS: `11_Upload-Package/J7596-evidence/` (18 PNGs with SHA-256 hashes in `STUDIO_READBACK_J7596.json`).
- Buffer: 0 posts existed for `7RvT6IZTVcA` (longs are never cross-posted via Buffer).
- **Chief follow-up retargeting needed:** Existing queued jobs `J7579` (post-Public pinned comment), `J7587` (7 Jan 18:10Z test start check), and `J7588` (provisional 21 Jan 18:10Z 14-day test readback) still name `7RvT6IZTVcA` / `T073` and should be retargeted by Chief to `PZO2oYYhAcE` / `T075` (lane check `J6895` already points at active `UPLOADS.json` ID).
- `releasePass` remains `false` and `scheduled` remains `doing` pending elected Chief review and merge of the HOS and orbit-with-ben PRs.
