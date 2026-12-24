#!/usr/bin/env python3
"""J7016: HOS 011 Part 01 missing opening start stills (7 rows, Route B, 0 Flow credits).

Generates 7 Nano Banana 2.1 start stills (16:9, x1, High, 0 credits) for the 7 missing
Part 01 opening rows ruled in orbit-with-ben:jobs/reviews/J5678/CHIEF_RULING.md (24 Dec 2026):
  P1:07a, P1:07b, P1:08, P1:09, P1:10, P1:11, P1:13.

Guardrails:
  - One Flow job at a time under ~/_desk/locks/studio-9222.lock + SharedFlowAccounting
  - Hard port-9222 blackout guard (free 16:55-18:00Z on 2026-12-24)
  - cdp_tabs.reuse_page(br.contexts[0], "flow.google.com") on CDP :9222
  - Single SHA-256 verified kept reference PNG attached per row (chips 0 -> 1)
  - Live STILL_EVIDENCE_JS verification: host=flow.google.com, Nano Banana 2.1, x1, 16:9,
    High, "Generating will use 0 credits", single Create button, Ultra account SHA
  - Balance read before and after every Create; hard stop on any non-zero debit
  - Zero forbidden trigger tokens and zero real person names in prompts
  - No silent restart/overwrite on existing intent/create/receipt

Usage:
  python3 run_j7016_stills.py offline-check
  python3 run_j7016_stills.py dryrun <row_id> <take 1|2>
  python3 run_j7016_stills.py submit <row_id> <take 1|2> [--fault "..."] [--extra "..."]
  python3 run_j7016_stills.py submit-all
  python3 run_j7016_stills.py sheets
"""
from __future__ import annotations

import datetime
import fcntl
import hashlib
import importlib.util
import io
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path

from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

HOS = Path("/Users/benjaminoats/YouTube/History Of Science")
OWB = Path("/Users/benjaminoats/YouTube/orbit-with-ben")
JOB = "J7016"
PARENT_JOB = "J5678"
PROJECT_URL = "https://flow.google.com/project/50cd9bba-f890-4aaa-b37d-b7129beda0d3"

KIT = Path.home() / "_desk/J7016"
STATE = Path.home() / "_desk/state/flow/hos011-j7016"
LOCK_9222 = Path.home() / "_desk/locks/studio-9222.lock"
NAS_BASE = Path(
    "/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips"
)
NAS_OUT = NAS_BASE / "J7016_opening_stills_v01"

REFS: dict[str, tuple[Path, str]] = {
    "P1:07a": (
        NAS_BASE / "J5905_p3_06b_v02/P3_06b_start_v02.png",
        "8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97",
    ),
    "P1:07b": (
        NAS_BASE / "J5905_p3_06b_v02/P3_06b_start_v02.png",
        "8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97",
    ),
    "P1:08": (
        NAS_BASE / "J5920_abbott_descendants_v02/P3_08a_start_v02.png",
        "a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f",
    ),
    "P1:09": (
        NAS_BASE / "J6046_p3_08b_v08_gallery_only/P3_08b_start_v08_t1.png",
        "edb4e8337d53e5ab0e2f48449a1f627e1cb488ac60ac0c0a3a39dd3dc87bfaf8",
    ),
    "P1:10": (
        NAS_BASE / "J5718_corrected_starts_v02/P4_07a_start_v02.png",
        "2c558b3b6bb732a9e72a89b9915b32ab44632aa81d7a9f625a79377dfcbaacb3",
    ),
    "P1:11": (
        NAS_BASE / "_start_frames_remaining_v01/P2_02a_t1.png",
        "ba0ff869ba97879d5f30c39b095d1fdc2d1a569ffc7610f9bc2a5573b5d00af8",
    ),
    "P1:13": (
        NAS_BASE / "J5718_corrected_starts_v02/P4_07a_start_v02.png",
        "2c558b3b6bb732a9e72a89b9915b32ab44632aa81d7a9f625a79377dfcbaacb3",
    ),
}

ROW_ORDER = ["P1:07a", "P1:07b", "P1:08", "P1:09", "P1:10", "P1:11", "P1:13"]

