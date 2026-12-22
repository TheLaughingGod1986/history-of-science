import sys, re, subprocess, numpy as np, json
wav, srt, out = sys.argv[1:4]
pcm = subprocess.run(["ffmpeg","-v","error","-i",wav,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True,check=True).stdout
a = np.frombuffer(pcm,np.int16).astype(np.float32)/32768
hop=160; fr=a[:len(a)//hop*hop].reshape(-1,hop); rms=20*np.log10(np.sqrt((fr**2).mean(1))+1e-9)
thr = np.percentile(rms[rms>-80], 30) if (rms>-80).any() else -45
thr = max(thr, -45.0); sp = rms > thr
def t2s(t): h,m,s=t.split(":"); s,ms=s.split(","); return int(h)*3600+int(m)*60+int(s)+int(ms)/1000
cues=[(t2s(a_),t2s(b_)) for a_,b_ in re.findall(r"(\d\d:\d\d:\d\d,\d\d\d) --> (\d\d:\d\d:\d\d,\d\d\d)", open(srt).read())]
cov=np.zeros(len(sp),bool)
for s,e in cues: cov[int(s*100):int(e*100)+1]=True
# speech runs >=150 ms outside any cue
unc=sp&~cov; runs=[]; i=0
while i<len(unc):
    if unc[i]:
        j=i
        while j<len(unc) and unc[j]: j+=1
        if j-i>=15: runs.append((round(i/100,2),round(j/100,2)))
        i=j
    else: i+=1
empty=[n+1 for n,(s,e) in enumerate(cues) if sp[int(s*100):int(e*100)].mean()<0.2]
# onset lag: first speech frame at/after cue start minus cue start
lags=[]
for s,e in cues:
    k=int(s*100); w=sp[k:k+100]; lags.append(float(np.argmax(w))/100 if w.any() else None)
L=[x for x in lags if x is not None]
rep={"threshold_db":round(float(thr),1),"cues":len(cues),"speech_s":round(sp.sum()/100,1),"speech_covered_pct":round(100*(sp&cov).sum()/sp.sum(),2),
     "uncovered_speech_runs_ge150ms":runs,"cues_mostly_silent":empty,"onset_lag_median_s":round(float(np.median(L)),3),"onset_lag_max_s":round(max(L),3),
     "cues_onset_lag_gt_0_5s":[n+1 for n,x in enumerate(lags) if x is not None and x>0.5]}
json.dump(rep,open(out,"w"),indent=1); print(rep)
