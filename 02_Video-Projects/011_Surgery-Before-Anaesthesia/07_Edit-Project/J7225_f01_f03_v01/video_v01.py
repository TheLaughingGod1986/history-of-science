#!/usr/bin/env python3
"""J7225 HOS 011 F01-F03 Veo 3.1 - Lite takes (execution gate 3), ported from ~/_desk/J5668/run_recovery_batch_b.py.
Authority: Chief J7185 (codex acting Chief, 27 Dec 2026); proposal J7179 v01 sha 4cc68f30...
- 4 rows P1:01, P1:06, P5:05a, P5:05b; one take (t01) per row first; 5 credits each, 8s, 16:9, x1, 720p original, audio stripped.
- Starts = non-maker Gemini KEEP stills (STILL_GATE_v01.json, HOS draft PR #1364), exact SHA-256.
- Prompts = verbatim video_prompt from REPAIR_PROPOSAL_v01.json (sha-checked prompt files).
- Absolute cap 40 credits across the entire J7225 scope (stills debited 0). Subscription credits only.
- One Flow job at a time under studio-9222.lock + SharedFlowAccounting. Balance read before/after every Create.
usage: video.py --dry-run | video.py
"""
from __future__ import annotations

import datetime
import fcntl
import hashlib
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

JOB_ID = "J7225"
PARENT_JOB_ID = "J7225"
MAKER = "claudecode"
RESERVATION_ID = "HOS011_J7225_F01F03_VIDEO_T01_4" + os.environ.get("RES_SUFFIX", "")
CREDIT_LIMIT = 40
STEP2_CAP = 40
BATCH_CAP = 20
REQUIRED_PHRASE = "Preserve the supplied composition, faces and object identities throughout; no new objects or writing."
NAS_ROOT = Path("/Volumes/data/studio-live")
FILM_SLUG = "011_Surgery-Before-Anaesthesia"
NAS_FILM = NAS_ROOT / "History Of Science/02_Video-Projects" / FILM_SLUG
KIT = Path.home() / "_desk/J7225"

rc.FILM_SLUG = FILM_SLUG
rc.NAS_FILM = NAS_FILM
rc.CLIPS_DIR = NAS_FILM / "04_Generated-Clips/J7225_f01_f03_clips_v01"
rc.CLIPS_MANIFEST_PATH = rc.CLIPS_DIR / "CLIPS_MANIFEST_v01.json"
rc.PROJECT_ID = "50cd9bba-f890-4aaa-b37d-b7129beda0d3"
rc.PROJECT_URL = f"https://flow.google.com/project/{rc.PROJECT_ID}"
rc.STATE_DIR = Path.home() / "_desk/state/flow/hos011-j7225/video"
rc.MANIFEST_JSONL = rc.STATE_DIR / "attempts.jsonl"
rc.FILM_ID = "HOS:011"
rc.JOB_ID = JOB_ID
rc.STILL_DECISIONS_PATH = None
rc.STILLS_MANIFEST_PATH = None
RULING = "J7185 Chief ruling (27 Dec 2026), J7179 proposal v01 sha 4cc68f30, gate 3 video route"
STILLS = "04_Generated-Clips/J7225_f01_f03_stills_v01/"
PROMPT_SHA = {
    "P1:01": ("P1_01_video_v01.txt", "d0c0ad23bcf0"),
    "P1:06": ("P1_06_video_v01.txt", "68e4e5e15758"),
    "P5:05a": ("P5_05a_video_v01.txt", "5ba9537be8aa"),
    "P5:05b": ("P5_05b_video_v01.txt", "f6293e5c6984"),
}
def _prompt(rid):
    f, want = PROMPT_SHA[rid]
    t = (KIT / "prompts" / f).read_text()
    rc.require(hashlib.sha256(t.encode()).hexdigest().startswith(want), f"{rid}: prompt file hash drift")
    return t.strip()

