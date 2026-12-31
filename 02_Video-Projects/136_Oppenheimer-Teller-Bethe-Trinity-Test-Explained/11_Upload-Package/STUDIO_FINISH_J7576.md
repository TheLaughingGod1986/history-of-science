# J7576 — HOS 136 Studio finish on `oTzsw6RhEC8` (31 December 2026)

Gemini covering as specialist Studio worker. Existing upload `oTzsw6RhEC8` only; no re-upload, no file swap, and no change to the approved title, description, tags, privacy (`private`), or schedule (`2027-01-14T18:00:00Z`, Thu 14 Jan 2027 18:00 London). GBP 0.

## Verified Studio & Data API finish (hard-reload readback `2026-12-31T15:26:23Z`)

1. **Altered / synthetic content & Studio details:**
   - Altered or synthetic content: **Yes** (`VIDEO_HAS_ALTERED_CONTENT_YES`; Data API omits `containsSyntheticMedia`, confirmed Yes in Studio and screenshot `ai_paid_audience.png`).
   - Audience: **No, it's not Made for Kids** (`VIDEO_MADE_FOR_KIDS_NOT_MFK`, age restriction none).
   - Paid promotion: **No** (`VIDEO_PAID_PRODUCT_PLACEMENT_NO`).
   - Premiere: **Off**; Visibility: **Private**, scheduled `2027-01-14T18:00:00Z` (`scheduledTimeSeconds: 1799949600`).
   - Automatic places: **Off** (`creatorOptOut: true`); automatic chapters & concepts: **On**; comments **On** with **Basic** moderation (`VIDEO_COMMENT_FILTER_AUTO_MODERATE`).
   - Audio & metadata languages: **en-GB**; caption certification: **Never aired on US TV** (`VIDEO_UNCAPTIONED_REASON_NO_US_TV_CONTENT`); category: **Education** (`Concept overview`, `England`, `Key stage 4`).
   - Processing: `VIDEO_STATUS_PROCESSED` (SD + HD done), copyright prechecks done (`VIDEO_COPYRIGHT_SUMMARY_STATUS_NO_CLAIMS_FOUND`, 0 claims).
2. **en-GB captions uploaded & verified:**
   - Source: `11_Upload-Package/Captions/hos136_cut_v07.en-GB.srt` (`SHA-256 8fdc366a58c0c2fe857cde09d45d0a13e05326b9bae48bcab1281b01c27857fd`).
   - Data API readback: track `AUieDaaGVTzJKVbm7cR-R2BzV5JFBrhWGH6EAplcNTdiLwON`, `language: en-GB`, `trackKind: standard`, `status: serving`, `isDraft: false`, `isAutoSynced: false`, `contentDetails.caption: "true"`. Existing `en` ASR track (`AUieDaYS_T9ZCthKm5SOchN6hRyCM1st9rr-jHsCAaJp-hYtVmQ`) preserved separately.
3. **End screen (last 20 s, `8:58:18`–`9:18:18`, `startMs: 538600`, `durationMs: 20000`):**
   - `6304562029355511085`: fixed public HOS video `GHZDsiH7L7A` (*What's Inside an Atom? Mostly Empty Space*), top-left.
   - `6304562029355508200`: fixed public HOS video `frP_YrNShsU` (*How Did We Discover X-rays?*), top-right.
   - `6304562029355509411`: `Subscribe` (`History of Science`), lower-left.
   - Visually checked at `9:16:29` on the cream end card (`History of Science / DISCOVERY. WONDER. PROOF.` completely unobstructed) and confirmed persisted after hard reload (`end_screen_reloaded.png`).
4. **Two Info Cards (both public HOS videos, after 1:00, matched to spoken handoffs, reload-verified):**
   - Card `8388279766290872965`: `frP_YrNShsU` (*How Did We Discover X-rays?*) at `2:01` (`teaserStartMs: 121010`), aligned to *"free electrons whip past charged nuclei and violently brake, pouring out X-rays and light"*.
   - Card `8388279766290871656`: `GHZDsiH7L7A` (*What's Inside an Atom? Mostly Empty Space*) at `3:11` (`teaserStartMs: 191029`), aligned to *"sibling isotope: plutonium-two-forty ... spontaneous fission ... flooding the metal with stray neutrons"*.
5. **Thumbnail-only Test & Compare (no title arms, reload-verified):**
   - `experimentId: 1`, `state: CREATOR_EXPERIMENT_STATE_INITIALIZED`, `armCount: CREATOR_EXPERIMENT_ARM_COUNT_2`, `hasThumbnails: true`, `hasTitles: false`, `ineligibilityReasons: [NOT_PUBLIC]` (armed and waiting for Public launch on 14 Jan 2027 18:00Z).
   - Arm 1: `hos_136_thumb_A_air_on_fire_v01.jpg` (`AIR ON FIRE?`, `SHA-256 391bdeb16cec32c4df3ec121e206dbad2f8e9fb9ea69a2749b014e982ccca347`).
   - Arm 2: `hos_136_thumb_B_measured_by_paper_v01.jpg` (`MEASURED BY PAPER`, `SHA-256 e3cef24088a8bff6f915da9915cd9228b50a5c16c1cd73c283dd4606a36d2663`).
   - Arm 3 left empty. Title unchanged; no title test.

## Validation & Receipts

```text
PASS  02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained/11_Upload-Package/PACKAGE_MANIFEST.json
PASS  long  oTzsw6RhEC8  private 2027-01-14 18:00 UK  Trinity Test Explained: Could It Ignite the Sky?
91 videos, 0 errors.
```

- Sanitized receipts: `11_Upload-Package/API_READBACK_J7576.json`, `11_Upload-Package/STUDIO_READBACK_J7576.json`.
- Screenshots stored off-git on NAS in `11_Upload-Package/J7576-evidence/` (13 PNGs with SHA-256 hashes in `STUDIO_READBACK_J7576.json`).
- Pinned comment follow-up queued as `J7577` for post-Public execution (`>= 2027-01-14T18:10:00Z`; never post/pin while Private).
- `releasePass` remains `false` and `scheduled` remains `doing` pending elected Chief review and merge of this PR. No film QA or Chief PASS claimed by worker.
