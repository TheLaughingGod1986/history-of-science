"""J6044 read-only probe after the fail-closed guard stop: no clicks except scrolling; NO Create."""
import json, sys, hashlib, urllib.request, io
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'scripts'))
sys.argv = [sys.argv[0], 'x']
import still_driver as D
D.setup_paths()
import orbit_flow_veo_ui as flow, attrib
from playwright.sync_api import sync_playwright
pre = json.load(open('evidence/P3_08b.pre_ids.json'))['media']
with sync_playwright() as pw:
    br = pw.chromium.connect_over_cdp('http://127.0.0.1:9222')
    page = next(p for c in br.contexts for p in c.pages if '/project/50cd9bba' in p.url)
    bal = D.base.read_live_balance(page)
    vis = page.evaluate(attrib.JS)
    post = attrib.snapshot(page)
    new = attrib.new_ids(pre, post)
    info = {m: dict(src=s[:120], label=l) for m, s, l in vis if m in new}
    out = dict(at=D.now(), creates=0, balance=bal, pre_n=len(pre), post_n=len(post), new_ids=new, new_visible=info,
               prompt_chips=D.st.v02.ingredient_chip_count(page) if hasattr(D, 'st') else None)
    print(json.dumps(out, indent=1, default=str))
    Path('evidence/probe_after_guard_stop.json').write_text(json.dumps(out, indent=1, default=str))
