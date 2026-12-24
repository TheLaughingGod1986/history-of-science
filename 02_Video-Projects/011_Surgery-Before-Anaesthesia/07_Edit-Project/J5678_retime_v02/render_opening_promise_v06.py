"""J5678 v02: Render retimed opening promise code graphic P1:02_cg_promise_v01.mp4.

Per J5663 DECISION.md:
  'Its P1:07a three-object promise graphic is provisional at the old time, even if
   rendered. Do not accept it as a 15-second promise fix. Rebuild or omit it in the
   new opening according to the accepted script/VO; retain the files.'

Builds a new versioned house code graphic (GBP 0 / 0 generative credits, Python/Pillow/ffmpeg)
in the exact smooth candlelit walnut + aged-parchment cartographic style proven PASS in
J5842_graphics_v05c, timed strictly to accepted take02 (4.20-10.40 s, 6.20 s, 186 frames @ 30 fps):
  - No label before 5.00 s (respects script lock 'no label before 0:05')
  - Cue 1: [5.00, 5.98) 'the gas' (anchor 'gas,' at 4.98 s) -> oiled-silk gas bag medallion
  - Cue 2: [6.04, 7.12) 'country doctor' (anchor 'doctor,' at 6.04 s) -> physician's bag medallion
  - Cue 3: [7.16, 9.92) 'the demonstration' (anchor 'demonstration' at 7.16 s) -> two-necked glass globe medallion

Preserves all previous renders (J5842_graphics_v05c/P1_07a_cg_three_chapters_map.mp4 untouched).
"""
import hashlib
import json
import math
import pathlib
import subprocess
import sys
import numpy as np
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
EDIT_DIR = HERE.parent
FILM_DIR = EDIT_DIR.parent
sys.path.insert(0, str(EDIT_DIR))
import render_graphics_repairs_v05c as g

W, H, FPS = 1920, 1080, 30
IN_S = 4.20
OUT_S = 10.40
DUR_S = round(OUT_S - IN_S, 3)  # 6.20 s
FRAMES = round(DUR_S * FPS)  # 186 frames

NAS_OUT_DIR = pathlib.Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/"
    "011_Surgery-Before-Anaesthesia/07_Edit-Project/J5678_graphics_v06"
)
OUT_MP4 = NAS_OUT_DIR / "P1_02_cg_promise_v01.mp4"
OUT_SHEET = NAS_OUT_DIR / "P1_02_cg_promise_v01_checks.jpg"


def sha_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def build_cues():
    stt = json.loads((FILM_DIR / "02_Voiceover/J5702/stt_take02/stt_raw.json").read_text())
    words = [
        dict(w, raw_index=i)
        for i, w in enumerate(stt["words"])
        if w.get("type") == "word"
    ]
    # Verify exact Scribe anchor word timestamps
    w_gas = next(w for w in words if w["text"] == "gas," and 4.5 <= w["start"] <= 5.5)
    w_doc = next(w for w in words if w["text"] == "doctor," and 5.5 <= w["start"] <= 6.8)
    w_dem = next(w for w in words if w["text"] == "demonstration" and 6.8 <= w["start"] <= 8.2)
    w_not = next(w for w in words if w["text"] == "notice." and 9.0 <= w["start"] <= 10.2)

    cues = [
        {
            "kind": "spoken_label",
            "text": "the gas",
            "anchor_text": "gas,",
            "spoken_in_s": round(w_gas["start"], 3),
            "in_s": 5.00,  # >= 4.98 anchor start AND >= 5.00 no-label-before-5s rule
            "out_s": 5.98,
            "duration_s": 0.98,
        },
        {
            "kind": "spoken_label",
            "text": "country doctor",
            "anchor_text": "country doctor,",
            "spoken_in_s": round(w_doc["start"], 3),
            "in_s": 6.04,
            "out_s": 7.12,
            "duration_s": 1.08,
        },
        {
            "kind": "spoken_label",
            "text": "the demonstration",
            "anchor_text": "demonstration",
            "spoken_in_s": round(w_dem["start"], 3),
            "in_s": 7.16,
            "out_s": round(w_not["end"], 3),  # 9.92 s
            "duration_s": round(w_not["end"] - 7.16, 3),
        },
    ]
    for a, b in zip(cues, cues[1:]):
        assert a["out_s"] <= b["in_s"]
    for c in cues:
        assert c["in_s"] >= 5.00
        assert c["in_s"] >= c["spoken_in_s"]
        assert 0.80 <= (c["out_s"] - c["in_s"]) <= 4.00
        assert len(c["text"].split()) <= 4
    return cues


