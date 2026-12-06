import json,re,sys
def norm(t): return [re.sub(r"[^a-z0-9'-]","",x.lower()) for x in t.split() if re.sub(r"[^a-z0-9'-]","",x.lower())]
def ts(x):
    h,m,r=x.split(':'); s,ms=r.split(','); return int(h)*3600+int(m)*60+int(s)+int(ms)/1000
out={}
for s,srt,meta in (('bells_v04','hos_008_s05_franklins_bells_v04.en-GB.srt','hos_008_s05_franklins_bells_v04_meta.json'),('marly_v05','hos_008_s06_marly_lightning_v05.en-GB.srt','hos_008_s06_marly_lightning_v05_meta.json')):
    W=f"/Volumes/MiniWork/scratch/J4912/{s}"
    wj=json.load(open(f"{W}/qa/words.json")); words=wj['words']
    m=json.load(open(f"{W}/{meta}"))
    def wt(w): return (w.get('start',w.get('t0')),w.get('end',w.get('t1')),w.get('word',w.get('text')))
    ww=[wt(w) for w in words]
    print(s,'words',len(ww),'first',ww[0],'last',ww[-1],'vo_sha',wj['vo_sha256'][:12])
    cues=[]
    for blk in open(f"{W}/{srt}").read().strip().split('\n\n'):
        l=blk.split('\n'); a,b=l[1].split(' --> '); cues.append((ts(a),ts(b),' '.join(l[2:])))
    caps=[(c['t0'],c['t1'],c['text']) for c in m['burned_captions']]
    issues=[]
    for kind,lst in (('srt',cues),('burned',caps)):
        allw=[];
        for (a,b,t) in lst:
            inw=[x for x in ww if x[0]>=a-0.25 and x[0]<b-0.02]
            nt=norm(t); nw=norm(' '.join(x[2] for x in inw))
            fw=inw[0][0] if inw else None; lw=inw[-1][1] if inw else None
            ok = nt==nw
            lead = round(fw-a,3) if fw is not None else None
            tailmiss = round(lw-b,3) if lw is not None else None
            print(f"  {kind} {a:6.3f}-{b:6.3f} first_word {fw} last_end {lw} lead {lead} overrun {tailmiss} {'OK' if ok else 'MISMATCH'} | {t}" + ('' if ok else f" | words: {' '.join(nw)}"))
            if not ok: issues.append((kind,a,t,nw))
            if lead is not None and lead< -0.001: issues.append((kind,a,'cue starts after its first word by',-lead))
            if tailmiss is not None and tailmiss>0.05: issues.append((kind,a,'last word runs past cue end by',tailmiss))
            allw+=nw
        full=norm(' '.join(x[2] for x in ww))
        print(f"  {kind} covers all words in order: {allw==full}")
        if allw!=full: issues.append((kind,'coverage',len(allw),len(full)))
    # spoken.txt vs words
    sp=norm(open(f"{W}/qa/spoken.txt").read()); print('  spoken.txt == words:',sp==norm(' '.join(x[2] for x in ww)))
    out[s]=issues; print('  ISSUES',issues)
json.dump(out,open('/Users/benjaminoats/_desk/J4912/captions.json','w'),indent=1,default=str)