ROWS = [
    {"row_id": "P1:01", "part": "01", "take": "t01", "attempt": 1, "still_rel": STILLS + "P1_01_start_J7225_t1.png",
     "still_sha256": "21025d5b69cd00d1a99520c248c68d927a4d324de295fe183bb4da8321937120",
     "still_source": "J7225 still t1, Gemini r1 KEEP", "camera": "very slow push in", "window": "final 0.00-4.20, source [0,4.20)"},
    {"row_id": "P1:06", "part": "01", "take": "t01", "attempt": 1, "still_rel": STILLS + "P1_06_start_J7225_t2.png",
     "still_sha256": "f31dc0c16061de004e09ece8a593591a87986257539c5c29f3745303c08b6598",
     "still_source": "J7225 still t2, Gemini r2 KEEP (t1 FIX)", "camera": "slow gentle camera drift", "window": "final 22.42-30.28, source [0,7.86)"},
    {"row_id": "P5:05a", "part": "05", "take": "t01", "attempt": 1, "still_rel": STILLS + "P5_05a_start_J7225_t1.png",
     "still_sha256": "693f99fca7453ffd0884b168a06bc8a735c0ffe355a8019b3cb293d5600a556d",
     "still_source": "J7225 still t1, Gemini r1 KEEP", "camera": "very slow push in", "window": "final 395.58-401.56, source [0,5.98)"},
    {"row_id": "P5:05b", "part": "05", "take": "t01", "attempt": 1, "still_rel": STILLS + "P5_05b_start_J7225_t1.png",
     "still_sha256": "e2939dbcad256d6bf8d34c83bfd08b7526f4b620793d24127809fbb07a85a143",
     "still_source": "J7225 still t1 (refs P5_04b + kept P5_05a 693f99fc), Gemini r2 KEEP", "camera": "slow gentle camera drift", "window": "final 401.56-406.58, source [0,5.02)"},
]
ONLY = os.environ.get("ONLY_ROWS")
if ONLY:
    ROWS = [r for r in ROWS if r["row_id"] in ONLY.split(",")]
TAKE2 = os.environ.get("TAKE2_FAULT")  # named take-1 fault; take 2 = same verbatim prompt + same KEEP still
for _r in ROWS:
    _r["prompt"] = _prompt(_r["row_id"])
    _r["why"] = f"First Lite take for {_r['row_id']} ({_r['window']}); " + RULING
    if TAKE2:
        rc.require(len(ROWS) == 1, "take 2 runs one row at a time")
        _r.update(take="t02", attempt=2, why=f"Second (final) Lite take for {_r['row_id']} after named t01 fault: {TAKE2}; " + RULING)

FORBIDDEN = re.compile(r"Pixar|Arcane", re.I)  # J7004's banned-word list does not apply; prompts are verbatim J7179
rc.require(all(REQUIRED_PHRASE in r["prompt"] for r in ROWS), "preservation line missing")


def check_blackout_window() -> None:
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    if now_utc.date() == datetime.date(2026, 12, 24):
        hhmm = now_utc.hour * 60 + now_utc.minute
        # Keep port 9222 free 16:55Z - 18:00Z; stop starting any Create at 16:48Z
        rc.require(
            not (16 * 60 + 48 <= hhmm < 18 * 60),
            f"Port 9222 blackout window active/imminent ({now_utc.strftime('%H:%MZ')}; free 16:55-18:00Z)",
        )


def count_frames(p: Path) -> int:
    out = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-count_frames",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=nb_read_frames",
            "-of",
            "csv=p=0",
            str(p),
        ],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    return int(out)


def assert_harvest(rec: dict) -> None:
    t = rec["technical"]
    rc.require(t["nb_frames_counted"] >= 192, f"{rec['row_id']}: only {t['nb_frames_counted']} frames (<192)")
    rc.require(t["r_frame_rate"] == "24/1", f"{rec['row_id']}: fps {t['r_frame_rate']}")
    rc.require(abs(float(t["duration_s"]) - 8.0) < 0.01, f"{rec['row_id']}: duration {t['duration_s']}")
    rc.require(t["width"] == 1280 and t["height"] == 720, f"{rec['row_id']}: size")
    rc.require(t["silent_audio_streams"] == 0 and t["decode_ok"], f"{rec['row_id']}: audio/decode")


def spent_011() -> int:
    total = 0
    if rc.STATE_DIR.is_dir():
        for p in rc.STATE_DIR.glob("video_*.receipt.json"):
            try:
                total += int(json.loads(p.read_text()).get("credits_debited") or 0)
            except Exception:
                pass
    return total


def spent_step2() -> int:
    total = 0
    if rc.STATE_DIR.is_dir():
        for p in rc.STATE_DIR.glob("video_*.receipt.json"):
            try:
                rec = json.loads(p.read_text())
                if rec.get("step") == "j7225_gate3_veo_lite":
                    total += int(rec.get("credits_debited") or 0)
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
    rc.write_atomic_json(
        rc.CLIPS_MANIFEST_PATH,
        {
            "film": "011",
            "job": PARENT_JOB_ID,
            "latest_job": JOB_ID,
            "flow_project_url": rc.PROJECT_URL,
            "updated_at_utc": rc.guard.now_iso(),
            "credits_spent_total": total,
            "rows_with_clips": sum(1 for r in rows.values() if r.get("outcome") == "HARVESTED"),
            "attempts_count": len(attempts),
            "rows": rows,
        },
    )


