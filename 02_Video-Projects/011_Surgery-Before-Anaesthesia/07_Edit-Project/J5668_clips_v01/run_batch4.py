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
RESERVATION_ID = "HOS011_J5668_B4_8" + os.environ.get("RES_SUFFIX", "")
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
FREEZE = "Hands, papers, bottles, tubes and every prop stay exactly in their starting positions."
TAIL = REQUIRED_PHRASE + " Silent."
W = "J6957 gemini Acting Chief Batch 4 ruling (HOS PR #1309): Rules 1-7 + 4b"
CALM = "Everyone stays in place and only blinks and breathes gently; mouths stay closed; hands and every prop stay motionless in their starting positions."
ASLEEP = "stay deeply asleep with eyes tightly shut and heads resting motionless; no one opens their eyes or wakes."
ROWS = [
    {"row_id": "P4:05b", "part": "04", "take": "t01", "why": "J5717 kept still; " + W,
     "prompt": STY + " A calm wood-panelled period study with tall bright windows and shelves of minerals, brass balance scales and plain bottles. A dark-haired man with round spectacles, a black frock coat and a white cravat leans over a wooden table, one finger resting on an open book beside a quill pen, a plain glass bottle and trays of mineral specimens. He keeps a serious expression, mouth closed, and only blinks and breathes gently; his hands, the book, the bottle and every prop stay motionless. Very slow push in. " + TAIL},
    {"row_id": "P4:09b", "part": "04", "take": "t01", "why": "J5729 kept still; " + W,
     "prompt": STY + " A calm steep wooden lecture theatre with tall windows and shadowed rows of benches. A balding man with grey side-whiskers in a black frock coat stands beside a small wooden table, one hand resting on a second table with brass instruments and folded cloths. On the small table stands a still clear glass apparatus with a dark wooden stopper, golden sponges inside and a dark tube lying coiled on the wood. He keeps a serious expression, mouth closed, and only blinks and breathes gently; the glass apparatus and every prop stay motionless. Very slow push in. " + TAIL},
    {"row_id": "P5:02a", "part": "05", "take": "t01", "why": "J6907 kept still; " + W,
     "prompt": STY + " A calm steep wooden lecture theatre with tall windows and rows of seated men in dark coats. A man in a white shirt lies on a padded table under a white sheet, his head on a pillow; a young dark-haired man in a black coat bends quietly beside him and a balding man with grey side-whiskers stands watching. On a small wooden table stands a still clear glass apparatus with a dark wooden stopper and golden sponges. The man on the table stays deeply asleep with eyes tightly shut and head resting motionless; he does not open his eyes or wake. The seated audience stay in place. The standing men keep mouths closed and hands motionless. Very slow push in. " + TAIL},
    {"row_id": "P5:03b", "part": "05", "take": "t01", "why": "J6907 kept still; " + W,
     "prompt": STY + " A calm steep wooden lecture theatre with tall windows and rows of seated men in dark coats. A balding man with grey side-whiskers in a black frock coat stands with one open hand held out toward a small wooden table, where a still clear glass apparatus with a dark wooden stopper and golden sponges stands beside a coiled dark tube. " + CALM + " Very slow push in. " + TAIL},
    {"row_id": "P5:04b", "part": "05", "take": "t01", "why": "J5729 kept still; " + W,
     "prompt": STY + " A calm dim period dining room in the evening, patterned wallpaper, a framed portrait and a lit brass oil lamp on a long wooden table set with white plates, wine glasses and faceted glass decanters. A dark-haired bearded man in a black evening coat and bow tie stands at the table holding up a small plain faceted glass bottle, looking at it calmly. He keeps a serious expression, mouth closed, and only blinks and breathes gently; his hands, the bottle and every prop stay motionless. Very slow push in. " + TAIL},
    {"row_id": "P5:05a", "part": "05", "take": "t01", "why": "J5897 kept still; " + W,
     "prompt": STY + " A calm dim period dining room in the evening, patterned wallpaper and a lit brass oil lamp on a long wooden table with white plates and plain faceted glass decanters. Three men in dark coats sit side by side at the table, each holding a small plain glass in one hand and looking down at it. " + CALM + " Very slow push in. " + TAIL},
    {"row_id": "P5:05b", "part": "05", "take": "t01", "why": "J5903 kept still; " + W,
     "prompt": STY + " A calm dim period dining room in the evening, patterned wallpaper, framed portraits and a lit brass oil lamp on the long wooden table behind, with plain decanters and glasses. Three men in dark coats sit slumped on the patterned carpet against the wooden chairs, heads resting on their arms and shoulders. The slumped men stay deeply asleep with eyes tightly shut and heads resting motionless; no one opens their eyes or wakes. Their hands and every prop stay motionless in their starting positions. Very slow push in. " + TAIL},
    {"row_id": "P3:04b", "part": "03", "take": "t02", "why": "J5730 kept still; J6956 approved reword text verbatim (1 attempt, HOS PR #1307); " + W,
     "prompt": "Stylised 3D animated historical scene, painterly lighting, rich period wood, brass and glass textures. A young dark-haired man in a black frock coat stands quietly at a wooden table in a steep sunlit 19th-century wooden lecture hall holding a plain golden silk pouch in both hands, surrounded by rows of seated men in period dark coats behind brass rails. Everyone remains calm and still, only blinking and breathing gently; mouths stay closed and hands stay in place. Very slow push in. Preserve the supplied composition and object identities throughout; no new objects or writing. Silent."},
]
if os.environ.get("ONLY_ROWS"):
    ROWS = [r for r in ROWS if r["row_id"] in os.environ["ONLY_ROWS"].split(",")]


