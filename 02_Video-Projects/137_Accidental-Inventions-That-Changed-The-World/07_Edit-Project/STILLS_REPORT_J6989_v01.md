# HOS 137 Accidental Inventions — J6989 4-Still Remint Report (`stills_v02`)

- **Job:** `J6989` (maker: `gemini`, completed `2026-12-24T10:57Z`)
- **Source ruling:** `07_Edit-Project/CHIEF_CLIP_RULING_J6901_v01.md` (HOS PR #1318, `f56050b1`)
- **Remint spec:** `remint_4_j6901_v01` (manifest extract in `07_Edit-Project/STILLS_REMINT_J6989_v01.json`)
- **Model & settings:** Google Flow `Nano Banana 2.1`, `16:9`, `x1`, `High`, `"Generating will use 0 credits"` (`1376x768`)
- **Spend:** **0 Flow credits** (`balance_before == balance_after` on all 4 rows: `8100 -> 8100`), **GBP 0 cash**. No video clips minted.
- **Guardrails:** Executed under `~/_desk/locks/studio-9222.lock` and `SharedFlowAccounting` (well clear of Claude blackout windows), 1 attachment per row (`001_how_did_we_discover_germs.jpg`, `sha256: 4dab1c5420aea0b73db7b4c4c1ba4d363498ec0920b3182b02f6ea3db8734ddc`), **0 Explorer refs**, no real person/institution names, no readable words/numbers.
- **Studio-live output directory:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World/04_Generated-Clips/stills_v02/`

## Reminted Stills (4/4 Ready — `PENDING_INDEPENDENT_REVIEW`)

| Row | Take | File | Dimensions | Bytes | SHA-256 | Flow Credits | Fix Applied |
|---|---|---|---|---:|---|---|---|
| `P1:06.3` | `t2` | `P1_06_3_t2.png` | `1376x768` | 867,577 | `1a7e36643ffb8ad294121132f4c895600534c41555e94bfc0464f2bf9ee99ef9` | `0` (`8100->8100`) | Small plain glass indicator bulb warmly LIT with bright golden filament on frame 0 beside compact epoxy pacemaker and flat spiral copper coil; clean glass, zero clocks/dials/text |
| `P3:03d.2` | `t2` | `P3_03d_2_t2.png` | `1376x768` | 965,502 | `091570bdc58805d409d8d5c7b4f428742d0faa2bc2b1cb5c567ed0e96ed589ad` | `0` (`8100->8100`) | Round spherical globe glass flask with crisp branching cracks and blank cream paper tag tied on neck matching `P3:03d.1` (`P3_03d_1_t1.png`), thin settled dust film, warm-to-cool light; strictly zero cobwebs, not conical |
| `P4:04d.2` | `t2` | `P4_04d_2_t2.png` | `1376x768` | 960,406 | `571cd70f5c36a6574236705e994f804f444a4976c75e80a18c6c8048c66c71eb` | `0` (`8100->8100`) | Strictly ONE single dark navy British police constable's custodian helmet on the wooden chair seat (bare empty backrest) beside crisp white linen hospital bed and plain glass medicine tray |
| `P5:05a.3` | `t2` | `P5_05a_3_t2.png` | `1376x768` | 1,141,872 | `30b61aea6173fe06c1a12583545f58da358601adfd7fbe8de81c08ea7f985871` | `0` (`8100->8100`) | Engineer in grey overcoat and tie holding visibly soft, heavily melted, drooping chocolate bar smeared inside plain peeled-back silver-foil/cream wrapper (zero logos/text) beside brass-and-tube radar assembly |

## Contact Sheet, Manifest & Checksum Verification

- **4-up contact sheet:** `stills_v02/sheets/sheet_remint_4rows_j6901.jpg` (`2640x492`, `sha256: f31a123774d1f70a6fcaee77d92a5f2f597e9dc65e079f17651bead638627c56`).
- **Updated NAS manifest:** `stills_v02/STILLS_MANIFEST_v02.json` (`sha256: 27ef7320fb31e7f321719e59451c7b10edad836bbe4a0a9a86ceb0ed64377a8b`).
- **Updated NAS checksums:** `stills_v02/SHA256SUMS.txt` (`sha256: c838ad23f3076c9b0cdf9f7db3aec2395deeb348a85ff47e3e588d4c47b1d267`) — `shasum -a 256 -c SHA256SUMS.txt` verified **153/153 OK, 0 failed**.
- **Runner verification:** `[VERIFY PASS] 4/4 reminted stills + sheet_remint_4rows_j6901.jpg verified (0 cr)`.

## Handoff

- **No KEEP or PASS claimed by maker (`gemini`).** All 4 rows remain `PENDING_INDEPENDENT_REVIEW` for independent non-maker QA (`J6990`, `claude`/`claudecode`), which inspects `sheets/sheet_remint_4rows_j6901.jpg` and all 4 full-res PNGs (`P3_03d_2_t2.png` side-by-side against `P3_03d_1_t1.png`) and publishes `07_Edit-Project/STILL_DECISIONS_v03.json`.
- No video clips generated in this job (`J6991` remains gated on `STILL_DECISIONS_v03.json`).
