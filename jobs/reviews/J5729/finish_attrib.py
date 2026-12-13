"""Complete the post-Create attribution for a row whose Create succeeded but whose driver post-check crashed (no Create here)."""
import sys, os, json, io, re, hashlib
from pathlib import Path
ROW=sys.argv[1]; sys.argv=[sys.argv[0],'dry-run']
sys.path.insert(0,str(Path(__file__).parent))
import still_driver as D, attrib
from PIL import Image
from playwright.sync_api import sync_playwright
D.setup_paths(); rows={r['row_id']:r for r in D.load_rows()}; d=rows[ROW]; t=D.tag(ROW)
prompt=json.loads((D.EVID/f'{t}.attempt.json').read_text())['prompt']; assert prompt==D.prompt_for(d)
pre=json.loads((D.EVID/f'{t}.pre_ids.json').read_text())['media']
dest=D.OUT/f'{t}_start_v02.png'; ev=json.loads((D.EVID/f'{t}.create_evidence.json').read_text())
with D.base.SharedFlowAccounting() as acc, sync_playwright() as pw:
    br=pw.chromium.connect_over_cdp('http://127.0.0.1:9222')
    page=[p for c in br.contexts for p in c.pages if 'flow.google' in p.url][0]
    page.goto(D.PROJECT, wait_until='domcontentloaded', timeout=120000); page.wait_for_timeout(6000)
    after=D.base.read_live_balance(page)
    page.goto(D.PROJECT, wait_until='domcontentloaded', timeout=120000); page.wait_for_timeout(6000)
    post=attrib.snapshot(page); new=attrib.new_ids(pre,post)
    bind=dict(at=D.now(), completed_by='finish_attrib.py (driver post-check crashed on click; no Create in this step)', pre_n=len(pre), post_n=len(post), new_ids=new)
    if len(new)==1:
        raw=page.request.get(re.sub(r"(?<!Signature)=s\d+","=s0",post[new[0]]['src']),timeout=60000).body()
        buf=io.BytesIO(); Image.open(io.BytesIO(raw)).convert('RGB').save(buf,format='PNG')
        bind.update(media_id=new[0], label=post[new[0]]['label'], tile_reencoded_sha256=hashlib.sha256(buf.getvalue()).hexdigest(), saved_sha256=D.sha(dest))
        attrib.click_tile(page,new[0]); page.wait_for_timeout(5000)
        bind['edit_url']=page.url; txt=page.evaluate('()=>document.body.innerText')
        try: shown=txt[txt.index('STYLE LOCK'):txt.index('keyboard_return')].strip()
        except ValueError: shown=''
        bind['prompt_exact']=shown==prompt.strip(); bind['shown_prompt_sha256']=hashlib.sha256(shown.encode()).hexdigest()
        page.screenshot(path=str(D.EVID/f'{t}.detail.png'))
        page.goto(D.PROJECT, wait_until='domcontentloaded', timeout=120000); page.wait_for_timeout(3000)
    bind['ok']=len(new)==1 and bind.get('tile_reencoded_sha256')==bind.get('saved_sha256') and bind.get('prompt_exact') is True
    D.base.immutable_bytes(D.EVID/f'{t}.attribution.json',(json.dumps(bind)+'\n').encode())
    print(json.dumps(bind,indent=1))
    if not bind['ok']: dest.replace(dest.with_name(dest.stem+'.REJECTED_ATTRIBUTION.png')); raise SystemExit('STOP attribution failed')
    hx=D.sha(dest)
    for f in D.PRIOR.rglob('*.png'):
        if D.sha(f)==hx: raise SystemExit(f'STOP duplicate of prior {f}')
    w,h=Image.open(dest).size; before=ev['ui']['balances'][0]
    if after<before: raise SystemExit(f'STOP balance fell {before}->{after}')
    rec=dict(at=D.now(), row_id=ROW, dest=str(dest), sha256=hx, bytes=dest.stat().st_size, size=[w,h], balance_before=before, balance_after=after, credits=0,
             attribution=bind, status='PENDING_INDEPENDENT_REVIEW', note='receipt written after crash-recovered attribution; balance_after read in finish step')
    D.base.immutable_bytes(D.EVID/f'{t}.receipt.json',(json.dumps(rec)+'\n').encode()); print('RECEIPT',hx,before,after)
