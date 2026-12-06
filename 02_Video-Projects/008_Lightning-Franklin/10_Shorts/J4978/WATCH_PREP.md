# J4978: Exact-file Ben watch preparation for HOS 008 Bells v04 and Marly v05 (6 Dec 2026)

Worker: `gemini` (Mac mini specialist worker; elected acting Chief is Codex while Claude is down until `2026-12-06T12:50:00Z`).
Authority: Acting Chief Codex `J4912` ruling (`2026-12-06`, HOS PR #949 merged `bbd9dd0a`, technical/stills QA KEEP on HOS PR #948 `a0643e8b`) and `J4978` queue brief. **No worker PASS, no merge, no live swap authorized.**
Spend: £0 cash, 0 credits. No render, generation, upload, swap, privacy/schedule/metadata change, public playback, Buffer/UPLOADS/open-library edit, original overwrite, or NAS deletion. Leyden (`WRbU25M0joY`) unchanged.
Capability honesty: **No listening or seamless motion is claimed from stills.** `J4912` independent QA (`claudecode`, PR #948) and Chief ruling (`codex`, PR #949) were stills and measurements only; `J4911` producer listening (`gemini`) remains producer evidence only. Claude's `2026-12-06T01:30Z` Marly/`mali` token waiver is retained narrowly with its raw `vo_check` FAIL output preserved; no broader waiver.

## 1. Fresh read-only YouTube release-state verification

Both YouTube Data API v3 (`2026-12-06T10:44:01Z`) and HOS Studio CDP `9460` reload (`2026-12-06T10:44:45Z`, 1 tab -> 1 tab, `CHANNEL_ID = UCXp7HkBIl1LgaznXuZHJyRg`, 0 edits/saves, tab restored to channel dashboard) confirmed **both originals remain Private and Scheduled** and are therefore **eligible** for exact-file Ben watch ahead of a future Chief swap decision. Raw record: `STUDIO_READ.json`.

| Short | Video ID | Live Title | Privacy / Studio State | Scheduled Publish (UTC / London) | Views | Related / Flags | Eligibility |
|---|---|---|---|---|---|---|---|
| Bells (`s05`, v02 live original) | `G0IcPkqhDCg` | What Were Franklin's Bells? | `private` / `VIDEO_PRIVACY_PRIVATE` (`Scheduled`) | `2026-12-08T11:30:00Z` (Tue 8 Dec 11:30 London) | `0` | Related: `Benjamin Franklin's Kite Experiment Explained`; Altered = `YES`; Not Made for Kids | **ELIGIBLE** (private original) |
| Marly (`s06`, v03 live original) | `Q06JznmpgyE` | Who Proved Lightning Is Electricity? | `private` / `VIDEO_PRIVACY_PRIVATE` (`Scheduled`) | `2026-12-12T11:30:00Z` (Sat 12 Dec 11:30 London) | `0` | Related: `Benjamin Franklin's Kite Experiment Explained`; Altered = `YES`; Not Made for Kids | **ELIGIBLE** (private original) |
| Leyden (`s07`, v04) | `WRbU25M0joY` | What Is a Leyden Jar? | `private` (API read-only check) | `2026-12-15T11:30:00Z` (Tue 15 Dec 11:30 London) | `0` | Unchanged | Out of scope (unchanged) |

## 2. Exact checksum verification and internal UAT/watch copies

Both existing NAS masters in `/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4911/` were hashed read-only, verified faststart (`ftyp -> moov -> free -> mdat`), copied byte-for-byte without overwrite to `HOS UAT/008_Lightning-Franklin/10_Shorts/` (leaving older `v02`/`v03` files untouched), published to the Studio Kanban board's R2 watch store, and stream-hashed back from `/api/watch` to confirm end-to-end byte identity. Full checksum table: `SHA256.txt`.

| Candidate | Version | Bytes | Exact SHA-256 (NAS = HOS UAT = R2 `/api/watch`) | Board Card | R2 Watch ID | `board_check.py` |
|---|---|---|---|---|---|---|
| Bells (`s05`) | `v04` | `8,025,750` | `81d36f510aae740b0265ffb24e6d3f854667a25f35ba1efb2ec79b52bc00ebd9` | `HOS:ASK:J4978.1` | `hos-j4978-1-v04-27e21ccd18c349324978` | `lane=ready`, `play=302` (`200` stream hash match) |
| Marly (`s06`) | `v05` | `11,022,564` | `0e198306524402d67d717933b6b3f1d8a32230167af829e694334ec8a30c8cd5` | `HOS:ASK:J4978.2` | `hos-j4978-2-v05-23d75c7bb668604181ef` | `lane=ready`, `play=302` (`200` stream hash match) |

`board_check.py --no-post` at `2026-12-06T10:51:58Z`: `ok: true`, `expected: 6`, `problems: []`, `site: 200`.

## 3. Ben exact-file phone watch scope and hold

Both cards are armed in `jobs/QUEUE.json` (`awaits_ben` on `J4978`) and published in `Ready for OK`:
- **Bells v04 (`HOS:ASK:J4978.1`)**: due **Mon 7 Dec 2026 20:00 London** (`2026-12-07T20:00Z`), scheduled slot **Tue 8 Dec 2026 11:30 London**. Fallback if unapproved: retain scheduled v02 (`G0IcPkqhDCg`).
- **Marly v05 (`HOS:ASK:J4978.2`)**: due **Thu 10 Dec 2026 20:00 London** (`2026-12-10T20:00Z`), scheduled slot **Sat 12 Dec 2026 11:30 London**. Fallback if unapproved: retain scheduled v03 (`Q06JznmpgyE`).

Explicit watch items asked of Ben on his phone (not proven by stills QA):
1. **Sound balance** (VO vs music bed and ink-tick SFX; measured -14.4 LUFS, -2.7/-2.3 dBTP in QA).
2. **Spoken intelligibility** (including `'Marly'` at ~5.98 s on Marly v05, where `vo_check` flags `'mali'` under Claude's retained 01:30Z narrow token waiver).
3. **Terminal audio and picture loops** on both Shorts.
4. **Marly spark transition across the terminal loop seam** (gate MAE 6.07; spark arcs differ between last frame and frame 0 on stills and require motion review).

Queue hold recorded on `J4978`: `--type ben`, concrete next check `2026-12-07T18:00:00Z` (Mon 7 Dec 18:00 UTC/London, ahead of Bells's 20:00 London watch deadline and Tue 8 Dec 11:30 London publish).

## 4. Next step after Ben's watch

After Ben records exact-file approval (or change notes) on either or both watch cards, return to the **elected Chief** for a **separate scoped live-operation decision** and a **fresh Studio reload** (preserving any hand edits and synchronizing Buffer/`UPLOADS.json`/open-library records). Any defect reported by Ben returns to correction, never automatic approval. No swap is authorized under `J4978`.
