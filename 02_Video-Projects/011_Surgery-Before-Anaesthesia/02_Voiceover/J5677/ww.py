import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
src, model, out = sys.argv[1], sys.argv[2], sys.argv[3]
ss = sys.argv[4] if len(sys.argv)>4 else None; tt = sys.argv[5] if len(sys.argv)>5 else None
cmd=["ffmpeg","-v","error"]+(["-ss",ss,"-t",tt] if ss else [])+["-i",src,"-ac","1","-ar","16000","-f","s16le","-"]
pcm=subprocess.run(cmd,capture_output=True,check=True).stdout
audio=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
m=WhisperModel(model,device="cpu",compute_type="int8")
segs,info=m.transcribe(audio,word_timestamps=True,language="en",beam_size=5,condition_on_previous_text=False)
off=float(ss) if ss else 0
words=[{"w":w.word.strip(),"s":round(w.start+off,2),"e":round(w.end+off,2),"p":round(w.probability,3)} for s in segs for w in s.words]
json.dump({"src":src,"model":model,"words":words},open(out,"w"),indent=0)
print(model, len(words)); print(" ".join(x["w"] for x in words))
