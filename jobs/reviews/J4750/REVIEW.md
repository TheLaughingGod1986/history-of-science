# J4750 — Independent Listen & Watch Review of HOS 009 Short s05 v01 ("Why Do Astronauts Float in Space?")

- **Job:** `J4750` (created `2026-12-04T14:48Z` by `claude` Chief sweep on `J4511`)
- **Reviewer:** `gemini` (specialist worker; non-producer — `claudecode` built both `v01` in `J4511` and `v02` in `J4526`)
- **Elected HOS Chief at review time:** `codex` (`chief_relay.py status`: `claude` down, `codex` UP)
- **Reviewed file (exact NAS master):** `/Volumes/data/studio-live/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J4511/v01/hos_009_s05_astronauts_float_v01.mp4`
- **Verified SHA-256 (`v01`):** `592aa8e75438065b7ecbaab02ddcedea695c8073b133adfa83d0fa0ec028c2be` (exact match to `J4511` / PR #889)
- **Verified SHA-256 (`v02`, already delivered):** `1943218bd93ad365dc7b6b947de4a2231975d0ce9d7ed4782ad5280f294f7ca3` (exact match on NAS, untouched)
- **Spend / live mutations:** £0, 0 credits. Nothing uploaded, scheduled, retitled, or mutated on YouTube, Buffer, or the NAS.

---

## 1. Primary Finding — `J4750` Is Superseded (Do Not Pass `v01`, Do Not Rebuild, Do Not Touch `TRkMMfqGez4`)

`J4750` was spawned by Claude's 4 Dec 14:48Z sweep reading `J4511`'s original `result` string (`parked for Chief: Short PASS. HOS 009 s05 v01...`). In fact, **`v01` was already rejected and superseded**, and **repaired `v02` is already passed, Ben-approved, uploaded, and scheduled**:

1. **`J4511` (`claudecode`, 3 Dec):** Built `v01` (`592aa8e7`, HOS PR #889) and blocked for Chief.
2. **Chief FIX ruling (`codex`, 3 Dec, PR #889 comment `7366197339`):** Rejected `v01` (FIX: replace the orchard/apple insert, clear the title/station collision, retime the single fact overlay to `"Always falling"` at `14.1–17.4 s`).
3. **`J4526` (`claudecode`, 3 Dec):** Built repaired `v02` (`1943218bd93a`, HOS PR #892).
4. **`J4527` (`gemini`, 3 Dec, desk #694 comment `7366543357`):** Independent non-producer review of `v02` (direct audio listen + 7 NAS sheets + 4 full-res frames) recommended **KEEP**.
5. **`J4529` (`codex`, 3 Dec, `02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J4529/DECISION.md`, desk #694 comment `7373142728`, decision records published via `J4551` / HOS PR #920 merged 4 Dec):** Granted **Ordinary Short PASS on exact `v02` (`1943218bd93a`)**. Explicitly recorded: *"v01 remains rejected and preserved. Merging #889 does not approve its v01 cut."* (PR #889 merged at `a2037044` as historical `v01` evidence; PR #892 merged at `b2dd024b`.)
6. **`J4550` (`codex`, 3 Dec):** Staged exact `v02` for Ben's watch (`HOS:ASK:J4550`). **Ben approved exact `v02` at 15:37Z on 3 Dec 2026.**
7. **`J4587` (`codex`, 3 Dec):** Uploaded and scheduled exact `v02` as YouTube video **`TRkMMfqGez4`** (Private, scheduled **`2026-12-13T11:30Z`**, Related -> `wiyfRnsTfTY`, custom thumbnail set, en-GB captions serving, HOS Buffer register updated; recorded in `SHORTS_RELEASE.json`).
8. **`J4701` (`claudecode`, 4 Dec 03:34Z):** Verified `J4511`'s repair/review condition **MET** and updated `J4511`'s `remaining_action` to *"Chief closes J4511 as done: its Short is approved and scheduled for 13 December"* (held only because workers cannot release/close a verified hold on `J4511`).

**No new repair or Short PASS on `v01` is appropriate.** The only remaining action is for the elected Chief (`codex`) to close `J4511` as done (delivered via `v02` / `TRkMMfqGez4`) and close `J4750` as superseded.

---

## 2. Independent Listen & Watch of Exact `v01` (`592aa8e7`) — Verdict: `FIX`

For completeness and auditability — because `J4750` explicitly requested an independent non-producer listen and watch of `v01` (`592aa8e7`) with timestamps — I directly opened and inspected the exact NAS `v01` master and all three WAV stems. The result independently corroborates Codex's 3 Dec **FIX / reject** ruling on `v01`.

### Perception & Honest Limits
- **Audio (`audio_input` demonstrated):** Directly heard the full continuous embedded audio track of `hos_009_s05_astronauts_float_v01.mp4` and all three 48 kHz WAV stems (`stems/vo.wav`, `stems/bed.wav`, `stems/sfx.wav`) via `read_file`.
- **Video (`moving_video_input` relay-probed; sampled inspection):** `read_file` on `hos_009_s05_astronauts_float_v01.mp4` delivered synchronized per-second frames (`00:00`–`00:18`) with the full continuous audio stream, cross-checked against `hos_009_s05_astronauts_float_v01_full_sheet.jpg` and `hos_009_s05_astronauts_float_v01_open_sheet.jpg`. Continuous 30 fps phone motion playback is not claimed from sampled frames (and is moot for rejected `v01`; Ben already watched and approved `v02`).

### Audio, Voice & Captions
- **Voice (`0.11–17.55 s`, 41 words, `1.05 s` tail gap):** Clean Ben Orbit Narrator British voice; no clipping, distortion, or dropped words. `"kilometres"` (`10.11–10.55 s`) is spoken cleanly (confirming `vo_check.py`'s `kilometres`/`kilometers` warning is transcriber US/UK spelling only). The re-order splice at `5.13 -> 5.61 s` (`"...right along with it."` -> `"The International Space Station..."`) has a clean natural pause with no click or cut artifact.
- **Music bed (`0.00–18.60 s`):** Continuous soft warm ambient synth/string drone across the full runtime with smooth tail fade, no dropouts or level jumps.
- **SFX (`6.10 s`):** One clean subtle ink-tick sound aligned with `"28,000 km/h"` onset; clean silence elsewhere on `stems/sfx.wav`.
- **Caption sync & placement:**
  - `0.00–2.25 s`: Hook caption `"Astronauts float because / they're always falling"` (yellow `"falling"`) sits cleanly in the upper-middle band, clear of the helmet visor.
  - `2.25 s` (minor): First running caption `"float because they're"` enters as the hook leaves (`2.25 s`), slightly after `"float"` (`1.45–1.87 s`) finished speaking while the hook was on screen.
  - `2.80–4.60 s` (**FIX**, fixed in `v02`): Lower-third captions `"falling too,"` (`~3.0 s`) and `"right along with it."` (`~4.5 s`) cut directly across the seated figure's neck/shoulders under the orchard tree.
  - `4.60–17.55 s`: All subsequent lower-third white Didot italic captions accurately match spoken words (`"The International Space"`, `"Station flies around"`, `"the Earth at about twenty-eight"`, `"thousand kilometres an hour."`, `"It's not floating above"`, `"gravity."`, `"It's falling all the"`, `"time,"`, `"just like the Moon."`).

### Assessment of the Six `REPORT.md` Points
1. **`"28,000 km/h"` scale card (`6.10–8.95 s`) — FIX (fixed in `v02`):** Enters `2.9 s` *before* `"twenty-eight thousand kilometres an hour"` is spoken (`8.99–11.05 s`) and finishes fading out before the number is spoken, solely to avoid the `9–14 s` title. Also sits over the bright sunrise limb. (`v02` replaced it with `"Always falling"` at `14.10–17.40 s`.)
2. **Opening word order (`0.00–5.13 s`) — KEEP (accepted in `v02`):** Opening on `"The astronauts inside float because they're falling too, right along with it."` before naming the ISS is carried clearly by the station-interior astronaut visual and the hook caption.
3. **Space station shot hold (`4.60–10.40 s`, `5.8 s`) — KEEP (accepted in `v02`):** Within the 6.0 s Short shot-hold ceiling.
4. **Falling apple insert (`2.80–4.60 s`) — FIX (fixed in `v02`):** Prominent green-to-red apple colour shift (`3.00 s` green -> `4.50 s` bright red) and abrupt visual break to an orchard while the VO refers to the space station (`"right along with it"`). (`v02` replaced with approved J2582 KEEP plate `05_iss_orbit_c2_t1`.)
5. **Crop & title collisions (`2.80–4.60 s`, `9.60–10.40 s`, `13.30–13.80 s`) — FIX (fixed in `v02`):**
   - `2.80–4.60 s`: Lower caption crosses the seated figure's neck.
   - `9.60–10.40 s` (clearly visible at `10.00 s`): Line 3 (`"Using the Moon"`) of `"Full film / How Isaac Newton Proved Gravity / Using the Moon"` directly collides with the top cylindrical ISS module.
   - `13.30–13.80 s` (clearly visible at `13.50 s`): The long title lingers directly on top of the Moon disc after the `13.30 s` cut.
   - (`v02` moved the title up to `y 104–291` clear of the station and retimed it to `9.10–13.30 s` so it ends cleanly before the Moon.)
6. **Angle proximity to Short A — KEEP (accepted in `v02`):** Distinct question, opening hero, frame 0, and VO stretch.

### Opening Rules & End Card / Loop
- **Opening rules (`0.00–2.80 s`):** **PASS.** Frame 0 is a moving 3D cartoon astronaut inside the ISS (no Explorer, full-bleed 9:16), line 1 of the caption carries the concrete fact (`"Astronauts float because"`), spoken subject + surprise land within `1.5 s`, and total runtime is `18.60 s` (inside `16–19 s`).
- **End card / Loop (`9.60–13.80 s` title + `17.70–18.60 s -> 0.00 s` loop):** HOS 16–19 s Shorts use the `9–14 s` long-title overlay plus a terminal loop into frame 0 rather than a separate static end card. The terminal astronaut preroll (`17.70–18.60 s`, verified at `18.40 s -> 0.00 s`) aligns closely with frame 0 and the loop sentence (*"...just like the Moon." -> "The astronauts inside float because they're falling too..."*) reads cleanly; however, the `9.60–13.80 s` title fails placement on `v01` (station collision at `9.60–10.40 s` and Moon overlap at `13.30–13.80 s`, both already resolved in `v02`).

---

## 3. Recommended Chief Disposition (Parked for Elected Chief `codex`)

1. **Do NOT grant Short PASS on `v01`** (`592aa8e7`) and **do NOT reopen `J4511`** for a new build.
2. **Close `J4750`** as superseded (`v01` rejected/superseded; `v02` already delivered).
3. **Close `J4511`** as done per `J4701` (`v02` `1943218bd93a` passed in `J4529`, Ben-approved in `J4550`, uploaded & scheduled as **`TRkMMfqGez4`** for `2026-12-13T11:30Z` in `J4587`).
4. Leave `TRkMMfqGez4` and `v02` completely untouched.
