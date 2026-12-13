"""J5676 bounded single-take runner; no automatic retries or corrective take."""
import datetime as dt
import hashlib
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / '04_Audio/tools'))
import el_client, el_guard, vo_take
from el_auth import load_token
from orbit_voice import LEGACY_VOICE_SETTINGS

OUT = Path('/Volumes/MiniWork/scratch/j5676-media')
OUT.mkdir(parents=True, exist_ok=True)
EVIDENCE = Path(__file__).resolve().parent
textfile = ROOT / '02_Video-Projects/011_Surgery-Before-Anaesthesia/01_Script/opening_v06_spoken.txt'
assert hashlib.sha256(textfile.read_bytes()).hexdigest() == 'ca387209f20452d542207f8538b3968c715f0468c4bc6584ca3d0154f50b2665'
text = textfile.read_text().strip()
assert len(text) == 1024
assert 'el_guard.before_spend' in Path(el_client.__file__).read_text()
token, mode = load_token(prefer_api_key=True)
el_guard.acquire_lock()
statefile = OUT / 'SPEND_STATE.json'
assert not statefile.exists(), 'Existing run state: inspect, never replay a take'
state = {'initial_balance': None, 'reserved_debit': 0, 'calls': [], 'protection': 46846, 'envelope': 6008}

def save():
    statefile.write_text(json.dumps(state, indent=2)+'\n')
    (EVIDENCE / 'SPEND_STATE.json').write_text(json.dumps(state, indent=2)+'\n')

def preflight(label, reserve):
    assert not el_guard.pause_path().exists(), 'TTS_PAUSE present'
    code, body, _ = el_client.request('GET', '/v1/user/subscription', token, mode)
    assert code == 200
    sub = json.loads(body)
    left = sub['character_limit'] - sub['character_count']
    assert sub.get('can_extend_character_limit') is False, 'Overage must be disabled'
    assert sub.get('status') == 'active'
    if state['initial_balance'] is None:
        state['initial_balance'] = left
    conservative = min(left, state['initial_balance'] - state['reserved_debit'])
    assert conservative >= state['protection'] + state['envelope'] - state['reserved_debit'], 'Insufficient protected balance'
    assert state['reserved_debit'] + reserve <= 6008
    state['calls'].append({'at': dt.datetime.now(dt.timezone.utc).isoformat(), 'label': label, 'live_remaining': left, 'conservative_remaining': conservative, 'reserve': reserve, 'status': 'reserved_before_POST'})
    state['reserved_debit'] += reserve
    save()

stem = 'hos_011_opening_j5676_take01'
mp3, wav = OUT / (stem+'.mp3'), OUT / (stem+'.wav')
assert not mp3.exists() and not wav.exists()
preflight('initial opening TTS', 1024)
receipt = vo_take.speak(token, mode, text, mp3, LEGACY_VOICE_SETTINGS)
state['calls'][-1]['status'] = 'returned_200'
save()
(EVIDENCE / 'TAKE01_API_RECEIPT.json').write_text(json.dumps(receipt, indent=2)+'\n')
vo_take.ff('-i', str(mp3), '-ar', '48000', '-ac', '2', '-c:a', 'pcm_s16le', str(wav))
duration = vo_take.duration(wav)
assert duration <= 90, 'Opening exceeds authorised Scribe duration'
preflight('initial opening Scribe v2', math.ceil(duration * 330 / 60))
heard = vo_take.scribe(token, mode, wav, EVIDENCE / 'stt_take01')
state['calls'][-1]['status'] = 'returned_200'
save()
summary = {'duration_s': duration, 'text_characters': len(text), 'voice': vo_take.VOICE_NAME, 'model': vo_take.MODEL_ID, 'settings_sent': LEGACY_VOICE_SETTINGS, 'loudness': vo_take.loudness(wav), 'scribe_diff': vo_take.script_diff(text, heard), 'wav_sha256': hashlib.sha256(wav.read_bytes()).hexdigest(), 'mp3_sha256': hashlib.sha256(mp3.read_bytes()).hexdigest(), 'media': str(wav), 'approval': 'J5675 v06; independent J5677 acceptance still required'}
(EVIDENCE / 'TAKE01_CHECKS.json').write_text(json.dumps(summary, indent=2)+'\n')
print(json.dumps(summary, indent=2))
