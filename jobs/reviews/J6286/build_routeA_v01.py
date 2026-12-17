#!/usr/bin/env python3
"""J6286: HOS 013 row 64 Route A plate. t2 f000-f076 (8-frame dissolve f069-f076, f076 = full portrait)
then PD Herbert Spencer portrait in the v03f house archive-card style. 1280x720 24fps silent, 140 frames."""
import hashlib, math, os, subprocess as sp, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, "/Users/benjaminoats/YouTube/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project")
import _build_code_graphics_v03f as hs  # house style: make_base_canvas, paste_doc_card, ease, GOLD/CREAM

FILM = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution")
T2 = FILM / "04_Generated-Clips/archive_v01_retake8/P06_06b_spencer_coined_t2.mp4"
PORTRAIT = FILM / "07_Edit-Project/archive_pulls_v01/raw/who_herbert_spencer.jpg"
OUT_NAS = FILM / "04_Generated-Clips/archive_v01_retake8/P06_06b_spencer_coined_t2_routeA_v01.mp4"
SCR = Path(os.environ.get("STUDIO_SCRATCH", "/private/tmp")) / "J6286"; SCR.mkdir(parents=True, exist_ok=True)
OUT = SCR / OUT_NAS.name
W, H, FPS, N = 1280, 720, 24, 140
D0, D1 = 69, 76          # dissolve frames; alpha (i-68)/8 -> f076 = 1.0, no t2 frame >= f077 used
HOLD_START = D0          # portrait motion clock starts at first dissolve frame
HOLD_DUR = (N - D0) / FPS

def sha(p):
    h = hashlib.sha256(); h.update(Path(p).read_bytes()); return h.hexdigest()

assert sha(T2).startswith("270ce75c"), "t2 hash"
assert sha(PORTRAIT).startswith("23b04a2b"), "portrait hash"
assert not OUT_NAS.exists(), "never overwrite"

raw = sp.run(["ffmpeg", "-v", "error", "-i", str(T2), "-frames:v", "77", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
             capture_output=True, check=True).stdout
t2 = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
assert t2.shape[0] == 77, t2.shape

src = Image.open(PORTRAIT).convert("RGB")   # 1000x1541, aspect 0.649
BW, BH = 520, 800                           # box at 1920x1080 keeps the portrait's own aspect (no stretch)
base = hs.make_base_canvas(1303)

def portrait_frame(i):
    t = (i - HOLD_START) / FPS
    u = t / HOLD_DUR
    shift_x = int(8 * math.sin(2 * math.pi * (t / max(HOLD_DUR, 1.5))))
    im = Image.fromarray(np.roll(base, shift_x, axis=1).copy(), "RGB")
    d = ImageDraw.Draw(im)
    cy = 1080 // 2 + int(10 * math.cos(u * math.pi))
    # gentle push: 1.02 -> 1.07 over ~2.96 s (0.017/s), slower than 04b's 1.02 -> 1.16 over 5.82 s (0.024/s)
    hs.paste_doc_card(im, d, src, BW, BH, 960, cy, zoom=1.02 + 0.05 * hs.ease(u), focus_xy=(0.5, 0.35))
    return np.asarray(im.resize((W, H), Image.Resampling.LANCZOS), dtype=np.float32)

enc = sp.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                "-i", "-", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p",
                "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(OUT)], stdin=sp.PIPE)
for i in range(N):
    if i < D0:
        fr = t2[i]
    else:
        p = portrait_frame(i)
        if i <= D1:
            a = (i - (D0 - 1)) / (D1 - D0 + 1)
            fr = np.uint8(np.clip(t2[i] * (1 - a) + p * a + 0.5, 0, 255))
        else:
            fr = np.uint8(np.clip(p + 0.5, 0, 255))
    if i in (0, 68, 72, 76, 77, 108, 139):
        Image.fromarray(fr).save(SCR / f"f{i:03d}.jpg", quality=90)
    enc.stdin.write(np.ascontiguousarray(fr).tobytes())
enc.stdin.close(); assert enc.wait() == 0
print(OUT, sha(OUT))
