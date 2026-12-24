#!/usr/bin/env python3
"""HOS 011 J5678: bind the 7 J7016 KEEP Route B opening plates into PICTURE_PLAN v06b.

Chief ruling a8a11d43e4 (J7016 PASS, HOS PR #1343 merge 720398f3). Row windows, order and
every other row are copied unchanged from PICTURE_PLAN_v06_j5678.json. P1:10 binds v02.
Writes PICTURE_PLAN_v06b_j5678.json + COMPOSITE_FRAME_CHECKS_v06b_j5678.json, frames to NAS.
0 credits, GBP 0, no generation, no upload.
"""
import copy
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
EDIT_DIR = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(EDIT_DIR))
import build_retimed_package_v02 as b2  # noqa: E402

NAS_EDIT = pathlib.Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
                        "011_Surgery-Before-Anaesthesia/07_Edit-Project")
PLATES = NAS_EDIT / "J7016_opening_plates_v01"
CHECK_DIR = NAS_EDIT / "J5678_composite_checks_v06b"

# Exact hashes from the J7016 Chief ruling (jobs/reviews/J7016/CHIEF_RULING.md in OWB).
RULING = {
    "P1:07a": ("P1_07a_stillpush_2cut_v01_silent.mp4", "a95077aae2b8b85bdb7c18dc5152737ec43baaf1d9078fb45f39bc3740c080c3"),
    "P1:07b": ("P1_07b_stillpush_2cut_v01_silent.mp4", "93aeae23f2a28f2c35b94b20e9bb1c5864e843f6a85cb0bb83ec9a38e481927e"),
    "P1:08": ("P1_08_stillpush_2cut_v01_silent.mp4", "f900a68f288c518feebd8c58636ec8e4cea2931fb8060bd6b9837397bb0fa786"),
    "P1:09": ("P1_09_stillpush_2cut_v01_silent.mp4", "41125c638af4e48f02a7a16460ebd0c48922fd13e942ae5c372472b6174aac00"),
    "P1:10": ("P1_10_stillpush_2cut_v02_silent.mp4", "928e15ed4955aede032afea556e121aa5e3884a8fb936860f277884aaaeb5f31"),
    "P1:11": ("P1_11_stillpush_2cut_v01_silent.mp4", "510e16229e895bc01f002f735f12deb3862b984e2082b66592dee8dd5239ee79"),
    "P1:13": ("P1_13_stillpush_2cut_v01_silent.mp4", "c7f30a3b340266d49d24933d15ae8382818fc7f74996324f7b31cae5989893a8"),
}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def main():
    v06_path = HERE / "PICTURE_PLAN_v06_j5678.json"
    cue_path = HERE / "OVERLAY_CUE_SCHEDULE_v05_j5678.json"
    man_path = EDIT_DIR / "J7016_opening_plates_v01" / "J7016_OPENING_PLATES_MANIFEST_v01.json"
    v06 = json.loads(v06_path.read_text())
    cues = json.loads(cue_path.read_text())
    man = json.loads(man_path.read_text())["rows"]

    plan = copy.deepcopy(v06)
    rows = plan["rows"]
    bound = []
    for r in rows:
        if r["row_id"] not in RULING:
            continue
        fn, want = RULING[r["row_id"]]
        m = man[r["row_id"]]
        assert m["output_filename"] == fn and m["output_sha256"] == want, r["row_id"]
        assert [round(x, 2) for x in m["timeline_window_s"]] == [r["in_s"], r["out_s"]], r["row_id"]
        path = PLATES / fn
        got = sha(path)
        assert got == want, f"{r['row_id']} hash {got} != {want}"
        pm = b2.probe_media(path)
        dur = round(r["out_s"] - r["in_s"], 3)
        assert pm["duration_s"] + 1e-6 >= dur, f"{r['row_id']} plate {pm['duration_s']} < window {dur}"
        assert pm["duration_s"] - dur < 1.0 / 30 + 1e-6, f"{r['row_id']} plate overhang >1 frame"
        assert pm["audio_streams"] == 0 and pm["width"] == 1920 and pm["height"] == 1080
        r.pop("missing_reason", None)
        req = r.pop("required_visual", None)
        r["asset_kind"] = "j7016_route_b_kept_still_2cut_push"
        r["asset_status"] = "BOUND_VERIFIED_FOR_J5669"
        r["media"] = dict(pm, path=str(path), sha256=want, source_window_s=[0.0, dur])
        r["source_still"] = {"rel": m["still_rel"], "sha256": m["still_sha256"], "keep": m["still_source"]}
        r["cuts"] = [m["cut_1"], m["cut_2"]]
        r["required_visual_v06"] = req
        r["j5669_note"] = (f"J7016 Route B plate (2-cut kept-still slow push, 0 cr), Chief non-maker PASS "
                           f"a8a11d43e4 / HOS PR #1343; uses 0.00-{dur:.2f} s of {pm['duration_s']:.4f} s.")
        bound.append(r["row_id"])
    assert sorted(bound) == sorted(RULING), bound

    # Row continuity across the whole plan, durations <= 8 s, no missing rows left.
    for a, c in zip(rows, rows[1:]):
        assert abs(a["out_s"] - c["in_s"]) < 1e-6, (a["row_id"], c["row_id"])
    assert rows[0]["in_s"] == 0.0
    assert all(r["asset_status"] == "BOUND_VERIFIED_FOR_J5669" for r in rows)
    assert max(r["out_s"] - r["in_s"] for r in rows) <= 8.0 + 1e-6
    hashes = [r["media"]["sha256"] for r in rows]
    # Rows unchanged from v06 except the 7 bound rows.
    for old, new in zip(v06["rows"], rows):
        assert old["row_id"] == new["row_id"] and old["in_s"] == new["in_s"] and old["out_s"] == new["out_s"]
        if old["row_id"] not in RULING:
            assert old == new, old["row_id"]

    plan["plan_version"] = "v06b_j5678"
    plan["supersedes"] = {"PICTURE_PLAN_v06_j5678.json": b2.sha_file(v06_path)}
    plan["status"] = "retimed_plan_all_rows_bound_ready_for_j5669_independent_acceptance"
    plan["input_hashes"] = dict(plan["input_hashes"], **{
        "07_Edit-Project/J5678_retime_v02/PICTURE_PLAN_v06_j5678.json": b2.sha_file(v06_path),
        "07_Edit-Project/J7016_opening_plates_v01/J7016_OPENING_PLATES_MANIFEST_v01.json": b2.sha_file(man_path),
        "07_Edit-Project/J5678_retime_v02/OVERLAY_CUE_SCHEDULE_v05_j5678.json": b2.sha_file(cue_path),
    })
    plan["opening_plates_ruling"] = ("J7016 Chief PASS a8a11d43e4 (OWB), HOS PR #1343 merge "
                                     "720398f343704c638314fc1bfd1ca0672fcb9a36; P1:10 v02 bound, v01 14fde8daf689 superseded")
    cnt = plan["counts"]
    cnt["opening_rows_bound_verified"] = sum(1 for r in rows if r["part"] == 1)
    cnt["opening_rows_missing_chief_scope"] = 0
    cnt["opening_rows_j7016_route_b"] = len(bound)
    cnt["total_bound_verified"] = len(rows)
    cnt["distinct_bound_hashes"] = len(set(hashes))
    cnt["max_row_duration_s"] = round(max(r["out_s"] - r["in_s"] for r in rows), 3)
    assert cnt["distinct_bound_hashes"] == len(rows), "duplicate media hash"

    # Composite frame checks: each bound row at its external cue time (overlay drawn) and at mid-row.
    by_row = {r["row_id"]: r for r in rows}
    ext = [x for x in cues["unified_timeline"] if x.get("layer") == "external_overlay" and x["row_id"] in RULING]
    points = []
    for x in ext:
        points.append((x["row_id"], round(x["in_s"] + 0.5, 2), x["text"], x["kind"]))
    for rid in RULING:
        r = by_row[rid]
        points.append((rid, round((r["in_s"] + r["out_s"]) / 2, 2), None, None))
    CHECK_DIR.mkdir(exist_ok=True)
    checks = []
    for i, (rid, t, text, kind) in enumerate(sorted(points, key=lambda p: p[1]), 1):
        r = by_row[rid]
        local = round(t - r["in_s"], 3)
        im = b2.extract_frame_pil(pathlib.Path(r["media"]["path"]), local)
        active = [{"row_id": x["row_id"], "layer": x["layer"], "text": x["text"]}
                  for x in cues["unified_timeline"]
                  if x["in_s"] <= t < x.get("out_s", x["in_s"] + 3.0)]
        if text:
            im = b2.draw_external_overlay(im, text, kind)
        met = b2.measure_frame_luma(im)
        cid = f"{i:02d}_{rid.replace(':', '_').lower()}_{str(t).replace('.', 'p')}s"
        fp = CHECK_DIR / f"{cid}.jpg"
        im.convert("RGB").save(fp, quality=90)
        checks.append({"check_id": cid, "row_id": rid, "abs_s": t, "local_s": local,
                       "purpose": f"cue '{text}' composite" if text else "mid-row plate frame",
                       "active_unified_cues": active, "metrics": met,
                       "frame_path": str(fp), "frame_sha256": sha(fp), "pass": met["near_black_pass"]})
    comp = {"job": "J5678", "version": "v06b", "plan": "PICTURE_PLAN_v06b_j5678.json",
            "all_pass": all(c["pass"] for c in checks), "count": len(checks), "checks": checks,
            "perception": "frame metrics + stills only; no motion playback or audio judged"}
    (HERE / "PICTURE_PLAN_v06b_j5678.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")
    (HERE / "COMPOSITE_FRAME_CHECKS_v06b_j5678.json").write_text(json.dumps(comp, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps({"bound": bound, "counts": cnt, "checks": len(checks), "all_pass": comp["all_pass"]}, indent=1))
    assert comp["all_pass"]


if __name__ == "__main__":
    main()
