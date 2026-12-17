"""J5729 stale-tile attribution: generation-ID snapshot of the whole (virtual-scrolled) Flow gallery."""
import time
JS="""()=>[...document.querySelectorAll("img[data-media-id]")].map(i=>{const c=i.closest('flow-grid-tile-container');return [i.getAttribute('data-media-id'), i.currentSrc||i.src, c?(c.getAttribute('aria-label')||''):'']})"""
def _scroller(page):
    return page.evaluate("""()=>{const s=document.querySelector('.virtual-scroll-container');let e=s;while(e&&e!==document.body){const st=getComputedStyle(e);if(/(auto|scroll)/.test(st.overflowY)&&e.scrollHeight>e.clientHeight)return true;e=e.parentElement}return false}""")
def snapshot(page, passes=2):
    """Return {media_id: {src,label}} for every tile, scrolling the virtual list top to bottom (twice, must agree)."""
    seen_runs=[]
    for _ in range(passes):
        seen={}
        page.evaluate("""()=>{const s=document.querySelector('.virtual-scroll-container');let e=s;while(e&&e!==document.body){if(e.scrollHeight>e.clientHeight+5){e.scrollTop=0}e=e.parentElement}window.scrollTo(0,0)}""")
        page.wait_for_timeout(1200)
        stall=0; last=-1
        for _k in range(80):
            for mid,src,lab in page.evaluate(JS): seen.setdefault(mid,dict(src=src,label=lab))
            moved=page.evaluate("""()=>{const s=document.querySelector('.virtual-scroll-container');let e=s,m=false;while(e&&e!==document.body){if(e.scrollHeight>e.clientHeight+5){const b=e.scrollTop;e.scrollTop=b+e.clientHeight*0.8;if(e.scrollTop!==b)m=true}e=e.parentElement}return m}""")
            if not moved:
                page.mouse.wheel(0,1500)
            page.wait_for_timeout(700)
            if len(seen)==last: stall+=1
            else: stall=0; last=len(seen)
            if stall>=4: break
        seen_runs.append(seen)
    a,bb=seen_runs[0],seen_runs[-1]
    if set(a)!=set(bb): raise RuntimeError(f'gallery snapshot unstable {len(a)} vs {len(bb)}')
    restore_top(page)  # J6140 (J6132 Option A): only after both complete sets are collected and agree
    return a
# J6140 (J6132 Option A): the downward gallery passes leave Flow's project header auto-hidden
# (visibility:hidden inherited by the account trigger), so read_live_balance then sees no account.
# Restore the virtual scroll container, its scrollable ancestors and the window to the top, then wait
# (read-only, max 3 s) until exactly one visible account trigger and one visible header identity exist.
# No clicks, no hidden nodes, no cached identity, no dialog text: identity is still verified only by the base.
RESTORE_JS = """()=>{const s=document.querySelector('.virtual-scroll-container');if(!s)return false;let e=s;while(e&&e!==document.body){if(e.scrollHeight>e.clientHeight+5){e.scrollTop=0}e=e.parentElement}window.scrollTo(0,0);return true}"""
HEADER_JS = r"""()=>{const visible=e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);return r.width>0&&r.height>0&&s.visibility!=='hidden'&&s.display!=='none'};
const triggers=[...document.querySelectorAll('[aria-label="Account details"]')].filter(visible).length;
const ids=new Set([...document.querySelectorAll('[aria-label]')].filter(visible).map(e=>e.getAttribute('aria-label')).filter(t=>/Google Account|Account details/i.test(t)).flatMap(t=>t.match(/[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/ig)||[]).map(t=>t.toLowerCase())).size;
return {triggers,ids}}"""
HEADER_WAIT_MS = 3000
def restore_top(page, max_ms=HEADER_WAIT_MS, step_ms=250):
    """Scroll the gallery back to the top and wait for the unique visible account header; raise if it never appears."""
    if not page.evaluate(RESTORE_JS): raise RuntimeError('gallery scroll container missing; cannot restore header')
    waited=0
    while True:
        h=page.evaluate(HEADER_JS)
        if h.get('triggers')==1 and h.get('ids')==1: return
        if waited>=max_ms: raise RuntimeError(f'account header not uniquely visible after scroll restore ({max_ms} ms): triggers={h.get("triggers")} ids={h.get("ids")}')
        page.wait_for_timeout(step_ms); waited+=step_ms

def new_ids(before, after):
    return [k for k in after if k not in before]

def click_tile(page, mid, tries=60):
    """Scroll from the top until the tile with this media id is rendered, then click it."""
    page.evaluate("()=>{document.querySelectorAll('*').forEach(e=>{if(e.scrollHeight>e.clientHeight+5&&e.scrollTop)e.scrollTop=0});window.scrollTo(0,0)}")
    page.wait_for_timeout(1500)
    sel = f"img[data-media-id='{mid}']"
    for _ in range(tries):
        if page.locator(sel).count():
            page.locator(sel).first.scroll_into_view_if_needed(); page.locator(sel).first.click(); return True
        page.evaluate("""()=>{const s=document.querySelector('.virtual-scroll-container');let e=s;while(e&&e!==document.body){if(e.scrollHeight>e.clientHeight+5){e.scrollTop=e.scrollTop+e.clientHeight*0.6}e=e.parentElement}}""")
        page.wait_for_timeout(700)
    raise RuntimeError(f'tile {mid} not found in gallery')