PROMPTS: dict[str, str] = {
    "P1:07a": (
        "ONE ATTACHED IMAGE. Image 1 establishes the exact stylised 3D animated house look, warm oak wood grain, "
        "and curved tiered 1846 wooden hospital operating theatre architecture. Preserve this exact 3D animated style "
        "and warm autumn daylight lighting. "
        "LANDSCAPE 16:9 wide architectural establishing view inside this curved tiered wooden 1846 operating theatre "
        "beneath a high multi-paned domed overhead skylight streaming warm golden-white daylight downward across the "
        "tiered oak gallery. On the wooden floor in the lower foreground stands an empty dark wooden operating chair "
        "with a deep-red upholstered seat and back beside a small plain wooden instrument stand (no people standing on "
        "the floor). Seated quietly across the curved rising oak gallery benches are about sixteen moderately spaced "
        "adult male period doctors and medical observers in dark 1840s frock coats, waistcoats, white collars, and dark "
        "cravats, with generous empty wooden bench spaces between them so the room is clearly uncrowded and never packed. "
        "Every seated observer sits calmly back on the bench with lips firmly closed together, empty hands resting quietly "
        "in their laps, zero notebooks, zero papers, zero pocket watches, and zero children or spectacled characters. "
        "Crystal-clear transparent air throughout the room. Smooth unadorned wood walls and rails with strictly zero "
        "plaques, zero wall signs, zero letters, zero writing, zero numbers, zero watermark, zero UI, and zero borders."
    ),
    "P1:07b": (
        "ONE ATTACHED IMAGE. Image 1 establishes the exact stylised 3D animated house look, the exact young dark-haired "
        "1846 dentist, the exact seated young adult male patient, the exact clear two-necked glass globe holding golden-brown "
        "natural sea sponges, and the exact warm sunlit tiered wooden operating theatre. Preserve every character face, "
        "hairstyle, dark 1840s clothing, and the exact two-necked glass globe design identically. "
        "LANDSCAPE 16:9 fresh slightly closer medium three-quarter shot angled softly from the patient's right-front side "
        "inside the exact same sunlit domed wooden operating theatre. On the left, the exact same young dentist (neat "
        "wavy black hair, dark sideburns, clean-shaven upper lip, dark 1840s frock coat, black bow cravat) leans steadily "
        "forward holding the exact clear round two-necked glass globe in his five-fingered hands: golden-brown natural sea "
        "sponges sit neatly inside the clear glass sphere, and the glass sphere has strictly two openings in total — one "
        "short open vertical cylindrical neck on top and one single angled flared glass mouthpiece held gently to the "
        "seated young man's lips, with completely smooth unbroken curved glass all around the rest of the sphere and "
        "crystal-clear transparent air inside and around the glass. On the right, the exact same seated young adult man "
        "(wavy light-brown hair, plain open-collar off-white linen shirt) sits calmly in the dark wooden chair with red "
        "upholstery, eyes gently closing, peaceful relaxed posture. In soft focus on the curved oak tiers behind them, "
        "a few sparsely spaced adult male period doctors in dark coats sit quietly with lips firmly closed and empty hands "
        "in their laps, beneath warm daylight from the upper multi-paned windows. "
        "Strictly zero plaques, zero labels, zero letters, zero writing, zero numbers, zero watermark, zero UI, zero borders."
    ),
    "P1:08": (
        "ONE ATTACHED IMAGE. Image 1 establishes the exact stylised 3D animated house look, the exact white-haired senior "
        "1846 surgeon, the exact seated young adult male patient, and the exact warm sunlit tiered wooden operating theatre. "
        "Preserve both characters' exact faces, hair, clothing, and the warm oak operating theatre identically. "
        "LANDSCAPE 16:9 fresh slightly wider three-quarter medium shot from a gently elevated front-left angle inside this "
        "exact sunlit domed wooden operating theatre. Standing calmly beside the wooden operating chair on the left is the "
        "exact same white-haired senior surgeon (swept-back silver-white hair, grey sideburns, formal dark 1840s frock "
        "coat, crisp high white collar, dark bow cravat), leaning forward with steady, composed concentration as he begins "
        "the initial clinical neck procedure beat with his clean five-fingered hands poised gently beside the seated young "
        "man's lower jaw and neck collar (completely clean unbroken skin on the neck, zero injury, zero wound, zero red "
        "marks, zero sharp cutting edge touching skin). Seated upright and completely calm in the dark wooden chair with "
        "red upholstery is the exact same young adult man (wavy light-brown hair, plain off-white linen shirt, dark "
        "trousers), relaxed hands resting smoothly along the wooden chair arms, peaceful composed expression with eyes "
        "softly closed and zero flinching or tension. In soft focus across the curved rising oak gallery behind them, "
        "sparsely seated period male doctors in dark 1840s coats watch quietly with lips firmly closed and empty hands "
        "in their laps under warm daylight from the tall upper windows. "
        "Crystal-clear transparent air throughout. Strictly zero plaques, zero letters, zero writing, zero numbers, "
        "zero watermark, zero UI, and zero borders."
    ),
    "P1:09": (
        "ONE ATTACHED IMAGE. Image 1 establishes the exact stylised 3D animated house look, warm oak curved gallery tiers, "
        "tall sunlit multi-paned upper windows, and 1840s gentleman character rendering style of the domed wooden operating "
        "theatre. Preserve this exact 3D animated style, warm daylight, and dark-oak gallery woodwork. "
        "LANDSCAPE 16:9 angled medium-wide shot looking gracefully along three curved rising dark-oak gallery tiers of the "
        "1846 operating theatre bathed in warm golden-white daylight streaming from the tall arched multi-paned windows "
        "above. Seated quietly along the curved wooden benches are about sixteen adult male doctors and medical observers "
        "in varied dark 1840s frock coats, waistcoats, crisp white collars, and dark cravats — a natural mix of older "
        "silver-haired physicians and younger clean-shaven or sideburned doctors — arranged in small spaced groups with "
        "clear empty wooden bench seats between them so the tiers are clearly uncrowded and never packed shoulder-to-shoulder. "
        "Every single observer sits calmly back on the bench facing gently downward toward the unseen operating floor below "
        "with intent, hushed concentration, every single mouth firmly closed with lips together, and empty hands resting "
        "quietly in their laps or lightly along the bare wooden ledge. Zero notebooks, zero papers, zero pocket watches, "
        "zero children, zero spectacled boy characters, and zero people standing or pointing. "
        "Crystal-clear transparent air throughout. Strictly zero plaques, zero wall signs, zero letters, zero writing, "
        "zero numbers, zero watermark, zero UI, and zero borders."
    ),
    "P1:10": (
        "ONE ATTACHED IMAGE. Image 1 establishes the exact stylised 3D animated house look, rich warm dark walnut woodwork, "
        "painterly lighting, and tactile antique material finish. Preserve this exact Animistry-class 3D animated style. "
        "LANDSCAPE 16:9 atmospheric medium-wide interior shot facing a dark rich walnut wood-panelled 1840s wall lit by "
        "warm evening candlelight. Hanging evenly side by side in a clean horizontal row across the upper half of the dark "
        "panelled wall are three ornate carved antique gilt-wood rectangular picture frames of matching height; inside each "
        "frame is a dark classic oil-painted portrait of a 19th-century gentleman in high collar and dark frock coat, with "
        "all three painted faces cast deeply in dramatic shadow so their features stay mysterious and obscured in silhouette. "
        "All three carved gilt frames and the dark walnut wall panels around and beneath them are completely smooth and "
        "unadorned, with strictly zero nameplates, zero brass plaques, zero labels, and zero markings anywhere. Directly "
        "below the centre frame on a polished dark walnut console shelf stands a single turned antique brass candlestick "
        "holding one cream tallow candle with a warm golden flame casting soft upward amber candlelight across the lower "
        "carved edges of the frames and panelled wood while keeping the three painted faces in deep shadow. "
        "Crystal-clear transparent air with no haze. Strictly zero books with spines showing lettering, zero papers, "
        "zero plaques, zero letters, zero writing, zero numbers, zero watermark, zero UI, and zero borders."
    ),
    "P1:11": (
        "ONE ATTACHED IMAGE. Image 1 establishes the exact stylised 3D animated house look, the exact 1800 period dark-green "
        "oiled-silk cloth bladder bag with turned wooden and brass stopcock mouthpiece, and the exact 1800 glass-and-brass "
        "pneumatic bell-jar apparatus. Preserve this exact 3D animated style and exact period laboratory object craft. "
        "LANDSCAPE 16:9 warm candlelit 1800 chemistry laboratory oak workbench tabletop still life at dusk, with no people "
        "in frame. Soft golden amber evening candlelight from a single lit cream tallow candle in a small antique brass "
        "candlestick on the far left illuminates the weathered oak table against warmly shadowed 1800 brick walls and "
        "wooden shelves holding plain unmarked glass bottles. Resting prominently on the aged oak tabletop at centre-left "
        "is the exact period 1800 dark-green oiled-silk cloth bladder bag from Image 1: matte softly creased stitched "
        "green woven oiled-silk fabric gathered tightly at the neck around its turned wooden and brass stopcock mouthpiece "
        "nozzle (clearly matte folded period silk cloth with fine seams, never shiny smooth rubber). Resting right beside "
        "it on the oak tabletop at centre-right stands a clear hand-blown 1800 glass pneumatic bell-jar flask with curved "
        "brass valve piping and a clear glass water dish alongside a small plain transparent glass retort flask. All glass "
        "is sparkling clear and transparent with crystal-clear air inside and around every object. A plain closed unmarked "
        "brown leather volume rests far back on the table edge. Strictly zero bottle labels, zero open pages, zero letters, "
        "zero writing, zero numbers, zero watermark, zero UI, and zero borders."
    ),
    "P1:13": (
        "ONE ATTACHED IMAGE. Image 1 establishes the exact stylised 3D animated house look, warm weathered brown leather "
        "bookbinding, natural cream feather quill texture, antique brass deskware, and rich dark oak study woodwork. "
        "Preserve this exact Animistry-class 3D animated style and warm painterly texture craft. "
        "LANDSCAPE 16:9 intimate warm candlelit close-medium tabletop view of a weathered dark oak 1800 study desk at "
        "evening, with no people in frame. Resting prominently at centre on the aged oak desktop is a thick, weathered "
        "warm-brown 1800 leather-bound notebook lying completely closed, its plain smooth aged brown leather cover adorned "
        "only with simple blind-tooled rectangular border lines and completely blank smooth leather across the middle "
        "(strictly closed, zero open pages, zero gold stamping, zero titles). Resting gracefully across the closed smooth "
        "brown leather cover is a single natural cream-white goose-quill feather pen with fine textured barbs and a clean "
        "tapered nib. Right behind and slightly to the right of the closed notebook stands a turned antique brass "
        "candlestick holding a lit cream tallow candle with a warm golden flame, beside a small plain turned brass inkpot "
        "with a hinged lid. Warm amber candlelight pools softly across the leather grain, feather barbs, brass sheen, and "
        "oak wood against a softly blurred dark candlelit wooden bookcase background with plain unmarked leather book "
        "spines in deep shadow. Crystal-clear transparent air. Strictly zero letters, zero writing, zero lines of ink, "
        "zero numbers, zero labels, zero watermark, zero UI, and zero borders."
    ),
}

