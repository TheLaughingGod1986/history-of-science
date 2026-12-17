"""Construct a new check derivative, preserving original downstream PCM exactly."""
import datetime as dt
import hashlib
import json
import math
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / '04_Audio/tools'))
import el_client, el_guard, vo_take
from el_auth import load_token

OUT = Path('/Volumes/MiniWork/scratch/j5702-media')
EV = Path(__file__).resolve().parent
source = Path('/Users/benjaminoats/_desk/media/HOS/011_Surgery-Before-Anaesthesia/02_Voiceover/hos_011_vo_v01.wav')
opening = OUT / 'hos_011_opening_j5702_take02.wav'
combined = OUT / 'hos_011_combined_j5702_candidate02.wav'
assert not combined.exists()
source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
assert source_hash == 'd873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2'
with wave.open(str(source)) as s, wave.open(str(opening)) as o:
    assert s.getparams()[:3] == o.getparams()[:3] == (2, 2, 48000)
    boundary = 4166400
    assert boundary == int(86.80 * s.getframerate())
    source_frames = s.getnframes()
    s.setpos(boundary)
    tail = s.readframes(source_frames - boundary)
    head = o.readframes(o.getnframes())
    params = o.getparams()
with wave.open(str(combined), 'wb') as w:
    w.setparams(params)
    w.writeframes(head + tail)
with wave.open(str(combined)) as w:
    w.setpos(len(head) // 4)
    assert w.readframes(w.getnframes()) == tail
assert hashlib.sha256(source.read_bytes()).hexdigest() == source_hash
duration = vo_take.duration(combined)
assert duration <= 540
audit = {'source_sha256': source_hash, 'source_frames': source_frames, 'source_boundary_frame': boundary, 'source_boundary_s': 86.8, 'source_end_s': 532.72, 'opening_frames': len(head)//4, 'opening_duration_s': len(head)/4/48000, 'tail_frames': len(tail)//4, 'tail_pcm_sha256': hashlib.sha256(tail).hexdigest(), 'downstream_sample_equality': True, 'combined_sha256': hashlib.sha256(combined.read_bytes()).hexdigest(), 'combined_duration_s': duration, 'loudness': vo_take.loudness(combined), 'note': 'Unapproved verification derivative only; original gap after 86.80 retained. No pacing or gain change.'}
(EV / 'SPLICE_AUDIT.json').write_text(json.dumps(audit, indent=2)+'\n')

print(json.dumps(audit,indent=2))
