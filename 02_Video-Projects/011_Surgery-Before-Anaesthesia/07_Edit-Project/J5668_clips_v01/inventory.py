import hashlib,json,os,glob,sys
N="/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips"
# row -> (decision source, sha prefix from decision record)
ROWS=[("P2:08a","J5729","506c71b9f42d"),("P2:10a","J5713","813b954a3b9f"),("P3:03a","J5717","d01e0d657d2b"),
("P3:03b","J5730","2b2509c3db0b"),("P3:04b","J5730","b6e2c84801ce"),("P3:05a","J5717","2e79dd519747"),
("P3:06a","J5747","50162dd6b97d"),("P3:06b","J5905","8133e3fb5440"),("P3:07a","J5920","185aa2a7b6fa"),
("P3:08a","J5920","a2172c31d497"),("P3:08b","J6046v08","edb4e8337d53"),("P3:10a","J5718","c50b5c4d55b8"),
("P4:02b","J5713","7fdbc3d1f2bc"),("P4:03b","J5713","6bb74ce90910"),("P4:04a","J5717","8bb49f897e93"),
("P4:04b","J5713","87b17526b48e"),("P4:05a","J5898","260b811b932f"),("P4:05b","J5717","d1f315568e5e"),
("P4:07a","J5718","2c558b3b6bb7"),("P4:07b","J5718","d90586a1d980"),("P4:08a","J5931","f622d64899af"),
("P4:09a","J6907","5384efc3d9a7"),("P4:09b","J5729","031b750154e5"),("P5:02a","J6907","a123d7ffa261"),
("P5:03b","J6907","aba1d53157cc"),("P5:04b","J5729","7a2d6cd8a62d"),("P5:05a","J5897","9b6774c3b244"),
("P5:05b","J5903","b03d9ef21554"),("P5:07b","J5895","5f9d1ba7ad0c"),("P5:09a","J5718","1291d63baf9b"),
("P5:15a","J5931","a7c33f143065")]
files={}
for f in glob.glob(N+"/*/*.png"):
    b=os.path.basename(f)
    if b.startswith("._"): continue
    files.setdefault(b[:6],[]).append(f)
out=[]
for r,src,pre in ROWS:
    cands=files.get(r.replace(":","_"),[])
    hit=None
    for f in cands:
        h=hashlib.sha256(open(f,'rb').read()).hexdigest()
        if h.startswith(pre): hit=(f,h);break
    out.append({"row":r,"keep_source":src,"sha_prefix":pre,"path":hit[0].replace("/Volumes/data/","NAS:") if hit else None,"sha256":hit[1] if hit else None,"found":bool(hit)})
    print(r,src,"OK" if hit else "MISSING",hit[0].split('/')[-2]+'/'+hit[0].split('/')[-1] if hit else '')
json.dump({"job":"J5668","built_utc":__import__('datetime').datetime.utcnow().isoformat()+"Z","rows":out,"pending":["P5:02b (J6945/J6946, joins last)"]},open(os.path.expanduser("~/_desk/J5668/KEPT_STILLS_INVENTORY_v01.json"),"w"),indent=1)
