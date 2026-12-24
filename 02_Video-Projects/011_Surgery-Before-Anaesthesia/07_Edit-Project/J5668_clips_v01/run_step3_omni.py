#!/usr/bin/env python3
"""J7008 / J5668 Recovery Step-3 Omni 1.2 Flash runner for HOS 011 (3 apparatus rows).

Per Chief ruling on J7007 (orbit-with-ben:jobs/reviews/J7007/CHIEF_RULING.md, 24 Dec 2026):
- At most one Omni 1.2 Flash take (720p, 16:9, x1, audio stripped) each of:
  1. P3:06b (used 0.00-7.08 s -> Length 8 sec, live price read before Create, <= 60 cr)
  2. P5:02a (used 0.00-3.77 s -> Length 5 sec, live price read before Create, <= 60 cr)
  3. P5:09a (used 0.00-6.70 s -> Length 8 sec, live price read before Create, <= 60 cr)
- Hard caps: <= 60 cr per take, <= 180 cr across all 3 takes, <= 400 cr cumulative J5668 (215 used).
  If any take's displayed price > 60 or would take J5668 over 400, do NOT start that take
  and record FALLBACK_TO_STILL_PUSH.
- Subscription credits only; GBP 0; no top-up; no upload.
- One Flow job at a time under studio-9222.lock + SharedFlowAccounting.
- Camera locked off or very slow push in, never a pan.
- No smoke, steam, mist, vapour, mask, float or blink words in any prompt (not even as prohibition).
- Balance read before and after every Create; stop immediately on any unexplained balance change.
- Keep port 9222 free 16:55Z - 18:00Z today (hard guard stops before 16:48Z).
"""
from __future__ import annotations

import datetime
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

JOB_ID = "J7008"
PARENT_JOB_ID = "J5668"
MAKER = "gemini"
RESERVATION_ID = "HOS011_J7008_STEP3_OMNI_3" + os.environ.get("RES_SUFFIX", "")
CREDIT_LIMIT = 400
PER_TAKE_CAP = 60
STEP3_CAP = 180
REQUIRED_PHRASE = "Preserve the supplied composition and object identities throughout; no new objects or writing."
NAS_ROOT = Path("/Volumes/data/studio-live")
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
rc.JOB_ID = PARENT_JOB_ID
rc.STILL_DECISIONS_PATH = None
rc.STILLS_MANIFEST_PATH = None

STY = "Stylised 3D animated historical scene, painterly lighting, rich period wood, brass and glass textures."
TAIL = REQUIRED_PHRASE + " Silent."
RULING = "J7007 Chief ruling (24 Dec 2026) + CHIEF_RULING_RECOVERY_v01.md Step 3 Omni 1.2 Flash"