def dry_run() -> int:
    check_blackout_window()
    shas = set()
    for item in ROWS:
        rid = item["row_id"]
        row_tag = rid.replace(":", "_")
        p = rc.norm(item["prompt"])
        rc.require(not FORBIDDEN.search(p), f"{rid}: forbidden token")
        rc.require(REQUIRED_PHRASE in p, f"{rid}: missing preservation line")
        sp = NAS_FILM / item["still_rel"]
        rc.require(sp.is_file(), f"{rid}: missing still {sp}")
        actual_sha = rc.sha256_file(sp)
        rc.require(actual_sha == item["still_sha256"], f"{rid}: sha mismatch {actual_sha} != {item['still_sha256']}")
        for tag in ("raw", "silent"):
            out_p = rc.CLIPS_DIR / f"{row_tag}_lite8s_{item['take']}_{tag}.mp4"
            rc.require(not out_p.exists(), f"{rid}: output already exists {out_p}")
        for prev_p in rc.STATE_DIR.glob(f"video_{row_tag}_*.receipt.json"):
            prev = json.loads(prev_p.read_text())
            ps = rc.sha256_bytes(p.encode("utf-8"))
            rc.require(prev.get("prompt_sha256") != ps or (TAKE2 and prev.get("outcome") == "FAILED_POLICY"), f"{rid}: prompt duplicates {prev_p.name}")
        ps = rc.sha256_bytes(p.encode("utf-8"))
        rc.require(ps not in shas, f"{rid}: dup prompt in batch")
        shas.add(ps)
        print(
            f"  {rid} {item['take']} cam={item['camera']} still={actual_sha[:12]} "
            f"({item['still_source']}) prompt={ps[:12]} ({len(p)} chars)"
        )
    s_all = spent_011()
    s_s2 = spent_step2()
    add = len(ROWS) * rc.CREDITS_PER_CLIP
    rc.require(add <= BATCH_CAP, f"batch cost {add} > {BATCH_CAP}")
    rc.require(s_s2 + add <= STEP2_CAP, f"step2 cost {s_s2 + add} > {STEP2_CAP}")
    rc.require(s_all + add <= CREDIT_LIMIT, f"cumulative cost {s_all + add} > {CREDIT_LIMIT}")
    print(
        f"DRY RUN OK: {len(ROWS)} rows , "
        f"spent_011={s_all}/{CREDIT_LIMIT}, spent_step2={s_s2}/{STEP2_CAP}, batch_max_add={add}"
    )
    return 0


def run_single_attempt(
    page,
    accounting,
    *,
    item: dict,
    still_path: Path,
    still_sha: str,
    prompt: str,
    state_tag: str,
    charge_suffix: str,
    raw_dest: Path,
    silent_dest: Path,
    res_cap: int,
    expected_before_balance: int | None,
) -> dict:
    check_blackout_window()
    rid = item["row_id"]
    row_tag = rid.replace(":", "_")
    prompt = rc.norm(prompt)
    prompt_sha = rc.sha256_bytes(prompt.encode("utf-8"))
    rc.require(REQUIRED_PHRASE in prompt, f"{rid}: missing required preservation line")
    rc.require(not FORBIDDEN.search(prompt), f"{rid}: forbidden token in prompt")

    for prev_p in rc.STATE_DIR.glob(f"video_{row_tag}_*.receipt.json"):
        prev = json.loads(prev_p.read_text())
        rc.require(prev.get("prompt_sha256") != prompt_sha or (TAKE2 and prev.get("outcome") == "FAILED_POLICY" and prev.get("credits_debited") == 0),
                   f"{rid}: prompt duplicates {prev_p.name}")
        rc.require(not (TAKE2 and prev.get("take") == "t02"), f"{rid}: take 2 already exists")

    charge_id = f"{rc.FILM_ID}:{PARENT_JOB_ID}:{rid}:{charge_suffix}"
    spent_so_far = spent_011()
    step2_so_far = spent_step2()
    rc.require(spent_so_far + rc.CREDITS_PER_CLIP <= CREDIT_LIMIT, f"credit cap reached: {spent_so_far}+5 > {CREDIT_LIMIT}")
    rc.require(step2_so_far + rc.CREDITS_PER_CLIP <= STEP2_CAP, f"step2 cap reached: {step2_so_far}+5 > {STEP2_CAP}")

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
        f"spent_011={spent_so_far}/{CREDIT_LIMIT}, step2={step2_so_far}/{STEP2_CAP}) ===",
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
    if expected_before_balance is not None:
        rc.require(
            before_balance == expected_before_balance,
            f"unexplained Flow balance change before {rid}: expected {expected_before_balance}, got {before_balance}",
        )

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
        "parent_job": PARENT_JOB_ID,
        "maker": MAKER,
        "film": "011",
        "kind": "video_clip",
        "step": "j7225_gate3_veo_lite",
        "batch": "F01-F03 t01",
        "part": item["part"],
        "row_id": rid,
        "take": state_tag,
        "attempt": item["attempt"],
        "state_tag": state_tag,
        "camera": item["camera"],
        "window": item["window"],
        "why": item["why"],
        "fault_for_take2": TAKE2,
        "route_ruling": RULING,
        "still_source": item["still_source"],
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
    accounting.export_ai_spend(rc.guard.canonical_spend_ledger(), by=MAKER)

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
        accounting.export_ai_spend(rc.guard.canonical_spend_ledger(), by=MAKER)
        receipt = {
            **intent_record,
            "outcome": outcome,
            "chat_url": dl["chat_url"],
            "error_tile_message": dl["error_tile_message"],
            "balance_before": before_balance,
            "balance_after": after_balance,
            "credits_debited": debit,
            "elapsed_s": elapsed,
            "review_status": "PENDING_NON_MAKER_J5669_CHECK",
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
    accounting.export_ai_spend(rc.guard.canonical_spend_ledger(), by=MAKER)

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
        "review_status": "PENDING_NON_MAKER_J5669_CHECK",
        "completed_at_utc": rc.guard.now_iso(),
    }
    rc.write_excl_json(receipt_path, receipt)
    rc.append_jsonl(receipt)
    update_manifest_011()
    print(
        f"  VIDEO OK {rid} {state_tag}: {tech['width']}x{tech['height']} {tech['duration_s']}s "
        f"frames={tech['nb_frames_counted']} audio={tech['silent_audio_streams']} decode={tech['decode_ok']} "
        f"debit={debit} cr ({before_balance}->{after_balance}) ({elapsed}s)",
        flush=True,
    )
    return receipt


