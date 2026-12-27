#!/usr/bin/env python3
"""J7177 v07 F04: P4:08a as an archive composite of the Moulton stereoview (left panel).

Chief ruling on J7179 (27 Dec 00:44Z): Moulton stereoview, NYPL, public domain, left
panel, crop and slow tilt and credit line as proposed in J7179 REPAIR_PROPOSAL_v01.
House look = J2563 v08 archive composite (paper, mat, credit font). 7.06 s, 212 frames
at 30 fps. The view window keeps the whole monument (group top to basin) in frame on
every frame; it tilts slowly from the top of the panel to the bottom, ending on the base.
No label in this row (MONUMENT stays in P4:08b). No paint, fill, freeze or stretch.
"""
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw

EDIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EDIT))
import render_archive_checkpoint_v08 as v08  # noqa: E402

W, H, FPS = v08.W, v08.H, v08.FPS
DUR, FRAMES = 7.06, 212
PANEL = (262, 92, 262 + 1063, 92 + 1143)      # left stereo panel, crop=1063:1143:262:92
VIEW_H = 1052                                   # 92 % of the panel height
DISP_H = 900
CREDIT = 'Ether Monument, Boston Public Garden. John S. Moulton, c.1865-90. NYPL / Public domain'


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', type=Path, required=True)
    ap.add_argument('--source-sha256', required=True)
    ap.add_argument('--out', type=Path, required=True)
    a = ap.parse_args()
    assert sha(a.source) == a.source_sha256
    assert not a.out.exists()
    panel = Image.open(a.source).convert('RGB').crop(PANEL)
    pw, ph = panel.size
    assert (pw, ph) == (1063, 1143)
    disp_w = round(pw * DISP_H / VIEW_H)
    x0 = (W - disp_w) // 2
    proc = subprocess.Popen(
        ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
         '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-an', '-c:v', 'libx264', '-preset', 'veryfast',
         '-crf', '18', '-pix_fmt', 'yuv420p', str(a.out)], stdin=subprocess.PIPE)
    luma, tops = [], []
    for n in range(FRAMES):
        t = n / FPS
        top = (ph - VIEW_H) * (t / DUR)            # float window: smooth, no integer steps
        view = panel.resize((disp_w, DISP_H), Image.Resampling.LANCZOS,
                            box=(0, top, pw, top + VIEW_H))
        canvas = Image.new('RGB', (W, H), v08.PAPER)
        v08.paste_mat(canvas, view, (x0, 48))
        v08.draw_credit(ImageDraw.Draw(canvas), CREDIT)
        luma.append(v08.luma_ok(canvas)[0])
        tops.append(round(top, 3))
        if n in (0, 106, 211):
            canvas.save(a.out.with_name(f'{a.out.stem}_f{n:03d}.png'))
        proc.stdin.write(canvas.tobytes())
    proc.stdin.close()
    assert proc.wait() == 0
    assert all(luma)
    probe = json.loads(subprocess.check_output(
        ['ffprobe', '-v', 'error', '-count_frames', '-show_streams', '-of', 'json', str(a.out)]))['streams']
    assert len(probe) == 1 and int(probe[0]['nb_read_frames']) == FRAMES
    print(json.dumps({'path': str(a.out), 'sha256': sha(a.out), 'frames': FRAMES, 'fps': FPS,
                      'panel_crop': PANEL, 'view_h': VIEW_H, 'display': [disp_w, DISP_H],
                      'display_origin': [x0, 48], 'scale': round(DISP_H / VIEW_H, 4),
                      'window_top_first_last': [tops[0], tops[-1]], 'credit': CREDIT}))


if __name__ == '__main__':
    main()
