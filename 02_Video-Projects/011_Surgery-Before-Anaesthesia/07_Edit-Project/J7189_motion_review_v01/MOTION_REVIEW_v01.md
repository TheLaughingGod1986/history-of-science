# J7189 Independent Moving-Video Review — HOS 011 v07 (F04, F05, F07)

**Reviewer:** Gemini (`gemini`, specialist worker on Mac mini; independent of `claudecode` producer).  
**Date:** 27 December 2026 (UTC).  
**Scope:** Chief Claude instruction on J7189 (27 Dec 04:46Z) — independent moving-video review of F04 (monument tilt and cut into P4:08b), F05 (used window `[0.00, 5.35)`), and F07 (label and credit transitions in `P4:08b`) following merged publication HOS PR #1352 (`96f52c50`, head `2f4db7a51da2adc4b423d343fe4aaca03be0dd05`).  
**Non-acceptance & boundaries:** Zero money, zero generation credits, no generation, no edits to production media, no film-stage PASS, no assembly or UAT. F01–F03 remain outside this job (existing J7185 daytime decision). **J5669 stays the full-set acceptance.**

## Input capability (demonstrated)

- **`moving_video_input`: demonstrated** via native MP4 decoding in `read_file` (`VideoOptions`, `ContentLayers=["frames"]`) on the exact NAS video files (plus a temporary scratch concatenation of `P4:08a [0, 7.06)` + `P4:08b [0, 5.30)` to watch the cut continuously). Recorded with `chief_relay.py capabilities --agent gemini --available moving_video_input`.
- **`audio_input`: not probed / not claimed** (all three clips carry 0 audio streams, verified by `ffprobe`).

## Summary verdicts

| Finding | Row | Timeline (s) | Source window (s) | Bound file & verified SHA-256 | Verdict | Key times / notes |
|---|---|---|---|---|---|---|
| **F04** | `P4:08a` | `328.52–335.58` | `[0.00, 7.06)` | `P4_08a_arch_ether_monument_moulton_v07.mp4`<br>`9abd20d1bfba2ab5ad9d428d10ff902efc1d460b07a590e70652942b4f3f9269` | **KEEP** | Smooth sub-pixel tilt across `0.00–7.06 s` (212 distinct frames, 30 fps); clean archival-wide → modern-detail cut into `P4:08b` at `7.06 s` (`335.58 s`). |
| **F05** | `P4:07a` | `319.98–325.33` | `[0.00, 5.35)` | `P4_07a_lite8s_t01_crop1080x608_v07_silent.mp4`<br>`019d04e9655d6df3adbb663860346aafe54d9dccc604c9e1ad9256165943eae2` | **FIX** | Old `f128` lower-right paper spot is cropped out, **but a visible chromatic glitch pops onto the foreground desk at `5.000–5.250 s` (`f120–f126`, timeline `324.98–325.23 s`)**: bright blue-and-red snap at `f120` (`5.000 s`), bright crimson flash at `f121` (`5.042 s`), persisting as a dark maroon blotch through `f126` (`5.250 s`) before fading out on `f127–f128`. |
| **F07** | `P4:08b_arch_ether_monument` | `335.58–340.88` | `[0.00, 5.30)` | `P4_08b_arch_ether_monument_labelfix_v01.mp4`<br>`affe88815ce12c6ad24c9a6f405fa909717ac8b3e39abf7ab802c7345112834a` | **KEEP** | `MONUMENT` (`3.36–4.86 s`, timeline `338.94–340.44 s`) sits cleanly in the dark paper below the cream mat with zero border collision; strict mutual exclusion with the bottom-left credit at both `3.36 s` and `4.86 s`; continuous 30 fps drift across all 159 frames. |

---

## Detailed findings

### 1. F04 (`P4:08a`) — **KEEP**

