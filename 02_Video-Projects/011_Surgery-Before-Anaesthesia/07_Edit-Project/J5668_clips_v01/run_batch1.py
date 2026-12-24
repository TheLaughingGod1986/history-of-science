#!/usr/bin/env python3
"""J5668 batch 1 guarded Veo 3.1 - Lite runner for HOS 011 (Surgery Before Anaesthesia).

Port of ~/_desk/J6947/run_retries_t02.py (which imports ~/_desk/J6881/run_clips.py as rc).
rc's module globals are re-pointed to HOS 011 before use: Flow project, state dir, NAS clip
dir, film id, job id. One Flow job at a time under studio-9222.lock + SharedFlowAccounting;
balance read before and after every Create; price must read 'Generating will use 5 credits';
stop on any unexplained change. One take per row, no reword retries (none authorised).
Chief rulings 22/23/24 Dec 2026: 450 credits max, batches of eight, non-maker look per batch.
Run with --dry-run to check stills/prompts/caps offline without touching Flow.
"""
from __future__ import annotations

import fcntl
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path.home() / "_desk/J6881"))
import run_clips as rc  # noqa: E402

JOB_ID = "J5668"
TAKE = "t01"
RESERVATION_ID = "HOS011_J5668_B1_8"
CREDIT_LIMIT = 450
BATCH_CAP = 40
REQUIRED_PHRASE = "Preserve the supplied composition and object identities throughout; no new objects or writing."
NAS_ROOT = Path("/Volumes/data/studio-live")
INVENTORY = Path.home() / "_desk/J5668/KEPT_STILLS_INVENTORY_v01.json"

FILM_SLUG = "011_Surgery-Before-Anaesthesia"
NAS_FILM = NAS_ROOT / "History Of Science/02_Video-Projects" / FILM_SLUG
rc.FILM_SLUG = FILM_SLUG
rc.NAS_FILM = NAS_FILM
rc.CLIPS_DIR = NAS_FILM / "04_Generated-Clips/J5668_clips_v01"
rc.CLIPS_MANIFEST_PATH = rc.CLIPS_DIR / "CLIPS_MANIFEST_v01.json"
rc.PROJECT_ID = "50cd9bba-f890-4aaa-b37d-b7129beda0d3"
rc.PROJECT_URL = f"https://flow.google.com/project/{rc.PROJECT_ID}"
rc.STATE_DIR = Path.home() / "_desk/state/flow/hos011-j5668-clips"
rc.MANIFEST_JSONL = rc.STATE_DIR / "attempts.jsonl"
rc.FILM_ID = "HOS:011"
rc.JOB_ID = JOB_ID
rc.STILL_DECISIONS_PATH = None
rc.STILLS_MANIFEST_PATH = None

