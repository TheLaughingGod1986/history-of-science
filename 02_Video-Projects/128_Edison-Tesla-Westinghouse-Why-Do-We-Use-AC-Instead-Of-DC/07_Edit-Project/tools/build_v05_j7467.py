#!/usr/bin/env python3
"""J7467 cut_v05 picture: from cut_v04 picture (video_v04.mp4, 18973 frames) with
 1. J6962 adopted FIX: P1:03a split at 19.900 s. 16.800-19.900 s = P1:03a re-rendered at 3.100 s with the
    same label PNG (WAR OF CURRENTS, fades out by 19.75 s); 19.900-22.167 s = kept flow_n2_safetya (sha 8f7fdcf5), 0.00-2.267 s.
 2. Timing edit only: every cut-list row starts at frame round(timeline_in*30) again (v03 concat had drifted up to
    9 frames early). Each row is nearest-frame resampled to its cut-list length (dups/drops spread, ~1 frame per row).
 Output frame count = round(632.714*30) = 18981 (matches the audio). No new picture, no generation.
Usage: build_v05_j7467.py <cuts_v04.json> <v03_frames.csv> <video_v04.mp4> <segP1_03a> <segSafety> <out_cuts.json> <out_map.json> <out.mp4>"""
import json, csv, subprocess, sys, math
import numpy as np
cuts_p, frames_csv, v04, seg_a, seg_b, out_cuts, out_map, out_mp4 = sys.argv[1:9]
W, H, FPS = 1920, 1080, 30
FS = W * H * 3 // 2
c4 = json.load(open(cuts_p))
rows = list(csv.reader(open(frames_csv)))
kf = [i for i, r in enumerate(rows) if r[0] == '1']
v4 = [k if k < 16362 else k - 301 for k in kf if not (16362 <= k < 16663)]
N4 = 18973
src_start = v4[:len(c4)]
assert src_start[0] == 0 and len(src_start) == 150
src_end = src_start[1:] + [N4]
TOT = round(632.714 * FPS)
tgt = [round(r['timeline_in'] * FPS) for r in c4] + [TOT]
I = [i for i, r in enumerate(c4) if r['row'] == 'P1:03a'][0]
SPLIT = round(19.900 * FPS)
assert tgt[I] == 504 and tgt[I + 1] == 665 and SPLIT == 597
# target frame -> ('v4', idx) | ('a', idx) | ('b', idx)
fmap = []
for i in range(len(c4)):
    T0, T1 = tgt[i], tgt[i + 1]
    if i == I:
        fmap += [('a', j) for j in range(SPLIT - T0)] + [('b', j) for j in range(T1 - SPLIT)]
        continue
    L, Lp = src_end[i] - src_start[i], T1 - T0
    fmap += [('v4', src_start[i] + min(L - 1, (j * L) // Lp)) for j in range(Lp)]
assert len(fmap) == TOT
v4idx = [x[1] for x in fmap if x[0] == 'v4']
assert all(b >= a for a, b in zip(v4idx, v4idx[1:]))
count = np.zeros(N4, int)
for x in v4idx: count[x] += 1
# cut list v05
c5 = []
for r in c4:
    if r['row'] == 'P1:03a':
        a = dict(r); a['timeline_out'] = 19.9
        b = dict(r); b.update(row='P1:03a2', timeline_in=19.9, source='flow_n2_safetya',
                              note='J7467: J6962 adopted FIX, kept N2:SAFETYa clip 0.00-2.267 s under "deadly high-voltage risks"')
        c5 += [a, b]
    else:
        c5.append(r)
json.dump(c5, open(out_cuts, 'w'), indent=1)
segrows = []
for i, r in enumerate(c4):
    segrows.append(dict(row=r['row'], plan_in_s=r['timeline_in'], v04_first_frame=src_start[i], v04_frames=src_end[i] - src_start[i],
                        v05_first_frame=tgt[i], v05_frames=tgt[i + 1] - tgt[i], change_frames=(tgt[i + 1] - tgt[i]) - (src_end[i] - src_start[i])))
json.dump(dict(total_frames=TOT, split_frame=SPLIT, rows=segrows), open(out_map, 'w'), indent=1)
def load(p, n):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], capture_output=True, check=True).stdout
    assert len(raw) == n * FS, (p, len(raw) / FS)
    return [raw[k * FS:(k + 1) * FS] for k in range(n)]
A = load(seg_a, SPLIT - 504); B = load(seg_b, 665 - SPLIT)
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', v04, '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}', '-framerate', str(FPS), '-i', '-',
    '-vf', 'setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv', '-r', '30', '-fps_mode', 'cfr',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-profile:v', 'high', '-pix_fmt', 'yuv420p',
    '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out_mp4], stdin=subprocess.PIPE)
written = 0; inserted = False
for s in range(N4):
    fr = dec.stdout.read(FS)
    assert len(fr) == FS, s
    if s == src_start[I] and not inserted:
        for f in A + B: enc.stdin.write(f); written += 1
        inserted = True
    for _ in range(count[s]): enc.stdin.write(fr); written += 1
    if s % 2000 == 0: print('src', s, 'written', written, flush=True)
assert dec.stdout.read(1) == b''
enc.stdin.close(); assert enc.wait() == 0 and dec.wait() == 0
assert written == TOT, written
print('wrote', out_mp4, written, 'frames')