def render_frame(t: float, cues) -> Image.Image:
    im = g.walnut_bg(t)
    a = IN_S + t
    intro_p = min(1.0, (t + 0.35) / 1.15)

    px0, py0 = 170, 235
    pw, ph = g.PARCHMENT_MAP_SHEET.size
    g.paste_with_shadow(im, g.PARCHMENT_MAP_SHEET, px0, py0, blur=18)

    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    # Double engraved cartographic border + brass clasps (matches J5842_graphics_v05c)
    d.rectangle((px0, py0, px0 + pw, py0 + ph), outline=(*g.INK, 215), width=4)
    d.rectangle((px0 + 18, py0 + 18, px0 + pw - 18, py0 + ph - 18), outline=(*g.INK_SOFT, 180), width=2)
    for cx, cy in (
        (px0 + 18, py0 + 18),
        (px0 + pw - 18, py0 + 18),
        (px0 + 18, py0 + ph - 18),
        (px0 + pw - 18, py0 + ph - 18),
    ):
        d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=(*g.GOLD_MUTED, 210), outline=(*g.INK, 220), width=2)

    # Graticule & terrain contours (zero text inside map)
    for gx in range(px0 + 180, px0 + pw - 120, 220):
        d.line((gx, py0 + 22, gx, py0 + ph - 22), fill=(*g.INK_SOFT, 55), width=2)
    for gy in range(py0 + 135, py0 + ph - 80, 145):
        d.line((px0 + 22, gy, px0 + pw - 22, gy), fill=(*g.INK_SOFT, 55), width=2)

    contour_a = [(240 + 48 * i, 335 + 34 * math.sin(i * 0.55) + 14 * math.cos(i * 1.1)) for i in range(11)]
    contour_b = [(980 + 52 * i, 745 - 30 * math.sin(i * 0.60) + 12 * math.sin(i * 1.2)) for i in range(13)]
    contour_c = [(460 + 44 * i, 790 - 24 * math.cos(i * 0.55)) for i in range(10)]
    for poly in (contour_a, contour_b, contour_c):
        d.line(poly, fill=(*g.INK_SOFT, 115), width=3)

    # Compass rose lower-left (pure visual motif, zero text)
    cx, cy = 325, 735
    r_outer = 68 * intro_p
    if r_outer > 8:
        d.ellipse((cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer), fill=(*g.PARCHMENT_LO, 180), outline=(*g.INK, 225), width=3)
        d.ellipse((cx - r_outer * 0.78, cy - r_outer * 0.78, cx + r_outer * 0.78, cy + r_outer * 0.78), outline=(*g.GOLD_MUTED, 210), width=2)
        rot = 0.08 * math.sin(t * 0.9)
        for k in range(8):
            ang = k * math.pi / 4 + rot
            r_len = (64 if k % 2 == 0 else 40) * intro_p
            col = (*g.INK, 235) if k % 2 == 0 else (*g.INK_SOFT, 185)
            d.line((cx, cy, cx + r_len * math.cos(ang), cy + r_len * math.sin(ang)), fill=col, width=4 if k % 2 == 0 else 2)
        d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=(*g.GOLD, 245), outline=(*g.INK, 235), width=2)

    # Continuous inked journey route drawing steadily across the three stops
    arc_p = min(1.0, (t + 0.25) / max(1.0, DUR_S * 0.78))
    pts = []
    steps = 96
    for i in range(int(steps * arc_p) + 1):
        u = i / steps
        x = 395 + 1140 * u
        y = 620 - 145 * math.sin(math.pi * u) + 22 * math.sin(2 * math.pi * u)
        pts.append((x, y))
    for i in range(0, len(pts) - 1, 2):
        d.line((pts[i], pts[min(i + 1, len(pts) - 1)]), fill=(*g.INK, 235), width=6)

    # Three period-object medallions along the route (gas bag, doctor's bag, two-necked globe)
    c1, c2, c3 = cues
    x1, y1 = 620, 525
    x2, y2 = 1045, 488
    x3, y3 = 1455, 578
    for wx, wy in ((x1, y1), (x2, y2), (x3, y3)):
        d.ellipse((wx - 28, wy - 28, wx + 28, wy + 28), fill=(*g.PARCHMENT_LO, 235), outline=(*g.INK, 200), width=3)
        d.ellipse((wx - 11, wy - 11, wx + 11, wy + 11), fill=(*g.GOLD_MUTED, 215))

    # Stop 1: oiled-silk gas bag with wooden mouthpiece (Davy 1800, no modern balloon)
    if a >= c1["in_s"]:
        p1 = min(1.0, (a - c1["in_s"]) / 0.30)
        d.ellipse((x1 - 46, y1 - 46, x1 + 46, y1 + 46), fill=(*g.WALNUT_MID, int(245 * p1)), outline=(*g.GOLD_BRIGHT, int(255 * p1)), width=5)
        d.ellipse((x1 - 15, y1 - 15, x1 + 15, y1 + 15), fill=(*g.GOLD_BRIGHT, int(255 * p1)))
        # Oiled-silk pouch + tapered mouthpiece
        d.rounded_rectangle((x1 - 48, y1 - 142, x1 + 26, y1 - 74), radius=24, fill=(*g.WALNUT_MID, int(225 * p1)), outline=(*g.INK, int(245 * p1)), width=4)
        d.polygon([(x1 + 22, y1 - 118), (x1 + 60, y1 - 128), (x1 + 60, y1 - 92), (x1 + 22, y1 - 102)], fill=(*g.GOLD_MUTED, int(235 * p1)), outline=(*g.INK, int(245 * p1)), width=3)
        d.line((x1 - 30, y1 - 116, x1 + 8, y1 - 116), fill=(*g.GOLD_BRIGHT, int(210 * p1)), width=3)

    # Stop 2: country doctor's leather bag (Crawford Long 1842)
    if a >= c2["in_s"]:
        p2 = min(1.0, (a - c2["in_s"]) / 0.30)
        d.ellipse((x2 - 46, y2 - 46, x2 + 46, y2 + 46), fill=(*g.WALNUT_MID, int(245 * p2)), outline=(*g.GOLD_BRIGHT, int(255 * p2)), width=5)
        d.ellipse((x2 - 15, y2 - 15, x2 + 15, y2 + 15), fill=(*g.GOLD_BRIGHT, int(255 * p2)))
        # Leather Gladstone bag + arched handle + brass clasp
        d.arc((x2 - 24, y2 - 160, x2 + 24, y2 - 124), start=180, end=360, fill=(*g.INK, int(245 * p2)), width=5)
        d.rounded_rectangle((x2 - 52, y2 - 140, x2 + 52, y2 - 70), radius=12, fill=(*g.WALNUT_MID, int(230 * p2)), outline=(*g.INK, int(245 * p2)), width=4)
        d.rectangle((x2 - 10, y2 - 118, x2 + 10, y2 - 98), fill=(*g.GOLD_BRIGHT, int(245 * p2)), outline=(*g.INK, int(235 * p2)), width=2)

    # Stop 3: two-necked glass ether globe with internal sponge & valved mouthpiece (Boston 1846; zero visible vapour)
    if a >= c3["in_s"]:
        p3 = min(1.0, (a - c3["in_s"]) / 0.30)
        d.ellipse((x3 - 46, y3 - 46, x3 + 46, y3 + 46), fill=(*g.WALNUT_MID, int(245 * p3)), outline=(*g.GOLD_BRIGHT, int(255 * p3)), width=5)
        d.ellipse((x3 - 15, y3 - 15, x3 + 15, y3 + 15), fill=(*g.GOLD_BRIGHT, int(255 * p3)))
        # Clear two-necked glass globe icon (top inlet neck + right valved mouthpiece + amber sponge inside)
        d.ellipse((x3 - 46, y3 - 154, x3 + 30, y3 - 78), fill=(*g.CREAM, int(205 * p3)), outline=(*g.INK, int(245 * p3)), width=4)
        d.ellipse((x3 - 28, y3 - 126, x3 + 12, y3 - 92), fill=(*g.GOLD, int(215 * p3)), outline=(*g.INK_SOFT, int(225 * p3)), width=2)
        d.rectangle((x3 - 16, y3 - 174, x3 + 0, y3 - 150), fill=(*g.PARCHMENT_HI, int(230 * p3)), outline=(*g.INK, int(245 * p3)), width=3)
        d.rectangle((x3 + 26, y3 - 126, x3 + 64, y3 - 108), fill=(*g.GOLD_MUTED, int(235 * p3)), outline=(*g.INK, int(245 * p3)), width=3)

    im.alpha_composite(layer)

    # Strictly one spoken label at a time, >= 5.00 s, high contrast cream Didot italic on dark walnut header
    active = next((c for c in cues if c["in_s"] <= a < c["out_s"]), None)
    if active:
        alpha = g.smooth_alpha(a, active["in_s"], active["out_s"], 0.20, 0.16)
        g.draw_centered(im, active["text"], 114, 78, g.CREAM, alpha)
    return im


