#!/usr/bin/env python3
"""J7005 / J5668 Recovery Step-2 Veo 3.1 - Lite Batch B runner for HOS 011.

Chief ruling on J7004 (jobs/reviews/J7004/CHIEF_RULING.md, 24 Dec 2026) and
CHIEF_RULING_RECOVERY_v01.md:
- Batch B (Part 5 of the 14 recovery rows): 7 rows
  (P5:02a, P5:02b, P5:03b, P5:04b, P5:07b, P5:09a, P5:15a).
- P3:04b stays excluded (no Step-2 Veo take; uses P3_04b_start_rec_t2.png in Step 3).
- P5:02b uses its kept take-3 still P5_02b_start_t3.png (J6946 / HOS PR #1302, sha d2ebcf13...)
  for its first Veo Lite take (t01).
- P5:04b uses its kept Step-1 recovery still P5_04b_start_rec_t1.png (J6997, sha 350389b3...).
- P5:15a uses its kept Step-1 recovery still P5_15a_start_rec_t1.png (J6997, sha a71a5f5e...).
- Max 7 rows, 35 credits (<= 35 Batch B, <= 70 Step 2 with 30 already used in Batch A,
  <= 400 of 450 cumulative J5668 cap).
- One Flow job at a time under studio-9222.lock + SharedFlowAccounting.
- Camera locked off or very slow push in, never a pan.
- No smoke/steam/mist/vapour/mask/float/blink/spray/dust/particle/nozzle/sponge/window words
  anywhere in any prompt, not even as a prohibition.
- Balance read before and after every Create; stop on any unexplained balance change.
- Keep port 9222 free from 16:55Z to 18:00Z today (hard guard stops before 16:48Z).
- Subscription credits only; GBP 0; no top-up; no upload.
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

JOB_ID = "J7005"
PARENT_JOB_ID = "J5668"
MAKER = "gemini"
RESERVATION_ID = "HOS011_J7005_STEP2_BB_7" + os.environ.get("RES_SUFFIX", "")
CREDIT_LIMIT = 400
STEP2_CAP = 70
BATCH_CAP = 35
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
RULING = "J7004 Chief ruling (24 Dec 2026) + CHIEF_RULING_RECOVERY_v01.md Step 2 Batch B"

ROWS = [
    {
        "row_id": "P5:02a",
        "part": "05",
        "take": "t02",
        "attempt": 2,
        "still_rel": "04_Generated-Clips/J6855_start_stills_v01/P5_02a_start_t2.png",
        "still_sha256": "a123d7ffa261e35b16ab88d65359b216b2e3fe0148ba5825b4c4f41b0659fa89",
        "still_source": "J6907 kept still",
        "camera": "locked-off",
        "why": "Step-2 recovery after Batch 4 FIX (interior glass vessel morph under push-in); " + RULING,
        "prompt": (
            STY
            + " A calm tiered wooden lecture hall with warm even indoor lighting on the wooden benches and rows of seated men in dark coats."
            + " A man in a cream shirt lies under a cream sheet on a wooden table, head resting on two pillows, staying deeply asleep with eyes tightly shut and head completely still; he does not open his eyes or wake."
            + " A young dark-haired man in a dark coat bends beside him holding the dark wooden spool steady, and a tall balding man with grey side-whiskers in a black frock coat stands motionless watching; both keep closed mouths and fixed hands."
            + " On the small wooden table at left, the solid closed glass vessel with its dark wooden top and dark coiled tube stays completely rigid and unchanging inside and out."
            + " Locked-off camera. "
            + TAIL
        ),
    },
    {
        "row_id": "P5:02b",
        "part": "05",
        "take": "t01",
        "attempt": 1,
        "still_rel": "04_Generated-Clips/J6855_start_stills_v01/P5_02b_start_t3.png",
        "still_sha256": "d2ebcf13f634972ef3c9f102df5a1100a659bd0b156e356baf8ac4d3408566ab",
        "still_source": "J6946 kept take-3 still (HOS PR #1302)",
        "camera": "locked-off",
        "why": "Step-2 Batch B first Lite take after J6946 still KEEP; " + RULING,
        "prompt": (
            STY
            + " A calm tiered wooden lecture hall with warm even indoor lighting on the wooden benches and rows of seated men in dark coats."
            + " A man in a cream shirt lies quietly awake under a cream sheet on a wooden table, head resting on two pillows, eyes open looking calmly up with a gentle closed-mouth smile."
            + " Beside him, a young dark-haired man in a dark coat holds the small dark wooden spool steady in his hand, and a tall balding man with grey side-whiskers in a black frock coat leans gently forward looking warmly down at the man on the table; everyone keeps closed mouths and fixed hands."
            + " On the small wooden table at left, the solid closed glass vessel with its dark wooden top and dark coiled tube stays completely rigid and unchanging inside and out; the seated men behind stay motionless."
            + " Locked-off camera. "
            + TAIL
        ),
    },
    {
        "row_id": "P5:03b",
        "part": "05",
        "take": "t02",
        "attempt": 2,
        "still_rel": "04_Generated-Clips/J6855_start_stills_v01/P5_03b_start_t1.png",
        "still_sha256": "aba1d53157cc362a9b7b5a2c1dfb93b3718695ad37313dc358d5ee6e527bbf2e",
        "still_source": "J6907 kept still",
        "camera": "locked-off",
        "why": "Step-2 recovery after Batch 4 FIX (snow, wisps, mouth-close contradiction, wrist rotation); " + RULING,
        "prompt": (
            STY
            + " A calm tiered wooden lecture hall with warm even indoor lighting on the wooden benches and rows of seated men in dark coats."
            + " A tall balding man with grey side-whiskers in a black frock coat stands completely still with one hand held out motionless toward a small wooden table, holding his calm confident expression steady without speaking or moving his jaw or wrist."
            + " On the small wooden table stands a solid closed glass vessel with its dark wooden top, dark coiled tube and dark wooden spool, completely rigid and unchanging inside and out; the brass tools and folded cloths on the wooden table behind stay motionless, and the seated men behind stay still in place."
            + " Locked-off camera. "
            + TAIL
        ),
    },
    {
        "row_id": "P5:04b",
        "part": "05",
        "take": "t02",
        "attempt": 2,
        "still_rel": "04_Generated-Clips/J5668_recovery_step1_stills_v01/P5_04b_start_rec_t1.png",
        "still_sha256": "350389b341d3b7d99ffaa32f6eb96590ee67f9ceede8a15587438c68b9b0651e",
        "still_source": "J6997 kept Step-1 recovery still (table cleared)",
        "camera": "locked-off",
        "why": "Step-2 recovery with J6997 bare-table still after Batch 4 FIX (foreground glassware bokeh/morph); " + RULING,
        "prompt": (
            STY
            + " A quiet dim period dining room in the evening with patterned wallpaper, a framed dark portrait, warm wood panelling and a bare polished dark wooden tabletop holding only a single lit brass oil lamp with a steady calm flame."
            + " A dark-haired bearded man in a black evening coat and dark bow tie stands completely still behind the bare wooden table, holding up a small solid patterned glass bottle in his right hand and resting his left hand motionless on the bare dark wood."
            + " He keeps his gaze steady on the small glass bottle with a calm serious closed-mouth expression; his hands, the small glass bottle, the bare dark tabletop and the brass lamp stay completely motionless in their starting positions."
            + " Locked-off camera. "
            + TAIL
        ),
    },
    {
        "row_id": "P5:07b",
        "part": "05",
        "take": "t02",
        "attempt": 2,
        "still_rel": "04_Generated-Clips/J5895_guided_stills_v04/P5_07b_still_v04.png",
        "still_sha256": "5f9d1ba7ad0c799dfe7765aaa58d64d0a938cd1e782b754e737b9891ab270446",
        "still_source": "J5895 kept still",
        "camera": "very slow push in",
        "why": "Step-2 recovery after Batch 2 FIX (pan-right invented canisters, mask/CLEAR priming); " + RULING,
        "prompt": (
            STY
            + " A quiet warm wooden apothecary counter in even indoor daylight with wooden shelves of plain blank glass bottles behind."
            + " Three brushed-silver metal cylinders with gold bands stand evenly spaced on the polished wood, each beside its small round silver lid and a curved green braided cord ending in a small brass-and-green cone resting flat on the tabletop."
            + " The three metal cylinders, three lids, three green braided cords and every plain blank bottle on the rear shelves stay completely rigid and motionless in their exact starting positions."
            + " Very slow push in. "
            + TAIL
        ),
    },
    {
        "row_id": "P5:09a",
        "part": "05",
        "take": "t02",
        "attempt": 2,
        "still_rel": "04_Generated-Clips/J5718_corrected_starts_v02/P5_09a_start_v02.png",
        "still_sha256": "1291d63baf9ba670c6b890e649b3a4dbe321343b8f1d9fb43476fbe192cdd8ce",
        "still_source": "J5718 kept still",
        "camera": "very slow push in",
        "why": "Step-2 recovery after Batch 2 FIX (CLEAR/vaporiser/floats priming); " + RULING,
        "prompt": (
            STY
            + " A clean modern cream-and-grey hospital equipment console in a quiet evenly lit hospital room."
            + " The idle console features two white banded units with rotary knobs, a sealed vertical glass gauge panel with three coloured dials below, two small round gauges, a blank notepad, a flat metal tray, and still blue and white corrugated hoses draped neatly along the left side."
            + " Every part of the machine, every gauge indicator, dial, hose, notepad and tray stays completely fixed and motionless as a solid idle unit."
            + " Very slow push in. "
            + TAIL
        ),
    },
    {
        "row_id": "P5:15a",
        "part": "05",
        "take": "t02",
        "attempt": 2,
        "still_rel": "04_Generated-Clips/J5668_recovery_step1_stills_v01/P5_15a_start_rec_t1.png",
        "still_sha256": "a71a5f5ee127759ee24f42d31437fbb2b5b040f6855d5b4ecf42732b572a904d",
        "still_source": "J6997 kept Step-1 recovery still (idle apparatus, no cone)",
        "camera": "very slow push in",
        "why": "Step-2 recovery with J6997 idle-apparatus still after Batch 2 FIX (pre-painted cone reset + jet); " + RULING,
        "prompt": (
            STY
            + " A quiet wooden laboratory workbench in warm even indoor lighting with a rear shelf holding three plain blank glass bottles against a plastered wall."
            + " On the left stands a solid idle brass cylinder with a wooden handle beside a clear glass bottle of still liquid; in the centre rests a white enamel tray holding small steel instruments; on the right stands a tall brass microscope."
            + " Every brass, glass, steel and enamel object stays completely solid, idle and motionless on the wooden bench in its exact starting position."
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

EXPECTED_ROWS = ["P5:02a", "P5:02b", "P5:03b", "P5:04b", "P5:07b", "P5:09a", "P5:15a"]
rc.require(len(ROWS) == 7, f"Expected 7 Batch B rows, got {len(ROWS)}")
rc.require([r["row_id"] for r in ROWS] == EXPECTED_ROWS, "Row list mismatch for Batch B")
rc.require(all(r["row_id"] != "P3:04b" for r in ROWS), "P3:04b must stay excluded from Step 2")
rc.require(all(r["part"] == "05" for r in ROWS), "Batch B must contain Part 5 rows only")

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
                if rec.get("step") == "recovery_step2_veo_lite":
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
            rc.require(prev.get("prompt_sha256") != ps, f"{rid}: prompt duplicates {prev_p.name}")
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
        f"DRY RUN OK: {len(ROWS)} rows (P3:04b excluded), "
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
        rc.require(prev.get("prompt_sha256") != prompt_sha, f"{rid}: prompt duplicates {prev_p.name}")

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
        "step": "recovery_step2_veo_lite",
        "batch": "Batch B",
        "part": item["part"],
        "row_id": rid,
        "take": state_tag,
        "attempt": item["attempt"],
        "state_tag": state_tag,
        "camera": item["camera"],
        "why": item["why"],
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
            "review_status": "PENDING_NON_MAKER_STEP2_BATCH_B_CHECK",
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
        "review_status": "PENDING_NON_MAKER_STEP2_BATCH_B_CHECK",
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
        f"PRECHECK OK: {len(ROWS)} rows verified (P3:04b excluded), "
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

    summary_path = Path.home() / "_desk/J5668/step2_batch_b_summary_v01.json"
    summary_path.write_text(json.dumps(results, indent=2, sort_keys=True) + "\n")
    harvested = sum(1 for r in results if r.get("outcome") == "HARVESTED")
    batch_cr = sum(int(r.get("credits_debited") or 0) for r in results)
    print(
        f"\nDONE J7005 Step-2 Batch B: harvested={harvested}/{len(ROWS)}, "
        f"batch_credits={batch_cr}/{BATCH_CAP}, spent_step2={spent_step2()}/{STEP2_CAP}, "
        f"spent_011={spent_011()}/{CREDIT_LIMIT}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(dry_run() if "--dry-run" in sys.argv else main())
