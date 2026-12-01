import concurrent.futures
import json
import subprocess
from pathlib import Path

r = Path('/Volumes/MiniWork/scratch/J4141-hos')
q = r / '02_Video-Projects/009_The-Falling-Moon-Gravity/10_Shorts/J3871/v05'
w = Path('/Volumes/MiniWork/scratch/J4141-build-v05')
owb = Path('/Users/benjaminoats/YouTube/orbit-with-ben')
hos = Path('/Users/benjaminoats/YouTube/History Of Science')

cmds = {
    'open': [
        'python3',
        str(r / '00_Brand/Channel-Setup/tools/gate_shorts_open.py'),
        'check',
        str(w / 'hos_009_s03_apple_head_v05.mp4'),
        '--sheet-dir',
        str(q),
        '--script',
        str(q / 'spoken.txt'),
        '--vo',
        str(w / 'vo.wav'),
    ],
    'picture': [
        'python3',
        str(r / 'scripts/picture_qa.py'),
        str(w / 'hos_009_s03_apple_head_v05.mp4'),
        '--cuts',
        str(q / 'cuts.json'),
        '--pool',
        str(q / 'pool.json'),
        '--out-dir',
        str(q / 'picture'),
        '--terminal-loop',
        str(q / 'terminal_loop.json'),
    ],
    'polish': [
        'python3',
        str(owb / 'scripts/polish_gate.py'),
        str(w / 'hos_009_s03_apple_head_v05.mp4'),
        '--cuts',
        str(q / 'cuts.json'),
        '--out',
        str(q / 'polish.json'),
    ],
    'music': [
        'python3',
        str(owb / 'scripts/music_gate.py'),
        str(hos / '02_Video-Projects/009_The-Falling-Moon-Gravity'),
        '--bed',
        str(hos / '02_Video-Projects/009_The-Falling-Moon-Gravity/05_Music/hos_009_score_v04_synth.wav'),
        '--video',
        str(w / 'hos_009_s03_apple_head_v05.mp4'),
        '--out',
        str(q / 'music.json'),
    ],
    'sfx': [
        'python3',
        str(owb / 'scripts/sfx_kit.py'),
        'level',
        '--vo',
        str(w / 'vo.wav'),
        '--sfx',
        str(w / 'sfx.wav'),
        '--out',
        str(q / 'sfx.json'),
    ],
    'vo': [
        'bash',
        str(r / '00_Brand/Channel-Setup/tools/vo_check_py312.sh'),
        str(w / 'vo.wav'),
        '--script',
        str(q / 'spoken.txt'),
    ],
}


def run(pair):
    name, cmd = pair
    p = subprocess.run(cmd, capture_output=True, text=True)
    out = p.stdout + p.stderr
    (q / f'{name}.txt').write_text(out)
    return name, dict(command=cmd, exit=p.returncode, output=out, status='executed')


with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
    res = dict(ex.map(run, cmds.items()))

(q / 'GATES.json').write_text(json.dumps(res, indent=2) + '\n')
print(json.dumps({n: dict(exit=d['exit'], tail=d['output'][-500:]) for n, d in res.items()}, indent=2))
