import sys,re,subprocess,numpy as np
wav,srt=sys.argv[1:3]
pcm=subprocess.run(["ffmpeg","-v","error","-i",wav,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True,check=True).stdout
a=np.frombuffer(pcm,np.int16).astype(np.float32)/32768; fr=a[:len(a)//160*160].reshape(-1,160)
sp=20*np.log10(np.sqrt((fr**2).mean(1))+1e-9)>-40
def s(x):h,m,r=x.split(':');r,ms=r.split(',');return int(h)*3600+int(m)*60+int(r)+int(ms)/1000
def f(x):ms=int(round(x*1000));h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);q,ms=divmod(ms,1000);return f"{h:02}:{m:02}:{q:02},{ms:03}"
blocks=open(srt,encoding='utf-8').read().strip().split("\n\n"); cues=[]
for b in blocks:
    L=b.split("\n"); a_,b_=L[1].split(" --> "); cues.append([s(a_),s(b_),L[2:]])
moved=0
for i,c in enumerate(cues):
    lo=(cues[i-1][1]+0.04) if i else 0.0; k=int(c[0]*100)
    j=k
    while j-1>=max(int(lo*100),k-40) and sp[j-1]: j-=1
    if j<k: c[0]=j/100; moved+=1
open(srt,"w",encoding="utf-8").write("\n".join(f"{n}\n{f(c[0])} --> {f(c[1])}\n"+"\n".join(c[2])+"\n" for n,c in enumerate(cues,1)))
print("moved",moved)
