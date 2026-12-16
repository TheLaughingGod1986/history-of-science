# J6206 — Read-only Flow activity and virtual-gallery coverage observation (HOS 011)

Gemini (`gemini`, specialist worker — not elected Chief), 16 December 2026. Commissioned by [J6203/DECISION.md](../J6203/DECISION.md) §4 after [J6202/REVIEW.md](../J6202/REVIEW.md). **Evidence-only observation for dependent offline correction J6207; NOT execution approval, NOT a rebind, and NOT a pass of any film stage.**

## Executive verdict for J6207

1. **Mounted virtual-gallery tiles do NOT cover the project (empirically confirmed).** On live Flow project `50cd9bba-f890-4aaa-b37d-b7129beda0d3`, `flow-grid-tile-container` at `scrollTop = 0` mounts only **33 of 84** unique tiles (**60.7% unmounted**). Scrolling to the bottom (`scrollTop = 6557 px`) unmounts **all 33** top tiles (`overlap = 0`, 28 bottom tiles mounted).
2. **No authoritative whole-project coverage or activity signal was found in the DOM (and network RPCs are obfuscated).** Zero DOM total-count, `aria-rowcount`, `data-total-count`, `data-index`, or end-of-list sentinel attributes exist; filter pills (`All media`, `Images`, `Characters`, `Scenes`, `Uploads`) display no counts; the real scrollable container's `scrollHeight` grows dynamically during scroll (`6925 -> 7497 px`) as Angular CDK measures variable-height rows; Flow's 21 initial-load API calls use Google's obfuscated positional-array `batchexecute` RPCs (0 calls during scroll).
3. **In-flight generation DOM markup: `NOT OBSERVED`.** No naturally occurring in-flight generation existed during observation, and none was started. **This idle-only observation cannot prove the in-flight DOM shape and cannot authorize execution.**
4. **Loaded/unloaded/error `VIDEO` tile DOM states: `NOT OBSERVED`.** Across both full virtual-scroll passes (84 unique tiles, 100% agreement), this project contained **84 `IMG` tiles and 0 `VIDEO` elements** (inside or outside `flow-grid-tile-container`).
5. **Implication for J6207:** Per J6203 and J6207, because neither mounted-tile reads nor virtual-scroll DOM traversal alone establishes authoritative whole-project completeness/inactivity — and neither in-flight markup nor `VIDEO` readiness was observed live — the offline correction MUST remain **disabled and fail-closed** (treating unproved project coverage/activity as `unknown` -> STOP, never `inactive` from stable mounted IDs, and rejecting unready/error/no-source `VIDEO` fail-closed).

## Safety, lock, ledger, and holds verification (`LOCKED_CHECK.json`)

- **Shared writer lock:** Acquired `~/_desk/state/flow/shared/writer.lock` non-blocking (`fcntl.LOCK_EX | fcntl.LOCK_NB`, identical lock file to `SharedFlowAccounting`) at `2026-12-16T22:50:31.311846+00:00` and released at `2026-12-16T22:50:46.605561+00:00` (**15.294 s** total hold).
- **Ledger byte-identical:** `~/_desk/state/flow/shared/account.jsonl` SHA-256 before and after = `c245e1aedd5fb28273fb80deb0f4d44086ac61ee2a3a9b79bf0b9239bfb2597a` (`220130` bytes, `801` events, `pending=false`, `active_reservations=[]`).
- **Browser & tab reuse:** Identified the single existing `flow.google.com` tab on CDP `:9222` via OWB `scripts/cdp_tabs.py` (`page_tabs` + `site`). Playwright `connect_over_cdp` timed out at 15 s on Chrome `158.0.8127.109` (34 targets including unrelated tabs/browser UI); attaching directly to the single `cdp_tabs`-selected Flow page WebSocket succeeded immediately with zero new tabs opened and zero interference with other tabs. The tab started on `https://flow.google.com/` (idle, 0 tiles/busy markers), navigated read-only to `https://flow.google.com/project/50cd9bba-f890-4aaa-b37d-b7129beda0d3`, performed two top reads and two virtual-scroll passes, restored `scrollTop = 0`, and disconnected without closing Chrome.
- **Strictly read-only:** Zero adapter imports/invocations, zero clicks, zero typing, zero attachments/clears, zero Create, zero reload of an active generation, zero account changes, 0 credits, GBP 0, zero NAS/art writes.
- **Holds and pins preserved:** `J6195` stays held; `J6180/REVOCATION.json` (`REVOKED_NO_REPLACEMENT`, revoked armed hash `a470244a1eeeca909b75420512ab2e4fffe7bfcc34c5719895216977e95c4713`) unchanged; `J6115` permanently STOP-held; all `18` `J6158_S1_v03` hashes verified intact; `J6158_S1_EXEC`, art, locked VO, source window, uploads, schedule, and budgets unchanged.

## Detailed technical observations (`OBSERVATION.json`, `FIXTURES.json`)

### 1. Virtual-gallery DOM architecture & mounted vs virtualized coverage

- **DOM chain:**
  `div.cdk-virtual-scrollable.page-container.no-header` (`overflowY: auto`, `clientHeight: 940`, `scrollHeight: 6925 -> 7497`, `scrollTop: 0 -> 6557`)
  → `div.mat-context-menu-trigger.content-container.no-header`
  → `cdk-virtual-scroll-viewport.tiles-container.cdk-virtual-scroll-orientation-vertical`
  → `div.cdk-virtual-scroll-content-wrapper` (`transform: translateY(...)`)
  → `div.virtual-scroll-container`
  → alternating `div.date-header.virtual-item-container` (`40 px`) and `div.tile-row.virtual-item-container` (`250–308 px`, 4–5 tiles/row)
  → `flow-grid-tile-container[role="group"]` → `flow-tile-container` → `flow-image-tile` → `img.image.fluid-image[data-media-id]`.
