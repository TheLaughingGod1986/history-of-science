#!/usr/bin/env python3
"""Mint HOS 137 long thumbnail plates A and B at 0 Flow credits (J6233).

Flow Image, Nano Banana 2.1, 16:9, x1, High. Create runs only when the live
page shows "Generating will use 0 credits" and the shared Flow writer lock is
held. Lettering is added later by `_compose_hos_137_thumbs_v01.py`.
No Vertex, no video, no cash.
"""
from __future__ import annotations

import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
FILM = HERE.parent
REPO = FILM.parents[1]
ASSETS = HERE / "_assets_v01"
LOG_PATH = HERE / "FLOW_MINT_LOG_J6233_v01.json"

sys.path.insert(0, str(REPO / "04_Audio/tools"))
sys.path.insert(0, str(REPO / "02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project"))
sys.path.insert(0, str(REPO / "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project"))

import _flow_still_v01 as still_tool  # noqa: E402
import _mint_flow_v01_pass1 as guard  # noqa: E402
import orbit_flow_veo_ui as flow  # noqa: E402

STYLE_REFS = [
    REPO / "00_Brand/Channel-Setup/style/long/001_how_did_we_discover_germs.jpg",
    REPO / "01_Character/05_Generation-References/hos-explorer-reference-v01.jpg",
]

LOOK_A = (
    "Warm sunlit vintage laboratory period palette. Golden-hour amber window light on the right, "
    "deep softly shaded dark walnut bookshelves in the upper left. Painted 3D cartoon in the exact "
    "History of Science style, not a photograph, not a diagram, not a flat graphic. No saturation push."
)

LOOK_B = (
    "Warm 1956 Buffalo electronics laboratory period palette. Golden amber workbench lamp light on the right, "
    "softly darkened warm shadow wall and shelves in the upper left. Painted 3D cartoon in the exact "
    "History of Science style, not a photograph, not a diagram, not a flat graphic. No saturation push."
)

