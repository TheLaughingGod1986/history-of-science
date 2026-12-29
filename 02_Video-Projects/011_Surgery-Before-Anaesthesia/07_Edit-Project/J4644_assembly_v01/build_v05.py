#!/usr/bin/env python3
"""J4644 v05: J7334 Chief-ruled picture fixes beside the v01/v03 candidate.

Changes only: row 48 (P4:03a) dissolve -> hard cut on the source's own static page frames,
credit on until the cut; row 59 (P4:08b) crop drift held near the top so the seated
figure's head stays in frame; rows 77/87 use the J4644-graphics-v04 renders (words from
the row start / first drawing on the cut); light temporal luma grain on brown-card rows
(stripes in the drawn background). Narration, 89 rows, row times and the v03 sound mix are
unchanged. No generation, money, upload or scheduling.
"""
import hashlib, importlib.util, json, math, os, shutil, subprocess as sp, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
EDIT = HERE.parent
ROOT = HERE.parents[3]
OWB = Path(os.environ.get('OWB', Path.home() / 'YouTube/orbit-with-ben'))
FILM_NAS = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
V02 = Path('/Volumes/MiniWork/scratch/J4644-picture-v02')
S03 = Path('/Volumes/MiniWork/scratch/J4644-sound-v03')
G04 = Path('/Volumes/MiniWork/scratch/J4644-graphics-v04')
OUT = Path('/Volumes/MiniWork/scratch/J4644-v05')
FPS = 30
GRAIN = 'noise=c0s=4:c0f=t+u'


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def run(cmd):
    sp.run(list(map(str, cmd)), check=True)


def dump(p, d):
    Path(p).write_text(json.dumps(d, indent=2) + '\n')


def frames_of(p):
    d = json.loads(sp.check_output(['ffprobe', '-v', 'error', '-count_frames', '-show_streams', '-of', 'json', str(p)]))
    return int(next(s for s in d['streams'] if s['codec_type'] == 'video')['nb_read_frames'])


def decode(p):
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', str(p), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    return np.frombuffer(raw, np.uint8).reshape(-1, 1080, 1920, 3)