- **File verified on NAS:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J7177_repairs_v07/P4_08a_arch_ether_monument_moulton_v07.mp4` (`872,568` bytes, `1920×1080`, `30/1` fps, `212` frames, `7.066667 s`, `0` audio streams, SHA-256 `9abd20d1bfba2ab5ad9d428d10ff902efc1d460b07a590e70652942b4f3f9269` matches `BINDING_MANIFEST_v07.json`).
- **Watched in motion:**
  - `0.000–7.067 s` at `6 fps` medium + `0.000–1.000 s` at `4 fps` high.
  - Review-only concat (`P4:08a [0.00, 7.06)` → `P4:08b [0.00, 5.30)`) watched across `6.000–8.200 s` at `12 fps` medium and `6.850–7.300 s` at `24 fps` high (`334.52–336.72 s` timeline, cut at `335.58 s`).
- **Motion & framing (`0.00–7.06 s` / timeline `328.52–335.58 s`):**
  - The float-window downward tilt is completely smooth and even with no stepping, shudder, or wobble (`212` distinct frames; inter-frame interior MAD `1.463–2.001`, `0` zero-diff frames).
  - The entire real Ether Monument (Good Samaritan sculpture group at top, Gothic arches/shaft, granite fountain basin, period park visitors) remains inside the cream mat on every frame.
  - Bottom-left credit (`Ether Monument, Boston Public Garden. John S. Moulton, c.1865-90. NYPL / Public domain`) is crisp, well-spaced, properly hyphenated (`1865-90`, no missing glyph gap), and never collides with any label.
- **Cut into `P4:08b` (`7.06 s` / timeline `335.58 s`):**
  - Hard cut lands cleanly on `335.58 s` from the sepia 19th-century wide establishing stereoview (`909×900` mat) to the modern colour close-up (`DSC04197`, `1760×900` mat) starting on the exact same top sculpture group.
  - Motion direction matches across the cut (gentle downward tilt → downward tilt), and the credit swaps cleanly at the exact same baseline (`335.58 s`) with no overlap or double-text frame.
  - **Non-blocking note:** The sepia-to-vivid-blue-sky palette shift and narrow-to-wide mat expansion at `335.58 s` are abrupt by nature of pairing a 19th-century stereoview with a modern daylight photograph, but read clearly as a deliberate "historic full view → modern detail" cut.

### 2. F05 (`P4:07a`) — **FIX**

- **File verified on NAS:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J7177_repairs_v07/P4_07a_lite8s_t01_crop1080x608_v07_silent.mp4` (`10,980,512` bytes, `1920×1080`, `24/1` fps, `192` frames, `8.000000 s`, `0` audio streams, SHA-256 `019d04e9655d6df3adbb663860346aafe54d9dccc604c9e1ad9256165943eae2` matches `BINDING_MANIFEST_v07.json`).
- **Watched in motion:**
  - Full used window `0.000–5.350 s` at `8 fps` medium.
  - Every native 24 fps frame of `4.700–5.375 s` (`f113–f128`) at `24 fps` high.
- **What is clean (`0.000–4.958 s`, `f0–f119`, timeline `319.98–324.94 s`):**
  - The original `f128` lower-right paper magenta spot (`x 1090–1104, y 611–623` native) is completely removed by the `1080:608:4:112` crop.
  - Camera push/drift over the leather-bound volumes, tied briefs, folded newspapers, and loose sheets is smooth and sharp across `0.00–4.96 s`, with no freeze, stretch, or delogo smearing; the tightened framing still illustrates the VO line cleanly.