FORBIDDEN_TOKENS = re.compile(
    r"\b("
    r"smoke|steam|mist|vapour|vapor|spray|mask|float|blink|gas|blood|pain|"
    r"pixar|arcane|balloon|"
    r"liston|squire|churchill|morton|wells|jackson|warren|abbott|simpson|lister|snow|davy|long|"
    r"samaritan|ward|explorer|orbit|rice|boston"
    r")\b",
    re.I,
)

for p in [
    "04_Audio/tools",
    "02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project",
    "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project",
]:
    sys.path.insert(0, str(HOS / p))
sys.path.insert(0, str(OWB / "scripts"))


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def sha256_text(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"GUARD STOP: {msg}")


def row_tag(row_id: str) -> str:
    return row_id.replace(":", "_")


def check_blackout_window() -> None:
    now_utc = datetime.datetime.now(datetime.timezone.utc)
    if now_utc.date() == datetime.date(2026, 12, 24):
        hhmm = now_utc.hour * 60 + now_utc.minute
        require(
            not (16 * 60 + 48 <= hhmm < 18 * 60),
            f"Port 9222 blackout window active/imminent ({now_utc.strftime('%H:%MZ')}; free 16:55-18:00Z)",
        )


def check_prompt_hygiene(row_id: str, prompt: str) -> None:
    hits = FORBIDDEN_TOKENS.findall(prompt)
    require(not hits, f"{row_id}: forbidden token(s) in prompt: {hits}")