ROWS = [
    {
        "row_id": "P3:06b",
        "part": "03",
        "take": "omni_t01",
        "attempt": 3,
        "duration_s": 8,
        "used_s": 7.08,
        "still_rel": "04_Generated-Clips/J5905_p3_06b_v02/P3_06b_start_v02.png",
        "still_sha256": "8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97",
        "still_source": "J5905 kept still",
        "camera": "locked-off",
        "why": "Step-3 Omni 1.2 Flash apparatus slot after Step-2 Veo Lite FIX (glass mouthpiece detached from sphere ~3.5 s); " + RULING,
        "prompt": (
            STY
            + " A calm tiered wooden lecture hall with warm even indoor lighting on the wooden benches and rows of seated men in dark coats."
            + " On the left, a bearded dark-haired man in a black frock coat stands completely steady holding a one-piece clear glass globe containing golden-brown organic clusters; the short clear glass tube fused to the right side of the globe stays rigidly joined to the globe and steady in one exact position at the seated young man's closed lips."
            + " On the right, the young man in a cream shirt sits calmly in the red wooden chair with his hand resting still on the wooden armrest."
            + " Every person, hand, and the one-piece glass globe with its fused side tube stays completely solid, unbroken, and motionless in its starting position."
            + " Locked-off camera. "
            + TAIL
        ),
    },
    {
        "row_id": "P5:02a",
        "part": "05",
        "take": "omni_t01",
        "attempt": 3,
        "duration_s": 5,
        "used_s": 3.77,
        "still_rel": "04_Generated-Clips/J6855_start_stills_v01/P5_02a_start_t2.png",
        "still_sha256": "a123d7ffa261e35b16ab88d65359b216b2e3fe0148ba5825b4c4f41b0659fa89",
        "still_source": "J6907 kept still",
        "camera": "locked-off",
        "why": "Step-3 Omni 1.2 Flash apparatus slot after Step-2 Veo Lite FIX (upper chamber golden mass morphed into wooden disc stack from 0.5 s); " + RULING,
        "prompt": (
            STY
            + " A calm tiered wooden lecture hall with warm even indoor lighting on the wooden benches and rows of seated men in dark coats."
            + " A man in a cream shirt lies under a cream sheet on a wooden table, head resting on two pillows, staying deeply asleep with eyes tightly shut and head completely still; he does not wake."
            + " A young dark-haired man in a dark coat leans calmly beside him holding the dark wooden hourglass cup steady, and a tall balding man with grey side-whiskers in a black frock coat stands motionless watching; both keep closed mouths and fixed hands."
            + " On the small wooden table at left, the two-tier clear glass vessel with its dark wooden finial top, the single continuous dark curved tube, and the single textured golden-amber organic mass inside the upper glass bulb stay completely solid, rigid, and unchanging in shape and texture."
            + " Locked-off camera. "
            + TAIL
        ),
    },
    {
        "row_id": "P5:09a",
        "part": "05",
        "take": "omni_t01",
        "attempt": 3,
        "duration_s": 8,
        "used_s": 6.70,
        "still_rel": "04_Generated-Clips/J5718_corrected_starts_v02/P5_09a_start_v02.png",
        "still_sha256": "1291d63baf9ba670c6b890e649b3a4dbe321343b8f1d9fb43476fbe192cdd8ce",
        "still_source": "J5718 kept still",
        "camera": "very slow push in",
        "why": "Step-3 Omni 1.2 Flash apparatus slot after Step-2 Veo Lite FIX (specks from 0.5 s and jumping gauge beads); " + RULING,
        "prompt": (
            STY
            + " A clean modern cream-and-grey hospital equipment console in a quiet evenly lit hospital room."
            + " The idle console holds two white canisters with purple and yellow bands and grey knobs, a recessed vertical glass panel with three vertical clear tubes each containing one stationary sphere (green in the left tube, blue in the middle tube, silver in the right tube) above green, blue and white buttons, two small round gauges, a blank pad, a flat metal tray, and still blue and white ribbed hoses draped neatly on the left side."
            + " Every sphere inside the three glass tubes, every dial, button, canister, hose, pad and tray stays completely locked in place and motionless as a solid idle machine."
            + " Very slow push in. "
            + TAIL
        ),
    },
]

FORBIDDEN = re.compile(
    r"smoke|steam|mist|vapou?r|mask|float|blink|pan right|pan left|"
    r"\bpain(ful)?\b|blood|\bcut\b|tooth|teeth|\bgas\b|inhal|dental|"
    r"sunlit|clean air|\bair\b|pour|smell|\bneck|\bface\b|spray|dust|particle|"
    r"open\s+bottle|open\s+neck|open-necked|breath|nozzle|sponge|window",
    re.I,
)

EXPECTED_ROWS = ["P3:06b", "P5:02a", "P5:09a"]
rc.require(len(ROWS) == 3, f"Expected 3 Omni rows, got {len(ROWS)}")
rc.require([r["row_id"] for r in ROWS] == EXPECTED_ROWS, "Row list mismatch for Step 3 Omni")

for _r in ROWS:
    rc.require(not FORBIDDEN.search(_r["prompt"]), f"{_r['row_id']}: forbidden token {FORBIDDEN.findall(_r['prompt'])}")
    rc.require(REQUIRED_PHRASE in _r["prompt"], f"{_r['row_id']}: missing preservation line")
    rc.require("Pixar" not in _r["prompt"] and "Arcane" not in _r["prompt"], f"{_r['row_id']}: brand word")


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


