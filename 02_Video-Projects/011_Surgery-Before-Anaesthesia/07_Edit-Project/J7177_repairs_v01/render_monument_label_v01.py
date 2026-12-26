#!/usr/bin/env python3
"""J7177 F07: re-render P4:08b_arch_ether_monument with MONUMENT clear of the photo mat.

Same source (DSC04197, CC0), same 159 frames at 30 fps, same vertical drift, same
relative label window [3.36, 4.86) s and credit spans as J2563 v08. Only change: the
label baseline moves from y=918 (crossing the image/mat border at 948/962) to the
clear paper margin below the mat. Credit and label are never on screen together.
"""
import argparse, hashlib, json, math, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw

EDIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EDIT))
import render_archive_checkpoint_v08 as v08  # noqa: E402

W, H, FPS = v08.W, v08.H, v08.FPS
DUR, FRAMES = 5.3, 159
LABEL_REL = (352.86 - 349.5, 354.36 - 349.5)       # 3.36 .. 4.86 s, unchanged
CREDIT_REL = [(0.0, LABEL_REL[0]), (LABEL_REL[1], DUR)]
CREDIT = 'Ether Monument (1868), Boston Public Garden / CC0'
MAT_BOTTOM = 48 + 900 + 14                           # 962
SRC_SHA = 'a97f61e85f4104044202a05b355d0754d07a3abc64e27a34e470e3b918c490fd'


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def draw_label_clear(d, text):
    f = v08.font(58)
    box = d.textbbox((0, 0), text, font=f)
    y = MAT_BOTTOM + 8 - box[1]                     # glyph top 8 px below the mat
    d.text(((W - box[2]) / 2, y), text, font=f, fill=v08.CREAM)
    top, bottom = y + box[1], y + box[3]
    assert top >= MAT_BOTTOM + 8 and bottom <= H - 24, (top, bottom)
    return top, bottom


def frame(monument, n):
    t = n / FPS
    canvas = Image.new('RGB', (W, H), v08.PAPER)
    d = ImageDraw.Draw(canvas)
    sw, sh = monument.size
    view_h = int(sw * 900 / 1760)
    top = int((sh - view_h) * (t / DUR))
    crop = monument.crop((0, top, sw, top + view_h)).resize((1760, 900), Image.Resampling.LANCZOS)
    v08.paste_mat(canvas, crop, (80, 48))
    label = None
    if LABEL_REL[0] <= t < LABEL_REL[1]:
        label = draw_label_clear(d, 'MONUMENT')
    elif any(b <= t < e for b, e in CREDIT_REL):
        v08.draw_credit(d, CREDIT)
    return canvas, label


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    a = ap.parse_args()
    assert sha(a.source) == SRC_SHA
    assert not a.out.exists()
    monument = Image.open(a.source).convert('RGB')
    proc = subprocess.Popen(
        ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
         '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'veryfast',
         '-crf', '18', '-pix_fmt', 'yuv420p', str(a.out)], stdin=subprocess.PIPE)
    label_box, luma = None, []
    for n in range(FRAMES):
        canvas, lb = frame(monument, n)
        label_box = label_box or lb
        luma.append(v08.luma_ok(canvas))
        if n in (round(3.36 * FPS) + 22, 40):
            canvas.save(a.out.with_name(f'{a.out.stem}_f{n:03d}.png'))
        proc.stdin.write(canvas.tobytes())
    proc.stdin.close()
    assert proc.wait() == 0
    assert all(ok for ok, _, _ in luma)
    probe = json.loads(subprocess.check_output(
        ['ffprobe', '-v', 'error', '-count_frames', '-show_streams', '-of', 'json', str(a.out)]))['streams']
    assert len(probe) == 1 and int(probe[0]['nb_read_frames']) == FRAMES
    print(json.dumps({'path': str(a.out), 'sha256': sha(a.out), 'frames': FRAMES,
                      'label_rel_s': LABEL_REL, 'credit_rel_s': CREDIT_REL,
                      'label_glyph_y': label_box, 'mat_bottom_y': MAT_BOTTOM}))


if __name__ == '__main__':
    main()
