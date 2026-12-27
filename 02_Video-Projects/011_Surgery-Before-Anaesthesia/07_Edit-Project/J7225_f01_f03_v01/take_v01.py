#!/usr/bin/env python3
"""J7225 HOS 011 F01-F03 start stills (P1:01, P1:06, P5:05a; P5:05b only after P5:05a KEEP):
ONE guarded Flow Nano Banana 2.1 /image Create at 0 credits. Adapted from ~/_desk/J6855/scripts/take.py.
Authority: Chief J7185 (codex acting Chief, 27 Dec 2026), proposal J7179 v01 sha 4cc68f30...
Exact per-row reference allow-list by full SHA-256; uploads job-unique copies of the hashed bytes.
usage: take.py dryrun|submit <ROW e.g. P1_01> <take 1|2> [--fault "<named fault in take 1>"]
"""
from __future__ import annotations
import hashlib, importlib.util, io, json, os, re, shutil, sys, time
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

HOS = Path("~/YouTube/History Of Science")
OWB = Path("~/YouTube/orbit-with-ben")
JOB = "J7225"; ATTEMPT = "v01_f01_f03_stills"
KIT = Path.home() / "_desk/J7225"
PROMPTS = {  # (row, take) -> (file, sha); verbatim still_prompt from REPAIR_PROPOSAL_v01.json
    ("P1_01", 1): (KIT / "prompts/P1_01_still_v01.txt", "fdf5820574d4ebb88a39378c888e908719d1c27343fc032e789244a45c21dfa5"),
    ("P1_06", 1): (KIT / "prompts/P1_06_still_v01.txt", "23b0c60240a3958e454c677bac2ee37a0aafea7f8b5b1189c101d0c099f8f254"),
    ("P5_05a", 1): (KIT / "prompts/P5_05a_still_v01.txt", "8ff713cc06a4814cc1446cc1334d8c77a18734478f366e36404267b1eb7bcdab"),
    ("P1_06", 2): (KIT / "prompts/P1_06_still_v02.txt", "9f8ef944d6d1e019fde58a56cd338231ce2400aa1627a0bfd294f28d55b4b76c"),  # v01 + camera/inhaler fix for Gemini r1 FIX
    ("P5_05b", 1): (KIT / "prompts/P5_05b_still_v01.txt", "b7b6a5696b95097affa2a6d1ade58726d72fd7bccefe6390f31f0b5f9a81c733"),
}
PROJECT_URL = "https://flow.google.com/project/50cd9bba-f890-4aaa-b37d-b7129beda0d3"  # proposal remint_route.project
REFS_DIR = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips")
_P306B = ("J5905_p3_06b_v02/P3_06b_start_v02.png", "8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97")
_P107B = ("J7016_opening_stills_v01/P1_07b_start_t1.png", "b2a544860520a6adc85ad7e15efb0a825d991f14ab07b2d21015334aa4d1db61")
_P409B = ("J5729_corrected_starts_v02/P4_09b_start_v02.png", "031b750154e5f7e3acfdf1c1b7203823b19bfa3eda6f9f2df0c7d740626e2435")
_P504B = ("J5668_recovery_step1_stills_v01/P5_04b_start_rec_t1.png", "350389b341d3b7d99ffaa32f6eb96590ee67f9ceede8a15587438c68b9b0651e")
ROW_REFS = {"P1_01": [_P306B, _P107B], "P1_06": [_P409B], "P5_05a": [_P504B]}  # P5_05b added only after P5_05a non-maker KEEP
P505A_KEEP = KIT / "P5_05a_KEEP.json"  # written only from a recorded non-maker review
if P505A_KEEP.is_file():
    _k = json.loads(P505A_KEEP.read_text())
    if _k.get("verdict") == "KEEP" and _k.get("reviewer") not in (None, "claudecode") and _k.get("nas_rel") and _k.get("sha256"):
        ROW_REFS["P5_05b"] = [_P504B, (_k["nas_rel"], _k["sha256"])]
HEADERS = {1: "ONE ATTACHED IMAGE.", 2: "TWO ATTACHED IMAGES."}
STATE_ROOT = Path.home() / "_desk/state/flow/hos011-j7225"
NAS_OUT = REFS_DIR / "J7225_f01_f03_stills_v01"

for p in ["04_Audio/tools", "02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project", "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project"]:
    sys.path.insert(0, str(HOS / p))
