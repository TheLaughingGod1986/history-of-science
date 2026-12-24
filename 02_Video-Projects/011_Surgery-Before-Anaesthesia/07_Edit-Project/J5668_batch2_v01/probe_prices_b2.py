#!/usr/bin/env python3
"""J5668 batch 2 READ-ONLY Flow price probe. No still attach, no prompt, no Create click.
Opens /chat/new in the 011 project under studio-9222.lock, /animate, lists model families,
selects each Omni/Lite option at 16:9 8s x1 and records the displayed 'Generating will use N credits'.
Also reads balance before/after (must be unchanged)."""
from __future__ import annotations
import fcntl, json, re, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(Path.home() / "_desk/J6881"))
import run_clips as rc  # noqa: E402

rc.PROJECT_ID = "50cd9bba-f890-4aaa-b37d-b7129beda0d3"
rc.PROJECT_URL = f"https://flow.google.com/project/{rc.PROJECT_ID}"
OUT = Path.home() / "_desk/J5668/PRICE_READ_B2_v01.json"


def main() -> int:
    rec = {"job": "J5668", "kind": "read-only price probe", "at_utc": rc.guard.now_iso(), "reads": []}
    lock_fh = rc.LOCK_9222.open("a+")
    fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX)
    try:
        with sync_playwright() as pw:
            br = pw.chromium.connect_over_cdp("http://127.0.0.1:9222")
            page = rc.cdp_tabs.reuse_page(br.contexts[0], "flow.google.com")
            page.goto(f"{rc.PROJECT_URL}/chat/new", wait_until="domcontentloaded", timeout=120_000)
            page.wait_for_timeout(2800)
            rc.flow.dismiss_banners(page)
            ent = rc.guard._read_still_entitlement(page)
            rc.require(ent["account_sha256"] == rc.guard.REQUIRED_ACCOUNT_SHA256, "wrong Flow account")
            rec["ultra"] = ent["ultra"]
            rec["balance_before"] = int(ent["balance"])
            page.keyboard.press("Escape")
            page.wait_for_timeout(300)
            ed = page.locator('[contenteditable="true"], textarea').first
            ed.click(); page.wait_for_timeout(200)
            page.keyboard.type("/"); page.wait_for_timeout(800)
            opt = page.locator('[role="option"]', has_text="/animate")
            rc.require(opt.count() == 1, "/animate option missing")
            opt.first.click(); page.wait_for_timeout(900)
            pill = page.locator('button[aria-label="Settings trigger"]')
            rc.require(pill.count() == 1, "Settings trigger missing")
            pill.click(); page.wait_for_timeout(700)
            fam = page.get_by_role("button", name=re.compile("Select model family", re.I))
            rc.require(fam.count() == 1, "model family selector missing")
            fam.click(); page.wait_for_timeout(600)
            choices = [m.strip() for m in page.locator('[role="menuitem"], [role="menuitemradio"], [role="option"]').all_text_contents()]
            rec["model_choices"] = choices
            page.keyboard.press("Escape"); page.wait_for_timeout(400)
            targets = [c for c in choices if re.search(r"omni|lite", c, re.I)]
            for name in targets:
                if not pill.is_visible():
                    pass
                if page.get_by_role("button", name=re.compile("Select model family", re.I)).count() == 0:
                    pill.click(); page.wait_for_timeout(700)
                fam = page.get_by_role("button", name=re.compile("Select model family", re.I))
                fam.click(); page.wait_for_timeout(600)
                it = page.get_by_role("menuitem", name=re.compile("^" + re.escape(name) + "$"))
                if it.count() != 1:
                    rec["reads"].append({"model": name, "error": f"menuitem count {it.count()}"})
                    page.keyboard.press("Escape"); continue
                it.click(); page.wait_for_timeout(800)
                radios = {}
                for lbl in ("16:9", "8s", "x1"):
                    r = page.get_by_role("radio", name=re.compile(r"(^|\s)" + re.escape(lbl) + r"$"))
                    if r.count() == 1:
                        if r.get_attribute("aria-checked") != "true":
                            r.click(); page.wait_for_timeout(400)
                        radios[lbl] = r.get_attribute("aria-checked")
                    else:
                        radios[lbl] = f"count={r.count()}"
                durs = [t.strip() for t in page.get_by_role("radio").all_text_contents()]
                body = rc.norm(page.evaluate("() => document.body.innerText || ''"))
                prices = re.findall(r"Generating will use \d+ credits?", body)
                rec["reads"].append({"model": name, "radios": radios, "radio_labels": durs, "prices": prices})
                print(name, radios, prices, flush=True)
            page.keyboard.press("Escape"); page.wait_for_timeout(400)
            page.keyboard.press("Escape"); page.wait_for_timeout(400)
            ent2 = rc.guard._read_still_entitlement(page)
            rec["balance_after"] = int(ent2["balance"])
            page.keyboard.press("Escape")
    finally:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_UN); lock_fh.close()
    rec["balance_unchanged"] = rec.get("balance_before") == rec.get("balance_after")
    OUT.write_text(json.dumps(rec, indent=2) + "\n")
    print(json.dumps(rec, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