STY = "Stylised 3D animated historical scene, painterly lighting, rich period wood, brass and glass textures."
ROWS = [
    {"row_id": "P2:10a", "part": "02", "why": "J5725 retake (lantern appeared)",
     "prompt": STY + " Quiet wooden porch of a rural doctor's office, dusty coach road under clear daylight, plain unlabelled amber bottle on the porch rail. Very slow pan right; nothing else moves. " + REQUIRED_PHRASE + " Silent."},
    {"row_id": "P4:02b", "part": "04", "why": "J5725 retake (seal grew out of bottle)",
     "prompt": STY + " Window daylight on a glass apothecary bottle of orange-tinted liquid beside a blank red-wax-sealed parchment on a mahogany desk. Very slow push in; the objects stay exactly as they are. " + REQUIRED_PHRASE + " Silent."},
    {"row_id": "P4:03b", "part": "04", "why": "J5725 retake (vapour plume, hand/cork drift)",
     "prompt": STY + " Two surgeons in a bright ward corridor stand still holding an open orange-tinted bottle and smile; they only blink. Clear still air with no smoke, steam, mist or vapour anywhere. Very slow push in. " + REQUIRED_PHRASE + " Silent."},
    {"row_id": "P4:04b", "part": "04", "why": "J5725 retake (pen levitated)",
     "prompt": STY + " A steel nib pen lies still beside a blank cream letter and a brass inkstand in daylight; the pen never moves. Very slow push in. " + REQUIRED_PHRASE + " Silent."},
    {"row_id": "P2:08a", "part": "02", "why": "J5729 kept still; old clip had pseudo-writing on a bottle label",
     "prompt": STY + " A sunlit study: a man in a dark coat holds a folded white cloth gently to the face of a seated young man in a waistcoat, whose eyes stay closed; an unlabelled amber bottle stands on the wooden table. Both stay in place; they only blink and breathe slowly; the cloth stays where it is. Every bottle, jar and book is blank and unlabelled. Very slow push in. " + REQUIRED_PHRASE + " Silent."},
    {"row_id": "P3:10a", "part": "03", "why": "J5735 accepted prep (prompt trimmed to slow camera only)",
     "prompt": STY + " Daylight ship's cabin table: a leather mail pouch with a brass buckle lies beside two folded journals with plain leather covers and completely blank cream pages; grey Atlantic waves past a round brass porthole. No rolled charts, no maps, no scrolls, no drawings, diagrams, lines or marks on any paper; every page and cover is plain and empty. The objects stay exactly as they are. Very slow pan right. " + REQUIRED_PHRASE + " Silent."},
    {"row_id": "P4:07a", "part": "04", "why": "J5735 accepted prep (prompt trimmed to slow camera only)",
     "prompt": STY + " Daylight over stacks of folded blank broadsheet newspapers and a pile of bound testimony on a dark mahogany table: thick leather-bound volumes with raised bands across the spine and plain tooled leather covers, plus a bundle of folded blank papers tied with a cloth ribbon. No spiral binding, no wire coils, no modern notebooks. Every broadsheet and page completely blank: no columns, no headlines, no printed lines. The objects stay exactly as they are. Very slow pan right. " + REQUIRED_PHRASE + " Silent."},
    {"row_id": "P4:07b", "part": "04", "why": "J5735 accepted prep (prompt trimmed to slow camera only)",
     "prompt": STY + " A wooden gavel resting on its round sounding block beside an empty, flattened, worn leather drawstring purse and a few loose blank bills on a law-office table. Every sheet of paper is completely blank cream paper: no writing, no lines, no signatures, no seals, no marks of any kind. The objects stay exactly as they are. Very slow pull back. " + REQUIRED_PHRASE + " Silent."},
]


def post_progress(*a, **k) -> None:
    return None


def spent_011() -> int:
    total = 0
    if rc.STATE_DIR.is_dir():
        for p in rc.STATE_DIR.glob("video_*.receipt.json"):
            try:
                total += int(json.loads(p.read_text()).get("credits_debited") or 0)
            except Exception:
                pass
    return total


def update_manifest_011() -> None:
    rows, attempts, total = {}, [], 0
    for p in sorted(rc.STATE_DIR.glob("video_*.receipt.json")):
        rec = json.loads(p.read_text())
        attempts.append(rec)
        total += int(rec.get("credits_debited") or 0)
        rows[rec["row_id"]] = rec
    rc.write_atomic_json(rc.CLIPS_MANIFEST_PATH, {
        "film": "011", "job": JOB_ID, "flow_project_url": rc.PROJECT_URL,
        "updated_at_utc": rc.guard.now_iso(), "credits_spent_total": total,
        "rows_with_clips": sum(1 for r in rows.values() if r.get("outcome") == "HARVESTED"),
        "attempts_count": len(attempts), "rows": rows,
    })


def dry_run() -> int:
    inv = {r["row"]: r for r in json.loads(INVENTORY.read_text())["rows"]}
    shas = set()
    for item in ROWS:
        rid = item["row_id"]
        p = rc.norm(item["prompt"])
        rc.require(REQUIRED_PHRASE in p, f"{rid} missing line")
        rc.require("Pixar" not in p and "Arcane" not in p, f"{rid} brand word")
        r = inv[rid]
        sp = NAS_ROOT / r["path"].split("NAS:studio-live/", 1)[1]
        rc.require(rc.sha256_file(sp) == r["sha256"], f"{rid} sha")
        for tag in ("raw", "silent"):
            rc.require(not (rc.CLIPS_DIR / f"{rid.replace(':','_')}_lite8s_{TAKE}_{tag}.mp4").exists(), f"{rid} output exists")
        ps = rc.sha256_bytes(p.encode())
        rc.require(ps not in shas, "dup prompt"); shas.add(ps)
        print(f"  {rid} still ok {r['sha256'][:12]} prompt {ps[:12]} ({len(p)} chars)")
    s = spent_011()
    rc.require(s + len(ROWS) * rc.CREDITS_PER_CLIP <= min(CREDIT_LIMIT, s + BATCH_CAP), "cap")
    print(f"DRY RUN OK: {len(ROWS)} rows, spent_011={s}, batch would add {len(ROWS)*rc.CREDITS_PER_CLIP} (cap {BATCH_CAP}/{CREDIT_LIMIT})")
    return 0