FORBIDDEN = re.compile(r"smoke|steam|mist|vapou?r|mask|pan right|pan left|\bpain(ful)?\b|blood|\bcut\b|tooth|teeth|\bgas\b|inhal|float|dental|sunlit air|clean air|\bair\b|pour|smell|\bneck|\bface\b", re.I)
for _r in ROWS:
    rc.require(not FORBIDDEN.search(_r["prompt"]), f"{_r['row_id']}: forbidden token {FORBIDDEN.findall(_r['prompt'])}")
    rc.require(not (_r["row_id"] in ("P5:05b", "P5:02a") and re.search("blink", _r["prompt"], re.I)), f"{_r['row_id']}: blink in sleeping shot")


def count_frames(p: Path) -> int:
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
                          "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(p)],
                         capture_output=True, text=True, check=True).stdout.strip()
    return int(out)


def assert_harvest(rec: dict) -> None:
    t = rec["technical"]
    rc.require(t["nb_frames_counted"] >= 192, f"{rec['row_id']}: only {t['nb_frames_counted']} frames (<192)")
    rc.require(t["r_frame_rate"] == "24/1", f"{rec['row_id']}: fps {t['r_frame_rate']}")
    rc.require(abs(float(t["duration_s"]) - 8.0) < 0.01, f"{rec['row_id']}: duration {t['duration_s']}")
    rc.require(t["width"] == 1280 and t["height"] == 720, f"{rec['row_id']}: size")
    rc.require(t["silent_audio_streams"] == 0 and t["decode_ok"], f"{rec['row_id']}: audio/decode")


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
            rc.require(not (rc.CLIPS_DIR / f"{rid.replace(':','_')}_lite8s_{item['take']}_{tag}.mp4").exists(), f"{rid} output exists")
        ps = rc.sha256_bytes(p.encode())
        rc.require(ps not in shas, "dup prompt"); shas.add(ps)
        print(f"  {rid} {item['take']} still ok {r['sha256'][:12]} prompt {ps[:12]} ({len(p)} chars)")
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
    if os.environ.get("EXPECT_BALANCE"):
        rc.require(before_balance == int(os.environ.pop("EXPECT_BALANCE")), f"unexplained balance before {rid}: {before_balance}")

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
        "route_ruling": "gemini acting Chief 24 Dec Option A (HOS PR #1305 c2fdc7f9): all Lite 5 cr, one take, batch of 8, non-maker look",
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
    tech["nb_frames_counted"] = count_frames(silent_dest)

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
        "review_status": "PENDING_NON_MAKER_BATCH3_LOOK",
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
                        tk = item["take"]
                        raw_dest = rc.CLIPS_DIR / f"{row_tag}_lite8s_{tk}_raw.mp4"
                        silent_dest = rc.CLIPS_DIR / f"{row_tag}_lite8s_{tk}_silent.mp4"

                        rec = run_single_attempt(
                            page,
                            accounting,
                            item=item,
                            still_path=sp,
                            still_sha=sha,
                            prompt=item["prompt"],
                            attempt_num=1,
                            state_tag=tk,
                            charge_suffix=tk,
                            raw_dest=raw_dest,
                            silent_dest=silent_dest,
                            res_cap=res_cap,
                        )
                        results.append(rec)
                        if rec.get("outcome") == "HARVESTED":
                            assert_harvest(rec)
                        else:
                            raise SystemExit(f"STOP: {rid} {rec.get('outcome')} (no reword authorised)")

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

    summary_path = Path.home() / ("_desk/J5668/batch4_run_summary_" + os.environ.get("RUN_TAG","a") + ".json")
    summary_path.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    harvested = sum(1 for r in results if r.get("outcome") == "HARVESTED")
    print(f"\nDONE J5668 batch4: harvested={harvested}/{len(ROWS)}, total_attempts={len(results)}, spent_total={spent_011()}/{CREDIT_LIMIT}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(dry_run() if "--dry-run" in sys.argv else main())
