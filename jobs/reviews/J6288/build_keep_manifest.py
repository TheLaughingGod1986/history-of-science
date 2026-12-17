#!/usr/bin/env python3
"""J6288: one KEEP manifest for all 66 HOS 013 plates (row, file, sha256, in/out).

Read-only on the NAS: re-hashes every KEEP file and checks it against the ruling
that kept it. Writes KEEP_MANIFEST.json next to this script. £0, 0 credits.
"""
import hashlib, json, pathlib, sys

REPO = pathlib.Path(__file__).resolve().parents[3]
FILM = REPO / "02_Video-Projects/013_Darwin-Wallace-Evolution"
NAS = pathlib.Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
                   "013_Darwin-Wallace-Evolution/04_Generated-Clips")
plan = json.loads((FILM / "07_Edit-Project/PICTURE_PLAN_v03f.json").read_text())
order = json.loads((FILM / "07_Edit-Project/PASS1_MINT_PLAN_J2499.json").read_text())["order"]
assert len(order) == 66

# row number -> (file, expected sha or None, ruling)
OVR = {}
r1 = json.loads((REPO / "jobs/reviews/J3747/RETAKE1_RECEIPT.json").read_text())
r1rows = {r["row_id"]: r for r in r1["rows"]}
for n in (3, 24, 28, 47, 54):
    rid = order[n - 1]["row_id"]
    OVR[n] = (r1rows[rid]["archive"], r1rows[rid]["sha256"], "take 2, Chief (claude) J3756 6 Dec, HOS PR #936")
r2 = json.loads((REPO / "jobs/reviews/J3760/RETAKE2_RECEIPT.json").read_text())
r2rows = {r["row_id"]: r for r in r2["rows"]}
OVR[49] = (r2rows["P4:12_lyell_hooker_bundle"]["archive"], r2rows["P4:12_lyell_hooker_bundle"]["sha256"],
           "take 3 0.00-5.36 s, Chief J4513, recorded J5230")
OVR[63] = (str(NAS / "archive_v01_retake7/P06_06a_origin_fifth_edition_t8.mp4"),
           "15dfde2ce61ad647dcfff644e30fddf54050c5a56dfc07550b57ae8616ae49f8",
           "take 8 0.00-5.16 s, Chief (codex) J5202 KEEP.json, 13 Dec")
R8 = NAS / "archive_v01_retake8"
OVR[10] = (str(R8 / "P01_07_darwin_1837_desk_t3.mp4"),
           "0fb292fd6bd2fda66aa4e505ebc52cfba3c2808d7c35d6f8ee2b3a4e979fa4f7", "take 3, Chief (gemini) J6285, 17 Dec")
OVR[58] = (str(R8 / "P05_10_darwin_worried_shelf_t2.mp4"),
           "a4754fdba97e5bb5292fdf921f9ea56a5706fcd3f47db4e8f1afd81b65e3923e", "take 2, Chief (gemini) J6285, 17 Dec")
OVR[61] = (str(R8 / "P06_04a_mendel_pea_garden_t2.mp4"),
           "b7f4cd8f8fe94cb86fdc7891e640ac44aa6dd8342295aab418cd5eea412bf5bd", "take 2, Chief (gemini) J6285, 17 Dec")
OVR[65] = (str(R8 / "P06_07_key_in_lock_t2.mp4"),
           "ca7824034b8e8a64420f837a8b558b19ac665f08d00a937aa5760016908f24d7", "take 2, Chief (gemini) J6285, 17 Dec")
OVR[64] = (str(R8 / "P06_06b_spencer_coined_t2_routeA_v01.mp4"), "05bc1012fa83",
           "Route A plate (J6286), Chief (gemini) KEEP J6287, 17 Dec, HOS PR #1208")
