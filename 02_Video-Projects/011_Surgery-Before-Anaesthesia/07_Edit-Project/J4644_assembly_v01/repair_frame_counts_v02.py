#!/usr/bin/env python3
"""Re-render four own composites on the accepted absolute frame grid.

Uses the original drawing code and cues, sampling n/30 without retiming.
Only frame-count selection and its quantization assertion change. Originals
and their manifests remain untouched. Outputs still require final review.
"""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
EDIT = HERE.parent
OUT = pathlib.Path('/Volumes/MiniWork/scratch/J4644-frame-repairs-v02')
NAS = pathlib.Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
CACHE = NAS / '07_Edit-Project/J2563_archive_recovery_v05/source_cache/archive_sources_v01'
sys.path.insert(0, str(EDIT))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def execute(name, replacements, args):
    path = EDIT / name
    source = path.read_text()
    for old, new in replacements:
        assert source.count(old) == 1, (name, old, source.count(old))
        source = source.replace(old, new)
    scope = {'__file__': str(path), '__name__': 'j4644_frame_repair'}
    exec(compile(source, str(path), 'exec'), scope)
    sys.argv = [str(path), *args]
    scope['main']()
    return {'script': name, 'original_script_sha256': sha(path),
            'patched_script_sha256': hashlib.sha256(source.encode()).hexdigest(),
            'changes': replacements}


def main():
    OUT.mkdir(exist_ok=False)
    runs = []
    runs.append(execute('render_graphics_repairs_v05.py', [
        ('if rid not in SELECTED:', "if rid != 'P2:01_card_p02':"),
        ('frames = round(row["duration_s"] * FPS)', 'frames = 90'),
        ('assert abs(q_err) <= 1 / 60 + 1e-5', 'assert abs(q_err) <= 1 / 30 + 1e-5'),
        ('(HERE / "GRAPHICS_REPAIRS_MANIFEST_v05.json").write_text', '(args.out / "SOURCE_MANIFEST_COPY.json").write_text'),
    ], ['--out', str(OUT / 'chapter')]))
    runs.append(execute('render_free_graphics_v02.py', [
        ("if row['row_id'] not in SELECTED:continue", "if row['row_id'] != 'P5:09b_cg_safety_stadium':continue"),
        ("frames=round(row['duration_s']*FPS)", 'frames=218'),
        ("assert abs(record['quantization_error_s'])<=1/60+.00001", "assert abs(record['quantization_error_s'])<=1/30+.00001"),
    ], ['--out', str(OUT / 'stadium')]))
    runs.append(execute('render_archive_checkpoint_v07.py', [
        ("if r['row_id'] not in SELECTED:continue", "if r['row_id'] != 'P3:05b':continue"),
        ("frames=round(r['duration_s']*30)", 'frames=240'),
        ("assert abs(float(v['duration'])-r['duration_s'])<1/60+.00001", "assert abs(float(v['duration'])-r['duration_s'])<1/30+.00001"),
    ], ['--cache', str(CACHE), '--out', str(OUT / 'inhaler')]))
    runs.append(execute('render_archive_repairs_v10c.py', [
        ('frames = round(row["duration_s"] * FPS)', 'frames = 165'),
        ('assert abs(q_err) <= 1 / 60 + 1e-5', 'assert abs(q_err) <= 1 / 30 + 1e-5'),
        ('(HERE / "ARCHIVE_COMPOSITES_v10c.json").write_text', '(args.out / "SOURCE_MANIFEST_COPY.json").write_text'),
    ], ['--ether-source', str(CACHE / 'archive_P3_09a_arch_ether_dome_1847.jpg'),
        '--out', str(OUT / 'ether-dome'), '--v10b-manifest',
        str(NAS / '07_Edit-Project/J5662_archive_composites_v10b/ARCHIVE_COMPOSITES_v10.json')]))
    mapping = {'P2:01_card_p02': ('chapter', 90),
               'P3:05b': ('inhaler', 240),
               'P3:09a_arch_ether_dome_1847': ('ether-dome', 165),
               'P5:09b_cg_safety_stadium': ('stadium', 218)}
    rows = []
    import subprocess
    for rid, (folder, frames) in mapping.items():
        path = OUT / folder / (rid.replace(':', '_') + '.mp4')
        probe = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', str(path)]))
        video = next(s for s in probe['streams'] if s['codec_type'] == 'video')
        assert int(video['nb_frames']) == frames
        subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-f', 'null', '-'], check=True)
        rows.append({'row_id': rid, 'path': str(path), 'sha256': sha(path), 'frames': frames,
                     'status': 'mechanically_verified_requires_final_review'})
    (OUT / 'FRAME_REPAIRS_v02.json').write_text(json.dumps({'job': 'J4644',
        'scope': 'Original code sampled at n/30; one additional drawing sample per row; no freeze, interpolation or changed film boundary',
        'runs': runs, 'rows': rows, 'final_approval': False}, indent=2) + '\n')
    print('Four exact-grid composites rendered and decoded; final review still required.', flush=True)


if __name__ == '__main__':
    main()
