#!/usr/bin/env python3
"""J7204 v03b (Chief 27 Dec 09:46Z): four label fixes on cut_v03. Same picture order, sound and length.
usage: cutlist_v03b_j7204.py CUT_LIST_v03_J7204.json <live_proj> CUT_LIST_v03b_J7204.json
Card alpha read from the J6878 .mov files (10 fps max alpha): Bethe full 0.40-2.55, Konopinski card starts 0.20,
Teller full 0.60-3.55, Bainbridge full 0.60-2.35 (each with a baked ~0.25 s fade)."""
import copy, hashlib, json, pathlib, sys

src, live, dst = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3]
CL = json.load(open(src)); by = {s["row"]: s for s in CL["segments"]}
FADE = 0.25

def one(row, i=0):
    return by[row]["list_b_overlays"][i]

# 1. Bethe readable 0.40 -> 2.25 s (1.85 s full) + 0.25 s fade; Konopinski's card begins at 2.55 s, after Bethe has gone.
b = one("P2:15a", 0); assert "Bethe" in b["text"]
b["trim_end_s"] = 2.50; b["fade_out_s"] = [2.25, FADE]
k = one("P2:15a", 1); assert "Konopinski" in k["text"]
k["start_offset_s"] = 2.35  # card alpha starts 0.20 into the .mov -> 2.55 s; baked fade ends 2.60+2.35 = 4.95 < 5.07 cut
# 2. Teller and Bainbridge: 0.25 s fade that ends 0.05 s before the picture changes.
for row in ("P1:07a", "P4:53b"):
    o = one(row); d = float(by[row]["edit_dur_s"])
    o["fade_out_s"] = [round(d - 0.05 - FADE, 3), FADE]
# 3. X-RAYS AND LIGHT: soft dark shadow.
by["P2:20b2"]["label_soft_shadow"] = True
# 4. P2:22a speaks only 'inverse Compton': MORE ENERGY OUT removed from the diagram.
s = by["P2:22a"]; new = live / "07_Edit-Project/J7204_diagrams_v03b/hos136_p2_22a_v03b.mp4"
s["asset"], s["asset_sha256"] = str(new), hashlib.sha256(new.read_bytes()).hexdigest()
s["note_j7204_label"] = "v03b: MORE ENERGY OUT removed (not spoken in this row); INVERSE COMPTON only"
CL["version"] = "v03b"; CL["note_v03b"] = "J7204 v03b label fixes (Chief 27 Dec 09:46Z): Bethe/Konopinski timing, Teller+Bainbridge fades, X-RAYS AND LIGHT shadow, P2:22a one label"
json.dump(CL, open(dst, "w"), indent=1, ensure_ascii=False); open(dst, "a").write("\n")
print("wrote", dst, "rows", len(CL["segments"]), "total", CL["total_s"])