def assert_harvest(rec: dict, used_s: float) -> None:
    t = rec["technical"]
    rc.require(t["width"] == 1280 and t["height"] == 720, f"{rec['row_id']}: size {t['width']}x{t['height']} != 1280x720")
    rc.require(float(t["duration_s"]) >= used_s, f"{rec['row_id']}: duration {t['duration_s']}s < used {used_s}s")
    rc.require(t["nb_frames_counted"] >= 90, f"{rec['row_id']}: only {t['nb_frames_counted']} frames")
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


def spent_step3_omni() -> int:
    total = 0
    if rc.STATE_DIR.is_dir():
        for p in rc.STATE_DIR.glob("video_*.receipt.json"):
            try:
                rec = json.loads(p.read_text())
                if rec.get("step") == "recovery_step3_omni12":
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


def configure_animate_omni12(page, duration_s: int) -> dict:
    rc.require(3 <= duration_s <= 15, f"Omni 1.2 Flash duration out of range: {duration_s}")
    aspect = "16:9"
    page.keyboard.press("Escape")
    page.wait_for_timeout(200)
    if page.locator('button[aria-label="Remove command"]').count() == 0:
        ed = page.locator('[contenteditable="true"], textarea').first
        ed.click()
        page.wait_for_timeout(200)
        page.keyboard.type("/")
        page.wait_for_timeout(800)
        opt = page.locator('[role="option"]', has_text="/animate")
        rc.require(opt.count() == 1, "/animate option missing")
        opt.first.click()
        page.wait_for_timeout(900)

    pill = page.locator('button[aria-label="Settings trigger"]')
    rc.require(pill.count() == 1, "Settings trigger missing")
    pill.click()
    page.wait_for_timeout(700)

    fam = page.get_by_role("button", name=re.compile("Select model family", re.I))
    rc.require(fam.count() == 1, "model family selector missing")
    fam.click()
    page.wait_for_timeout(600)
    model_choices = [
        m.strip()
        for m in page.locator('[role="menuitem"], [role="menuitemradio"], [role="option"]').all_text_contents()
    ]
    it = page.get_by_role("menuitem", name=re.compile(r"^Omni 1\.2 Flash$"))
    rc.require(it.count() == 1, f"Omni 1.2 Flash unavailable (choices={model_choices})")
    it.click()
    page.wait_for_timeout(800)

    for lbl in (aspect, "720p", "x1"):
        r = page.get_by_role("radio", name=re.compile(r"(^|\s)" + re.escape(lbl) + r"$"))
        rc.require(r.count() == 1, f"radio {lbl} missing")
        if r.get_attribute("aria-checked") != "true":
            r.click()
            page.wait_for_timeout(400)
        rc.require(r.get_attribute("aria-checked") == "true", f"radio {lbl} not checked")

    # Set Length slider (min=0 -> 3s, max=12 -> 15s)
    sl = page.locator('input[type="range"][aria-label="Length"]')
    rc.require(sl.count() == 1, "Omni 1.2 Flash Length slider missing")
    slider_val = duration_s - 3
    sl.evaluate(
        """(el, v) => {
            const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
            setter.call(el, String(v));
            el.dispatchEvent(new Event('input', {bubbles: true}));
            el.dispatchEvent(new Event('change', {bubbles: true}));
        }""",
        slider_val,
    )
    page.wait_for_timeout(500)

    body = rc.norm(page.evaluate("() => document.body.innerText || ''"))
    lens = re.findall(r"Length \d+ sec", body)
    rc.require(lens == [f"Length {duration_s} sec"], f"Omni length mismatch: {lens} != Length {duration_s} sec")
    prices = re.findall(r"Generating will use (\d+) credits?", body)
    rc.require(len(prices) == 1, f"unexpected Omni price read: {prices}")
    price_cr = int(prices[0])
    displayed_price = f"Generating will use {price_cr} credits"

    page.keyboard.press("Escape")
    page.wait_for_timeout(400)
    got_pill = rc.norm(pill.inner_text())
    expected_pill = f"Omni 1.2 Flash crop_16_9 {duration_s}s x1"
    rc.require(got_pill == expected_pill, f"pill mismatch: {got_pill!r} != {expected_pill!r}")
    return {
        "model": "Omni 1.2 Flash",
        "model_choices": model_choices,
        "aspect": aspect,
        "resolution": "720p",
        "duration_s": duration_s,
        "outputs": "x1",
        "price_credits": price_cr,
        "displayed_price": displayed_price,
        "pill": got_pill,
    }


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
        dur = item["duration_s"]
        for tag in ("raw", "silent"):
            out_p = rc.CLIPS_DIR / f"{row_tag}_omni12_{dur}s_{item['take']}_{tag}.mp4"
            rc.require(not out_p.exists(), f"{rid}: output already exists {out_p}")
        ps = rc.sha256_bytes(p.encode("utf-8"))
        for prev_p in rc.STATE_DIR.glob(f"video_{row_tag}_*.receipt.json"):
            prev = json.loads(prev_p.read_text())
            rc.require(prev.get("prompt_sha256") != ps, f"{rid}: prompt duplicates {prev_p.name}")
        rc.require(ps not in shas, f"{rid}: dup prompt in batch")
        shas.add(ps)
        print(
            f"  {rid} {item['take']} dur={dur}s (used={item['used_s']}s) cam={item['camera']} "
            f"still={actual_sha[:12]} prompt={ps[:12]} ({len(p)} chars)"
        )
    s_all = spent_011()
    s_s3 = spent_step3_omni()
    print(
        f"DRY RUN OK: {len(ROWS)} Omni 1.2 Flash rows, "
        f"spent_011={s_all}/{CREDIT_LIMIT} (headroom={CREDIT_LIMIT - s_all}), "
        f"spent_step3_omni={s_s3}/{STEP3_CAP}"
    )
    return 0


