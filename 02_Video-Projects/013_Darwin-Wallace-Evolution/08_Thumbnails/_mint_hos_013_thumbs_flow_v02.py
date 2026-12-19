#!/usr/bin/env python3
"""Mint HOS 013 long thumbnail plates A v02 (smaller Explorer) and C v02 (locked drawer) at 0 Flow credits (J6389).

Guarded J6361 v03 Flow driver (no clearing outside /project/, fresh project per mint). v01 plates untouched.
Usage: python3 _mint_hos_013_thumbs_flow_v02.py A|C
Flow Image, Nano Banana 2.1, 16:9, x1, High. Create runs only when the live
page shows "Generating will use 0 credits" and the shared Flow writer lock is
held. Lettering is added later by `_compose_hos_013_thumbs_v02.py`.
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
ASSETS = HERE / "_assets_v02"
LOG_PATH = HERE / "FLOW_MINT_LOG_J6389_v02.json"
NAS_V01 = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/08_Thumbnails/_assets_v01")

sys.path.insert(0, str(REPO / "04_Audio/tools"))
sys.path.insert(0, str(REPO / "02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project"))
sys.path.insert(0, str(REPO / "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project"))

import _flow_still_v01 as still_tool  # noqa: E402
import _mint_flow_v01_pass1 as guard  # noqa: E402
import orbit_flow_veo_ui as flow  # noqa: E402

LOOK_STUDY = (
    "Warm Victorian Down House naturalist study period palette. Golden amber candlelight and sunlit window "
    "glow on the right, softly darkened warm brown mahogany bookcase and shadow wall in the upper left. "
    "Painted 3D cartoon in the exact History of Science style, not a photograph, not a diagram, not a flat graphic. "
    "No saturation push."
)

EXPLORER_REF = REPO / "01_Character/05_Generation-References/hos-explorer-reference-v01.jpg"
HOUSE_REF = REPO / "00_Brand/Channel-Setup/style/long/001_how_did_we_discover_germs.jpg"

CONCEPTS = {
    "A": {
        "stem": "hos_013_thumb_A_break_the_seal_plate02",
        "hook": "BREAK / THE SEAL?",
        "refs": [NAS_V01 / "hos_013_thumb_A_break_the_seal_plate01.jpg", EXPLORER_REF],
        "prompt": still_tool.still_prompt(
            LOOK_STUDY,
            "Recreate the first attached picture, the candlelit Victorian study with the giant cream parchment packet "
            "tied with hemp twine and the big blank crimson wax seal on the dark oak desk, the brass magnifying glass and "
            "globe on the right, the bookcases and candles, keeping the same camera, the same packet size and position, "
            "the same light and colours. ONE CHANGE ONLY: the Explorer (the boy from the second attached character "
            "reference, teal coat, round gold glasses, waistcoat, leather satchel) is now noticeably smaller, about half "
            "the frame height, his whole figure in frame from the top of his hair down to both boots standing on the "
            "floorboards, with visible floor below his boots; the top of his hair sits just below the middle of the "
            "frame. He stands in the lower-left corner, well to the left of the packet with a clear gap of dark study "
            "between him and the packet's left edge, looking right in wide-eyed wonder at the packet. "
            "Upper left stays a calm, softly darkened bookcase and wall forming a clean empty dark band for lettering. "
            "Keep the extreme bottom-right corner calm dark shaded oak desk for the YouTube duration badge. "
            "No words, letters, numbers, stamps, postmarks, dates, handwriting, or signs anywhere in the picture.",
        ),
    },
    "C": {
        "stem": "hos_013_thumb_C_dont_open_it_plate01",
        "hook": "DON'T / OPEN IT",
        "refs": [HOUSE_REF, EXPLORER_REF],
        "prompt": still_tool.still_prompt(
            LOOK_STUDY,
            "Hero composition on the right two-thirds of the frame, whole and uncovered with margin on every side: the "
            "front of a richly carved Victorian mahogany study desk with one wide drawer FIRMLY SHUT. A heavy antique "
            "brass hasp is fixed across the closed drawer front and a giant gleaming antique brass padlock hangs LOCKED "
            "through the hasp's staple, its shackle closed, catching bright warm candle rim-light; no key anywhere. "
            "Lying on top of the desk directly above the locked drawer sits one thick sealed bundle of folded cream "
            "parchment manuscript pages, tied tightly with a faded crimson silk ribbon in a neat bow and closed with a "
            "small blank dark-red wax seal; the bundle's paper is completely blank on the outside, no writing at all. "
            "No tree, no plant, no leaves, no open book, no notebook drawings anywhere. A brass candlestick glows behind "
            "the bundle on the right. Keep the extreme bottom-right corner calm dark shaded mahogany, clear of the "
            "padlock and of any object, for the YouTube duration badge. "
            "Lower left: the Explorer from the attached character reference, small, about half the frame height, his "
            "whole figure fully in frame from the top of his head down to both boots standing on the floorboards, with "
            "visible floor below his boots, teal coat, round gold glasses, waistcoat and leather satchel, peering in from "
            "the lower-left looking right in wide-eyed suspense at the locked drawer and the sealed bundle. He stays "
            "strictly in the lower-left third, never overlapping the desk, padlock or upper left. "
            "Upper left: calm, softly darkened warm brown shadowed study bookcase and dark wall forming a clean, empty "
            "dark band with no bright lamps or windows, leaving clear room for painted serif cover lettering later. "
            "No words, letters, numbers, dates, handwriting, labels, or signs anywhere in the picture.",
        ),
    },
    "C2": {
        "stem": "hos_013_thumb_C_dont_open_it_plate02",
        "hook": "DON'T / OPEN IT",
        "refs": [HERE / "_assets_v02" / "hos_013_thumb_A_break_the_seal_plate02.jpg", EXPLORER_REF],
        "prompt": still_tool.still_prompt(
            LOOK_STUDY,
            "Use the first attached picture for the room, the camera, the painted 3D cartoon rendering, the candlelight "
            "and the Explorer: keep the same dark candlelit study with the dark bookcases filling the upper left, and keep "
            "the Explorer (the boy from the second attached reference, teal coat, round gold glasses, waistcoat, leather "
            "satchel) exactly as small and exactly where he stands in the first picture, about half the frame height, the "
            "top of his hair just below the middle of the frame, whole figure from hair to both boots on the floorboards "
            "in the lower-left corner, now looking right in wide-eyed suspense. "
            "REPLACE the packet, the magnifying glass and the globe with this hero on the right two-thirds: the front of "
            "the dark carved oak desk with one wide drawer FIRMLY SHUT, facing the camera. A heavy antique brass hasp is "
            "fixed across the closed drawer front and a giant gleaming antique brass padlock hangs LOCKED through the "
            "hasp's staple, shackle closed, catching warm candle rim-light; no key anywhere. On the desk top directly "
            "above the locked drawer lies one thick sealed bundle of folded cream parchment pages tied tightly with a "
            "faded crimson ribbon in a neat bow, closed with a small blank dark-red wax seal; completely blank paper, no "
            "writing. Candles glow behind it. No tree, no plant, no leaves, no open book or notebook anywhere. "
            "There is a clear gap of dark study between the Explorer and the desk. "
            "Keep the upper left a calm, softly darkened bookcase and wall forming a clean empty dark band for lettering, "
            "and keep the extreme bottom-right corner calm dark shaded wood for the YouTube duration badge. "
            "No words, letters, numbers, dates, handwriting, labels, or signs anywhere in the picture.",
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
    """Clear prior ingredient chips without clicking 'Remove command' (which exits /image).

    J6361 guard: the Dec-2026 Flow home page lists projects with 'delete' icon buttons in the lower half; the v02
    matcher opened ten 'Delete project' dialogs there (all cancelled, nothing deleted). Only run inside a project
    editor, never match the word delete, and refuse if any dialog is open.
    """
    if "/project/" not in page.url:
        raise RuntimeError(f"STOP refusing to clear attachments outside a Flow project editor: {page.url}")
    for _ in range(10):
        if page.locator("mat-dialog-container").count():
            page.keyboard.press("Escape")
            raise RuntimeError("STOP a Flow dialog is open during attachment clearing (escaped)")
        removed = page.evaluate(
            """() => {
              const h = window.innerHeight || 900;
              const btns = [...document.querySelectorAll('button')].filter(b => {
                const aria = (b.getAttribute('aria-label') || '').trim();
                if (/remove command/i.test(aria)) return false;
                const t = ((b.innerText || '') + ' ' + aria).trim();
                const r = b.getBoundingClientRect();
                return r.y > h * 0.45 && r.width > 10 && r.height > 10 && r.width < 48 &&
                  (/close|clear|remove/i.test(t) && !/delete|project/i.test(t) || t === '×' || t === 'x');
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
    arm = sys.argv[1]
    cfg = CONCEPTS[arm]
    for ref in cfg["refs"]:
        if not ref.is_file():
            raise SystemExit(f"missing style reference: {ref}")
    ASSETS.mkdir(parents=True, exist_ok=True)
    log = json.loads(LOG_PATH.read_text()) if LOG_PATH.exists() else {
        "film": "013",
        "job": "J6389",
        "engine": "Flow Image Nano Banana 2.1 16:9 x1 High via the open Flow tab",
        "price": "0 credits",
        "styleRefs": {},
        "plates": {},
    }

    from playwright.sync_api import sync_playwright

    log["styleRefs"][arm] = [str(r) for r in cfg["refs"]]
    png_dest = ASSETS / f"{cfg['stem']}.png"
    jpg_dest = ASSETS / f"{cfg['stem']}.jpg"
    evidence_path = ASSETS / f"{cfg['stem']}.create.json"
    if evidence_path.exists():
        raise SystemExit(f"STOP immutable create evidence already exists: {evidence_path}")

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
            if "/project/" in page.url:  # always start a fresh empty project (no leftover ingredient chips)
                page.goto(flow.FLOW_HOME, wait_until="domcontentloaded", timeout=120_000)
                page.wait_for_timeout(3000)
                flow.dismiss_banners(page)
            if "/project/" not in page.url:
                newp = page.get_by_role("button", name="New project")
                if newp.count() < 1:
                    newp = page.locator("button", has_text="New project")
                if newp.count() < 1:
                    raise SystemExit("STOP Flow home has no New project button")
                newp.first.click()
                page.wait_for_url("**/project/**", timeout=60_000)
                page.wait_for_timeout(2500)
                flow.dismiss_banners(page)
            print(f"PROJECT {page.url}", flush=True)
            before = guard.read_live_balance(page)
            print(f"GATE credits={before} liability={state['liability']}", flush=True)
            log["creditsStart"] = before
            log["liability"] = state["liability"]

            print(f"\n=== Concept {arm} credits_before={before} ===", flush=True)
            t0 = time.time()

            row = guard.Row(
                index=0,
                row_id=f"J6389-thumb-{arm}-v02",
                part=0,
                plate_id=f"thumb_{arm}",
                board="08_Thumbnails",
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
                    reservation="J6389",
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
                style_refs=cfg["refs"],
                media_root=ASSETS,
                replace_prompt=False,
                exact_ref_count=True,
            )
            after = guard.read_live_balance(page)
            used = max(0, before - after)
            elapsed = round(time.time() - t0, 1)
            print(f"  credits_after={after} used={used} elapsed={elapsed}s", flush=True)
            if used > 0:
                raise SystemExit(f"STOP still {arm} v02 spent {used} Flow credits")
            im = Image.open(png_dest).convert("RGB")
            if im.size != (1280, 720):
                im = im.resize((1280, 720), Image.Resampling.LANCZOS)
            im.save(jpg_dest, "JPEG", quality=94, optimize=True, subsampling=1)
            log["plates"][arm] = {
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

    print(f"PLATE {arm} v02 MINTED AT 0 FLOW CREDITS", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