def write_excl(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as fh:
        fh.write((json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("utf-8"))
        fh.flush()
        os.fsync(fh.fileno())
    d = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(d)
    finally:
        os.close(d)


def offline_check() -> int:
    for rid in ROW_ORDER:
        check_prompt_hygiene(rid, PROMPTS[rid])
        srcp, want_sha = REFS[rid]
        require(srcp.is_file(), f"{rid}: missing reference {srcp}")
        got = sha256_file(srcp)
        require(got == want_sha, f"{rid}: ref sha mismatch {got} != {want_sha}")
        print(f"OK {rid:6s} ref={srcp.name} sha={got[:12]} prompt_len={len(PROMPTS[rid])}")
    print("OFFLINE CHECK PASS (7/7 rows, 0 forbidden tokens, 7/7 refs SHA-verified)")
    return 0


def load_flow_runtime():
    import cdp_tabs  # noqa: E402
    import orbit_flow_veo_ui as flow  # noqa: E402

    _spec = importlib.util.spec_from_file_location(
        "p1_guard",
        HOS / "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py",
    )
    guard = importlib.util.module_from_spec(_spec)
    sys.modules["p1_guard"] = guard
    _spec.loader.exec_module(guard)

    ns: dict = {
        "Path": Path,
        "re": re,
        "time": time,
        "require": require,
        "flow": flow,
        "guard": guard,
    }
    exec((Path.home() / "_desk/J6046v08/scripts/_helpers_from_J6619.py").read_text(), ns)
    return cdp_tabs, flow, guard, ns


def attach_ref_file(page, ref_path: Path, chip_count_fn) -> None:
    before = chip_count_fn(page)
    add_btn = page.locator('button[aria-label*="Add ingredients" i]')
    require(add_btn.count() >= 1, "Add ingredients button missing")
    add_btn.first.click(force=True, timeout=5000)
    page.wait_for_timeout(800)

    item_loc = page.locator("button", has_text=ref_path.name)
    if item_loc.count() == 0:
        uploaded = False
        up = page.get_by_role("button", name=re.compile(r"Upload media|^Upload$", re.I))
        if up.count():
            try:
                with page.expect_file_chooser(timeout=10_000) as fc:
                    up.last.click(force=True)
                fc.value.set_files(str(ref_path))
                uploaded = True
            except Exception as exc:
                print(f"  upload chooser fallback: {exc}", flush=True)
        if not uploaded:
            fi = page.locator('input[type="file"]')
            require(fi.count() >= 1, "no file input available for reference upload")
            fi.last.set_input_files(str(ref_path))
            uploaded = True
        t0 = time.time()
        while time.time() - t0 < 30:
            if item_loc.count() >= 1:
                page.wait_for_timeout(1500)
                break
            if chip_count_fn(page) > before:
                break
            page.wait_for_timeout(400)

    if chip_count_fn(page) == before:
        require(item_loc.count() >= 1, f"uploaded asset row not found for {ref_path.name}")
        deadline = time.time() + 25
        while time.time() < deadline and chip_count_fn(page) == before:
            try:
                item_loc.first.click(force=True, timeout=3000)
            except Exception:
                pass
            page.wait_for_timeout(800)
            if chip_count_fn(page) > before:
                break
            atp = page.locator("button", has_text="Add to prompt")
            if atp.count() >= 1:
                try:
                    atp.last.click(force=True, timeout=3000)
                except Exception:
                    pass
                page.wait_for_timeout(1200)
            if chip_count_fn(page) > before:
                break
            page.wait_for_timeout(600)

    t0 = time.time()
    while time.time() - t0 < 10:
        if chip_count_fn(page) > before:
            break
        page.wait_for_timeout(300)
    after = chip_count_fn(page)
    page.keyboard.press("Escape")
    page.wait_for_timeout(300)
    require(after == before + 1, f"expected {before + 1} ingredient chips after attaching {ref_path.name}, got {after}")
    print(f"  attached {ref_path.name} (chips {before} -> {after})", flush=True)


def download_generated_still(page, dest: Path, before_srcs: set[str], canonical_src_fn, aspect: str = "16:9", timeout_s: int = 180) -> dict:
    old_canon = {canonical_src_fn(s) for s in before_srcs}
    target_ratio = (16 / 9) if aspect == "16:9" else (9 / 16)
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        body_text = page.evaluate("() => document.body.innerText || ''") or ""
        body_low = body_text.lower()
        if "we noticed some unusual activity" in body_low:
            raise RuntimeError("Flow session block banner detected")
        if time.time() - t0 > 8 and (
            "this result was blocked" in body_low
            or "violate our policies" in body_low
            or "could not generate" in body_low
            or "couldn't generate" in body_low
        ):
            m = re.search(r"(Failed[^\n]*|This result was blocked[^\n]*|[^.\n]*policies[^\n]*)", body_text, re.I)
            msg = m.group(0).strip() if m else "policy refusal detected"
            return {"status": "FAILED_POLICY", "error": msg}

        urls = page.evaluate(
            """(beforeList) => {
                const before = new Set(beforeList || []);
                return [...document.querySelectorAll('img')].map(i => {
                    const r = i.getBoundingClientRect();
                    const src = i.currentSrc || i.src || '';
                    const alt = (i.alt || '').toLowerCase();
                    return {src, alt, w: r.width, h: r.height, area: r.width * r.height, nw: i.naturalWidth, nh: i.naturalHeight};
                }).filter(i => i.src && !before.has(i.src) && !i.alt.includes('ingredient') && i.w > 120 && i.h > 120)
                  .sort((a, b) => b.area - a.area);
            }""",
            list(before_srcs),
        ) or []
        for item in urls[:6]:
            src = item["src"]
            if canonical_src_fn(src) in old_canon:
                continue
            dl_url = re.sub(r"(?<!Signature)=s\d+", "=s0", src)
            try:
                resp = page.request.get(dl_url, timeout=60_000)
                if not resp.ok or len(resp.body()) < 40_000:
                    continue
                im = Image.open(io.BytesIO(resp.body())).convert("RGB")
                w, h = im.size
                ratio = w / h
                if min(w, h) < 600 or abs(ratio - target_ratio) > 0.12:
                    continue
                dest.parent.mkdir(parents=True, exist_ok=True)
                tmp = dest.with_suffix(".tmp.png")
                im.save(tmp, format="PNG")
                tmp.replace(dest)
                return {
                    "status": "OK",
                    "provider_src": src.split("?")[0],
                    "width": w,
                    "height": h,
                    "bytes": dest.stat().st_size,
                    "sha256": sha256_file(dest),
                }
            except Exception as exc:
                print(f"  still fetch retry: {exc}", flush=True)
        time.sleep(2.5)
    raise RuntimeError(f"timed out waiting for generated still ({aspect}) after {timeout_s}s")


def run_one_in_session(page, flow, guard, ns, mode: str, row_id: str, take: int, fault: str | None = None, extra: str | None = None) -> int:
    check_blackout_window()
    require(row_id in PROMPTS, f"unknown row_id {row_id}")
    require(take in (1, 2), "only takes 1 and 2 are allowed")
    tag = row_tag(row_id)

    if take == 2:
        require(bool(fault and len(fault) >= 10), "take 2 requires --fault naming the concrete take-1 fault")
        require((STATE / f"{tag}_t1.receipt.json").is_file(), "take 2 requires completed take 1 receipt")

    prompt = PROMPTS[row_id] + (f" {extra}" if extra else "")
    check_prompt_hygiene(row_id, prompt)
    prompt_sha = sha256_text(prompt)

    srcp, want_sha = REFS[row_id]
    require(srcp.is_file(), f"missing source ref {srcp}")
    require(sha256_file(srcp) == want_sha, f"source ref hash mismatch for {srcp.name}")

    intent_p = STATE / f"{tag}_t{take}.intent.json"
    create_p = STATE / f"{tag}_t{take}.create.json"
    receipt_p = STATE / f"{tag}_t{take}.receipt.json"
    out_png = STATE / f"{tag}_start_t{take}.png"

    if mode == "submit":
        for p in (intent_p, create_p, receipt_p, out_png):
            require(not p.exists(), f"existing trace/output {p.name}: no silent restart or overwrite")

    run_id = f"{JOB}_{tag}_t{take}_{'d' if mode == 'dryrun' else 's'}{time.strftime('%H%M%S', time.gmtime())}"
    stage = KIT / "upload" / run_id
    stage.mkdir(parents=True, exist_ok=True)
    dst = stage / f"{run_id}_ref1_{want_sha[:8]}{srcp.suffix.lower() or '.png'}"
    shutil.copyfile(srcp, dst)
    require(sha256_file(dst) == want_sha, f"staged ref hash mismatch for {dst.name}")
    ref_rec = {
        "slot": 1,
        "source": str(srcp),
        "upload_name": dst.name,
        "sha256": want_sha,
        "path": dst,
    }

    configure_image_mode = ns["configure_image_mode"]
    chip_count = ns["chip_count"]
    all_img_srcs = ns["all_img_srcs"]
    canonical_src = ns["canonical_src"]

    page.goto(f"{PROJECT_URL}/chat/new", wait_until="domcontentloaded", timeout=120_000)
    page.wait_for_timeout(2500)
    flow.dismiss_banners(page)

    pill_txt = configure_image_mode(page, "16:9")
    require(chip_count(page) == 0, f"chips present before attaching: {chip_count(page)}")
    attach_ref_file(page, ref_rec["path"], chip_count)
    require(page.locator("button", has_text=ref_rec["upload_name"]).count() <= 1, "duplicate upload name")
    require(chip_count(page) == 1, f"expected 1 chip, got {chip_count(page)}")

    ed = page.locator('[contenteditable="true"], textarea').first
    ed.click()
    page.wait_for_timeout(200)
    page.keyboard.insert_text(prompt)
    page.wait_for_timeout(500)
    require(
        re.sub(r"\s+", " ", ed.inner_text()).strip() == re.sub(r"\s+", " ", prompt).strip(),
        "typed prompt mismatch",
    )

    ent = guard._read_still_entitlement(page)
    require(ent["account_sha256"] == guard.REQUIRED_ACCOUNT_SHA256, "wrong Flow account")
    require(ent["ultra"] is True, "not Ultra entitlement")
    before = int(ent["balance"])

    guard._open_settings_trigger_if_needed(page)
    require(guard._overlay_state(page) == {"backdrops": 0, "settings": 1}, "obstructed settings popover")
    raw = page.evaluate(guard.STILL_EVIDENCE_JS, None)
    require(isinstance(raw, dict), "no live STILL_EVIDENCE_JS evidence")
    require(raw.get("host") == "flow.google.com", f"bad host {raw.get('host')}")
    require(raw.get("models") == ["Nano Banana 2.1"], f"bad models {raw.get('models')}")
    require(raw.get("outputs") == ["x1"], f"bad outputs {raw.get('outputs')}")
    require(raw.get("aspects") == ["16:9"], f"bad aspects {raw.get('aspects')}")
    require(raw.get("qualities") == ["High"], f"bad quality {raw.get('qualities')}")
    require(raw.get("prices") == ["Generating will use 0 credits"], f"NON-ZERO PRICE {raw.get('prices')}")
    require(raw.get("create_count") == 1, f"ambiguous Create {raw.get('create_count')}")
    acct = guard.verify_account_list(raw.get("accounts"))
    require(acct == ent["account_sha256"], "account drift")
    require(chip_count(page) == 1, "attachment count drift")

    ui = {k: raw[k] for k in ("host", "models", "outputs", "aspects", "qualities", "prices", "create_count")}
    ui.update(
        account_sha256=acct,
        ultra=True,
        balance_before=before,
        pill=pill_txt,
        entitlement_read_at=ent["read_at"],
    )
    armed_png = STATE / f"armed_{run_id}.png"
    page.screenshot(path=str(armed_png))
    shutil.copy2(armed_png, NAS_OUT / armed_png.name)
    print(f"ARMED {row_id} t{take} {json.dumps(ui)}", flush=True)

    if mode == "dryrun":
        page.goto(PROJECT_URL, wait_until="domcontentloaded", timeout=120_000)
        print(f"DRYRUN OK {row_id} t{take}: all guards passed; no Create clicked", flush=True)
        return 0

    require(time.monotonic() - ent["monotonic"] <= 30.0, "stale entitlement read")
    final = page.evaluate(guard.STILL_EVIDENCE_JS, raw)
    require(isinstance(final, dict) and final.get("ready") is True, f"UI drift {final}")
    target = guard._extract_trusted_click_target(final.get("target"))
    require(target is not None, "no Create target")

    before_srcs = all_img_srcs(page)
    intent = {
        "job": JOB,
        "parent_job": PARENT_JOB,
        "film": "HOS:011",
        "maker": "gemini",
        "row_id": row_id,
        "take": take,
        "fault_for_take2": fault,
        "extra_fix": extra,
        "prompt": prompt,
        "prompt_sha256": prompt_sha,
        "attachments": [{k: ref_rec[k] for k in ("slot", "source", "upload_name", "sha256")}],
        "ui": ui,
        "project": PROJECT_URL,
        "at_utc": guard.now_iso(),
    }
    create_rec = {"ui": ui, "target": list(target), "at_utc": guard.now_iso()}
    write_excl(intent_p, intent)
    write_excl(create_p, create_rec)
    shutil.copy2(intent_p, NAS_OUT / intent_p.name)
    shutil.copy2(create_p, NAS_OUT / create_p.name)

    t0 = time.time()
    page.mouse.click(*target)
    print(f"CLICKED Create {row_id} t{take} (balance_before={before})", flush=True)

    dl = download_generated_still(page, out_png, before_srcs, canonical_src, "16:9", timeout_s=180)
    after = int(guard._read_still_entitlement(page)["balance"])
    debited = before - after

    if dl.get("status") == "FAILED_POLICY":
        rec = {
            **intent,
            "status": "FAILED_POLICY",
            "error": dl.get("error"),
            "chat_url": page.url.split("?")[0],
            "balance_before": before,
            "balance_after": after,
            "credits_debited": debited,
            "elapsed_s": round(time.time() - t0, 1),
            "completed_at_utc": guard.now_iso(),
        }
        write_excl(receipt_p, rec)
        shutil.copy2(receipt_p, NAS_OUT / receipt_p.name)
        require(debited == 0, f"STOP debited {debited} credits")
        print(f"POLICY REFUSAL {row_id} t{take}: {dl.get('error')} (debit=0)", flush=True)
        return 2

    nas_png = NAS_OUT / out_png.name
    shutil.copy2(out_png, nas_png)
    require(sha256_file(nas_png) == dl["sha256"], "NAS copy sha256 mismatch")

    rec = {
        **intent,
        "status": "OK",
        "chat_url": page.url.split("?")[0],
        "output_path": str(nas_png),
        "local_output_path": str(out_png),
        "output_sha256": dl["sha256"],
        "output_bytes": dl["bytes"],
        "output_dimensions": [dl["width"], dl["height"]],
        "provider_src": dl["provider_src"],
        "balance_before": before,
        "balance_after": after,
        "credits_debited": debited,
        "elapsed_s": round(time.time() - t0, 1),
        "visual_review": "PENDING_INDEPENDENT_REVIEW",
        "completed_at_utc": guard.now_iso(),
    }
    write_excl(receipt_p, rec)
    shutil.copy2(receipt_p, NAS_OUT / receipt_p.name)
    require(debited == 0, f"STOP debited {debited} credits")
    print(f"STILL OK {row_id} t{take} {dl['width']}x{dl['height']} sha={dl['sha256']} debit=0 path={nas_png}", flush=True)
    return 0


def build_sheets_and_checksums() -> int:
    sheets_dir = NAS_OUT / "sheets"
    sheets_dir.mkdir(parents=True, exist_ok=True)
    panels: list[tuple[str, Image.Image]] = []
    manifest_rows = []
    total_debited = 0

    for rid in ROW_ORDER:
        tag = row_tag(rid)
        rec_p = NAS_OUT / f"{tag}_t1.receipt.json"
        if not rec_p.is_file():
            raise RuntimeError(f"Missing receipt for {rid}: {rec_p}")
        rec = json.loads(rec_p.read_text())
        total_debited += int(rec.get("credits_debited") or 0)
        still_p = NAS_OUT / f"{tag}_start_t1.png"
        require(still_p.is_file(), f"Missing still {still_p}")
        srcp, want_sha = REFS[rid]
        ref_im = Image.open(srcp).convert("RGB").resize((960, 540), Image.Resampling.LANCZOS)
        gen_im = Image.open(still_p).convert("RGB").resize((960, 540), Image.Resampling.LANCZOS)

        comp = Image.new("RGB", (1920, 580), (20, 20, 24))
        draw = ImageDraw.Draw(comp)
        comp.paste(ref_im, (0, 40))
        comp.paste(gen_im, (960, 40))
        draw.text((16, 12), f"{rid} REF ({srcp.name}, sha {want_sha[:10]})", fill=(235, 225, 200))
        draw.text((976, 12), f"{rid} NEW t1 ({still_p.name}, sha {rec['output_sha256'][:10]}, 0 cr)", fill=(180, 245, 190))
        comp_path = sheets_dir / f"compare_{tag}_ref_vs_t1.jpg"
        comp.save(comp_path, format="JPEG", quality=92)
        rec["compare_sheet"] = {
            "path": f"NAS:studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J7016_opening_stills_v01/sheets/{comp_path.name}",
            "sha256": sha256_file(comp_path),
            "bytes": comp_path.stat().st_size,
        }
        manifest_rows.append(rec)
        panels.append((f"{rid} ({rec['output_sha256'][:8]})", gen_im.resize((640, 360), Image.Resampling.LANCZOS)))

    # Overview contact sheet (4 cols x 2 rows)
    cols, rows = 4, 2
    pw, ph, hdr = 640, 360, 34
    grid = Image.new("RGB", (cols * pw, rows * (ph + hdr)), (18, 18, 22))
    gdraw = ImageDraw.Draw(grid)
    for idx, (label, pim) in enumerate(panels):
        c, r = idx % cols, idx // cols
        x, y = c * pw, r * (ph + hdr)
        gdraw.text((x + 12, y + 8), label, fill=(240, 235, 210))
        grid.paste(pim, (x, y + hdr))
    overview_p = sheets_dir / "sheet_j7016_7stills_t1.jpg"
    grid.save(overview_p, format="JPEG", quality=92)

    manifest = {
        "job": JOB,
        "parent_job": PARENT_JOB,
        "film": "HOS:011",
        "step": "opening_stills_route_b_v01",
        "ruling": "orbit-with-ben:jobs/reviews/J5678/CHIEF_RULING.md",
        "scope": "02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5678_retime_v02/MISSING_OPENING_FOOTAGE_SCOPE_v01.md",
        "maker": "gemini",
        "built_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "total_credits_debited": total_debited,
        "cash_gbp": 0,
        "overview_sheet": {
            "path": f"NAS:studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J7016_opening_stills_v01/sheets/{overview_p.name}",
            "sha256": sha256_file(overview_p),
            "bytes": overview_p.stat().st_size,
        },
        "rows": manifest_rows,
    }
    manifest_p = NAS_OUT / "J7016_OPENING_STILLS_MANIFEST_v01.json"
    manifest_p.write_text(json.dumps(manifest, indent=2) + "\n")

    # Write SHA256SUMS.txt covering all non-AppleDouble files in NAS_OUT and sheets/
    sum_lines = []
    for rel in sorted(
        [p.relative_to(NAS_OUT) for p in NAS_OUT.rglob("*") if p.is_file() and not p.name.startswith("._") and p.name != "SHA256SUMS.txt"]
    ):
        digest = sha256_file(NAS_OUT / rel)
        sum_lines.append(f"{digest}  {rel.as_posix()}")
    (NAS_OUT / "SHA256SUMS.txt").write_text("\n".join(sum_lines) + "\n")
    print(f"SHEETS + MANIFEST + SHA256SUMS OK ({len(sum_lines)} files, total_credits={total_debited})")
    return 0


def main() -> int:
    require(len(sys.argv) >= 2, "usage: run_j7016_stills.py offline-check|dryrun|submit|submit-all|sheets ...")
    cmd = sys.argv[1]
    if cmd == "offline-check":
        return offline_check()
    if cmd == "sheets":
        return build_sheets_and_checksums()

    check_blackout_window()
    cdp_tabs, flow, guard, ns = load_flow_runtime()
    NAS_OUT.mkdir(parents=True, exist_ok=True)
    STATE.mkdir(parents=True, exist_ok=True)
    LOCK_9222.parent.mkdir(parents=True, exist_ok=True)

    with LOCK_9222.open("w") as lock_fh:
        try:
            fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError("GUARD STOP: studio-9222.lock is held by another Flow job")
        try:
            with guard.SharedFlowAccounting() as acc:
                snap = acc.snapshot()
                require(not snap["pending"], "pending Create in shared Flow ledger")
                require(snap["unposted"] == 0, "unposted charges in shared Flow ledger")

                with sync_playwright() as pw:
                    br = pw.chromium.connect_over_cdp(os.environ.get("ORBIT_FLOW_CDP", "http://127.0.0.1:9222"))
                    page = cdp_tabs.reuse_page(br.contexts[0], "flow.google.com")

                    if cmd == "submit-all":
                        for rid in ROW_ORDER:
                            tag = row_tag(rid)
                            if (STATE / f"{tag}_t1.receipt.json").is_file() and (NAS_OUT / f"{tag}_start_t1.png").is_file():
                                print(f"SKIP {rid} t1 (already completed)", flush=True)
                                continue
                            rc = run_one_in_session(page, flow, guard, ns, "submit", rid, 1)
                            if rc != 0:
                                return rc
                        return build_sheets_and_checksums()

                    require(len(sys.argv) >= 4, "usage: dryrun|submit <row_id> <take 1|2> [--fault '...'] [--extra '...']")
                    row_id = sys.argv[2]
                    take = int(sys.argv[3])
                    fault = None
                    extra = None
                    i = 4
                    while i < len(sys.argv):
                        if sys.argv[i] == "--fault":
                            fault = sys.argv[i + 1].strip()
                            i += 2
                        elif sys.argv[i] == "--extra":
                            extra = sys.argv[i + 1].strip()
                            i += 2
                        else:
                            raise RuntimeError(f"unknown arg {sys.argv[i]}")
                    return run_one_in_session(page, flow, guard, ns, cmd, row_id, take, fault=fault, extra=extra)
        finally:
            fcntl.flock(lock_fh.fileno(), fcntl.LOCK_UN)


if __name__ == "__main__":
    raise SystemExit(main())
