# J0912 — HOS 008 Short A v03

Cursor, 5 Nov 2026. £0. Locked VO unchanged (`hos_008_short_A_v02.mp3`, sha256 `40ed4c4e…a28e`). No upload, no generation, no schedule.

Chief recipe (5 Nov 2026 09:22Z): title draft **Why Was Franklin's Kite Experiment So Dangerous?** On-screen long title at 9–14 s is **Why Did Franklin Fly a Kite in a Storm?** One card, **PHILADELPHIA · 1752**, at 2.7–6.2 s. Hook caption **NEVER HIT IT**. The charge diagram is not in the cut. 15.76–19.52 s uses the unused tail of `13_key_ribbon_t1.mp4` (source 4.10–7.86 s; the 5.76–9.14 s shot used 0.60–3.98 s).

Master: `10_Shorts/hos_008_short_A_v03.mp4`, sha256 `f88315e04718366aa8446ce9aec6ea947b9ebfb7da566698132e8344d3bceab6`, 23.3 s, 952×1692. The 720p plates cannot fill 1080×1920 inside the 2.35× limit (that would be 2.67×), so the frame is the largest even 9:16 at 2.35×. Loudness −14.3 LUFS, true peak −1.9 dBTP. Payoff “If” at 17.84 s (0.77 of the 23.24 s plan). First word at 0.14 s. Last word to end 1.13 s on the open gate.

| Gate | Result |
|---|---|
| `gate_shorts_open.py check --air-date 2026-11-18` | PASS. That date is the comparison date only. Nothing is scheduled. |
| `polish_gate.py` | PASS. Loop plate is a low-detail look-at. |
| `music_gate.py` | PASS. Own 68 BPM bed, Pace 64–76. Unreadable OWB UAT files are warnings. |
| `sfx_kit.py level` | PASS |
| `picture_qa.py` | FAIL. One row: the key-ribbon return at 0:18 is the same stretch as 0:07 (starts 3.5 s apart; the rule treats starts within 10 s as one stretch). An 8 s plate cannot start a second stretch 10 s later. Sharpness is a warning at 2.35×, not a fail. |

This is not a Short PASS. The reuse row is the Chief’s late-section recipe meeting the 10 s stretch rule.
