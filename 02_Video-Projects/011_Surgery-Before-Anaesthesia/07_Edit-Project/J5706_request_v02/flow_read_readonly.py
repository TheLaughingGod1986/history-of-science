"""J5706 read-only Flow read: models, displayed per-output price, Ultra balance, pending charges. No Create click."""
import hashlib, importlib.util, json, re, sys
from datetime import datetime, timezone
from pathlib import Path
HOS = Path.home()/"YouTube/History Of Science"
P1 = HOS/"02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py"
sys.path.insert(0, str(HOS/"04_Audio/tools")); sys.path.insert(0, str(P1.parent))
spec = importlib.util.spec_from_file_location("p1", P1); p1 = importlib.util.module_from_spec(spec); sys.modules["p1"] = p1; spec.loader.exec_module(p1)
import orbit_flow_veo_ui as flow
from playwright.sync_api import sync_playwright
out = {"job": "J5706", "read_at_start": datetime.now(timezone.utc).isoformat(timespec="seconds"), "create_clicks": 0, "spend_credits": 0}
led = p1.SharedFlowAccounting.peek_readonly()
out["shared_ledger"] = {k: (v if not isinstance(v, dict) else {kk: vv for kk, vv in v.items() if not (isinstance(vv, dict) and vv.get("active") is False)}) for k, v in led.items() if k in ("pending", "liability", "spent", "reservations")}
PRICE_JS = r"""() => { const b=document.body.innerText; return {
 price:[...new Set((b.match(/Generating will use [\d,]+ credits?/g)||[]))],
 models:[...new Set([...document.querySelectorAll('[role=option],[role=menuitem],[role=menuitemradio],button')].map(e=>e.innerText.trim()).filter(t=>/Veo|Omni|Nano/i.test(t)&&t.length<80))] }; }"""
with sync_playwright() as pw:
    br = pw.chromium.connect_over_cdp("http://127.0.0.1:9222")
    page = p1.open_flow_page(br, flow.FLOW_HOME, lambda c, u: c.goto(u, wait_until="domcontentloaded", timeout=120_000))
    raw = page.evaluate(p1.BALANCE_EVIDENCE_JS, None)
    if not raw.get("balances"):
        try: bal = p1.read_live_balance(page); raw["balances"] = [bal]
        except Exception as e: out["balance_error"] = str(e)[:200]
        raw = {**raw, **({"balances": raw["balances"]})}
    out["host"] = raw.get("host"); out["ultra"] = raw.get("ultra"); out["balances"] = raw.get("balances")
    out["account_count"] = len(raw.get("accounts") or [])
    try:
        ent = p1._read_still_entitlement(page); out["entitlement"] = {k: v for k, v in ent.items() if k != "account_sha256" and "account" not in k}
    except Exception as e: out["entitlement_error"] = str(e)[:200]
    p1._close_flow_overlays(page)
    if "--prices" in sys.argv:
        if "/project/" not in (page.url or ""): flow.ensure_project(page)
        out["prices"] = {}
        for m in (flow.MODEL_VEO_LITE, flow.MODEL_OMNI_1_2_FLASH):
            try:
                flow.configure_veo_settings(page, model=m, frames_mode=True, ingredients_mode=False, allow_omni=flow.is_omni_model(m))
                page.wait_for_timeout(800)
                opened = p1._open_settings_trigger_if_needed(page); page.wait_for_timeout(800)
                ev = page.evaluate(p1.CREATE_EVIDENCE_JS, None); ev.pop("accounts", None)
                ev["settings_opened"] = opened; ev["slider_text"] = page.evaluate(PRICE_JS)
                out["prices"][m] = ev
            except Exception as e:
                out["prices"][m] = {"error": str(e)[:300]}
            p1._close_flow_overlays(page)
out["read_at_end"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
s = json.dumps(out, indent=1, default=str)
assert not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", s), "account address leaked"
print(s)
