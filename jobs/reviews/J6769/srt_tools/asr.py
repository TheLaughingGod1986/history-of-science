import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
pcm = subprocess.run(["ffmpeg","-v","error","-i",src,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True,check=True).stdout
a = np.frombuffer(pcm,np.int16).astype(np.float32)/32768
m = WhisperModel("small.en", device="cpu", compute_type="int8")
segs,_ = m.transcribe(a, language="en", word_timestamps=True, beam_size=5, vad_filter=False)
words=[]
for s in segs:
    for w in s.words: words.append({"w":w.word.strip(),"s":round(w.start,3),"e":round(w.end,3)})
json.dump({"duration":len(a)/16000,"words":words},open(out,"w"))
print("words",len(words))
