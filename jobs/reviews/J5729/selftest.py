"""J5729 attribution self-test (no Create): (1) full gallery snapshot finds every tile incl. the J5711 P5:15a stale tile
the J5717 run mis-saved, so an old-ID pick is rejectable; (2) re-downloading a known tile at =s0 and re-encoding exactly as
make_still does reproduces the saved PNG sha256 byte-for-byte (proves the post-Create hash binding)."""
import importlib.util, sys, os, json, io, re, hashlib
from pathlib import Path
from PIL import Image
ROOT=Path('/Users/benjaminoats/YouTube/History Of Science')
BASE=ROOT/'02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py'
spec=importlib.util.spec_from_file_location('b',BASE); b=importlib.util.module_from_spec(spec); sys.modules['b']=b; spec.loader.exec_module(b)
sys.path.insert(0,str(Path(__file__).parent)); import attrib
from playwright.sync_api import sync_playwright
NAS=Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips')
def encode(raw):
    buf=io.BytesIO(); Image.open(io.BytesIO(raw)).convert('RGB').save(buf,format='PNG'); return buf.getvalue()
res={}
with b.SharedFlowAccounting() as acc, sync_playwright() as pw:
    br=pw.chromium.connect_over_cdp('http://127.0.0.1:9222')
    p=[p for c in br.contexts for p in c.pages if 'flow.google' in p.url][0]
    p.goto('https://flow.google.com/project/50cd9bba-f890-4aaa-b37d-b7129beda0d3', wait_until='domcontentloaded', timeout=120000); p.wait_for_timeout(6000)
    snap=attrib.snapshot(p); res['snapshot_n']=len(snap)
    checks=[]
    for mid,v in snap.items():
        if not v['label'] or v['label'].endswith('.jpg'): continue
        raw=p.request.get(re.sub(r"(?<!Signature)=s\d+","=s0",v["src"]),timeout=60000).body()
        h=hashlib.sha256(encode(raw)).hexdigest()
        hit=[str(f.relative_to(NAS)) for f in NAS.rglob('*.png') if not f.name.startswith('._') and ('J57' in str(f)) and hashlib.sha256(f.read_bytes()).hexdigest()==h]
        checks.append(dict(media_id=mid,label=v['label'],reencoded_sha256=h,exact_saved_matches=hit)); print(mid[:8],v['label'][:30],h[:8],hit,flush=True)
    res['tiles']=checks
json.dump(res,open(Path(__file__).parent.parent/'evidence/ATTRIBUTION_SELFTEST.json','w'),indent=1)
