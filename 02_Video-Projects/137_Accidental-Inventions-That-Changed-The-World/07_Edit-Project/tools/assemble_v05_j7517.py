#!/usr/bin/env python3
"""J7517: HOS 137 cut_v05 = cut_v04 with two teaching cards moved off faces (Chief FIX on J6996, 31 Dec 2026).

Changes from v04 (and nothing else):
  1. P1:OV10 (both SCALE states, 46.90-51.15 s, on segment P1:04.2): the cream card is drawn exactly as before,
     then scaled x0.78 and placed top-left at (40, 24) over the dark shelf/lamp background, clear of the
     inventor's face, glasses, hands and the oscilloscope.
  2. P5:OV11 (both DATA states, 546.44-550.94 s, on segment P5:03c): same card scaled x0.85, top-left at (300, 20)
     over the wood wall / painting, clear of every head, hand and yellow note.
  Same words, same state timing, same fades, same drawing; only position and size change.

Picture: the v03 assembler (which v04 reuses with -c:v copy) builds the cut list; only those two segments are
re-rendered; every other segment is the identical v03 scratch file (v04 video stream = v03 video-only, checked by
streamhash). Audio: the v04 audio stream is copied byte-for-byte (-c:a copy). No new narration, no generation, GBP 0.
"""
from __future__ import annotations

import importlib.util
import json
import pathlib
import subprocess
import sys

from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("a03", HERE / "assemble_v03_j7205.py")
v3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v3)
m = v3.m

CARD_BOX = (1235, 110, 1853, 400)  # original right-inset card incl. its 7/9 px drop shadow
MOVES = {  # overlay id prefix -> (scale, top-left x, top-left y)
    "P1:OV10": (0.78, 40, 24),
    "P5:OV11": (0.85, 300, 20),
}
SEGS = {"P1:04.2": "P1:OV10", "P5:03c": "P5:OV11"}
V03_SCRATCH = pathlib.Path("/Volumes/data/studio-live/scratch/hos137_cut_v03")

_orig_png = m.render_long_overlay_png


def render_long_overlay_png_v05(ov, state, out_png):
    sid = (state or {}).get("state_id", "")
    mv = next((v for k, v in MOVES.items() if sid.startswith(k + ".")), None)
    if mv is None:
        return _orig_png(ov, state, out_png)
    tmp = out_png.with_name(out_png.stem + "_orig.png")
    _orig_png(ov, state, tmp)
    src = Image.open(tmp).convert("RGBA")
    # nothing may be drawn outside the original card box
    outside = src.copy()
    outside.paste((0, 0, 0, 0), CARD_BOX)
    assert outside.getbbox() is None, f"{sid}: card drawing outside {CARD_BOX}"
    card = src.crop(CARD_BOX)
    sc, x, y = mv
    card = card.resize((round(card.width * sc), round(card.height * sc)), Image.LANCZOS)
    im = Image.new("RGBA", src.size, (0, 0, 0, 0))
    im.alpha_composite(card, (x, y))
    im.save(out_png)
    return out_png


def main():
    args = sys.argv[1:]
    get = lambda k: args[args.index(k) + 1]
    repo_film, live_proj = pathlib.Path(get("--repo-film")), pathlib.Path(get("--live-proj"))
    scratch, out_dir = pathlib.Path(get("--scratch")), pathlib.Path(get("--out-dir"))
    v04 = pathlib.Path(get("--v04"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (scratch / "segs").mkdir(parents=True, exist_ok=True)
    v3.REPO_FILM, v3.LIVE_PROJ = repo_film, live_proj
    m.LONG_TOTAL = v3.NEW_TOTAL
    m.render_long_overlay_png = render_long_overlay_png_v05
    segs, ovs = v3.build_long_cutlist_v03(repo_film, live_proj)

    # The moved overlays must sit wholly inside their one re-rendered segment.
    by = {s["row"]: s for s in segs}
    for rid, oid in SEGS.items():
        o = next(o for o in ovs if o["id"] == oid)
        s = by[rid]
        assert s["edit_in_s"] - 1e-6 <= o["film_in_s"] and o["film_out_s"] <= s["edit_out_s"] + 1e-6, (rid, oid)
        for other in segs:
            if other["row"] != rid:
                assert not [x for x in m.collect_segment_overlay_slices(other, [o], scratch / "ov_chk") if True], (oid, other["row"])

    cg_mod = m.load_cg_module(repo_film)
    rendered = {}
    for rid in SEGS:
        out = m.render_long_segment(by[rid], ovs, cg_mod, scratch, reuse=False)
        rendered[rid] = out
        print("rendered", rid, out, flush=True)

    lines = []
    for s in segs:
        safe = s["row"].replace(":", "_").replace(".", "_")
        p = rendered.get(s["row"]) or (V03_SCRATCH / "segs" / f"{safe}.mp4")
        assert p.exists(), p
        lines.append("file '" + str(p).replace("'", "'\\''") + "'\n")
    concat = scratch / "concat_long_v05.txt"
    concat.write_text("".join(lines))
    vonly = scratch / "hos137_video_only_v05.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0",
                           "-i", str(concat), "-c", "copy", str(vonly)])
    final = out_dir / "hos137_cut_v05_with_music.mp4"
    subprocess.check_call(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(vonly), "-i", str(v04),
                           "-map", "0:v:0", "-map", "1:a:0", "-c", "copy", "-movflags", "+faststart", str(final)])

    def sh(f, sel):
        return subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(f), "-map", sel, "-c", "copy",
                               "-f", "streamhash", "-hash", "sha256", "-"], capture_output=True, text=True).stdout.strip()

    def nf(f):
        return subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                               "stream=nb_read_packets", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout.strip()

    rec = {
        "job": "J7517", "film": "137", "tag": "v05", "base_v04": str(v04), "base_v04_sha256": m.sha256_file(v04),
        "moves": {k: {"scale": v[0], "top_left": [v[1], v[2]], "box_px": [v[1], v[2], v[1] + round(618 * v[0]), v[2] + round(290 * v[0])]} for k, v in MOVES.items()},
        "rerendered_segments": {k: str(p) for k, p in rendered.items()},
        "other_segments_from": str(V03_SCRATCH / "segs"),
        "mp4": str(final), "sha256": m.sha256_file(final), "bytes": final.stat().st_size,
        "video_frames": nf(final), "v04_video_frames": nf(v04),
        "audio_streamhash": sh(final, "0:a"), "v04_audio_streamhash": sh(v04, "0:a"),
    }
    rec["audio_identical"] = rec["audio_streamhash"].split("=")[-1] == rec["v04_audio_streamhash"].split("=")[-1]
    assert rec["audio_identical"] and rec["video_frames"] == rec["v04_video_frames"] == "17885", rec
    (out_dir / "BUILD_MANIFEST_long_v05.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec, indent=1))


if __name__ == "__main__":
    main()
