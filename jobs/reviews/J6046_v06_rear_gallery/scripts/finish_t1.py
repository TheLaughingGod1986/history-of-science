"""Create-free receipt for J6046 v06 t1 after the sha256_file NameError (no click, read-only page reads)."""
import sys, json, re, io, hashlib, time
from pathlib import Path
sys.argv = ["take.py", "dryrun", "1"]
exec(compile(open(Path(__file__).with_name("take.py")).read().replace('if __name__ == "__main__":', 'if False:'), "take.py", "exec"))
S = STATE; out = S / "P3_08b_start_v06_t1.png"
with sync_playwright() as pw:
    br = pw.chromium.connect_over_cdp("http://127.0.0.1:9222")
    page = cdp_tabs.reuse_page(br.contexts[0], "flow.google.com")
    url = page.url.split("?")[0]
    imgs = page.evaluate("""() => [...document.querySelectorAll('img')].map(i=>{const r=i.getBoundingClientRect();return {src:(i.currentSrc||i.src||''),alt:i.alt||'',w:r.width,h:r.height,nw:i.naturalWidth,nh:i.naturalHeight}}).filter(i=>i.w>120&&i.h>120)""")
    gen = [i for i in imgs if 'ingredient' not in i['alt'].lower()]
    hashes = []
    for i in gen:
        u = re.sub(r"(?<!Signature)=s\d+", "=s0", i['src']); r = page.request.get(u, timeout=60000)
        if not r.ok: continue
        im = Image.open(io.BytesIO(r.body())).convert("RGB"); b = io.BytesIO(); im.save(b, format="PNG")
        hashes.append({"src": i['src'].split('?')[0][:120], "alt": i['alt'][:80], "size": im.size, "png_sha256": hashlib.sha256(b.getvalue()).hexdigest()})
    body = page.evaluate("() => document.body.innerText")
    ent = guard._read_still_entitlement(page)
print(json.dumps({"chat_url": url, "large_imgs": hashes, "balance_after": ent["balance"], "file_sha": sha(out)}, indent=1, default=str))
print("BODY_TAIL", re.sub(r"\s+"," ",body)[-600:])
