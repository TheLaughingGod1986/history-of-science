#!/usr/bin/env python3
"""J7177 v07 evidence: full decode frame counts, used-window coverage, magenta scan on P4:07a
(original vs fixed crop), half-second sheets and full-size frames for P4:07a and P4:08a."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

N = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips')
ORIG = N / 'J5668_clips_v01/P4_07a_lite8s_t01_silent.mp4'
F05 = N / 'J7177_repairs_v07/P4_07a_lite8s_t01_crop1080x608_v07_silent.mp4'
F04 = N / 'J7177_repairs_v07/P4_08a_arch_ether_monument_moulton_v07.mp4'
EV = Path(sys.argv[1]); EV.mkdir(parents=True, exist_ok=True)


def frames(p, w, h):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(p), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    a = np.frombuffer(raw, np.uint8)
    return a.reshape(-1, h, w, 3)


def magenta(f):
    # calibrated on the original: (r+b)/2-g peaks 86 on f128 and 107 on f129 at the spot,
    # and stays <= 50 on every other frame
    r, g, b = (f[..., i].astype(int) for i in range(3))
    return int(((r + b) / 2 - g > 60).sum())


out = {}
o = frames(ORIG, 1280, 720); c = frames(F05, 1920, 1080); m = frames(F04, 1920, 1080)
used05 = int(np.ceil(5.35 * 24)); used04 = int(np.ceil(7.06 * 30))
out['P4:07a'] = {'orig_frames': len(o), 'new_frames': len(c), 'used_frames_needed': used05,
                 'magenta_px_orig_per_frame_nonzero': {i: magenta(f) for i, f in enumerate(o[:used05]) if magenta(f)},
                 'magenta_px_new_max_over_used': max(magenta(f) for f in c[:used05]),
                 'magenta_px_new_nonzero_outside_window': {i: magenta(f) for i, f in enumerate(c) if i >= used05 and magenta(f)}}
out['P4:08a'] = {'frames': len(m), 'used_frames_needed': used04,
                 'distinct_consecutive_frames': int(sum((np.abs(a.astype(int) - b).sum() > 0) for a, b in zip(m, m[1:]))) + 1}
assert len(c) == 192 and len(m) == 212 and used04 <= 212 and used05 <= 192
assert 128 in out['P4:07a']['magenta_px_orig_per_frame_nonzero']
assert out['P4:07a']['magenta_px_new_max_over_used'] == 0


def sheet(arr, fps, dur, name, label):
    ts = [round(x * 0.5, 2) for x in range(int(dur / 0.5) + 1) if x * 0.5 < dur]
    th = [Image.fromarray(arr[min(int(round(t * fps)), len(arr) - 1)]).resize((384, 216)) for t in ts]
    cols = 4; rows = -(-len(th) // cols)
    s = Image.new('RGB', (cols * 384, rows * 236), (20, 20, 20)); d = ImageDraw.Draw(s)
    for i, (t, im) in enumerate(zip(ts, th)):
        x, y = (i % cols) * 384, (i // cols) * 236
        s.paste(im, (x, y + 20)); d.text((x + 4, y + 4), f'{label} src {t:.2f}s f{int(round(t*fps))}', fill=(255, 255, 0))
    s.save(EV / name, quality=90)


sheet(c[:used05], 24, 5.35, 'p407a_v07_halfsecond_sheet.jpg', 'P4:07a v07')
sheet(m, 30, 7.06, 'p408a_v07_halfsecond_sheet.jpg', 'P4:08a v07')
for n in (0, 64, 128): Image.fromarray(c[n]).save(EV / f'p407a_v07_f{n:03d}_fullsize.png')
for n in (0, 106, 211): Image.fromarray(m[n]).save(EV / f'p408a_v07_f{n:03d}_fullsize.png')
Image.fromarray(c[128]).crop((1500, 700, 1920, 1080)).save(EV / 'p407a_v07_f128_lowerright.png')
(EV / 'CHECKS_v07.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out))
