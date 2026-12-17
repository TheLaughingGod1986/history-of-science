import importlib.util,json
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[3]
spec=importlib.util.spec_from_file_location('fixture',root/'jobs/reviews/J6158_S1_v05/test_coverage_v05.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
results={}
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome',headless=True)
 ctx=b.new_context(offline=True)
 for name,html in {
  'missing_scrollable_ancestor':m.page_html([m.tile('fixture-1')]).replace('cdk-virtual-scrollable page-container no-header','page-container no-header'),
  'unknown_inside_date_header':m.page_html([m.tile('fixture-1'),'!<div class="date-header virtual-item-container"><flow-pending-tile>working</flow-pending-tile></div>']),
  'unknown_outside_gallery':m.page_html([m.tile('fixture-1')],extra='<flow-pending-tile>working</flow-pending-tile>'),
  'unready_video_outside_tile_without_id':m.page_html([m.tile('fixture-1')],extra='<video></video>'),
 }.items():
  p=ctx.new_page();p.set_content(html);p.wait_for_function('()=>[...document.images].every(i=>i.complete)');r=p.evaluate(m.AG.STATE_JS);p.close();r['url']=m.URL
  results[name]={'read':r,'dom_classification':m.AG.classify(r),'shipped_check':m.stop_state(r)[0]}
 b.close()
(root/'jobs/reviews/J6213/DOM_PROBES.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps({k:{'dom':v['dom_classification'],'check':v['shipped_check']} for k,v in results.items()},indent=2))
