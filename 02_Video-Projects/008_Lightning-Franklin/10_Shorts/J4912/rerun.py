import json,subprocess,sys,os
H="/Users/benjaminoats/YouTube/History Of Science"
s=sys.argv[1]; short={'bells_v04':'out_bells','marly_v05':'out_marly'}[s]
W=f"/Volumes/MiniWork/scratch/J4912/{s}"
os.makedirs(f"{W}/rq",exist_ok=True)
g=json.load(open(f"{W}/qa/GATES.json"))
res={}
for k,v in g.items():
    cmd=[]
    for a in v['command']:
        a=a.replace("/Volumes/MiniWork/scratch/J4911-wt",H)
        a=a.replace(f"/Volumes/MiniWork/scratch/J4911/{short}/qa/sfx.json",f"{W}/rq/sfx.json")
        a=a.replace(f"/Volumes/MiniWork/scratch/J4911/{short}/qa/polish.json",f"{W}/rq/polish.json")
        a=a.replace(f"/Volumes/MiniWork/scratch/J4911/{short}/qa/music.json",f"{W}/rq/music.json")
        a=a.replace(f"/Volumes/MiniWork/scratch/J4911/{short}/qa/picture",f"{W}/rq/picture")
        if a==f"/Volumes/MiniWork/scratch/J4911/{short}/qa": a=f"{W}/rq"
        a=a.replace(f"/Volumes/MiniWork/scratch/J4911/{short}",W)
        cmd.append(a)
    assert not any("J4911" in a for a in cmd), cmd
    p=subprocess.run(cmd,capture_output=True,text=True)
    res[k]={'command':cmd,'exit':p.returncode,'output':(p.stdout+p.stderr)[-4000:]}
    print(s,k,p.returncode,flush=True)
json.dump(res,open(f"{W}/rq/RERUN.json","w"),indent=1)