CONCEPTS = {
    "A": {
        "stem": "hos_137_thumb_A_nearly_trashed_plate01",
        "hook": "NEARLY TRASHED",
        "prompt": still_tool.still_prompt(
            LOOK_A,
            "Hero composition occupying the right two-thirds of the frame, whole and uncovered: on the edge of a "
            "warm sunlit antique wooden laboratory workbench sits one giant luminous round glass flask fractured "
            "into a glowing golden spiderweb of intact cracks (holding its round shape without shattering), "
            "teetering dramatically at the brass rim of an open woven wooden laboratory wastebasket. Right beside "
            "the flask on the bench edge sit a clear glass Petri dish containing a fuzzy blue-green mould spot "
            "ringed by a bright clear halo, and a crisp blank canary-yellow square paper note curling over the "
            "brass wastebasket rim. Keep the extreme bottom-right corner calm dark shaded wood, clear of any key "
            "object, for the YouTube duration badge. "
            "Lower left: the Explorer from the attached character reference, small, about a third of the frame "
            "height, wearing his teal coat, round gold glasses, waistcoat and leather satchel, peeking eagerly "
            "over the lower-left edge of the wooden bench and looking right in wonder at the glowing cracked flask "
            "and wastebasket. He stays strictly in the lower-left third, never overlapping the hero or upper left. "
            "Upper left: deep dark shaded wooden bookshelves and heavy dark drapery forming a clean, calm, empty "
            "band with no bright objects or lamps, leaving room for painted serif cover lettering later. "
            "The canary-yellow note is completely blank paper. No words, letters, numbers, labels, or signs anywhere.",
        ),
    },
    "B": {
        "stem": "hos_137_thumb_B_wrong_resistor_plate01",
        "hook": "WRONG RESISTOR",
        "prompt": still_tool.still_prompt(
            LOOK_B,
            "Hero macro composition occupying the right two-thirds of the frame, whole and uncovered: on a warm "
            "1956 Buffalo wooden electronics workbench, one giant oversized glossy ceramic resistor (warm cream "
            "body with vivid brown, black, green, and gold colour bands and shiny silver wire leads) is plugged "
            "prominently into a warm brass-and-bakelite vintage transistor circuit board. Right behind and beside "
            "it sits a vintage round glowing dark-green glass oscilloscope cathode-ray tube displaying one crisp, "
            "bright golden heartbeat spike trace across the screen, with plain unmarked bakelite knobs and zero "
            "dial text or numbers. Warm golden desk-lamp highlights glint off the brass and resistor. Keep the "
            "extreme bottom-right corner calm dark shaded wood, clear of any key object, for the duration badge. "
            "Lower left: the Explorer from the attached character reference, small, about a third of the frame "
            "height, wearing his teal coat, round gold glasses, waistcoat and leather satchel, leaning in at the "
            "lower-left edge looking right in wonder at the giant colour-banded resistor and glowing heartbeat trace. "
            "He stays strictly in the lower-left third, never overlapping the hero or upper left. "
            "Upper left: calm, softly darkened warm brown shadowed laboratory wall and dark wooden shelf forming a "
            "clean empty band with no bright objects or clutter, leaving room for painted serif lettering later. "
            "No words, letters, numbers, scale markings, ohm symbols, or signs anywhere in the picture.",
        ),
    },
}


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ensure_direct_image_mode(page) -> None:
    """Switch Flow's Dec-2026 chat prompt bar into /image direct prompting if needed."""
    if still_tool.prompt_pill_text(page):
        return
    ed = page.locator('[contenteditable="true"], textarea').first
    ed.click()
    page.wait_for_timeout(200)
    page.keyboard.type("/")
    page.wait_for_timeout(600)
    opt = page.locator('[role="option"]', has_text="/image")
    if opt.count() < 1:
        raise RuntimeError("Flow /image direct-prompting option not found")
    opt.first.click()
    page.wait_for_timeout(700)
    if not still_tool.prompt_pill_text(page):
        raise RuntimeError("Flow Settings trigger pill still missing after selecting /image")


def select_image_16x9_slash(page) -> str:
    """Configure Flow /image mode for exact 16:9, x1, High (supports Dec-2026 /image UI)."""
    import re
    ensure_direct_image_mode(page)
    flow._open_prompt_settings_pill(page)
    page.wait_for_timeout(500)
    image = page.get_by_role("radio", name=re.compile(r"^(image )?Image$"))
    if image.count() == 1:
        image.click()
        page.wait_for_timeout(300)
    trigger = page.locator('button[aria-label^="Aspect ratio:"]')
    if trigger.count() != 1:
        raise RuntimeError("unknown or ambiguous Flow aspect dropdown")
    if "16:9" not in (trigger.get_attribute("aria-label") or ""):
        trigger.click()
        option = page.get_by_role("menuitemradio", name="16:9 Widescreen", exact=True)
        if option.count() != 1:
            raise RuntimeError("unknown or ambiguous Flow 16:9 option")
        option.click()
    for name in ("x1", "High"):
        radio = page.get_by_role("radio", name=name, exact=True)
        if radio.count() != 1:
            raise RuntimeError(f"unknown or ambiguous Flow {name} control")
        if radio.get_attribute("aria-checked") != "true":
            radio.click()
    controls = page.evaluate(still_tool.STILL_SETTINGS_JS)
    if controls != {"aspects": ["16:9"], "outputs": ["x1"], "qualities": ["High"]}:
        raise RuntimeError(f"Flow exact 16:9, x1 and High readback failed: {controls}")
    page.keyboard.press("Escape")
    page.wait_for_timeout(200)
    pill = still_tool.prompt_pill_text(page)
    if not still_tool._pill_is_image_wide(pill):
        raise RuntimeError(f"Flow Image 16:9 pill readback failed: {pill!r}")
    return pill


