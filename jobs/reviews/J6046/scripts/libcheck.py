#!/usr/bin/env python3
"""J6046 step 3: read the live gallery (compare with J6044 pre_ids), then attach the four refs with NO Create to prove each is already in the
project library (0 new gallery ids expected), clear the chips, re-snapshot. Writes evidence/libcheck.json."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.argv = [sys.argv[0], 'x']
import still_driver as D
D.setup_paths()
import orbit_flow_veo_ui as flow, _flow_still_v01 as st, attrib
from playwright.sync_api import sync_playwright
rows = D.load_rows(); d = rows[0]; refs = D.style_refs()
A = [r['path'] for r in refs] + [x['file'] for x in d['extra_refs']]
SH = [D.sha(a) for a in A]
assert SH == D.STYLE_SHA + D.EXPECT_EXTRA['P3:08b'], SH
j44 = json.load(open(Path.home() / '_desk/J6044/evidence/P3_08b.pre_ids.json'))['media']
with D.base.SharedFlowAccounting() as acc, sync_playwright() as pw:
    br = pw.chromium.connect_over_cdp('http://127.0.0.1:9222')
    page = D.base.open_flow_page(br, flow.FLOW_HOME, lambda c, u: c.goto(u, wait_until='domcontentloaded', timeout=120_000))
    if '/project/50cd9bba' not in page.url:
        page.goto(D.PROJECT, wait_until='domcontentloaded', timeout=120_000); page.wait_for_timeout(6000)
    bal0 = D.base.read_live_balance(page)
    pre = attrib.snapshot(page)
    since_j6044 = attrib.new_ids(j44, pre)
    page.evaluate("()=>{document.querySelectorAll('*').forEach(e=>{if(e.scrollHeight>e.clientHeight+5&&e.scrollTop)e.scrollTop=0})}"); page.wait_for_timeout(1500)
    st.v02.close_overlays(page); st.select_image_16x9(page); st.v02.clear_prompt_attachments(page)
    res = {}
    for a in A: res[a] = st.attach_completed_style_ref(page, Path(a))
    chips = st.v02.ingredient_chip_count(page)
    st.v02.clear_prompt_attachments(page); chips_after_clear = st.v02.ingredient_chip_count(page)
    page.wait_for_timeout(3000)
    post = attrib.snapshot(page)
    page.evaluate("()=>{document.querySelectorAll('*').forEach(e=>{if(e.scrollHeight>e.clientHeight+5&&e.scrollTop)e.scrollTop=0})}"); page.wait_for_timeout(2000)
    try: bal1 = D.base.read_live_balance(page)
    except Exception as e: bal1 = f'read failed: {e}'
    out = dict(at=D.now(), creates=0, refs=dict(zip(A, SH)), attached=res, chips=chips, chips_after_clear=chips_after_clear,
               j6044_pre_n=len(j44), pre_n=len(pre), new_since_j6044_pre=since_j6044, post_n=len(post), new_gallery_ids_during_check=attrib.new_ids(pre, post),
               balance_before=bal0, balance_after=bal1)
    Path(D.EVID / 'libcheck.json').write_text(json.dumps(out, indent=1, default=str) + '\n')
    print(json.dumps(out, indent=1, default=str))
