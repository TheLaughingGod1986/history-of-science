import json,subprocess,numpy as np
D="/Users/benjaminoats/YouTube/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/02_Voiceover/J5676/"
T="/Volumes/MiniWork/scratch/j5676-media/hos_011_opening_j5676_take01.wav"
C="/Volumes/MiniWork/scratch/j5676-media/hos_011_combined_j5676_candidate01.wav"
sc=[w for w in json.load(open(D+"stt_take01/stt_raw.json"))['words'] if w['type']=='word']
lp=sorted(sc,key=lambda w:w['logprob'])[:6]; print("lowest scribe logprob:",[(w['text'],w['start'],w['logprob']) for w in lp])
wh=json.load(open("take_smallen.json"))['words']
def rms(src,sr=16000):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",src,"-ac","1","-ar",str(sr),"-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    h=sr//100; n=len(x)//h; return 20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9)
r=rms(T)
def offset(t):  # first 10ms frame after t-0.15 where 150ms of < -45 dB begins
    i=int((t-0.15)*100)
    while i<len(r)-15:
        if (r[i:i+15]< -45).all(): return i/100
        i+=1
for key in ['pain?','notice.','Speed.','possible.']:
    s=[w for w in sc if w['text']==key][0]; ww=[w for w in wh if w['w']==key]
    print(f"{key:10s} scribe_end {s['end']:6.2f} whisper_end {ww[0]['e'] if ww else None} rms_offset(<-45dB) {offset(s['end'])}")
# silences >0.7s in take
sil=r< -45; runs=[];st=None
for i,v in enumerate(sil):
    if v and st is None: st=i
    if not v and st is not None:
        if i-st>=70: runs.append((st/100,(i-st)/100))
        st=None
print("take silences>=0.7s:",runs, "trailing", None if st is None else (st/100,(len(r)-st)/100))
print("take head: first frame >-45dB at", np.argmax(r>-45)/100)
rc=rms(C); i0=int(77.36*100)
print("combined around join (10ms dB):",[round(v,1) for v in rc[i0-80:i0+120:10]])
silc=rc[i0-200:i0+300]< -45
# last voiced before join and first voiced after
lv=i0-1
while rc[lv]< -45: lv-=1
fv=i0
while rc[fv]< -45: fv+=1
print(f"last speech before join {lv/100:.2f}, first speech after {fv/100:.2f}, gap {(fv-lv)/100:.2f}s")