def strict_prompt_chip_count(page) -> int:
    """Count only actual prompt-bar Ingredient image chips (ignore bottom-left profile avatar)."""
    return int(page.evaluate(
        """() => [...document.querySelectorAll('img')].filter(i => {
          const r = i.getBoundingClientRect();
          if (r.width < 24 || r.height < 24 || r.width > 160 || r.height > 160) return false;
          return /ingredient image/i.test(i.alt || '');
        }).length"""
    ) or 0)


def safe_clear_prompt_attachments(page) -> None:
    """Clear prior ingredient chips without clicking 'Remove command' (which exits /image)."""
    for _ in range(10):
        removed = page.evaluate(
            """() => {
              const h = window.innerHeight || 900;
              const btns = [...document.querySelectorAll('button')].filter(b => {
                const aria = (b.getAttribute('aria-label') || '').trim();
                if (/remove command/i.test(aria)) return false;
                const t = ((b.innerText || '') + ' ' + aria).trim();
                const r = b.getBoundingClientRect();
                return r.y > h * 0.45 && r.width > 10 && r.height > 10 && r.width < 48 &&
                  (/close|clear|remove|delete/i.test(t) || t === '×' || t === 'x');
              });
              if (!btns.length) return false;
              try { btns[0].click(); return true; } catch (e) { return false; }
            }"""
        )
        if not removed:
            break
        page.wait_for_timeout(250)
    ensure_direct_image_mode(page)


still_tool.select_image_16x9 = select_image_16x9_slash
still_tool.prompt_chip_count = strict_prompt_chip_count
still_tool.v02.ingredient_chip_count = strict_prompt_chip_count
still_tool.v02.clear_prompt_attachments = safe_clear_prompt_attachments


def clear_editor_text(page) -> None:
    box = flow.editor_box(page)
    if not box:
        return
    page.mouse.click(box["x"] + min(box["w"] - 40, 200), box["y"] + max(8, box["h"] / 2))
    page.wait_for_timeout(120)
    page.keyboard.press("Meta+A")
    page.keyboard.press("Backspace")
    page.keyboard.press("Control+A")
    page.keyboard.press("Backspace")
    page.wait_for_timeout(120)