def encode(frames, out):
    proc = sp.Popen(['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30', '-i', '-',
                     '-an', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', str(out)], stdin=sp.PIPE)
    for f in frames:
        proc.stdin.write(np.ascontiguousarray(f).tobytes())
    proc.stdin.close()
    assert proc.wait() == 0


def patent_hard_cut(src, out):
    """Source frames 0-60 = page 1 with credit, 61-84 = dissolve, 85+ = page 2 (both pages static).
    Hard cut at the dissolve midpoint (frame 73): page 1 runs to 72, page 2 from 73. Each side is
    filled from that page's own clean frames, so nothing is blended and the frame count stays 142."""
    f = decode(src)
    assert len(f) == 142, len(f)
    seq = list(f[0:61]) + list(f[49:61]) + list(f[86:99]) + list(f[86:142])
    assert len(seq) == 142
    encode(seq, out)
    Image.fromarray(f[60]).save(out.with_name(out.stem + '_page1_f060.png'))
    Image.fromarray(f[86]).save(out.with_name(out.stem + '_page2_f086.png'))
    return {'cut_frame': 73, 'cut_rel_s': 2.433, 'page1_frames': '0-60 then 49-60', 'page2_frames': '86-98 then 86-141',
            'credit': 'page 1 credit stays on until the cut'}


def monument_reframe(out, top_max=180):
    spec = importlib.util.spec_from_file_location('m', EDIT / 'J7177_repairs_v01/render_monument_label_v01.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    src = EDIT.parent / '07_Edit-Project/J2563_archive_sources_v08/P4_08b_ether_monument.jpg'
    if not src.exists():
        src = FILM_NAS / '07_Edit-Project/J2563_archive_sources_v08/P4_08b_ether_monument.jpg'
    assert sha(src) == m.SRC_SHA
    mon = Image.open(src).convert('RGB')
    sw, sh = mon.size
    view_h = int(sw * 900 / 1760)
    seq = []
    for n in range(m.FRAMES):
        t = n / m.FPS
        top = top_max * (t / m.DUR)
        crop = mon.resize((1760, round(sh * 1760 / sw)), Image.Resampling.LANCZOS, box=(0, 0, sw, sh)) if n == 0 else None
        if n == 0:
            full = crop
        y = top * 1760 / sw
        y0 = int(math.floor(y)); fr = y - y0
        a = np.asarray(full.crop((0, y0, 1760, y0 + 901)), np.float32)
        view = (a[:900] * (1 - fr) + a[1:901] * fr).clip(0, 255).astype(np.uint8)
        canvas = Image.new('RGB', (m.W, m.H), m.v08.PAPER)
        from PIL import ImageDraw
        d = ImageDraw.Draw(canvas)
        m.v08.paste_mat(canvas, Image.fromarray(view), (80, 48))
        if m.LABEL_REL[0] <= t < m.LABEL_REL[1]:
            m.draw_label_clear(d, 'MONUMENT')
        elif any(b <= t < e for b, e in m.CREDIT_REL):
            m.v08.draw_credit(d, m.CREDIT)
        if n in (0, 79, 158):
            canvas.save(out.with_name(f'{out.stem}_f{n:03d}.png'))
        seq.append(np.asarray(canvas))
    encode(seq, out)
    return {'source_sha256': m.SRC_SHA, 'crop_top_source_px': [0, top_max], 'view_h_source_px': view_h,
            'note': 'sub-pixel drift down 0-180 source px (was 0-1479); turban top ~289 px stays in frame'}


def is_card(row_render):
    a = decode_one(row_render)
    luma = a[..., 0] * .299 + a[..., 1] * .587 + a[..., 2] * .114
    return float(((luma >= 26) & (luma <= 46)).mean())


def decode_one(p):
    n = frames_of(p) // 2
    raw = sp.check_output(['ffmpeg', '-v', 'error', '-i', str(p), '-vf', f'select=eq(n\\,{n})', '-frames:v', '1',
                           '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    return np.frombuffer(raw, np.uint8).reshape(1080, 1920, 3).astype(np.float32)


def main():
    OUT.mkdir(exist_ok=True)
    media = OUT / 'media'; rows_dir = OUT / 'rows'
    media.mkdir(exist_ok=True); rows_dir.mkdir(exist_ok=True)
    plan = json.loads((V02 / 'ASSEMBLY_PLAN_v01.json').read_text())
    rows = plan['rows']
    receipts = {}

    # 1. repaired media
    p48 = media / 'P4_03a_arch_letheon_patent_hardcut_v05.mp4'
    if not p48.exists():
        receipts['row48'] = patent_hard_cut(rows[47]['media']['path'], p48)
    p59 = media / 'P4_08b_arch_ether_monument_reframe_v05.mp4'
    if not p59.exists():
        receipts['row59'] = monument_reframe(p59)
    g04 = json.loads((G04 / 'REPAIRS.json').read_text())
    for r in g04:
        assert sha(r['path']) == r['sha256'], r['row_id']
    new_media = {47: p48, 58: p59, 76: Path(g04[0]['path']), 86: Path(g04[1]['path'])}
    print('MEDIA READY', flush=True)

    # 2. re-render changed rows with the v02 renderer (same overlays, encode and frame grid)
    spec = importlib.util.spec_from_file_location('rp', HERE / 'render_picture_v01.py')
    rp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rp)
    final_paths = {}
    for i, p in new_media.items():
        r = json.loads(json.dumps(rows[i]))
        n = frames_of(p)
        assert n >= r['output_frames'], (i, n)
        r['media'].update(path=str(p), sha256=sha(p), source_window_s=[0.0, r['output_frames'] / FPS], frames=n)
        r['actual_fps'] = 30.0; r['actual_frames'] = n
        r['render_path'] = str(rows_dir / f'{i:02d}_{r["row_id"].replace(":", "_")}_v05.mp4')
        rp.render_row((i, r, plan['external_overlays']))
        rows[i] = r
        final_paths[i] = Path(r['render_path'])

    # 3. light grain on brown-card rows
    cards = []
    for i, r in enumerate(rows):
        src = final_paths.get(i, Path(r['render_path']))
        graphic = ('_cg_' in r['row_id'] or 'card' in r['row_id'] or 'graphics' in r['media']['path'] or i in (76, 86))
        if not graphic:
            continue  # archive pages on brown mats keep their accepted picture
        share = is_card(src)
        if share > 0.6:
            g = rows_dir / f'{i:02d}_{r["row_id"].replace(":", "_")}_v05_grain.mp4'
            if not g.exists():
                run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', GRAIN, '-an', '-c:v', 'libx264', '-preset', 'fast',
                     '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', g])
            assert frames_of(g) == r['output_frames'], r['row_id']
            final_paths[i] = g
            cards.append({'row': i + 1, 'row_id': r['row_id'], 'brown_share': round(share, 3)})
    print('CARDS', json.dumps(cards), flush=True)

    # 4. concat + mux the unchanged v03 mix
    concat = OUT / 'concat.txt'
    concat.write_text(''.join(f"file '{final_paths.get(i, Path(r['render_path']))}'\n" for i, r in enumerate(rows)))
    silent = OUT / 'hos011_picture_v05_SILENT_INTERMEDIATE.mp4'
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', concat, '-map', '0:v', '-c', 'copy', silent])
    assert frames_of(silent) == plan['output_frames']
    mix = S03 / 'hos011_mix_v01.wav'
    final = OUT / 'hos011_master_v05_CANDIDATE.mp4'
    run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', mix, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
         '-b:a', '320k', '-t', plan['duration_s'], '-movflags', '+faststart', final])
    cuts = [{'row': r['row_id'], 'timeline_in': r['start_frame'] / 30, 'timeline_out': r['end_frame'] / 30,
             'source': r['media']['path'], 'framing': {'offset': r['media']['source_window_s'][0]}} for r in rows]
    dump(OUT / 'cuts.json', cuts)
    dump(OUT / 'BUILD_v05.json', {'job': 'J4644', 'status': 'CANDIDATE_NOT_APPROVED', 'repairs': receipts,
                                  'new_media': {str(i + 1): {'path': str(p), 'sha256': sha(p)} for i, p in new_media.items()},
                                  'grain_rows': cards, 'grain_filter': GRAIN, 'mix': {'path': str(mix), 'sha256': sha(mix)},
                                  'silent_sha256': sha(silent), 'candidate_sha256': sha(final)})
    print('CANDIDATE', final, flush=True)

    # 5. gates (Chief J7334 ruling: nine reviewed_ok rows)
    ok = OUT / 'REVIEWED_OK_v05.json'
    shutil.copy2(HERE / 'REVIEWED_OK_v05.json', ok)
    film = S03 / 'film'
    vo, bed, sfx = S03 / 'hos011_voice_v02.wav', film / '05_Music/hos011_original_score_v01.wav', S03 / 'hos011_sfx_v01.wav'
    hos = ROOT
    commands = {
        'sfx_level': ['python3', OWB / 'scripts/sfx_kit.py', 'level', '--vo', vo, '--sfx', sfx, '--bed', bed, '--minutes', str(521.38 / 60), '--out', OUT / 'sfx_level.json'],
        'picture_qa': ['python3', OWB / 'scripts/picture_qa.py', final, '--cuts', OUT / 'cuts.json', '--out-dir', OUT / 'picture_qa', '--reviewed-ok', ok],
        'polish_gate': ['python3', OWB / 'scripts/polish_gate.py', final, '--cuts', OUT / 'cuts.json', '--out', OUT / 'polish_gate.json', '--reviewed-ok', ok],
        'music_gate': ['python3', OWB / 'scripts/music_gate.py', film, '--bed', bed, '--video', final, '--others',
                       *[p for p in (hos / '02_Video-Projects').glob('*/05_Music') if not p.parent.name.startswith('011_')], '--out', OUT / 'music_gate.json'],
        'check_all': ['bash', ROOT / '00_Brand/Channel-Setup/tools/check_all.sh', '02_Video-Projects/011_Surgery-Before-Anaesthesia']}
    results = {}
    for name, cmd in commands.items():
        print('CHECK', name, flush=True)
        with (OUT / f'{name}.log').open('w') as log:
            res = sp.run(list(map(str, cmd)), stdout=log, stderr=sp.STDOUT, cwd=ROOT)
        results[name] = res.returncode; dump(OUT / 'GATE_EXITS_v05.json', results)
        print(name, res.returncode, flush=True)

    # 6. checksum safety copy beside v01 (new folder, never overwrites)
    nas = FILM_NAS / '07_Edit-Project/J4644_assembly_v01/master_v05'
    nas.mkdir(parents=True, exist_ok=True)
    manifest = []
    for p in [final, silent, OUT / 'cuts.json', OUT / 'BUILD_v05.json', OUT / 'GATE_EXITS_v05.json', ok]:
        t = nas / p.name
        if t.exists():
            assert sha(t) == sha(p), 'refuse overwrite ' + str(t)
        else:
            shutil.copyfile(p, t)
        assert sha(t) == sha(p)
        manifest.append({'file': p.name, 'sha256': sha(p), 'nas_path': str(t)})
    dump(OUT / 'SAFETY_COPY_v05.json', {'status': 'CANDIDATE_NOT_APPROVED', 'gates': results, 'files': manifest})
    shutil.copyfile(OUT / 'SAFETY_COPY_v05.json', nas / 'SAFETY_COPY_v05.json')
    print('SAFETY COPY VERIFIED', flush=True)
    if any(results.values()):
        raise SystemExit(2)


if __name__ == '__main__':
    main()