- **Top-of-gallery reads (2,000 ms apart):** Both `top_read_1` and `top_read_2` returned identical `v04_equivalent` snapshots: `container=true`, `tiles=33`, `complete_ids=33`, `incomplete=0`, `busy=0`, `failed=0`, `progressbars=0`, `aria_busy=0`.
- **Two-pass virtual-scroll traversal:** Pass 0 (10 steps) and Pass 1 (10 steps) each discovered **84 unique `[data-media-id]` tiles** with exact set agreement (`pass_0 == pass_1`, 0 symmetric difference).
  - At `scrollTop = 0`, **51 / 84 tiles (60.7%) were not mounted in the DOM**.
  - By step 8–9 at the bottom (`scrollTop = 6557`), **0 / 33** top-slice tiles remained mounted (`33 / 33` unmounted; 28 bottom tiles mounted).
- **Dynamic `scrollHeight` & absence of completeness markers:**
  - `div.cdk-virtual-scrollable.page-container.scrollHeight` expanded from `6925 px` (step 0) to `7497 px` (bottom) as variable-height rows rendered.
  - Zero elements matched `[aria-rowcount]`, `[aria-colcount]`, `[data-total-count]`, `[data-item-count]`, `[data-count]`, `[data-virtuoso-scroller]`, `[data-index]`, or `[data-row-index]`.
  - Filter controls (`flow-media-filter-bar`) showed `All media` (`aria-pressed="true"`), `Images`, `Characters`, `Scenes`, `Uploads` (`aria-pressed="false"`), plus `Search` and `Advanced filters` — none expose an item count. (Note for J6207: verifying `All media` has `aria-pressed="true"` is necessary to detect subset-filtered views, though still not sufficient for whole-project coverage.)
- **Passive network capture:** 21 Flow responses (`GET /project/<UUID>`, `manifest.json`, and 19 `POST /_/<TOKEN>/data/batchexecute` RPCs including `Zzl0ze` 815 KB, `tRARke` 45 KB, `HTrJv` 42 KB) fired during initial load (`22:50:31.53Z–22:50:33.94Z`); **0 API calls** fired during Pass 0 or Pass 1 scrolling (`22:50:38Z–22:50:46Z`). The `batchexecute` responses use obfuscated RPC IDs and positional JSON arrays rather than a documented stable API contract.

### 2. Idle markers, unsolicited modal, and header behavior

- **Idle markers:** `0` `[role=progressbar]` / `<progress>`, `0` `[aria-busy]`, `1` empty `div[aria-live="polite"]`, `0` spinner/loading/progress/queue/generating/skeleton/shimmer/pending/`data-status`/`data-state` elements.
- **Unsolicited modal:** `mat-dialog-container` containing `flow-change-log-modal` appeared on project load (`aisandbox-root` had `aria-hidden="true"`), while tiles and the header account trigger remained visible (`triggers=1, ids=1`).
- **Header visibility:** Remained `triggers=1, ids=1` throughout all scroll steps in the `2560x940` viewport (`header_hidden_while_scrolled=false`); `restore_top` verified `(1, 1)` in 3 ms. Header auto-hide was **NOT OBSERVED** at this viewport; keep `attrib.restore_top` intact for narrower viewports.

### 3. Media states (`IMG` vs `VIDEO`)

- **`IMG` elements (84 unique tiles):**
  - At settled `top_read_1` and `top_read_2`: **33 / 33** `IMG` elements were loaded (`complete=true`, `naturalWidth=1376`, `naturalHeight=768`, `loading="auto"`, `src_host="flow.google.com"`).
  - During rapid scrolling (350 ms/step in Pass 0): **49 / 84** newly mounted `IMG` elements were transiently captured on first mount with `complete=false, naturalWidth=0` while fetching/decoding (`pass0_bottom`: 27/28 loaded, 1/28 still decoding; `pass1_bottom`: 28/28 loaded). Offline/live guards that scroll must account for transient decode latency without relaxing loaded-media verification.
- **`VIDEO` elements:** **0 observed** across all 84 tiles and outside `flow-grid-tile-container` (`video_stats.total = 0`). Loaded, unloaded, and error `VIDEO` DOM states are explicitly **`NOT OBSERVED`**.

## Explicit `NOT OBSERVED` limits

1. **In-flight generation DOM / activity markers:** `NOT OBSERVED` (no naturally occurring in-flight generation; never start generation to produce evidence).
2. **Loaded / unloaded / error `VIDEO` tile states:** `NOT OBSERVED` (0 `VIDEO` elements in HOS 011 project).
3. **Authoritative whole-project completeness or activity signal (DOM or stable API):** `NOT OBSERVED / ABSENT IN DOM` (no DOM count/sentinel; obfuscated positional `batchexecute` RPCs).
4. **Header auto-hide while scrolled:** `NOT OBSERVED` at `2560x940`.

## Privacy and disk note

- Raw DOM snapshots and network payloads remain strictly private outside git under `~/_desk/J6206/private/`.
- Published files (`LOCKED_CHECK.json`, `OBSERVATION.json`, `FIXTURES.json`, `REPORT.md`) contain sanitized structural telemetry, SHA-256 12-char media-ID prefixes, and placeholder fixtures only — verified clean by `PRIVACY_AUDIT.json` (0 emails, 0 tokens/secrets, 0 signed query params, 0 raw media IDs).
- **Mini disk prerequisite:** Root `/` was below 20 GB (4.5 GiB free); existing `nas_offload.py` (PID 19533) already holds the offload lock, so no duplicate offload was started. This worktree and all temporary files use `/Volumes/MiniWork` (20 GiB free).

Nothing needs Ben.
