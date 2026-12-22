import importlib.util, sys, json, os, base64, hashlib, io, re, time
from pathlib import Path
from PIL import Image
import numpy as np
ROOT=Path('/Users/benjaminoats/YouTube/History Of Science')
BASE=ROOT/'02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py'
spec=importlib.util.spec_from_file_location('b',BASE); b=importlib.util.module_from_spec(spec); sys.modules['b']=b; spec.loader.exec_module(b)
from playwright.sync_api import sync_playwright
E=Path(os.path.expanduser('~/_desk/J5729/evidence'))
OUT=Path('/Volumes/MiniWork/scratch/J5729/P2_08a_recovered'); OUT.mkdir(parents=True,exist_ok=True)
ref=np.asarray(Image.open(E/'tiles/tile14.bin').convert('L').resize((64,36)),dtype=float)
def mad(data): return float(np.abs(np.asarray(Image.open(io.BytesIO(data)).convert('L').resize((64,36)),dtype=float)-ref).mean())
rec=dict(at=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()), project='https://flow.google.com/project/50cd9bba-f890-4aaa-b37d-b7129beda0d3', project_title='Dec 13 - 05:01')
with b.SharedFlowAccounting() as acc, sync_playwright() as pw:
    br=pw.chromium.connect_over_cdp('http://127.0.0.1:9222')
    p=[p for c in br.contexts for p in c.pages if 'flow.google' in p.url][0]
    resp_log=[]
    p.on('response', lambda r: resp_log.append(r.url) if ('batch' in r.url or 'media' in r.url.lower() or 'workflow' in r.url.lower()) else None)
    p.goto(rec['project'], wait_until='domcontentloaded', timeout=120000); p.wait_for_timeout(6000)
    for k in range(6): p.mouse.wheel(0,3000); p.wait_for_timeout(1000)
    p.mouse.wheel(0,-30000); p.wait_for_timeout(1500)
    tiles=p.query_selector_all("img[alt*='Tile']")
    t=tiles[14]; src=t.evaluate("i=>i.currentSrc||i.src")
    r=p.request.get(src); m=mad(r.body()); rec['tile_src']=src; rec['tile_thumb_mad_vs_probe']=round(m,3)
    print('tile14 mad',m); assert m<2, 'tile 14 moved'
    full=p.request.get(re.sub(r"(?<!Signature)=s\d+[^?&]*","=s0",src),timeout=60000)
    raw=full.body(); rec['full_url_status']=full.status; rec['full_content_type']=full.headers.get('content-type'); rec['full_raw_bytes']=len(raw); rec['full_raw_sha256']=hashlib.sha256(raw).hexdigest()
    (OUT/'P2_08a_flow_raw.bin').write_bytes(raw)
    im=Image.open(io.BytesIO(raw)); rec['full_size']=list(im.size); rec['full_format']=im.format
    dest=OUT/'P2_08a_start_v02.png'; im.convert('RGB').save(dest,format='PNG')
    rec['dest']=str(dest); rec['sha256']=hashlib.sha256(dest.read_bytes()).hexdigest(); rec['bytes']=dest.stat().st_size
    t.scroll_into_view_if_needed(); t.click(); p.wait_for_timeout(5000)
    rec['detail_url']=p.url
    txt=p.evaluate("()=>document.body.innerText"); rec['detail_text']=txt[:6000]
    p.screenshot(path=str(E/'P2_08a_detail.png'))
    rec['api_urls_seen']=resp_log[:40]
    print(p.url); print(txt[:3000])
json.dump(rec,open(E/'P2_08a_recovery.json','w'),indent=1)