def main() -> int:
    check_blackout_window()
    prepared = []
    for item in ROWS:
        rid = item["row_id"]
        sp = NAS_FILM / item["still_rel"]
        rc.require(sp.is_file(), f"missing still on NAS: {sp}")
        sha = rc.sha256_file(sp)
        rc.require(sha == item["still_sha256"], f"{rid}: kept still sha mismatch {sha} != {item['still_sha256']}")
        prepared.append((item, sp, sha))

    rc.CLIPS_DIR.mkdir(parents=True, exist_ok=True)
    probe = rc.CLIPS_DIR / f".nas_write_probe_{os.getpid()}"
    probe.write_text("ok\n")
    probe.unlink()

    spent_start = spent_011()
    step2_start = spent_step2()
    rc.require(spent_start + len(ROWS) * rc.CREDITS_PER_CLIP <= CREDIT_LIMIT, f"cap check failed: {spent_start}")
    rc.require(step2_start + len(ROWS) * rc.CREDITS_PER_CLIP <= STEP2_CAP, f"step2 cap failed: {step2_start}")
    print(
        f"PRECHECK OK: {len(ROWS)} rows verified , "
        f"spent_011={spent_start}/{CREDIT_LIMIT}, spent_step2={step2_start}/{STEP2_CAP}",
        flush=True,
    )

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
            last_balance = None
            with sync_playwright() as pw:
                br = pw.chromium.connect_over_cdp("http://127.0.0.1:9222")
                page = rc.cdp_tabs.reuse_page(br.contexts[0], "flow.google.com")

                try:
                    for item, sp, sha in prepared:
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
                            state_tag=tk,
                            charge_suffix=tk,
                            raw_dest=raw_dest,
                            silent_dest=silent_dest,
                            res_cap=res_cap,
                            expected_before_balance=last_balance,
                        )
                        results.append(rec)
                        last_balance = int(rec["balance_after"])
                        if rec.get("outcome") == "HARVESTED":
                            assert_harvest(rec)
                finally:
                    snap_end = accounting.snapshot()
                    res_end = snap_end["reservations"].get(RESERVATION_ID)
                    if res_end and res_end.get("active") and not snap_end["pending"] and snap_end["unposted"] == 0:
                        accounting.release(RESERVATION_ID)
                        print(f"RELEASED reservation {RESERVATION_ID}", flush=True)
                    accounting.export_ai_spend(rc.guard.canonical_spend_ledger(), by=MAKER)
                    update_manifest_011()
    finally:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_UN)
        lock_fh.close()

    summary_path = KIT / ("video_t02_P1_06_summary_v01.json" if TAKE2 else "video_t01_summary_v01.json")
    summary_path.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    harvested = sum(1 for r in results if r.get("outcome") == "HARVESTED")
    batch_cr = sum(int(r.get("credits_debited") or 0) for r in results)
    print(
        f"\nDONE J7225 video t01: harvested={harvested}/{len(ROWS)}, "
        f"batch_credits={batch_cr}/{BATCH_CAP}, spent_step2={spent_step2()}/{STEP2_CAP}, "
        f"spent_011={spent_011()}/{CREDIT_LIMIT}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(dry_run() if "--dry-run" in sys.argv else main())
