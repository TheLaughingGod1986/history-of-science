#!/usr/bin/env python3
"""Mint HOS 137 long thumbnail Plate C v03 (SAVED BY / MOULD) at 0 Flow credits (J6361).

Preserves all J6233/J6234 originals untouched.
Flow Image, Nano Banana 2.1, 16:9, x1, High. Create runs only when the live
page shows "Generating will use 0 credits" and the shared Flow writer lock is
held. Lettering is added later by `_compose_hos_137_thumbs_v03.py`.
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
LOG_PATH = HERE / "FLOW_MINT_LOG_J6361_v03.json"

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

LOOK_C = (
    "Warm 1928 London hospital bacteriology laboratory period palette. Golden morning sunlight from the right "
    "falling across a warm wooden laboratory bench; softly darkened warm brown shadowed plaster wall and dark wooden "
    "shelf in the upper left. Painted 3D cartoon in the exact History of Science style, not a photograph, not a "
    "diagram, not a flat graphic. No saturation push."
)

CONCEPT_C = {
    "stem": "hos_137_thumb_C_saved_by_mould_plate05",
    "hook": "SAVED BY / MOULD",
    "prompt": still_tool.still_prompt(
        LOOK_C,
        "Hero composition on the right two-thirds of the frame, whole and uncovered with generous margin on every "
        "side: one giant oversized round shallow clear glass Petri dish, seen from a gentle three-quarter angle above, "
        "resting flat on a warm sunlit wooden laboratory bench, its entire circular glass rim fully visible inside the "
        "frame and never touching any edge. Inside the dish a thin pale amber agar layer carries many small warm "
        "golden-cream bacterial colonies scattered across the plate; off-centre sits one distinct fuzzy velvety "
        "blue-green Penicillium mould colony, and around the mould a wide luminous crystal-clear empty ring where no "
        "bacterial colonies grow, the clear halo glowing softly and contrasting clearly against the golden-cream "
        "colonies outside it. There is NO lid and no second dish anywhere: only this one open dish. The right edge of the "
        "dish stays well inside the frame with plain wooden bench visible to its right. Warm golden "
        "sunlight glints on the glass rim. Keep the extreme bottom-right corner calm dark shaded wood, clear of the "
        "dish and of any object, for the YouTube duration badge. "
        "Lower left: the Explorer from the attached character reference, small, only about a third of the frame height, "
        "his whole figure fully in frame from the top of his head down to both boots standing on the floorboards, with "
        "visible floor below his boots and space above his head, wearing his teal coat, round gold glasses, waistcoat and "
        "leather satchel, leaning in from the lower-left looking right in wide-eyed wonder at the glowing Petri dish. "
        "He stays strictly in the lower-left third, never overlapping the dish or the upper left. "
        "Upper left: the top-left half of the frame above the Explorer is a calm, plain, softly darkened warm brown "
        "shadowed plaster wall forming a large clean empty dark band with no shelves, bottles, windows or lamps, leaving clear room for painted serif cover lettering later. "
        "No words, letters, numbers, labels, brand names, or signs anywhere in the picture.",
    ),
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
    for ref in STYLE_REFS:
        if not ref.is_file():
            raise SystemExit(f"missing style reference: {ref}")
    ASSETS.mkdir(parents=True, exist_ok=True)
    log = json.loads(LOG_PATH.read_text()) if LOG_PATH.exists() else {
        "film": "137",
        "job": "J6361",
        "engine": "Flow Image Nano Banana 2.1 16:9 x1 High via the open Flow tab",
        "price": "0 credits",
        "styleRefs": [str(ref.relative_to(REPO)) for ref in STYLE_REFS],
        "plates": {},
    }

    from playwright.sync_api import sync_playwright

    cfg = CONCEPT_C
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

            print(f"\n=== Concept C credits_before={before} ===", flush=True)
            t0 = time.time()

            row = guard.Row(
                index=0,
                row_id="J6361-thumb-C-v03",
                part=0,
                plate_id="thumb_C",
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
                    reservation="J6361",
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
                raise SystemExit(f"STOP still C v03 spent {used} Flow credits")
            im = Image.open(png_dest).convert("RGB")
            if im.size != (1280, 720):
                im = im.resize((1280, 720), Image.Resampling.LANCZOS)
            im.save(jpg_dest, "JPEG", quality=94, optimize=True, subsampling=1)
            log["plates"][cfg["stem"].rsplit("_",1)[1]] = {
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

    print("PLATE C v03 MINTED AT 0 FLOW CREDITS", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