# Chief-ruled windows that must match the plan's source windows
RULED = {49: [(0.0, 5.36)], 63: [(0.0, 5.16)], 64: [(0.0, 5.82)], 58: [(0.0, 7.0)], 61: [(0.0, 3.02)],
         10: [(0.0, 2.72), (2.72, 7.9)], 65: [(0.0, 3.44), (3.44, 7.68)]}

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def windows(row_id):
    out = []
    for r in plan["rows"]:
        if r.get("source_row_v02") == row_id:
            sw = r.get("source_window_s") or [0.0, r["use_s"]]
            out.append({"plan_row": r["id"], "in_s": round(float(sw[0]), 3), "out_s": round(float(sw[1]), 3),
                        "film_in_s": r["t_s"], "film_out_s": r["t_end_s"]})
    return out

rows, errors = [], []
for o in order:
    n, rid = o["index"], o["row_id"]
    if n in OVR:
        f, want, ruling = OVR[n]
    else:
        stem = f"P{o['part']:02d}_{o['id']}_t1.mp4"
        f = str(NAS / "archive_v01_pass1" / stem)
        if not pathlib.Path(f).exists():  # row 56: pass-1 t1 was SESSION_BLOCKED (J6191), pass-1 plate is t2
            f = f.replace("_t1.mp4", "_t2.mp4")
        sj = pathlib.Path(f + ".sha256.json")
        want = json.loads(sj.read_text()).get("sha256") if sj.exists() else None
        ruling = ("pass 1 take 1, Chief (claude) J3178 5 Dec" if n in (56, 57, 59, 60, 62, 66)
                  else "pass 1 take 1 KEEP (pass-1 review)")
    if not pathlib.Path(f).exists():
        errors.append(f"row {n} missing {f}"); continue
    got = sha(f)
    if want and not got.startswith(want):
        errors.append(f"row {n} sha {got[:12]} != {want[:12]}")
    w = windows(rid)
    if n in RULED:
        lo, hi = RULED[n][0][0], RULED[n][-1][1]
        if not w or any(x["in_s"] < lo - 1e-6 or x["out_s"] > hi + 1e-6 for x in w):
            errors.append(f"row {n} plan windows {w} outside ruled {RULED[n]}")
    rows.append({"row": n, "row_id": rid, "file": f, "sha256": got, "windows": w,
                 "in_cut_v03f": bool(w), "keep_ruling": ruling})

# windows each Chief KEEP actually reviewed (J3756 used plan v02 windows)
REVN = {3: [0.0, 4.0], 24: [0.0, 6.22], 28: [0.0, 4.54], 47: [0.0, 6.08], 54: [0.0, 6.9], 49: [0.0, 5.36],
        63: [0.0, 5.16], 64: [0.0, 5.82], 10: [0.0, 7.9], 58: [0.0, 7.0], 61: [0.0, 3.02], 65: [0.0, 7.68]}
flags = []
for x in rows:
    if x["row"] in REVN:
        x["ruled_window_s"] = REVN[x["row"]]
        hi = max([w["out_s"] for w in x["windows"]] or [0])
        if hi > REVN[x["row"]][1] + 1e-6:
            x["flag"] = (f"plan v03f uses up to {hi:.2f} s; Chief KEEP covers "
                         f"{REVN[x['row']][0]:.2f}-{REVN[x['row']][1]:.2f} s")
            flags.append({"row": x["row"], "row_id": x["row_id"], "plan_out_s": hi,
                          "ruled_out_s": REVN[x["row"]][1]})

out = {"job": "J6288", "film": "HOS:013", "plan": "07_Edit-Project/PICTURE_PLAN_v03f.json",
       "keep_count": len(rows) if not errors else None, "rows_total": 66,
       "not_in_cut_v03f": [r["row"] for r in rows if not r["windows"]], "window_flags": flags, "errors": errors, "rows": rows}
(pathlib.Path(__file__).parent / "KEEP_MANIFEST.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
print(f"{len(rows)} rows, {len(errors)} errors"); print("\n".join(errors))
sys.exit(1 if errors else 0)
