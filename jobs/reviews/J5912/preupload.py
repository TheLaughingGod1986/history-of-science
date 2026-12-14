#!/usr/bin/env python3
"""J5912: upload the Explorer reference and the accepted P3:06b v02 anchor to the HOS Flow library with NO Create, recording gallery media IDs before/after."""
import json, os, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.argv = [sys.argv[0], 'x']
import still_driver as D
D.setup_paths()
import orbit_flow_veo_ui as flow, _flow_still_v01 as st, attrib
from playwright.sync_api import sync_playwright
A = [str(Path.home() / '_desk/J5912/anchors/hos-explorer-reference-v01.jpg'), str(Path.home() / '_desk/J5912/anchors/J5905_anchor_P3_06b_8133e3fb.png')]; assert [D.sha(a) for a in A] == D.EXPECT_EXTRA['P3:07a']
with D.base.SharedFlowAccounting() as acc, sync_playwright() as pw:
    br = pw.chromium.connect_over_cdp('http://127.0.0.1:9222')
    page = D.base.open_flow_page(br, flow.FLOW_HOME, lambda c, u: c.goto(u, wait_until='domcontentloaded', timeout=120_000))
    if '/project/50cd9bba' not in page.url:
        page.goto(D.PROJECT, wait_until='domcontentloaded', timeout=120_000); page.wait_for_timeout(6000)
    bal0 = D.base.read_live_balance(page)
    pre = attrib.snapshot(page)
    page.evaluate("()=>{document.querySelectorAll('*').forEach(e=>{if(e.scrollHeight>e.clientHeight+5&&e.scrollTop)e.scrollTop=0})}"); page.wait_for_timeout(1500)
    st.v02.close_overlays(page); st.select_image_16x9(page); st.v02.clear_prompt_attachments(page)
    res = {a: st.attach_completed_style_ref(page, Path(a)) for a in A}
    chips = st.v02.ingredient_chip_count(page)
    st.v02.clear_prompt_attachments(page); chips_after_clear = st.v02.ingredient_chip_count(page)
    page.wait_for_timeout(3000)
    post = attrib.snapshot(page)
    page.evaluate("()=>{document.querySelectorAll('*').forEach(e=>{if(e.scrollHeight>e.clientHeight+5&&e.scrollTop)e.scrollTop=0})}"); page.wait_for_timeout(2000)
    try: bal1 = D.base.read_live_balance(page)
    except Exception as e: bal1 = f'read failed: {e}'
    out = dict(at=D.now(), creates=0, anchors={a: D.sha(a) for a in A}, attached=res, chips=chips, chips_after_clear=chips_after_clear,
               pre_n=len(pre), post_n=len(post), new_gallery_ids=attrib.new_ids(pre, post), balance_before=bal0, balance_after=bal1)
    Path(D.EVID / f'preupload_{os.environ.get("RUN","2")}.json').write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps(out, indent=1))
