import json, hashlib, subprocess
from pathlib import Path
H=Path.home()/'_desk/J4907'
NAS='/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4907'
V=json.load(open(H/'VERIFY.json'))
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
rows=[]
for k,qa,gates,mp4,srt in [('bells',H/'bells_v03/qa',H/'bells_v03/qa/GATES.json','bells_v03/hos_008_s05_franklins_bells_v03.mp4','bells_v03/hos_008_s05_franklins_bells_v03.en-GB.srt'),
                           ('marly',H/'marly_v04',H/'marly_v04/GATES.json','marly_v04/hos_008_s06_marly_lightning_v04.mp4','marly_v04/hos_008_s06_marly_lightning_v04.en-GB.srt')]:
    g=json.load(open(gates)); v=V[k]
    rows.append((k,{n:x['exit'] for n,x in g.items()},v,mp4,srt))
L=["[Claude Code] J4907 — HOS 008 Bells v03 / Marly v04 gap-closed candidates (5 Dec 2026)","",
"Local assembly only, by claudecode. £0 / 0 credits. No upload, swap, schedule, privacy, metadata, Buffer, UPLOADS or original-master/manifest change. Scheduled originals remain the releases. These are technical candidates for independent QA, not a film-stage PASS. Not heard, not watched.","",
"## Method","",
"Rebuilt from source layers with the approved builders (`_build_short_s05_franklins_bells_v02.py`, `_build_short_s06_marly_lightning_v03.py`) via `_build_short_s05_franklins_bells_v03.py` / `_build_short_s06_marly_lightning_v04.py` (derived by `make_builders.py`). Same plates, crops, VO source/atempo 1.00, bed, tick, text recipes and the builders' own two-pass loudnorm. The only edit: J4904's verified VO-silence intervals (`GAP_CUTS`, all inside aligned word gaps; asserted per word) are removed from the VO stem, with 5 ms fades at the joins. No spoken sample is removed or stretched; the initial consonant is untouched (first word kept at the original offset). Beat boundaries, burned captions, WHEN card and tick are mapped through the cut; each plate plays continuously (no jump cut inside a plate); bed re-sliced continuous for the new length; the long title is composited from its source layer at its original absolute window. Sidecar SRTs retimed through the same cuts (`retime_srt.py`; asserts no cue boundary inside a cut). None of J4904's failed loudnorm/limiter/clipping recipes is used. No check edited, nothing waived.","",
"| | Bells v03 (G0IcPkqhDCg) | Marly v04 (Q06JznmpgyE) |","|---|---|---|"]
b,m=rows
def r(label,f): L.append(f"| {label} | {f(b)} | {f(m)} |")
r("Gap cuts (pre-cut s)", lambda x: "2.200–2.400, 5.667–5.833" if x[0]=='bells' else "2.033–2.367, 5.600–5.733")
r("Duration", lambda x: f"{x[2]['duration_s']:.3f} s")
r("Title window", lambda x: f"{x[2]['title_window_s'][0]:.2f}–{x[2]['title_window_s'][1]:.2f} s")
r("WHEN card", lambda x: f"{x[2]['when_window_s'][0]:.3f}–{x[2]['when_window_s'][1]:.3f} s")
r("First aligned word", lambda x: f"“{x[2]['first_word']['word']}” {x[2]['first_word']['start']:.2f} s")
r("Acoustic silences >0.4 s in opening 6 s (−40 dB)", lambda x: str(len(x[2]['acoustic_over_0_4_opening'])))
r("Aligned gaps >0.4 s in opening 6 s", lambda x: f"{len(x[2]['aligned_gaps_over_0_4_opening'])} (max {x[2]['max_aligned_gap_opening']:.3f} s)")
r("Final AAC integrated / true peak (ebur128)", lambda x: f"{x[2]['integrated_lufs']:.1f} LUFS / {x[2]['true_peak_dbtp']:.1f} dBTP")
r("Full decode", lambda x: x[2]['full_decode'])
for gname in ['open','picture','polish','music','sfx','vo']:
    r(f"Gate {gname} (exit)", lambda x,g=gname: ("PASS" if x[1].get(g)==0 else f"FAIL ({x[1].get(g)})"))
r("MP4 SHA-256", lambda x: f"`{x[2]['sha256']['mp4']}`")
r("VO stem SHA-256", lambda x: f"`{x[2]['sha256']['vo']}`")
r("words.json SHA-256", lambda x: f"`{x[2]['sha256']['words']}`")
r("Sidecar SRT SHA-256", lambda x: f"`{sha(Path(NAS)/x[4])}`")
L+=["",f"Files: `{NAS}/bells_v03/` and `{NAS}/marly_v04/` (new folder; nothing existing moved, replaced or deleted). Full gate output: each folder's `GATES.json` and `*.txt`; independent readbacks in `VERIFY.json` beside this report. Contact sheets: `*_full_sheet.jpg`, `*_open_sheet.jpg`.",""]
L+=["## Open points for Chief / independent QA",""]
if m[1].get('vo')!=0:
    L.append("- **Marly vo_check FAIL (not waived):** ASR hears “mali” for “Marly” at ~0:05.98. The identical failure is recorded in the shipped Marly v03 `J4322/v03/vo.txt` (~0:06.46), so it is inherited from the locked VO, not introduced here; it still fails the unmodified check. Chief decides whether that blocks a candidate.")
L+=["- Technical metrics are not listening or motion approval. Needs independent QA, then Ben's watch of the exact file before any swap job.",
"- `check_opening.py`'s misleading trailing loudnorm suggestion is corrected in this PR (comment only; no gate/check logic changed).",
"- Leyden WRbU25M0joY unchanged."]
Path(H/'wt/02_Video-Projects/008_Lightning-Franklin/10_Shorts/J4907/REPORT.md').write_text("\n".join(L)+"\n")
print("\n".join(L))