def main() -> int:
    only = set(sys.argv[1:]) if len(sys.argv) > 1 else {"A", "B"}
    for ref in STYLE_REFS:
        if not ref.is_file():
            raise SystemExit(f"missing style reference: {ref}")
    ASSETS.mkdir(parents=True, exist_ok=True)
    log = json.loads(LOG_PATH.read_text()) if LOG_PATH.exists() else {
        "film": "137",
        "job": "J6233",
        "engine": "Flow Image Nano Banana 2.1 16:9 x1 High via the open Flow tab",
        "price": "0 credits",
        "styleRefs": [str(ref.relative_to(REPO)) for ref in STYLE_REFS],
        "plates": {},
    }

    from playwright.sync_api import sync_playwright

    with guard.SharedFlowAccounting() as accounting:
        state = accounting.snapshot()
        if state["pending"]:
            raise SystemExit("STOP shared Flow ledger has a pending charge")
        with sync_playwright() as pw:
            browser = pw.chromium.connect_over_cdp("http://127.0.0.1:9222")
            page = guard.open_flow_page(
                browser,
                flow.FLOW_HOME,
                lambda current, url: current.goto(url, wait_until="domcontentloaded", timeout=120_000),
            )
            flow.dismiss_banners(page)
            balance = guard.read_live_balance(page)
            print(f"GATE credits={balance} liability={state['liability']}", flush=True)
            log["creditsStart"] = log.get("creditsStart", balance)
            log["liability"] = state["liability"]

            for cid in ("A", "B"):
                if cid not in only:
                    continue
                cfg = CONCEPTS[cid]
                png_dest = ASSETS / f"{cfg['stem']}.png"
                jpg_dest = ASSETS / f"{cfg['stem']}.jpg"
                evidence_path = ASSETS / f"{cfg['stem']}.create.json"
                if evidence_path.exists():
                    raise SystemExit(f"STOP immutable create evidence already exists: {evidence_path}")
                before = guard.read_live_balance(page)
                print(f"\n=== Concept {cid} credits_before={before} ===", flush=True)
                t0 = time.time()

                row = guard.Row(
                    index=0,
                    row_id=f"J6233-thumb-{cid}",
                    part=0,
                    plate_id=f"thumb_{cid}",
                    board="08_Thumbnail",
                    quality="still",
                    flow_model="Nano Banana 2.1",
                    max_takes=1,
                    try1_credits=0,
                    flow_clip_s=0,
                    t_s=0.0,
                    t_end_s=0.0,
                    use_s=0.0,
                    explorer=True,
                    prompt=cfg["prompt"],
                    prompt_sha256=hashlib.sha256(cfg["prompt"].encode()).hexdigest(),
                    normalized_prompt_sha256=hashlib.sha256(" ".join(cfg["prompt"].split()).encode()).hexdigest(),
                )

                def create_guard(configured_page, row=row, evidence_path=evidence_path, known_balance=before):
                    guard._open_settings_trigger_if_needed(configured_page)
                    raw = configured_page.evaluate(guard.STILL_EVIDENCE_JS, None)
                    if isinstance(raw, dict):
                        safe = {
                            k: raw.get(k)
                            for k in (
                                "host",
                                "models",
                                "outputs",
                                "aspects",
                                "qualities",
                                "prices",
                                "balances",
                                "ultra",
                                "create_count",
                            )
                        }
                        print("STILL EVIDENCE " + json.dumps(safe), flush=True)
                    guard.guarded_still_create(
                        configured_page,
                        accounting,
                        reservation="J6233",
                        row=row,
                        evidence_path=evidence_path,
                        floor=0,
                        balance=known_balance,
                    )

                clear_editor_text(page)
                safe_clear_prompt_attachments(page)
                ensure_direct_image_mode(page)
                still_tool.make_still(
                    page,
                    cfg["prompt"],
                    png_dest,
                    timeout_s=300,
                    create_guard=create_guard,
                    style_refs=STYLE_REFS,
                    media_root=ASSETS,
                    replace_prompt=False,
                    exact_ref_count=True,
                )
                after = guard.read_live_balance(page)
                used = max(0, before - after)
                elapsed = round(time.time() - t0, 1)
                print(f"  credits_after={after} used={used} elapsed={elapsed}s", flush=True)
                if used > 0:
                    raise SystemExit(f"STOP still {cid} spent {used} Flow credits")
                im = Image.open(png_dest).convert("RGB")
                if im.size != (1280, 720):
                    im = im.resize((1280, 720), Image.Resampling.LANCZOS)
                im.save(jpg_dest, "JPEG", quality=94, optimize=True, subsampling=1)
                log["plates"][cid] = {
                    "hook": cfg["hook"],
                    "png": png_dest.name,
                    "jpg": jpg_dest.name,
                    "createEvidence": evidence_path.name,
                    "sha256_png": sha256(png_dest),
                    "sha256_jpg": sha256(jpg_dest),
                    "sha256_create_evidence": sha256(evidence_path),
                    "size": list(im.size),
                    "creditsBefore": before,
                    "creditsAfter": after,
                    "creditsUsed": used,
                    "elapsedSeconds": elapsed,
                    "mintedAt": now(),
                }
                log["creditsEnd"] = after
                log["totalCreditsUsed"] = sum(p.get("creditsUsed", 0) for p in log["plates"].values())
                LOG_PATH.write_text(json.dumps(log, indent=2) + "\n")

    print("ALL STILLS MINTED AT 0 FLOW CREDITS", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