def main():
    cues = build_cues()
    NAS_OUT_DIR.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        f"{W}x{H}",
        "-r",
        str(FPS),
        "-i",
        "-",
        "-an",
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        "16",
        "-preset",
        "medium",
        "-movflags",
        "+faststart",
        str(OUT_MP4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    samples = {}
    sample_times = [0.30, 1.20, 2.30, 4.30]  # abs 4.50 (pre-5s), 5.40 (gas), 6.50 (doctor), 8.50 (demonstration)
    sample_frames = {round(st * FPS): st for st in sample_times}
    luma_stats = []
    for idx in range(FRAMES):
        t = idx / FPS
        im = render_frame(t, cues)
        if idx in sample_frames:
            ok, mean, p95 = g.luma_ok(im)
            arr = np.asarray(im.resize((480, 270)).convert("L"), dtype=np.float32)
            std = float(arr.std())
            assert ok, f"near-black FAIL at t={t}: mean={mean}, p95={p95}"
            luma_stats.append(
                {
                    "local_s": round(t, 3),
                    "abs_s": round(IN_S + t, 3),
                    "mean": round(mean, 2),
                    "p95": round(p95, 2),
                    "std": round(std, 2),
                    "luma_ok": ok,
                }
            )
            samples[idx] = im.convert("RGB")
        proc.stdin.write(im.convert("RGB").tobytes())
    proc.stdin.close()
    err = proc.stderr.read().decode("utf-8", errors="replace")
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg failed ({ret}): {err[-500:]}")

    # Save 2x2 verification sheet on NAS
    sheet = Image.new("RGB", (1920, 1080), (20, 14, 10))
    positions = [(0, 0), (960, 0), (0, 540), (960, 540)]
    for (idx, frame_im), (ox, oy) in zip(sorted(samples.items()), positions):
        sheet.paste(frame_im.resize((960, 540), Image.Resampling.LANCZOS), (ox, oy))
    sheet.save(OUT_SHEET, quality=92)

    # Probe rendered MP4
    probe = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-count_frames",
                "-show_streams",
                "-show_format",
                "-of",
                "json",
                str(OUT_MP4),
            ],
            text=True,
        )
    )
    vstreams = [s for s in probe["streams"] if s["codec_type"] == "video"]
    astreams = [s for s in probe["streams"] if s["codec_type"] == "audio"]
    assert len(vstreams) == 1 and len(astreams) == 0
    vs = vstreams[0]
    nb_frames = int(vs["nb_read_frames"])
    assert nb_frames == FRAMES
    assert int(vs["width"]) == W and int(vs["height"]) == H

    mp4_sha = sha_file(OUT_MP4)
    sheet_sha = sha_file(OUT_SHEET)
    manifest = {
        "job": "J5678",
        "version": "v06",
        "spend_gbp": 0,
        "credits_used": 0,
        "status": "rebuilt_opening_promise_graphic_requires_j5669_acceptance",
        "supersedes_provisional": "J5842_graphics_v05c/P1_07a_cg_three_chapters_map.mp4 (retained untouched)",
        "rows": [
            {
                "row_id": "P1:02_cg_promise",
                "replaces_old_row": "P1:07a_cg_three_chapters_map",
                "path": str(OUT_MP4),
                "bytes": OUT_MP4.stat().st_size,
                "sha256": mp4_sha,
                "check_sheet_path": str(OUT_SHEET),
                "check_sheet_sha256": sheet_sha,
                "width": W,
                "height": H,
                "fps": FPS,
                "frames": nb_frames,
                "duration_s": round(float(probe["format"]["duration"]), 6),
                "audio_streams": 0,
                "in_s": IN_S,
                "out_s": OUT_S,
                "plan_duration_s": DUR_S,
                "cues": cues,
                "luma_checks": luma_stats,
            }
        ],
    }
    (HERE / "OPENING_GRAPHICS_MANIFEST_v06.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )
    (NAS_OUT_DIR / "OPENING_GRAPHICS_MANIFEST_v06.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )
    print(f"PASS: rendered {OUT_MP4.name} ({nb_frames} frames, sha={mp4_sha[:12]})")
    print("Luma checks:", luma_stats)


if __name__ == "__main__":
    main()