def run_single_omni(
    page,
    accounting,
    *,
    item: dict,
    still_path: Path,
    still_sha: str,
    expected_before_balance: int | None,
) -> dict:
    check_blackout_window()
    rid = item["row_id"]
    row_tag = rid.replace(":", "_")
    state_tag = item["take"]
    dur = item["duration_s"]
    prompt = rc.norm(item["prompt"])
    prompt_sha = rc.sha256_bytes(prompt.encode("utf-8"))
    rc.require(REQUIRED_PHRASE in prompt, f"{rid}: missing preservation line")
    rc.require(not FORBIDDEN.search(prompt), f"{rid}: forbidden token")

    for prev_p in rc.STATE_DIR.glob(f"video_{row_tag}_*.receipt.json"):
        prev = json.loads(prev_p.read_text())
        rc.require(prev.get("prompt_sha256") != prompt_sha, f"{rid}: prompt duplicates {prev_p.name}")

    charge_id = f"{rc.FILM_ID}:{PARENT_JOB_ID}:{rid}:{state_tag}"
    intent_path = rc.STATE_DIR / f"video_{row_tag}_{state_tag}.intent.json"
    create_path = rc.STATE_DIR / f"video_{row_tag}_{state_tag}.create.json"
    receipt_path = rc.STATE_DIR / f"video_{row_tag}_{state_tag}.receipt.json"
    raw_dest = rc.CLIPS_DIR / f"{row_tag}_omni12_{dur}s_{state_tag}_raw.mp4"
    silent_dest = rc.CLIPS_DIR / f"{row_tag}_omni12_{dur}s_{state_tag}_silent.mp4"

    rc.require(not intent_path.exists(), f"{intent_path.name} already exists")
    rc.require(not receipt_path.exists(), f"{receipt_path.name} already exists")
    rc.require(not raw_dest.exists(), f"{raw_dest.name} already exists")
    rc.require(not silent_dest.exists(), f"{silent_dest.name} already exists")
    rc.require(charge_id not in accounting.snapshot()["charges"], f"{charge_id} already in ledger")

    spent_so_far = spent_011()
    step3_so_far = spent_step3_omni()
    print(
        f"\n=== OMNI 1.2 FLASH {rid} {state_tag} (16:9, 720p, {dur}s, used={item['used_s']}s; "
        f"spent_011={spent_so_far}/{CREDIT_LIMIT}, step3={step3_so_far}/{STEP3_CAP}) ===",
        flush=True,
    )

    page.goto(f"{rc.PROJECT_URL}/chat/new", wait_until="domcontentloaded", timeout=120_000)
    page.wait_for_timeout(2800)
    rc.flow.dismiss_banners(page)

    rc.require(page.locator("div.media-gallery flow-video-tile").count() == 0, "/chat/new not clean (video tiles)")
    rc.require(page.locator("flow-image-tile").count() == 0, "/chat/new not clean (gallery image tiles)")

    cfg = configure_animate_omni12(page, dur)
    price_cr = int(cfg["price_credits"])
    print(f"  Live price read: {cfg['displayed_price']} ({price_cr} cr; cap <= {PER_TAKE_CAP})", flush=True)

    # Check ruling cap BEFORE Create: if price > 60 or would push J5668 > 400 or Step 3 > 180, DO NOT start
    if price_cr > PER_TAKE_CAP or spent_so_far + price_cr > CREDIT_LIMIT or step3_so_far + price_cr > STEP3_CAP:
        print(
            f"  PRICE CAP TRIGGERED for {rid}: price={price_cr}, spent_011={spent_so_far}/{CREDIT_LIMIT}, "
            f"step3={step3_so_far}/{STEP3_CAP} -> NOT starting Create; fallback to kept still.",
            flush=True,
        )
        return {
            "row_id": rid,
            "outcome": "SKIPPED_OVER_CAP_USE_STILL",
            "displayed_price": cfg["displayed_price"],
            "price_credits": price_cr,
            "credits_debited": 0,
            "balance_before": expected_before_balance,
            "balance_after": expected_before_balance,
        }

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

    # Re-verify pill & exact displayed price right before Create
    pill = page.locator('button[aria-label="Settings trigger"]')
    rc.require(pill.count() == 1 and rc.norm(pill.inner_text()) == cfg["pill"], "pill drift")
    pill.click()
    page.wait_for_timeout(500)
    body_now = rc.norm(page.evaluate("() => document.body.innerText || ''"))
    prices_now = re.findall(r"Generating will use (\d+) credits?", body_now)
    rc.require(prices_now == [str(price_cr)], f"price drift before Create: {prices_now} != [{price_cr}]")
    rc.require(f"Length {dur} sec" in body_now, f"length drift before Create")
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
        accounting.reserve(RESERVATION_ID, rc.FILM_ID, STEP3_CAP, live=before_balance, floor=0)

    ui_evidence = {
        "host": "flow.google.com",
        "account_sha256": entitlement["account_sha256"],
        "ultra": True,
        "balances": [before_balance],
        "entitlement_read_at": entitlement["read_at"],
        "models": [cfg["model"]],
        "model_choices": cfg["model_choices"],
        "aspects": ["16:9"],
        "resolutions": ["720p"],
        "durations": [f"{dur}s"],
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
        "step": "recovery_step3_omni12",
        "batch": "Step 3 Omni 1.2 Flash",
        "part": item["part"],
        "row_id": rid,
        "take": state_tag,
        "attempt": item["attempt"],
        "state_tag": state_tag,
        "requested_duration_s": dur,
        "used_window_s": [0.0, item["used_s"]],
        "camera": item["camera"],
        "why": item["why"],
        "route_ruling": RULING,
        "still_source": item["still_source"],
        "reservation_id": RESERVATION_ID,
        "charge_id": charge_id,
        "credits_expected": price_cr,
        "start_still_path": str(still_path),
        "start_still_sha256": still_sha,
        "attached_frame": attached_info,
        "prompt": prompt,
        "prompt_sha256": prompt_sha,
        "ui": ui_evidence,
        "at_utc": rc.guard.now_iso(),
    }

    rc.write_excl_json(intent_path, intent_record)
    accounting.intent(charge_id, RESERVATION_ID, price_cr, live=before_balance, floor=0)
    rc.write_excl_json(create_path, {"ui": ui_evidence, "attached": attached_info, "at_utc": rc.guard.now_iso()})

    t_click = time.time()
    try:
        go.click()
    except BaseException as exc:
        accounting.resolve(charge_id, submitted=False, evidence={"error": str(exc), "at": rc.guard.now_iso()})
        raise
    accounting.resolve(charge_id, submitted=True, evidence={"ui": ui_evidence, "at": rc.guard.now_iso()})
    print(f"  clicked Create for {charge_id} (price={price_cr} cr, balance_before={before_balance})", flush=True)
    accounting.export_ai_spend(rc.guard.canonical_spend_ledger(), by=MAKER)

    dl = rc.wait_and_harvest_exact_chat(page, prompt, raw_dest, timeout_s=420)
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
            "review_status": "PENDING_NON_MAKER_STEP3_OMNI_CHECK",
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
        if before_balance - after_balance == price_cr:
            break
        time.sleep(5)
    debit = before_balance - (after_balance if after_balance is not None else before_balance)
    rc.require(
        debit == price_cr,
        f"debit mismatch for {charge_id}: before={before_balance}, after={after_balance}, delta={debit}, expected={price_cr}",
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
        "review_status": "PENDING_NON_MAKER_STEP3_OMNI_CHECK",
        "completed_at_utc": rc.guard.now_iso(),
    }
    rc.write_excl_json(receipt_path, receipt)
    rc.append_jsonl(receipt)
    update_manifest_011()
    print(
        f"  OMNI OK {rid} {state_tag}: {tech['width']}x{tech['height']} {tech['duration_s']}s "
        f"fps={tech['r_frame_rate']} frames={tech['nb_frames_counted']} audio={tech['silent_audio_streams']} "
        f"decode={tech['decode_ok']} debit={debit} cr ({before_balance}->{after_balance}) ({elapsed}s)",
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
    step3_start = spent_step3_omni()
    print(
        f"PRECHECK OK: {len(ROWS)} Omni 1.2 Flash rows verified, "
        f"spent_011={spent_start}/{CREDIT_LIMIT}, spent_step3={step3_start}/{STEP3_CAP}",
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

            last_balance = None
            with sync_playwright() as pw:
                br = pw.chromium.connect_over_cdp("http://127.0.0.1:9222")
                page = rc.cdp_tabs.reuse_page(br.contexts[0], "flow.google.com")

                try:
                    for item, sp, sha in prepared:
                        rec = run_single_omni(
                            page,
                            accounting,
                            item=item,
                            still_path=sp,
                            still_sha=sha,
                            expected_before_balance=last_balance,
                        )
                        results.append(rec)
                        if rec.get("balance_after") is not None:
                            last_balance = int(rec["balance_after"])
                        if rec.get("outcome") == "HARVESTED":
                            assert_harvest(rec, item["used_s"])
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

    summary_path = Path.home() / "_desk/J5668/step3_omni_summary_v01.json"
    summary_path.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    # Write SHA256SUMS_STEP3_OMNI.txt on NAS for harvested clips
    sum_lines = []
    for r in results:
        if r.get("outcome") == "HARVESTED":
            sum_lines.append(f"{r['raw_sha256']}  {Path(r['raw_path']).name}")
            sum_lines.append(f"{r['technical']['silent_sha256']}  {Path(r['technical']['silent_path']).name}")
    if sum_lines:
        sums_p = rc.CLIPS_DIR / "SHA256SUMS_STEP3_OMNI.txt"
        sums_p.write_text("\n".join(sum_lines) + "\n")
    harvested = sum(1 for r in results if r.get("outcome") == "HARVESTED")
    step3_cr = sum(int(r.get("credits_debited") or 0) for r in results)
    print(
        f"\nDONE J7008 Step-3 Omni 1.2 Flash: harvested={harvested}/{len(ROWS)}, "
        f"step3_credits={step3_cr}/{STEP3_CAP}, spent_011={spent_011()}/{CREDIT_LIMIT}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(dry_run() if "--dry-run" in sys.argv else main())
