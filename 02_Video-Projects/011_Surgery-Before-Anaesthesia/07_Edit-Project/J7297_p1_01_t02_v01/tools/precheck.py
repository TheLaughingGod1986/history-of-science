import sys, json, fcntl
from pathlib import Path
sys.path.insert(0, str(Path.home()/"_desk/J6881"))
import run_clips as rc
from playwright.sync_api import sync_playwright
URL="https://flow.google.com/project/50cd9bba-f890-4aaa-b37d-b7129beda0d3"
fh=rc.LOCK_9222.open("a+"); fcntl.flock(fh.fileno(), fcntl.LOCK_EX|fcntl.LOCK_NB)
out={}
with sync_playwright() as pw:
    br=pw.chromium.connect_over_cdp("http://127.0.0.1:9222", timeout=30000)
    page=rc.cdp_tabs.reuse_page(br.contexts[0],"flow.google.com")
    page.goto(URL, wait_until="domcontentloaded", timeout=120000); page.wait_for_timeout(5000)
    rc.flow.dismiss_banners(page)
    body=page.evaluate("()=>document.body.innerText||''")
    out["project_has_new_sentence"]="perfectly clear and still" in body
    links=page.evaluate("()=>Array.from(document.querySelectorAll('a[href*=\"/chat/\"]')).map(a=>[a.href,(a.innerText||'').slice(0,120)])")
    out["chat_links"]=len(links); out["chat_hits"]=[l for l in links if "clear and still" in l[1] or "glass globe steady" in l[1]]
    ent=rc.guard._read_still_entitlement(page)
    out["balance"]=ent["balance"]; out["ultra"]=ent["ultra"]; out["account_ok"]=ent["account_sha256"]==rc.guard.REQUIRED_ACCOUNT_SHA256; out["read_at"]=ent["read_at"]
    page.keyboard.press("Escape")
    Path(sys.argv[1]).write_text(body)
print(json.dumps(out,indent=1))
