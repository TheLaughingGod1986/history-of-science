import json, subprocess, sys
from pathlib import Path
HOS = Path(__file__).resolve().parents[4]  # HOS repo root
OUT = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J7016_opening_plates_v01")
man = json.load(open(OUT / "J7016_OPENING_PLATES_MANIFEST_v01.json"))
qa = OUT / "polish_gate"; qa.mkdir(exist_ok=True)
summary = {}
for rid, r in man["rows"].items():
    tag = rid.replace(":", "_")
    src = Path(r["still_rel"]).name
    cuts = [dict(row=f"{rid}c1", timeline_in=0.0, timeline_out=r["cut_1"]["end_s"], source=src, framing={}),
            dict(row=f"{rid}c2", timeline_in=r["cut_2"]["start_s"], timeline_out=r["cut_2"]["end_s"], source=src, framing={})]
    cp = qa / f"{tag}_cuts.json"; cp.write_text(json.dumps(cuts, indent=1))
    op = qa / f"{tag}_polish_gate.json"
    p = subprocess.run([sys.executable, str(HOS / "scripts/polish_gate.py"), r["output_path"], "--cuts", str(cp), "--out", str(op)],
                       capture_output=True, text=True)
    print(p.stdout.strip()); print(p.stderr.strip()[-500:]) if p.returncode not in (0, 1) else None
    res = json.load(open(op))
    jit = [x.get("jitter") for x in res.get("rows", [])]
    summary[rid] = dict(verdict=res["verdict"], failed=res["failed"], jitter=jit, rc=p.returncode)
    print(rid, res["verdict"], jit)
(qa / "POLISH_GATE_SUMMARY.json").write_text(json.dumps(summary, indent=1))
