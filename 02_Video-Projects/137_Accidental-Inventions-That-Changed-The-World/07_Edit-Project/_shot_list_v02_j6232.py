import json,glob,sys
from pathlib import Path
F=Path(sys.argv[1]); E=F/'07_Edit-Project'
plan=json.load(open(E/'PICTURE_PLAN_v02.json')); T=plan['totals']; B=plan['flow_balance']
o=[]
o.append("# HOS 137 Accidental Inventions: shot list v02 (re-timed to the passed voice-overs)\n")
o.append("**J6232, claudecode (worker), 17 Dec 2026.** No generation in this job. Every row is `generation_authorized: false` until the Chief scopes the build.\n")
o.append("## What changed from v01\n")
o.append("- v01 had 25 rows written before the voice existed (about 20 s a row on Part 01). The passed takes run 9:53, so v02 cuts every 4-6 s on a measured gap between words (Scribe word times; 0 cuts inside a word, all long holds 4.0-6.0 s).")
o.append("- Every v01 row keeps its id, prompt and teach overlays. New rows carry a letter (`P1:04a`); extra cuts on the same set carry a number (`P2:03.2`, a new angle or move on the same subject).")
o.append("- Part 01 v01 `P1:06` was a text comparison card in the plate prompt; Flow must not draw text, so it is now a plate of the 1958 Stockholm theatre and the comparison is a cream teach card added in the edit. v01 `P2:03`, `P5:03`, `P5:04` (code graphics) are now Lite plates with the DATA graphic drawn over them in the edit, so no two full-frame teach graphics run back to back.")
o.append("- Shorts: S01 and S02 boards from `SHORTS_SCRIPTS_v03.md`, timed to the J6033-passed fallback takes. S02 row 4 is now a 1980 launch shelf plate (J6183), not Boise offices. S01 keeps `10kΩ → 1MΩ` at 6.32-8.59 s. Each Short's 0.4 s loop breath reuses its Frame 0 plate (no mint).\n")
o.append("## Price (Flow credits, try 1)\n")
o.append("| | Rows | Omni 1.2 Flash | Veo 3.1 Lite | Try 1 (Lite standard 5 cr) | Try 1 (Lite Lower Priority 0 cr) |")
o.append("|---|---:|---:|---:|---:|---:|")
for p in plan['per_part']:
    o.append(f"| Part {p['part']} | {p['rows']} | {p['flow_omni_1_2_flash']} | {p['flow_veo_3_1_lite']} | {p['flow_try1_standard']} | {p['flow_try1_lower_priority']} |")
for s in plan['shorts']:
    o.append(f"| Short {s['short']} | {s['rows']} | {s['flow_omni_1_2_flash']} | {s['flow_veo_3_1_lite']} | {s['flow_try1_standard']} | {s['flow_try1_lower_priority']} |")
o.append(f"| **Total** | **{T['rows']}** | **{T['omni_1_2_flash']}** | **{T['veo_lite']}** | **{T['flow_credits_try1_standard']}** | **{T['flow_credits_try1_lower_priority_lite']}** |\n")
o.append(f"- Omni 1.2 Flash at 3 cr/s: a 6 s clip (cut ≤ 5.5 s) is 18 cr, an 8 s clip 24 cr. Chapter cards, end card, teach cards and loop tails are 0 cr (edit).")
o.append(f"- With a 2× retake buffer: **{T['flow_credits_expected_2x_retake_buffer_lp']} cr** on Lite Lower Priority, **{T['flow_credits_expected_2x_retake_buffer_standard']} cr** on Lite standard.")
o.append(f"- **Live balance: {B['live_credits']:,} Flow credits**, read {B['read_at']} from the Flow account menu on the Mini's Flow browser (read-only; resets 12 Jan 2027 19:14). That leaves {B['left_after_2x_lp']:,} (Lower Priority) or {B['left_after_2x_standard']:,} (standard) after the 2× budget. The pool is shared with the other HOS films in build, so the Chief's scope should set a cap.")
o.append("- 4 Explorer rows (P2:04, P5:05 and their coverage cuts) stay on Omni for character consistency; first-use style UAT for Lite/Omni still applies as in v01.\n")
o.append("## For the Chief to decide (build scope)\n")
o.append("1. Credit cap and Lite tier (Lower Priority 0 cr vs standard 5 cr) for the 96 Lite rows.")
o.append("2. Coverage cuts (`.2`, `.3` …) as separate mints, or cut from one longer take where the set allows (fewer mints, same 4-6 s holds).")
o.append("3. Rows whose first cut drifts more than 2 s from the words it illustrates (picture leads or lags the line); the edit can slide these within the gap-legal cut points: " + ", ".join(sorted({r for r in plan.get('drift_over_2s', [])})) + ".\n")
o.append("## Rows\n")
for f in sorted(glob.glob(str(E/'parts/*_v02.json')))+sorted(glob.glob(str(F/'10_Shorts/S0*_plates_v02.json'))):
    d=json.load(open(f)); name=f"Part {d['part']}" if 'part' in d else f"Short {d['short']}"
    o.append(f"### {name}\n")
    o.append("| Row | In-out (VO s) | Model | Shot | Overlays |"); o.append("|---|---|---|---|---|")
    for r in d['plates']:
        t = "card" if r['vo_in_s'] is None else f"{r['vo_in_s']:.2f}-{r['vo_out_s']:.2f}"
        m={'flow_omni_1_2_flash':'Omni','flow_veo_3_1_lite':'Lite','chapter_or_end_card':'card (edit)','reuse_frame0':'reuse F0'}.get(r['source_kind'],r['source_kind'])
        ov="; ".join(f"{k.upper()}: {' / '.join(v)}" for k,v in r['teach_overlays'].items())
        sd=r['shot_description'].replace('|','/')
        if sd.startswith('coverage'): sd=sd.split(':')[0]
        o.append(f"| {r['id']} | {t} | {m} | {sd[:150]} | {ov.replace('|','/')[:140]} |")
    o.append("")
(E/'SHOT_LIST_v02.md').write_text("\n".join(o)+"\n")
