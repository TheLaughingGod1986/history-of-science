"""J5678: HOS 011 derivative VO = take02 (+50 ms qsin micro-fade at its tail) + original [86.80, 532.72) sample-for-sample."""
import hashlib, json, math, sys, wave
from pathlib import Path
import numpy as np

SRC = Path('/Users/benjaminoats/_desk/media/HOS/011_Surgery-Before-Anaesthesia/02_Voiceover/hos_011_vo_v01.wav')
TAKE = Path('/Volumes/MiniWork/scratch/j5702-media/hos_011_opening_j5702_take02.wav')
OUT = Path('/Volumes/MiniWork/scratch/j5678-retime/hos_011_vo_v02_j5678.wav')
AUDIT = Path(sys.argv[1])
SRC_SHA = 'd873f1d0c9158087fd61ce0b9f53de985055d778cd58b8df70c67c0701300ae2'
TAKE_SHA = 'c75ed10af4fd3e480ed797142fb034be160414623c2ad6fcf4587c2f53728204'
TAIL_SHA = '12a4bb119b4f7e4bfea837ea662ebfb01ef81e587a1c1973a7f85bcec78dd5e4'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(SRC) == SRC_SHA and sha(TAKE) == TAKE_SHA
assert not OUT.exists()
with wave.open(str(SRC)) as s, wave.open(str(TAKE)) as o:
    assert s.getparams()[:3] == o.getparams()[:3] == (2, 2, 48000)
    sr = 48000; B = 4166400
    assert B == round(86.80 * sr)
    nsrc = s.getnframes(); assert nsrc == round(532.72 * sr)
    s.setpos(B); tail = s.readframes(nsrc - B)
    s.setpos(B - 2400); pre = np.frombuffer(s.readframes(2400 + 2400), '<i2').reshape(-1, 2)
    head = np.frombuffer(o.readframes(o.getnframes()), '<i2').reshape(-1, 2).astype(np.float64)
    params = o.getparams()
assert hashlib.sha256(tail).hexdigest() == TAIL_SHA
dbfs = lambda a: 20 * math.log10(max(np.sqrt(np.mean((a.astype(np.float64) / 32768) ** 2)), 1e-9))
F = 2400  # 50 ms
take_last50_before = dbfs(head[-F:])
take_last10_before = dbfs(head[-480:])
t = np.arange(F) / (F - 1)
g = np.sin((1 - t) * math.pi / 2)  # qsin fade-out, 1 -> 0
head[-F:] *= g[:, None]
headi = np.clip(np.round(head), -32768, 32767).astype('<i2')
tail_arr = np.frombuffer(tail, '<i2').reshape(-1, 2)
with wave.open(str(OUT), 'wb') as w:
    w.setparams(params); w.writeframes(headi.tobytes() + tail)
with wave.open(str(OUT)) as w:
    n = w.getnframes(); w.setpos(len(headi)); assert w.readframes(n - len(headi)) == tail
    w.setpos(0); body = np.frombuffer(w.readframes(len(headi) - F), '<i2')
D = len(headi) / sr
delta = D - 86.80
step = abs(int(headi[-1].astype(int).max()) - int(tail_arr[0].astype(int).max()))
audit = {
  'job': 'J5678', 'method': 'take02 frames 0..end with 50 ms (2400-frame) qsin fade-out on its last frames (Chief J5705 disposition); then source frames [4166400, 25570560) byte-identical',
  'source_sha256': SRC_SHA, 'take02_sha256': TAKE_SHA, 'source_frames': nsrc, 'source_boundary_frame': B,
  'source_boundary_s': 86.80, 'source_end_s': 532.72, 'source_preboundary_50ms_dbfs': round(dbfs(pre[:2400]), 2), 'source_postboundary_50ms_dbfs': round(dbfs(pre[2400:]), 2),
  'opening_frames': len(headi), 'D_s': D, 'delta_s': round(delta, 6),
  'take02_last50ms_dbfs_before_fade': round(take_last50_before, 2), 'take02_last10ms_dbfs_before_fade': round(take_last10_before, 2),
  'take02_last50ms_dbfs_after_fade': round(dbfs(headi[-F:]), 2), 'join_last_opening_sample': headi[-1].tolist(), 'join_first_tail_sample': tail_arr[0].tolist(),
  'tail_frames': len(tail_arr), 'tail_pcm_sha256': TAIL_SHA, 'downstream_sample_equality': True,
  'derivative_path': str(OUT), 'derivative_sha256': sha(OUT), 'derivative_bytes': OUT.stat().st_size,
  'derivative_duration_s': (len(headi) + len(tail_arr)) / sr, 'expected_duration_s': round(532.72 + delta, 6),
  'originals_unchanged': sha(SRC) == SRC_SHA and sha(TAKE) == TAKE_SHA,
  'note': 'No gain, pace or other edit. Micro-fade covers only the last 50 ms of take02, at the join into the original tail silence. Tools only; no listening claimed.'}
AUDIT.write_text(json.dumps(audit, indent=2) + '\n'); print(json.dumps(audit, indent=2))
