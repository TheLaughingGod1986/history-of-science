import sys,subprocess,numpy as np
src,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
sr=16000
pcm=subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",src,"-ac","1","-ar",str(sr),"-f","s16le","-"],capture_output=True,check=True).stdout
x=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
hop=160;win=400;f=np.fft.rfftfreq(win,1/sr);band=(f>=300)&(f<=2500);hi=(f>3500)
w=np.hanning(win);rows=[]
for i in range(0,len(x)-win,hop):
    S=np.abs(np.fft.rfft(x[i:i+win]*w))**2
    rows.append((10*np.log10(S[band].sum()+1e-12),10*np.log10(S[hi].sum()+1e-12)))
r=np.array(rows);sm=np.convolve(r[:,0],np.ones(5)/5,'same')
pk=[i for i in range(4,len(sm)-4) if sm[i]==sm[i-4:i+5].max() and sm[i]-min(sm[max(0,i-15):i].min(),sm[i:i+15].min())>4]
for i in range(len(sm)):
    t=a+i*0.01;m=' <PEAK' if i in pk else ''
    if i%2==0 or m: print(f"{t:6.2f} v{sm[i]:6.1f} h{r[i,1]:6.1f} {'#'*max(0,int((sm[i]+10)/1.5))}{m}")
print("peaks:",[round(a+p*0.01,2) for p in pk])
