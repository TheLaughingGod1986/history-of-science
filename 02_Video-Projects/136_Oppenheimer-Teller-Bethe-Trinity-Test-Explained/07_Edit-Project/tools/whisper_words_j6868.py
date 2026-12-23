"""J6868: faster_whisper word timestamps for HOS 136 natural v03 master (raw ASR, not a listening claim)."""
import sys, json, subprocess, hashlib, numpy as np
from faster_whisper import WhisperModel
wav, out = sys.argv[1], sys.argv[2]
sha = hashlib.sha256(open(wav,'rb').read()).hexdigest()
assert sha == 'efd4c297e84acf5ab80cba004bc79382347a19c2c822f5abcc87f00f2948797e', sha
pcm = subprocess.run(['ffmpeg','-v','error','-i',wav,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout
a = np.frombuffer(pcm, np.int16).astype(np.float32)/32768
m = WhisperModel('small.en', device='cpu', compute_type='int8')
segs, info = m.transcribe(a, language='en', word_timestamps=True, beam_size=5, condition_on_previous_text=False)
words=[]
for s in segs:
    for w in s.words:
        words.append({'text': w.word.strip(), 'start': round(w.start,3), 'end': round(w.end,3), 'p': round(w.probability,3)})
json.dump({'provenance':'faster-whisper small.en int8 word timestamps of the passed master; raw ASR, words may start 0.15-0.4 s early (J4773); not a listening claim',
           'wav':'02_Voiceover/hos136_long_natural_v03.wav','wav_sha256':sha,'duration_s':len(a)/16000,'words':words}, open(out,'w'), indent=0)
print('words', len(words), 'dur', len(a)/16000)