def run_single_attempt(
    page,
    accounting,
    *,
    item: dict,
    still_path: Path,
    still_sha: str,
    prompt: str,
    attempt_num: int,
    state_tag: str,
    charge_suffix: str,
    raw_dest: Path,
    silent_dest: Path,
    res_cap: int,
) -> dict:
    rid = item["row_id"]
    row_tag = rid.replace(":", "_")
    prompt = rc.norm(prompt)
    prompt_sha = rc.sha256_bytes(prompt.encode("utf-8"))
    rc.require(REQUIRED_PHRASE in prompt, f"{rid}: missing required preservation line")

    # Never duplicate any prior prompt SHA for this row
    for prev_p in rc.STATE_DIR.glob(f"video_{row_tag}_*.receipt.json"):
        prev = json.loads(prev_p.read_text())
        rc.require(prev.get("prompt_sha256") != prompt_sha, f"{rid}: prompt duplicates {prev_p.name}")

    charge_id = f"{rc.FILM_ID}:{JOB_ID}:{rid}:{charge_suffix}"
    spent_so_far = spent_011()
    rc.require(
        spent_so_far + rc.CREDITS_PER_CLIP <= CREDIT_LIMIT,
        f"credit cap reached: spent={spent_so_far} + 5 > {CREDIT_LIMIT}",
    )

    intent_path = rc.STATE_DIR / f"video_{row_tag}_{state_tag}.intent.json"
    create_path = rc.STATE_DIR / f"video_{row_tag}_{state_tag}.create.json"
    receipt_path = rc.STATE_DIR / f"video_{row_tag}_{state_tag}.receipt.json"
    rc.require(not intent_path.exists(), f"{intent_path.name} already exists")
    rc.require(not receipt_path.exists(), f"{receipt_path.name} already exists")
    rc.require(not raw_dest.exists(), f"{raw_dest.name} already exists")
    rc.require(not silent_dest.exists(), f"{silent_dest.name} already exists")
    rc.require(charge_id not in accounting.snapshot()["charges"], f"{charge_id} already in ledger")

    print(
        f"\n=== VIDEO {rid} {state_tag} (16:9, 8s, Veo 3.1 - Lite, 5 cr; "
        f"spent={spent_so_far}/{CREDIT_LIMIT}) ===",
        flush=True,
    )
    page.goto(f"{rc.PROJECT_URL}/chat/new", wait_until="domcontentloaded", timeout=120_000)
    page.wait_for_timeout(2800)
    rc.flow.dismiss_banners(page)

    rc.require(page.locator("div.media-gallery flow-video-tile").count() == 0, "/chat/new not clean (video tiles)")
    rc.require(page.locator("flow-image-tile").count() == 0, "/chat/new not clean (gallery image tiles)")

    cfg = rc.configure_animate_lite(page)
    rc.attach_start_still(page, still_path)
    attached_info = rc.verify_start_frame_pixels(page, still_path)
    print(f"  Start frame verified pixel_dist={attached_info['pixel_distance']}", flush=True)

    ed = page.locator('[contenteditable="true"], textarea').first
    ed.click()
    page.wait_for_timeout(200)
    page.keyboard.insert_text(prompt)
    page.wait_for_timeout(500)
    rc.require(rc.norm(ed.inner_text()) == prompt, f"{rid}: prompt mismatch in editor")

    entitlement = rc.guard._read_still_entitlement(page)
    rc.require(entitlement["account_sha256"] == rc.guard.REQUIRED_ACCOUNT_SHA256, "wrong Flow account")
    rc.require(entitlement["ultra"] is True, "not Ultra")
    before_balance = int(entitlement["balance"])

    pill = page.locator('button[aria-label="Settings trigger"]')
    rc.require(pill.count() == 1 and rc.norm(pill.inner_text()) == cfg["pill"], "pill drift")
    pill.click()
    page.wait_for_timeout(500)
    body_now = rc.norm(page.evaluate("() => document.body.innerText || ''"))
    prices_now = re.findall(r"Generating will use \d+ credits?", body_now)
    rc.require(prices_now == ["Generating will use 5 credits"], f"price drift before Create: {prices_now}")
    page.keyboard.press("Escape")
    page.wait_for_timeout(300)

    slots_now = page.evaluate(rc.FRAME_SLOTS_JS)
    rc.require(isinstance(slots_now, dict) and slots_now.get("ok") is True, "Start/End slot drift before Create")
    rc.require(rc.sha256_file(still_path) == still_sha, "start still changed on disk")

    go = page.get_by_role("button", name="Start generation")
    rc.require(go.count() == 1 and go.is_enabled(), "Start generation button missing or disabled")

    snap_now = accounting.snapshot()
    rc.require(not snap_now["pending"], "pending shared charge")
    rc.require(snap_now["unposted"] == 0, "unposted shared charge")
    if RESERVATION_ID not in snap_now["reservations"]:
        accounting.reserve(RESERVATION_ID, rc.FILM_ID, res_cap, live=before_balance, floor=0)

    ui_evidence = {
        "host": "flow.google.com",
        "account_sha256": entitlement["account_sha256"],
        "ultra": True,
        "balances": [before_balance],
        "entitlement_read_at": entitlement["read_at"],
        "models": [cfg["model"]],
        "model_choices": cfg["model_choices"],
        "aspects": ["16:9"],
        "durations": ["8s"],
        "outputs": ["x1"],
        "prices": [cfg["displayed_price"]],
        "pill": cfg["pill"],
        "create_count": 1,
    }
    intent_record = {
        "job": JOB_ID,
        "film": "011",
        "kind": "video_clip",
        "part": item["part"],
        "row_id": rid,
        "take": state_tag,
        "attempt": attempt_num,
        "state_tag": state_tag,
        "why": item["why"],
        "route_ruling": "Chief 22/23/24 Dec J5668 rulings (Lite 5 cr, one take, batch of 8, non-maker look)",
        "source_inventory": str(INVENTORY),
        "reservation_id": RESERVATION_ID,
        "charge_id": charge_id,
        "credits_expected": rc.CREDITS_PER_CLIP,
        "start_still_path": str(still_path),
        "start_still_sha256": still_sha,
        "attached_frame": attached_info,
        "prompt": prompt,
        "prompt_sha256": prompt_sha,
        "ui": ui_evidence,
        "at_utc": rc.guard.now_iso(),
    }

    rc.write_excl_json(intent_path, intent_record)
    accounting.intent(charge_id, RESERVATION_ID, rc.CREDITS_PER_CLIP, live=before_balance, floor=0)
    rc.write_excl_json(create_path, {"ui": ui_evidence, "attached": attached_info, "at_utc": rc.guard.now_iso()})

    t_click = time.time()
    try:
        go.click()
    except BaseException as exc:
        accounting.resolve(charge_id, submitted=False, evidence={"error": str(exc), "at": rc.guard.now_iso()})
        raise
    accounting.resolve(charge_id, submitted=True, evidence={"ui": ui_evidence, "at": rc.guard.now_iso()})
    print(f"  clicked Create for {charge_id} (balance_before={before_balance})", flush=True)
    accounting.export_ai_spend(rc.guard.canonical_spend_ledger(), by="claudecode")

    dl = rc.wait_and_harvest_exact_chat(page, prompt, raw_dest, timeout_s=360)
    elapsed = round(time.time() - t_click, 1)

    if dl["outcome"] in ("FAILED_POLICY", "FAILED_PROVIDER_ERROR"):
        outcome = dl["outcome"]
        tag_sfx = "policy" if outcome == "FAILED_POLICY" else "provider_err"
        err_png = rc.STATE_DIR / f"video_{row_tag}_{state_tag}_{tag_sfx}.png"
        page.screenshot(path=str(err_png))
        page.keyboard.press("Escape")
        page.wait_for_timeout(400)
        after_balance = int(rc.guard._read_still_entitlement(page)["balance"])
        page.keyboard.press("Escape")
        debit = before_balance - after_balance
        rc.require(
            debit == 0,
            f"unexpected non-zero debit={debit} on {outcome} for {charge_id} ({before_balance}->{after_balance})",
        )
        accounting.reverse_policy_refusal(
            charge_id,
            evidence={
                "at": rc.guard.now_iso(),
                "balance_before": before_balance,
                "balance_after": after_balance,
                "delta": debit,
                "chat_url": dl["chat_url"],
                "error_tile_message": dl["error_tile_message"],
                "outcome": outcome,
                "screenshot_sha256": rc.sha256_file(err_png),
            },
        )
        accounting.export_ai_spend(rc.guard.canonical_spend_ledger(), by="claudecode")
        receipt = {
            **intent_record,
            "outcome": outcome,
            "chat_url": dl["chat_url"],
            "error_tile_message": dl["error_tile_message"],
            "balance_before": before_balance,
            "balance_after": after_balance,
            "credits_debited": debit,
            "elapsed_s": elapsed,
            "completed_at_utc": rc.guard.now_iso(),
        }
        rc.write_excl_json(receipt_path, receipt)
        rc.append_jsonl(receipt)
        update_manifest_011()
        print(
            f"  {outcome} {rid} {state_tag}: {dl['error_tile_message']} "
            f"(balance {before_balance}->{after_balance})",
            flush=True,
        )
        return receipt

    tech = rc.strip_and_probe(raw_dest, silent_dest)

    page.keyboard.press("Escape")
    page.wait_for_timeout(400)
    after_balance = None
    for _ in range(24):
        after_ent = rc.guard._read_still_entitlement(page)
        after_balance = int(after_ent["balance"])
        page.keyboard.press("Escape")
        if before_balance - after_balance == rc.CREDITS_PER_CLIP:
            break
        time.sleep(5)
    debit = before_balance - (after_balance if after_balance is not None else before_balance)
    rc.require(
        debit == rc.CREDITS_PER_CLIP,
        f"debit mismatch for {charge_id}: before={before_balance}, after={after_balance}, delta={debit}",
    )
    accounting.reconcile_posted(
        charge_id,
        evidence={
            "before": before_balance,
            "after": after_balance,
            "delta": debit,
            "chat_url": dl["chat_url"],
            "raw_sha256": dl["raw_sha256"],
            "at": rc.guard.now_iso(),
        },
    )
    accounting.export_ai_spend(rc.guard.canonical_spend_ledger(), by="claudecode")

    receipt = {
        **intent_record,
        "outcome": "HARVESTED",
        "chat_url": dl["chat_url"],
        "harvest_method": dl["harvest_method"],
        "suggested_filename": dl["suggested_filename"],
        "tile_thumb_src": dl["tile_thumb_src"],
        "provider_video_src": dl["provider_video_src"],
        "raw_path": str(raw_dest),
        "raw_bytes": dl["raw_bytes"],
        "raw_sha256": dl["raw_sha256"],
        "technical": tech,
        "balance_before": before_balance,
        "balance_after": after_balance,
        "credits_debited": debit,
        "elapsed_s": elapsed,
        "review_status": "PENDING_NON_MAKER_BATCH1_LOOK",
        "completed_at_utc": rc.guard.now_iso(),
    }
    rc.write_excl_json(receipt_path, receipt)
    rc.append_jsonl(receipt)
    update_manifest_011()
    print(
        f"  VIDEO OK {rid} {state_tag}: {tech['width']}x{tech['height']} {tech['duration_s']}s "
        f"audio={tech['silent_audio_streams']} decode={tech['decode_ok']} "
        f"debit={debit} cr ({before_balance}->{after_balance}) ({elapsed}s)",
        flush=True,
    )
    return receipt


