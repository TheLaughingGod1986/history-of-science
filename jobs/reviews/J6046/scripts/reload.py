from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.connect_over_cdp('http://127.0.0.1:9222')
    for c in b.contexts:
        for p in c.pages:
            if '/project/50cd9bba' in p.url: p.reload(wait_until='domcontentloaded', timeout=120000); p.wait_for_timeout(6000); print('reloaded', p.url)