sys.path.insert(0, str(OWB / "scripts"))
import cdp_tabs  # noqa
import orbit_flow_veo_ui as flow  # noqa
_s = importlib.util.spec_from_file_location("p1_guard", HOS / "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py")
guard = importlib.util.module_from_spec(_s); sys.modules["p1_guard"] = guard; _s.loader.exec_module(guard)

def sha(p: Path) -> str: return hashlib.sha256(p.read_bytes()).hexdigest()
sha256_file = sha  # helpers from J6619 call this name (t1 bug)
def require(c, m):
    if not c: raise RuntimeError(f"GUARD STOP: {m}")
def write_excl(path: Path, payload: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as fh:
        fh.write((json.dumps(payload, indent=2, sort_keys=True) + "\n").encode()); fh.flush(); os.fsync(fh.fileno())
    d = os.open(path.parent, os.O_RDONLY); os.fsync(d); os.close(d)

exec(open(Path(__file__).with_name("_helpers_from_J6619.py")).read())

def main() -> int:
    mode = sys.argv[1]; row = sys.argv[2]; take = int(sys.argv[3]); require(row in ROW_REFS, "unknown row")
    STATE = STATE_ROOT / row; ALLOWED = ROW_REFS[row]; require(mode in ("dryrun", "submit"), "mode"); require(take in (1, 2), "only takes 1 and 2 are allowed")
    fault = None
    if take == 2:
        require("--fault" in sys.argv, "take 2 needs --fault naming the take-1 fault"); fault = sys.argv[sys.argv.index("--fault") + 1].strip()
        require(len(fault) >= 10, "fault text too short")
        require((STATE / "t1.receipt.json").is_file() or (STATE / "t1.intent.json").is_file(), "take 2 before take 1")
    require((row, take) in PROMPTS, "no prompt for this take"); PROMPT_FILE, PROMPT_SHA = PROMPTS[(row, take)]
    prompt = PROMPT_FILE.read_text(); require(sha(PROMPT_FILE) == PROMPT_SHA, "prompt hash drift")
    require(prompt.startswith(HEADERS[len(ALLOWED)]), "prompt header vs ref count")
    tag = f"t{take}"
    intent_p, create_p, receipt_p = STATE / f"{tag}.intent.json", STATE / f"{tag}.create.json", STATE / f"{tag}.receipt.json"
    if mode == "submit":
        for p in STATE.glob(f"{tag}.*"):
            require(False, f"existing trace {p.name}: no restart, no retry")
        if take == 1:
            require(not any(STATE.glob("t2.*")), "take 2 trace exists")
    # stage job-unique copies of the two allowed refs and hash them
    run = f"{JOB}{row}{tag}{'d' if mode=='dryrun' else 's'}{time.strftime('%H%M%S', time.gmtime())}"
    stage = KIT / "upload" / run; stage.mkdir(parents=True)
    refs = []
    for i, (name, want) in enumerate(ALLOWED, 1):
        srcp = REFS_DIR / name; require(sha(srcp) == want, f"source ref hash {name}")
        dst = stage / f"{run}_ref{i}_{want[:8]}.png"; shutil.copyfile(srcp, dst); require(sha(dst) == want, f"staged ref hash {dst.name}")
        refs.append({"slot": i, "source": str(srcp), "upload_name": dst.name, "sha256": want, "path": dst})
    require([r["sha256"] for r in refs] == [h for _, h in ALLOWED], "allow-list order")
    out = STATE / f"{row}_start_J7225_{tag}.png"
    require(not out.exists(), f"output exists {out}")
    with guard.SharedFlowAccounting() as acc:
        snap = acc.snapshot(); require(not snap["pending"], "pending Create in shared ledger"); require(snap["unposted"] == 0, "unposted charges")
        with sync_playwright() as pw:
            br = pw.chromium.connect_over_cdp("http://127.0.0.1:9222")
            page = cdp_tabs.reuse_page(br.contexts[0], "flow.google.com")
            page.goto(f"{PROJECT_URL}/chat/new", wait_until="domcontentloaded", timeout=120_000); page.wait_for_timeout(2500)
            flow.dismiss_banners(page)
            pill_txt = configure_image_mode(page, "16:9")
            require(chip_count(page) == 0, f"chips present before attaching: {chip_count(page)}")
            for r in refs:
                attach_ref_file(page, r["path"])
                require(page.locator("button", has_text=r["upload_name"]).count() <= 1, "duplicate upload name")
            require(chip_count(page) == len(ALLOWED), f"exactly {len(ALLOWED)} attachments required, got {chip_count(page)}")
            ed = page.locator('[contenteditable="true"], textarea').first
            ed.click(); page.wait_for_timeout(200); page.keyboard.insert_text(prompt); page.wait_for_timeout(500)
            require(re.sub(r"\s+", " ", ed.inner_text()).strip() == re.sub(r"\s+", " ", prompt).strip(), "typed prompt mismatch")
            ent = guard._read_still_entitlement(page)
            require(ent["account_sha256"] == guard.REQUIRED_ACCOUNT_SHA256, "wrong account"); require(ent["ultra"] is True, "not Ultra")
            before = int(ent["balance"])
            guard._open_settings_trigger_if_needed(page)
            require(guard._overlay_state(page) == {"backdrops": 0, "settings": 1}, "obstructed settings popover")
            raw = page.evaluate(guard.STILL_EVIDENCE_JS, None); require(isinstance(raw, dict), "no evidence")
            require(raw.get("host") == "flow.google.com", "host"); require(raw.get("models") == ["Nano Banana 2.1"], f"models {raw.get('models')}")
            require(raw.get("outputs") == ["x1"], "outputs"); require(raw.get("aspects") == ["16:9"], f"aspects {raw.get('aspects')}")
            require(raw.get("qualities") == ["High"], "quality"); require(raw.get("prices") == ["Generating will use 0 credits"], f"NON-ZERO PRICE {raw.get('prices')}")
            require(raw.get("create_count") == 1, "ambiguous Create")
            acct = guard.verify_account_list(raw.get("accounts")); require(acct == ent["account_sha256"], "account drift")
            require(chip_count(page) == len(ALLOWED), "attachment count drift")
            ui = {k: raw[k] for k in ("host", "models", "outputs", "aspects", "qualities", "prices", "create_count")}
            ui.update(account_sha256=acct, ultra=True, balance_before=before, pill=pill_txt, entitlement_read_at=ent["read_at"])
            page.screenshot(path=str(KIT / f"armed_{run}.png"))
            print("ARMED", json.dumps(ui), flush=True)
            if mode == "dryrun":
                page.goto(f"{PROJECT_URL}", wait_until="domcontentloaded", timeout=120_000)
                print("DRYRUN OK: every guard passed; no Create clicked", flush=True); return 0
            require(time.monotonic() - ent["monotonic"] <= 30.0, "stale entitlement read")
            final = page.evaluate(guard.STILL_EVIDENCE_JS, raw); require(isinstance(final, dict) and final.get("ready") is True, f"UI drift {final}")
            target = guard._extract_trusted_click_target(final.get("target")); require(target is not None, "no Create target")
            before_srcs = all_img_srcs(page)
            intent = {"job": JOB, "attempt": ATTEMPT, "take": take, "fault_for_take2": fault, "row_id": row.replace("_", ":"),
                      "prompt": prompt, "prompt_sha256": PROMPT_SHA,
                      "attachments": [{k: r[k] for k in ("slot", "source", "upload_name", "sha256")} for r in refs],
                      "ui": ui, "project": PROJECT_URL, "at_utc": guard.now_iso()}
            write_excl(intent_p, intent); write_excl(create_p, {"ui": ui, "target": list(target), "at_utc": guard.now_iso()})
            t0 = time.time(); page.mouse.click(*target); print(f"clicked Create (balance_before={before})", flush=True)
            dl = download_generated_still(page, out, before_srcs, "16:9", timeout_s=180)
            after = int(guard._read_still_entitlement(page)["balance"])
            rec = {**intent, "chat_url": page.url.split("?")[0], "output_path": str(out), "output_sha256": dl["sha256"],
                   "output_bytes": dl["bytes"], "output_dimensions": [dl["width"], dl["height"]], "provider_src": dl["provider_src"],
                   "balance_before": before, "balance_after": after, "credits_debited": before - after,
                   "elapsed_s": round(time.time() - t0, 1), "visual_review": "PENDING non-maker KEEP/FIX", "completed_at_utc": guard.now_iso()}
            write_excl(receipt_p, rec)
            require(before - after == 0, f"STOP debited {before - after} credits")
            print(f"STILL OK {dl['width']}x{dl['height']} sha={dl['sha256']} debit=0", flush=True)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
