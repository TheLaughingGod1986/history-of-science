#!/usr/bin/env python3
"""J7530: HOS 137 cut_v06 = cut_v05 with the "1.8 ms pulse" DATA card (P1:OV09) ended before the inventor cut.

Chief FIX ruling by codex on J6996, 31 Dec 2026. In v05 P1:OV09 (43.60-46.70 s) ran 0.28 s past the picture cut
P1:04.1 -> P1:04.2 (46.42 s, encoded frame 1393) and its fade-out sat over the inventor's face. v06 ends the card
at the cut: the whole card, its 0.25 s fade-out and its shadow now finish on the apparatus shot P1:04.1. Same words,
drawing, position and fade-in; on-screen 43.60-46.42 s (2.82 s, was 2.82 s opaque + 0.28 s over the inventor).

Only P1:04.1 and P1:04.2 are re-rendered. P1:04.2 is rendered with the v05 card-move patch, so the J7517 top-left
P1:OV10 SCALE card is unchanged. P5:03c (J7517 P5:OV11) and every other segment are the v05 concat files. Audio is the
v05 audio stream copied byte-for-byte (-c:a copy), asserted by streamhash; 17,885 frames asserted.
"""
from __future__ import annotations

import importlib.util
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("a05", HERE / "assemble_v05_j7517.py")
a5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a5)
v3, m = a5.v3, a5.m

OV_ID, OUT_SEG, IN_SEG = "P1:OV09", "P1:04.1", "P1:04.2"
RERENDER = (OUT_SEG, IN_SEG)
V05_SCRATCH = pathlib.Path("/Volumes/data/studio-live/scratch/hos137_cut_v05")


def main():
    args = sys.argv[1:]
    get = lambda k: args[args.index(k) + 1]
    repo_film, live_proj = pathlib.Path(get("--repo-film")), pathlib.Path(get("--live-proj"))
    scratch, out_dir = pathlib.Path(get("--scratch")), pathlib.Path(get("--out-dir"))
    v05 = pathlib.Path(get("--v05"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (scratch / "segs").mkdir(parents=True, exist_ok=True)
    (scratch / "ov_chk").mkdir(parents=True, exist_ok=True)
    v3.REPO_FILM, v3.LIVE_PROJ = repo_film, live_proj
    m.LONG_TOTAL = v3.NEW_TOTAL
    m.render_long_overlay_png = a5.render_long_overlay_png_v05
    segs, ovs = v3.build_long_cutlist_v03(repo_film, live_proj)
    by = {s["row"]: s for s in segs}

    # End P1:OV09 (and its single state) exactly at the P1:04.1 -> P1:04.2 cut.
    cut = float(by[OUT_SEG]["edit_out_s"])
    assert abs(cut - float(by[IN_SEG]["edit_in_s"])) < 1e-6
    o = next(o for o in ovs if o["id"] == OV_ID)
    old_out = float(o["film_out_s"])
    assert old_out > cut and len(o["states"]) == 1, (old_out, cut)
    o["film_out_s"] = cut
    o["states"][-1]["film_out_s"] = cut

    sl_out = m.collect_segment_overlay_slices(by[OUT_SEG], [o], scratch / "ov_chk")
    assert len(sl_out) == 1 and sl_out[0][4] >= 0.25 - 1e-9, sl_out  # fade-out now on the apparatus shot
    for s in segs:
        if s["row"] != OUT_SEG:
            assert not m.collect_segment_overlay_slices(s, [o], scratch / "ov_chk"), (OV_ID, s["row"])

    cg_mod = m.load_cg_module(repo_film)
    rendered = {}
    for rid in RERENDER:
        rendered[rid] = m.render_long_segment(by[rid], ovs, cg_mod, scratch, reuse=False)
        print("rendered", rid, rendered[rid], flush=True)

    v05_lines = (V05_SCRATCH / "concat_long_v05.txt").read_text().splitlines(keepends=True)
    assert len(v05_lines) == len(segs)
    lines = []
    for s, ln in zip(segs, v05_lines):
        safe = s["row"].replace(":", "_").replace(".", "_")
        assert f"/{safe}.mp4'" in ln, (s["row"], ln)
        if s["row"] in rendered:
            ln = "file '" + str(rendered[s["row"]]).replace("'", "'\\''") + "'\n"
        lines.append(ln)
    concat = scratch / "concat_long_v06.txt"
    concat.write_text("".join(lines))
    vonly = scratch / "hos137_video_only_v06.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0",
                           "-i", str(concat), "-c", "copy", str(vonly)])
    final = out_dir / "hos137_cut_v06_with_music.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(vonly), "-i", str(v05),
                           "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-movflags", "+faststart", str(final)])

    def sh(f, sel):
        return subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(f), "-map", sel, "-c", "copy",
                               "-f", "streamhash", "-hash", "sha256", "-"], capture_output=True, text=True).stdout.strip()

    def nf(f):
        return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                               "stream=nb_read_packets", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.strip()

    rec = {
        "job": "J7530", "film": "137", "tag": "v06", "base_v05": str(v05), "base_v05_sha256": m.sha256_file(v05),
        "change": {"overlay": OV_ID, "film_out_s_was": old_out, "film_out_s_now": cut,
                   "cut_frame": int(round(cut * m.FPS)), "slice_on_P1_04_1": list(sl_out[0][1:])},
        "rerendered_segments": {k: str(p) for k, p in rendered.items()},
        "other_segments_from": str(V05_SCRATCH / "concat_long_v05.txt"),
        "mp4": str(final), "sha256": m.sha256_file(final), "bytes": final.stat().st_size,
        "video_frames": nf(final), "v05_video_frames": nf(v05),
        "audio_streamhash": sh(final, "0:a"), "v05_audio_streamhash": sh(v05, "0:a"),
    }
    rec["audio_identical"] = rec["audio_streamhash"].split("=")[-1] == rec["v05_audio_streamhash"].split("=")[-1]
    assert rec["audio_identical"] and rec["video_frames"] == rec["v05_video_frames"] == "17885", rec
    (out_dir / "BUILD_MANIFEST_long_v06.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec, indent=1))


if __name__ == "__main__":
    main()
