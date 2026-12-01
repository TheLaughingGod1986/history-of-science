import hashlib
import json
import subprocess
import sys
from pathlib import Path

r = Path('/Volumes/MiniWork/scratch/J4141-hos')
q = r / '02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v05'
w = Path('/Volumes/MiniWork/scratch/J4141-build-v05')
old = Path('/Volumes/MiniWork/scratch/J3871-build-v04')
nas_v05 = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v05/hos_009_s03_apple_head_v05.mp4')
nas_v04 = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v04/hos_009_s03_apple_head_v04.mp4')


def sha(p):
    with open(p, 'rb') as fh:
        return hashlib.file_digest(fh, 'sha256').hexdigest()


def ev(p):
    return dict(path=str(p), sha256=sha(p))


proof = {
    n: dict(old=sha(old / n), new=sha(w / n))
    for n in ['seg1.mp4', 'seg2.mp4', 'seg3.mp4', 'seg4.mp4', 'seg5.mp4', 'vo.wav', 'sfx.wav']
    + ['hook.png', 'title.png', 'who.png']
    + [f'cap{i}.png' for i in range(12)]
}
assert all(v['old'] == v['new'] for v in proof.values()), 'v04 vs v05 unchanged input mismatch'

f = json.loads(
    subprocess.check_output(
        ['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_frames', '-of', 'json', str(w / 'seg0.mp4')]
    )
)['frames']
assert len(f) == 24, f'expected 24 frames in seg0, got {len(f)}'
assert float(f[0]['pts_time']) == 0.0, f'expected first pts_time 0.0, got {f[0]["pts_time"]}'

(q / 'UNCHANGED_INPUTS.json').write_text(json.dumps(proof, indent=2) + '\n')
(q / 'OPENING_FRAMES.json').write_text(json.dumps(f, indent=2) + '\n')

d = json.loads((q / 'terminal_loop.json').read_text())
c = json.loads((q / 'cuts.json').read_text())

hashes = {
    'video': ev(w / 'hos_009_s03_apple_head_v05.mp4'),
    'vo': ev(w / 'vo.wav'),
    'sfx': ev(w / 'sfx.wav'),
    'source': ev(Path(d['source']['path'])),
    'nas_video': ev(nas_v05),
    'nas_v04_untouched': ev(nas_v04),
}
assert hashes['video']['sha256'] == 'f5b49520d63ed62af80329ec629e95c94669e1aa20dd689587747287bf9fc51a'
assert hashes['nas_video']['sha256'] == hashes['video']['sha256']
assert hashes['nas_v04_untouched']['sha256'] == '3e21b51f9314df661b1556fc94ac313a6a73830a66c04ddfb59d33a8e2731dac'
assert hashes['source']['sha256'] == d['source']['sha256']
(q / 'HASHES.json').write_text(json.dumps(hashes, indent=2) + '\n')

# Unmodified merged HOS origin/main terminal_loop implementation (HOS #834 / OWB #1461).
sys.path.insert(0, str(r / 'scripts'))
import terminal_loop as loop

assert d['version'] == 3
assert d['framing']['source_sar_policy'] == loop.ABSENT_SAR_POLICY
for row in (c[0], c[-1]):
    assert row['framing']['source_sar_policy'] == loop.ABSENT_SAR_POLICY

result = dict(
    hashes=hashes,
    source_probe=loop.probe(d['source']['path']),
    render_probe=loop.probe(hashes['video']['path']),
    declaration=d,
    cuts=c,
    preflight=loop.validate(c, d),
    correspondence=loop.validate(c, d, hashes['video']['path']),
    policy_status='MERGED on origin/main (OWB #1461 / HOS #834)',
    no_media_changes=True,
    heard=False,
    watched=False,
)
(q / 'CORRESPONDENCE.json').write_text(json.dumps(result, indent=2) + '\n')

code_hashes = {
    'scripts/terminal_loop.py': sha(r / 'scripts/terminal_loop.py'),
    'scripts/picture_qa.py': sha(r / 'scripts/picture_qa.py'),
    '00_Brand/Channel-Setup/tools/gate_shorts_open.py': sha(r / '00_Brand/Channel-Setup/tools/gate_shorts_open.py'),
    '00_Brand/Channel-Setup/tools/vo_check.py': sha(r / '00_Brand/Channel-Setup/tools/vo_check.py'),
    'owb/scripts/terminal_loop.py': sha(Path('/Users/benjaminoats/YouTube/orbit-with-ben/scripts/terminal_loop.py')),
    'owb/scripts/picture_qa.py': sha(Path('/Users/benjaminoats/YouTube/orbit-with-ben/scripts/picture_qa.py')),
    'owb/scripts/polish_gate.py': sha(Path('/Users/benjaminoats/YouTube/orbit-with-ben/scripts/polish_gate.py')),
    'owb/scripts/music_gate.py': sha(Path('/Users/benjaminoats/YouTube/orbit-with-ben/scripts/music_gate.py')),
    'owb/scripts/sfx_kit.py': sha(Path('/Users/benjaminoats/YouTube/orbit-with-ben/scripts/sfx_kit.py')),
    'diagnose.py': sha(q / 'diagnose.py'),
}
assert code_hashes['scripts/terminal_loop.py'] == code_hashes['owb/scripts/terminal_loop.py']
assert code_hashes['scripts/picture_qa.py'] == code_hashes['owb/scripts/picture_qa.py']
assert code_hashes['diagnose.py'] == '4a02962b843cfb6250ee68684ebbeed757383fa5ef75a0a31c3a4625f5ce0a20'
(q / 'CODE_HASHES.json').write_text(json.dumps(code_hashes, indent=2) + '\n')

p = subprocess.run(['python3', str(q / 'diagnose.py')], capture_output=True, text=True)
(q / 'diagnose.txt').write_text(p.stdout + p.stderr)
assert p.returncode == 0, f'diagnose.py failed: {p.returncode}\n{p.stderr}'

print('opening frames:', len(f))
print('preflight:', result['preflight']['status'], result['preflight']['errors'])
print('correspondence:', result['correspondence']['status'], result['correspondence']['errors'], result['correspondence']['evidence'].get('rendered_frame_mae'))
