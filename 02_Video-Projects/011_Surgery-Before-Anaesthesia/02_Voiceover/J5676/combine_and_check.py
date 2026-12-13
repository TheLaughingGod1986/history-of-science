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

OUT = Path('/Volumes/MiniWork/scratch/j5676-media')
EV = Path(__file__).resolve().parent
source = Path('/Users/benjaminoats/_desk/media/HOS/011_Surgery-Before-Anaesthesia/02_Voiceover/hos_011_vo_v01.wav')
opening = OUT / 'hos_011_opening_j5676_take01.wav'
combined = OUT / 'hos_011_combined_j5676_candidate01.wav'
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
token, mode = load_token(prefer_api_key=True)
el_guard.acquire_lock()
assert not el_guard.pause_path().exists()
statefile = OUT / 'SPEND_STATE.json'
state = json.loads(statefile.read_text())
assert len(state['calls']) == 2 and all(c['status']=='returned_200' for c in state['calls'])
code, body, _ = el_client.request('GET', '/v1/user/subscription', token, mode)
assert code == 200
sub = json.loads(body)
assert sub.get('can_extend_character_limit') is False and sub.get('status') == 'active'
left = sub['character_limit'] - sub['character_count']
reserve = math.ceil(duration * 330 / 60)
assert min(left, state['initial_balance']-state['reserved_debit']) >= state['protection'] + state['envelope'] - state['reserved_debit']
assert state['reserved_debit'] + reserve <= 6008
state['reserved_debit'] += reserve
state['calls'].append({'at':dt.datetime.now(dt.timezone.utc).isoformat(), 'label':'combined candidate Scribe v2', 'live_remaining':left, 'reserve':reserve, 'status':'reserved_before_POST'})
def save():
    for p in [statefile, EV / 'SPEND_STATE.json']:
        p.write_text(json.dumps(state,indent=2)+'\n')
save()
heard = vo_take.scribe(token, mode, combined, EV / 'stt_combined_candidate01')
state['calls'][-1]['status']='returned_200'
save()
script = ROOT / '02_Video-Projects/011_Surgery-Before-Anaesthesia/01_Script/surgery_script_master_v06.md'
expected='\n\n'.join(c['text'] for c in vo_take.spoken_chapters(script.read_text()))
audit['scribe_diff'] = vo_take.script_diff(expected, heard)
(EV / 'COMBINED_CHECKS.json').write_text(json.dumps(audit,indent=2)+'\n')
print('Combined candidate verified and transcribed:', duration)