def main() -> int:
    # 1. Pre-verify every kept still against KEPT_STILLS_INVENTORY_v01.json (sha256 of NAS file)
    inv = {r["row"]: r for r in json.loads(INVENTORY.read_text())["rows"]}
    prepared = []
    for item in ROWS:
        rid = item["row_id"]
        r = inv.get(rid)
        rc.require(r is not None and r.get("found") is True, f"{rid}: not in kept-still inventory")
        sp = NAS_ROOT / r["path"].split("NAS:studio-live/", 1)[1]
        rc.require(sp.is_file(), f"missing still on NAS: {sp}")
        sha = rc.sha256_file(sp)
        rc.require(sha == r["sha256"], f"{rid}: kept still sha mismatch")
        prepared.append((item, sp, sha))

    # 2. Check NAS write permission
    rc.CLIPS_DIR.mkdir(parents=True, exist_ok=True)
    probe = rc.CLIPS_DIR / f".nas_write_probe_{os.getpid()}"
    probe.write_text("ok\n")
    probe.unlink()

    spent_start = spent_011()
    rc.require(spent_start + len(ROWS) * rc.CREDITS_PER_CLIP <= CREDIT_LIMIT, f"cap check failed: {spent_start}")
    print(f"PRECHECK OK: {len(ROWS)} rows verified, spent_start={spent_start}/{CREDIT_LIMIT}", flush=True)

    rc.STATE_DIR.mkdir(parents=True, exist_ok=True)
    rc.LOCK_9222.parent.mkdir(parents=True, exist_ok=True)
    lock_fh = rc.LOCK_9222.open("a+")
    fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX)
    results = []
    try:
        with rc.guard.SharedFlowAccounting() as accounting:
            snap = accounting.snapshot()
            rc.require(not snap["pending"], "shared pending Create unresolved")
            rc.require(snap["unposted"] == 0, f"unposted shared charges exist: {snap['unposted']}")

            res_cap = len(ROWS) * rc.CREDITS_PER_CLIP
            with sync_playwright() as pw:
                br = pw.chromium.connect_over_cdp("http://127.0.0.1:9222")
                page = rc.cdp_tabs.reuse_page(br.contexts[0], "flow.google.com")

                try:
                    for idx, (item, sp, sha) in enumerate(prepared, start=1):
                        rid = item["row_id"]
                        row_tag = rid.replace(":", "_")
                        raw_dest = rc.CLIPS_DIR / f"{row_tag}_lite8s_{TAKE}_raw.mp4"
                        silent_dest = rc.CLIPS_DIR / f"{row_tag}_lite8s_{TAKE}_silent.mp4"

                        rec = run_single_attempt(
                            page,
                            accounting,
                            item=item,
                            still_path=sp,
                            still_sha=sha,
                            prompt=item["prompt"],
                            attempt_num=1,
                            state_tag=TAKE,
                            charge_suffix=TAKE,
                            raw_dest=raw_dest,
                            silent_dest=silent_dest,
                            res_cap=res_cap,
                        )
                        results.append(rec)

                        # Chief rule 4: if Flow refuses a prompt (0 cr), reword once; never send same words twice.
                        if rec["outcome"] in ("FAILED_POLICY", "FAILED_PROVIDER_ERROR") and item.get("reword_prompt"):
                            print(f"  Rewording once for {rid} after 0-cr {rec['outcome']}...", flush=True)
                            rec2 = run_single_attempt(
                                page,
                                accounting,
                                item=item,
                                still_path=sp,
                                still_sha=sha,
                                prompt=item["reword_prompt"],
                                attempt_num=2,
                                state_tag=TAKE + "r",
                                charge_suffix=TAKE + "r",
                                raw_dest=raw_dest,
                                silent_dest=silent_dest,
                                res_cap=res_cap,
                            )
                            results.append(rec2)

                        if False:
                            harvested_so_far = sum(1 for r in results if r.get("outcome") == "HARVESTED")
                            post_progress(
                                idx,
                                len(prepared),
                                f"Harvested {harvested_so_far}/{idx} retry clips so far (latest {rid}: {results[-1]['outcome']}, bal={results[-1]['balance_after']})",
                                f"Minting remaining retry Veo Lite clips ({idx + 1}..7 of 7)",
                            )
                finally:
                    snap_end = accounting.snapshot()
                    res_end = snap_end["reservations"].get(RESERVATION_ID)
                    if res_end and res_end.get("active") and not snap_end["pending"] and snap_end["unposted"] == 0:
                        accounting.release(RESERVATION_ID)
                        print(f"RELEASED reservation {RESERVATION_ID}", flush=True)
                    accounting.export_ai_spend(rc.guard.canonical_spend_ledger(), by="claudecode")
                    update_manifest_011()
    finally:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_UN)
        lock_fh.close()

    summary_path = Path.home() / "_desk/J5668/batch1_run_summary.json"
    summary_path.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    harvested = sum(1 for r in results if r.get("outcome") == "HARVESTED")
    print(f"\nDONE J5668 batch1: harvested={harvested}/{len(ROWS)}, total_attempts={len(results)}, spent_total={spent_011()}/{CREDIT_LIMIT}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(dry_run() if "--dry-run" in sys.argv else main())
