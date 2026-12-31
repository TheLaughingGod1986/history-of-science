# J7578 — HOS 128 Studio finish on `7RvT6IZTVcA` (31 December 2026)

Gemini covering as specialist Studio worker. Existing upload `7RvT6IZTVcA` only; no re-upload, no file swap (not v09 either), and no change to the approved title, description, tags, privacy (`private`), or schedule (`2027-01-07T18:00:00Z`, Thu 7 Jan 2027 18:00 London). GBP 0.

## Verified Studio & Data API finish (hard-reload readback `2026-12-31T16:18:44Z`)

1. **Altered / synthetic content & Studio details:**
   - Altered or synthetic content: **Yes** (`VIDEO_HAS_ALTERED_CONTENT_YES`; Data API omits `containsSyntheticMedia`, confirmed Yes in Studio and screenshot `ai_paid_audience.png`).
   - Audience: **No, it's not Made for Kids** (`VIDEO_MADE_FOR_KIDS_NOT_MFK`, age restriction none).
   - Paid promotion: **No** (`VIDEO_PAID_PRODUCT_PLACEMENT_NO`).
   - Premiere: **Off**; Visibility: **Private**, scheduled `2027-01-07T18:00:00Z` (`scheduledTimeSeconds: 1799344800`).
   - Automatic places: **Off** (`creatorOptOut: true`); automatic chapters & concepts: **On**; comments **On** with **Basic** moderation (`VIDEO_COMMENT_FILTER_AUTO_MODERATE`).
   - Audio & metadata languages: **en-GB**; caption certification: **Never aired on US TV** (`VIDEO_UNCAPTIONED_REASON_NO_US_TV_CONTENT`); category: **Education** (`Concept overview`, `England`, `Key stage 4`).
   - Processing: `VIDEO_STATUS_PROCESSED` (SD + HD done), copyright prechecks done (`VIDEO_COPYRIGHT_SUMMARY_STATUS_NO_CLAIMS_FOUND`, 0 claims).
2. **v07 vs v08 timing verification & en-GB captions upload:**
   - Timing check before upload: `hos128_cut_v07_with_music.mp4` and `hos128_cut_v08_with_music.mp4` match identically (`622.714000 s` format/audio duration, `622.700000 s` video duration, `18681` video frames @ 30 fps, `29191` audio frames, AAC stream MD5 `1d69715d40e2ed7c0b3d4cb02a87ab00`, decoded audio SHA-256 `b83a8029e816d05af30f6fb3119df9f498424cc84329cea732eb5a4ef71a88c6`).
   - Source: `11_Upload-Package/Captions/hos128_cut_v07.en-GB.srt` (`SHA-256 d5d516eea7df13ef2a2d4e4ff575c38fb95a211ba7c80336928fa4685a1f7d4e`).
   - Data API readback: track `AUieDaaaizHo0WU9I5epm_cfFQHRDNaJj7zEEolE2Be1Yn3y`, `language: en-GB`, `trackKind: standard`, `status: serving`, `isDraft: false`, `isAutoSynced: false`, `contentDetails.caption: "true"`. Existing `en` ASR track (`AUieDaY5PF88LLGjpTP2-QSy41LXRhNCIXxQ6aG63hbch-mRWiE`) preserved separately.
3. **End screen (last 20 s, `10:02:21`–`10:22:21`, `startMs: 602700`, `durationMs: 20000`):**
   - `8899390443998947855`: fixed public HOS video `YqCWYlv_LCY` (*Benjamin Franklin's Kite Experiment Explained*), lower-left (`left: 0.022807017`, `top: 0.52492213`, `width: 0.322807`).
   - `8899390443998946798`: `Subscribe` (`History of Science`), lower-right (`left: 0.822807`, `top: 0.5490654`, `width: 0.15438597`).
   - Follows `STUDIO_PLAYBOOK.md` §9 (*one related long + Subscribe, clear of the cream card's words*; `studio/RULES.md` does not ask for two). Visually verified clear of `History of Science / DISCOVERY. WONDER. PROOF.` on the cream end card and confirmed persisted after hard reload (`end_screen_cream_check.png`, `end_screen_reloaded.png`).
4. **Two Info Cards (both verified public HOS videos, after 1:00, matched to spoken handoffs, reload-verified):**
   - Card `16753235717687785559` (`16753235717687785559.7RvT6IZTVcA`): `frP_YrNShsU` (*How Did We Discover X-rays?*) at `2:08` (`teaserStartMs: 128008`), aligned to *"Because it reverses direction repeatedly, its shifting magnetic field induces a new voltage in a neighboring coil with no moving parts."*
   - Card `16753235717687786186` (`16753235717687786186.7RvT6IZTVcA`): `YqCWYlv_LCY` (*Benjamin Franklin's Kite Experiment Explained*) at `5:35` (`teaserStartMs: 335034`), aligned to *"Overhead high-voltage lines truly were poorly insulated back then, and the great blizzard of March eighteen eighty-eight tore tangled wires down across New York."*
5. **Thumbnail-only Test & Compare (no title arms, reload-verified):**
   - `experimentId: 1`, `state: CREATOR_EXPERIMENT_STATE_INITIALIZED`, `armCount: CREATOR_EXPERIMENT_ARM_COUNT_2`, `hasThumbnails: true`, `hasTitles: false`, `ineligibilityReasons: [CREATOR_EXPERIMENT_INELIGIBILITY_REASON_TYPE_NOT_PUBLIC]` (armed and waiting for Public launch on 7 Jan 2027 18:00Z).
   - Arm 1: `hos_128_thumb_A_wasted_as_heat_v01.jpg` (`WASTED AS / HEAT`, `SHA-256 c0bdc655fe0e2e7e6362fadc9fb0855bb53d624b900b082c0cafd2e9a857ac8a`).
   - Arm 2: `hos_128_thumb_C_high_voltage_v01.jpg` (`HIGH / VOLTAGE`, `SHA-256 f51c21ea1e5ff29a4f6c22ae69a29fe899a947b561fd54d60bd4485bbc8b684e`).
   - Arm 3 left empty. Title unchanged; no title arms.

## Validation & Receipts

```text
PASS  02_Video-Projects/128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC/11_Upload-Package/PACKAGE_MANIFEST.json
PASS  long  7RvT6IZTVcA  private 2027-01-07 18:00 UK  Why Do We Use AC Instead of DC? (Edison vs Tesla)
91 videos, 0 errors.
13 status files and BOARD.json are in order
```

- Sanitized receipts: `11_Upload-Package/API_READBACK_J7578.json`, `11_Upload-Package/STUDIO_READBACK_J7578.json`.
- Screenshots stored off-git on NAS in `11_Upload-Package/J7578-evidence/` (14 PNGs with SHA-256 hashes in `STUDIO_READBACK_J7578.json`).
- Pinned comment follow-up already queued as `J7579` for post-Public execution (`>= 2027-01-07T18:10:00Z`; out of scope here, never post/pin while Private).
- `releasePass` remains `false` and `scheduled` remains `doing` pending elected Chief review and merge of this PR. No film QA or Chief PASS claimed by worker.
