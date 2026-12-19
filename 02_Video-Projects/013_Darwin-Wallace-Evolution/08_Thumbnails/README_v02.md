# HOS 013 — long thumbnails A v02 + C v02 (J6389)

Built to the Chief decision `orbit-with-ben 05_Analytics/tests/panels/hos-013-darwin-thumbs/DECISION.md` (J6308). B is dropped. Test plan: 2-arm thumbnail-only Test & Compare at upload, A v02 launch/default, C v02 as B.

- **Spend:** £0 cash, 0 Flow credits (9980 → 9980; 3 guarded Nano Banana 2.1 16:9 x1 High stills, J6361 v03 guarded driver). No upload, no Studio change.
- **Masters and sheets (NAS):** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/08_Thumbnails/Selected/` (`*_v02*`), plates in `_assets_v02/`. SHA-256s in `THUMBS_INDEX_v02.json` (mirrored on NAS).

| Arm | Words (cream / **gold**) | What changed | Master SHA-256 |
|---|---|---|---|
| A v02 | `BREAK` / **`THE SEAL?`** | v01 plate re-rendered by Flow with the v01 plate attached and one change: the Explorer is ~0.57 of frame height (v01 0.674), standing well left of the packet. Words, lettering box, scrim, seal and grade identical to v01. | `008d49fd3dad0a1bd184f4917776bd8d9c6ad51cc70721b016cfa86960c2c53b` |
| C v02 | `DON'T` / **`OPEN IT`** | Drawer shut, brass padlock locked through a hasp (no key), a sealed ribbon-tied bundle (the 1844 essay) on the desk top. No tree, no year. Same room, house band and font. | `8a2f60eaf5b46f3a7604c4433d9ab2b4c8f5bd54a9fc153ba6a44ae40842b344` |

C plate01 was rejected (Explorer ~0.85 of frame height filling the lettering band, flatter 2D look); plate02 used A plate02 as the room/Explorer reference. Plate01 stays on the NAS.

## Checks (maker self-check; the non-maker 168 px check is J6390)

- `thumb_preview.py long` run for each arm and for both together (`hos_013_thumbs_v02_preview_AC.jpg`). The brief asked for `--score`, but no `thumb_preview.py` in HOS, OWB or WW2 has a `--score` option, so the score below is by hand from the sheet.
- `style_sheet.py long` vs live HOS 001–004 (`hos_013_thumbs_v02_family_AC.jpg`); 8:35 badge sheet (`hos_013_thumbs_v02_badge_835_168_AC.jpg`).
- Layout: `clearOfHero`, `clearOfExplorer`, `clearOfBadge` all True for both.

| Check | A v02 | C v02 |
|---|---|---|
| HOOK (concrete dare, no title words) | PASS | PASS |
| BAND (lettering in the dark upper-left band, clear of hero, Explorer, badge) | PASS | PASS |
| PHONE (168×94: both lines readable, one subject reads) | PASS: seal packet reads | PASS: padlock + ribbon bundle read; the bundle is smaller than A's packet |
| Explorer ~0.55 of frame height | 0.57 | 0.57 |