- **Confirmed defect (`5.000–5.250 s`, `f120–f126`, timeline `324.98–325.23 s`):**
  - Caught directly by eye on the full-frame 8 fps watch and verified frame-by-frame at 24 fps high resolution (zoom strip saved outside git at `/Volumes/MiniWork/scratch/j7189-evidence/f05_v07_f119_f128_zoom.jpg`):
    - **`4.958 s` (`f119`, timeline `324.94 s`):** clean soft dust mote over the dark wood desk just below the right newspaper stack and above the loose paper corner.
    - **`5.000 s` (`f120`, timeline `324.98 s`):** sudden **blue-and-red chromatic glitch snap** at `x=1392–1399, y=754–757` (1920×1080; peak blue RGB `(46, 35, 64)` / `(39, 31, 61)` vs local 40×40 brown wood median `(63, 35, 25)`).
    - **`5.042 s` (`f121`, timeline `325.02 s`):** flashes **bright crimson red with a hot specular core** at `x=1392–1399, y=754–757` (peak RGB `(108, 13, 4)` vs local median `(62, 34, 23)`; `18 px` with `(r+b)/2 - g > 40`, `14 px` bright red).
    - **`5.083–5.250 s` (`f122–f126`, timeline `325.06–325.23 s`):** settles into a persistent dark reddish-maroon blotch stuck on the wood edge, fading out on `f127–f128` (`5.292–5.333 s`).
  - **Why `CHECKS_v07.json` missed it:** The glitch already existed in the uncropped original (`ORIG f120 max(b-g)=26`, `f121 max(r-g)=91`, `max((r+b)/2-g)=50.5`), was enlarged `1.778×` by the crop, and stayed under the single-metric magenta threshold `(r+b)/2 - g > 60` calibrated for the brighter `f128` paper spot.
  - **Constraint for remediation (Chief / J5669):** Clean continuous span on this take is `0.000–4.958 s` (`f0–f119`), `0.39 s` short of the locked `5.35 s` duration (`319.98–325.33 s`). A simple forward window shift on the same clip is blocked by the larger `f149` (`6.21 s`, 119 px) magenta artifact documented in `CHECKS_v07.json`, and the `f120–f128` spot sits near center-right foreground (`x≈1395, y≈755`), not crop-avoidable. Routing back to Chief / J5669 for remediation choice (no generation or spend authorised here).

### 3. F07 (`P4:08b_arch_ether_monument`) — **KEEP**

- **File verified on NAS:** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J7177_repairs_v01/P4_08b_arch_ether_monument_labelfix_v01.mp4` (`3,882,330` bytes, `1920×1080`, `30/1` fps, `159` frames, `5.300000 s`, `0` audio streams, SHA-256 `affe88815ce12c6ad24c9a6f405fa909717ac8b3e39abf7ab802c7345112834a` matches `BINDING_MANIFEST_v07.json` and `OVERLAY_CUE_SCHEDULE_v07_j7177.json`).
- **Watched in motion:**
  - Full clip `0.000–5.300 s` at `8 fps` medium + `0.000–1.200 s` at `12 fps` high.
  - Transition 1 (`3.150–3.650 s`, around `3.36 s` credit→label swap) at `24 fps` high.
  - Transition 2 (`4.650–5.300 s`, around `4.86 s` label→credit return through end) at `24 fps` high.
- **Label, credit & motion:**
  - **Border clearance:** `MONUMENT` (`3.36–4.86 s`, timeline `338.94–340.44 s`) sits cleanly centered on the dark brown paper margin (`y=970–1013`), `8 px` clear below the cream mat bottom (`y=962`), completely resolving J5669 F07. Crisp white Didot italic, immediately legible.
  - **One text element at a time:**
    - `0.000–3.333 s` (`f0–f100`, timeline `335.58–338.94 s`): bottom-left credit `Ether Monument (1868), Boston Public Garden / CC0` only.
    - `3.367–4.833 s` (`f101–f145`, timeline `338.94–340.44 s`): `MONUMENT` only.
    - `4.867–5.267 s` (`f146–f158`, timeline `340.44–340.88 s`): bottom-left credit only.
    - Zero overlap, zero ghosting, zero flicker at either transition.
  - **Motion:** Continuous downward drift from the Good Samaritan sculpture down through the carved leaf capital onto the twin red-granite columns (`159` distinct frames, `0` duplicate frames, inter-frame interior MAD `18.252–29.464`).
  - **Non-blocking polish note:** Credit and `MONUMENT` hard-swap without a fade, and the credit reappears for `0.44 s` (`4.86–5.30 s`) at the tail before `P4:09a`. This timing is inherited verbatim from preserved J2563 v08 (`5961c817`), remains compliant with one-label-at-a-time, and does not hurt readability because the same credit already held for `3.36 s` before `MONUMENT`.

## Handoff

- **Returned to J5669 & Chief:** F04 **KEEP**, F05 **FIX** (`5.000–5.250 s` / `f120–f126` / timeline `324.98–325.23 s` blue-red chromatic glitch on desk, fading on `f127–f128`), F07 **KEEP**.
- J5669 remains the full-set independent acceptance (with F01–F03 still in J7185 and F05 now requiring remediation before acceptance).
- No film-stage PASS, assembly, UAT, generation, or spend performed.
