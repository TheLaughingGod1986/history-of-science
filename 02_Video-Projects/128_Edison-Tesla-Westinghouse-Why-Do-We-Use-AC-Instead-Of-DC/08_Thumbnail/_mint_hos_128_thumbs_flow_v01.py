#!/usr/bin/env python3
"""Mint HOS 128 long thumbnail plates A, B, C at 0 Flow credits (J6864).

Guarded Flow Image Nano Banana 2.1 driver (16:9, x1, High, fresh project per run,
no clearing outside /project/). Create runs ONLY when the live Flow page confirms
"Generating will use 0 credits" and the shared Flow writer lock is held.
Lettering is composited in Python by `_compose_hos_128_thumbs_v01.py`.
No Vertex, no video, no cash (£0, 0 Flow credits).

Usage:
  python3 _mint_hos_128_thumbs_flow_v01.py A [B C ...]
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
SCRATCH_ASSETS = Path("/Volumes/MiniWork/scratch/J6864-assets-v01")
LOG_PATH = HERE / "FLOW_MINT_LOG_J6864_v01.json"

sys.path.insert(0, str(REPO / "04_Audio/tools"))
sys.path.insert(0, str(REPO / "02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project"))
sys.path.insert(0, str(REPO / "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project"))

import _flow_still_v01 as still_tool  # noqa: E402
import _mint_flow_v01_pass1 as guard  # noqa: E402
import orbit_flow_veo_ui as flow  # noqa: E402

LOOK_WORKSHOP = (
    "Warm 1880s Victorian electrical workshop period palette. Golden amber candlelight and warm glowing filament "
    "light on the right, softly darkened warm brown brick-and-mahogany shelving and shadow wall in the upper left. "
    "Painted 3D cartoon in the exact History of Science house style, rich tactile brass, copper, oak, and warm "
    "rim light; not a photograph, not a diagram, not a flat graphic, not a split panel. No saturation push."
)

LOOK_NIAGARA = (
    "Warm 1895 twilight hydroelectric period palette. Rich golden twilight warmth and glowing turquoise waterfall "
    "mist on the right, softly darkened deep slate-brown evening cliff and dusk sky in the upper left. "
    "Painted 3D cartoon in the exact History of Science house style, painterly 3D depth, gleaming brass and carved "
    "limestone; not a photograph, not a diagram, not a flat graphic. No saturation push."
)

EXPLORER_REF = REPO / "01_Character/05_Generation-References/hos-explorer-reference-v01.jpg"
HOUSE_REF = REPO / "00_Brand/Channel-Setup/style/long/001_how_did_we_discover_germs.jpg"
HOUSE_REF_ATOM = REPO / "00_Brand/Channel-Setup/style/long/004_whats_really_inside_an_atom_A.jpg"

CONCEPTS = {
    "A": {
        "stem": "hos_128_thumb_A_wasted_as_heat_plate01",
        "hook": "WASTED AS / HEAT",
        "refs": [HOUSE_REF, EXPLORER_REF],
        "prompt": still_tool.still_prompt(
            LOOK_WORKSHOP,
            "One unified 3D painted scene (NOT a split screen, NOT two panels): hero object filling the right "
            "two-thirds of the frame, whole and uncovered with clean margin on every side. On a heavy dark 1882 "
            "Manhattan brick-and-oak trench workbench sits a GIANT cut-open underground iron conduit exposing massive, "
            "thick twin half-moon copper feeder cables glowing intensely warm amber-orange from wasted electrical heat, "
            "with shimmering orange heat haze and soft wisps of warm steam curling upward off the overheated copper. "
            "Rising cleanly behind and above the hot copper conduit in the softly lit evening window glow on the right, "
            "a gleaming antique brass transformer lifts a single thin radiant golden wire stretching out toward glowing "
            "1882 streetlamps. Keep the extreme bottom-right corner calm dark shaded wood and brickwork, clear of the "
            "hot cable, for the YouTube duration badge. "
            "Lower left: the Explorer from the second attached character reference (teal coat, round gold glasses, "
            "brown waistcoat, leather satchel), SMALL — about half the frame height, his whole figure fully in frame "
            "from the top of his hair down to both boots standing on the dark timber floorboards with visible floor "
            "below his boots, top of his hair sitting just below the vertical middle of the frame, holding his small "
            "brass compass, looking right in wide-eyed concern at the overheating thick copper cable, with a clear gap "
            "of dark workshop between him and the conduit. "
            "Upper left: calm, softly darkened shadowed brown workshop wall and dark shelves with NO bright lamps or "
            "windows, forming a clean empty dark band for painted serif cover lettering later. "
            "Zero words, letters, numbers, labels, gauges with digits, signs, or handwriting anywhere in the picture.",
        ),
    },
    "B": {
        "stem": "hos_128_thumb_B_22_miles_away_plate01",
        "hook": "22 MILES / AWAY",
        "refs": [HOUSE_REF, EXPLORER_REF],
        "prompt": still_tool.still_prompt(
            LOOK_NIAGARA,
            "Hero composition filling the right two-thirds of the frame, whole and uncovered: dramatic turquoise "
            "Niagara Falls cascading with sunlit mist beside a GIANT gleaming antique 1895 brass-and-copper cylindrical "
            "hydroelectric dynamo generator seated inside a carved limestone powerhouse cutaway on the right cliff. "
            "From the giant brass generator, crisp slender glowing golden power lines leap cleanly across tall wooden "
            "and iron transmission towers over dark rolling twilight hills toward a warm brightly lit golden city "
            "skyline sparkling in the far right distance. Keep the extreme bottom-right corner calm dark shaded "
            "limestone rock and shadowed water, clear of bright details, for the YouTube duration badge. "
            "Lower left: the Explorer from the second attached character reference (teal coat, round gold glasses, "
            "brown waistcoat, leather satchel), SMALL — about half the frame height, his whole figure fully in frame "
            "from the top of his hair down to both boots standing on a dark wooden observation walkway with visible "
            "planks below his boots, top of his hair sitting just below the vertical middle of the frame, holding a "
            "completely plain closed dark-blue notebook with zero text on its cover, looking right in wide-eyed awe "
            "at the giant brass generator and glowing lines, with a clear gap between him and the powerhouse. "
            "Upper left: calm, softly darkened deep twilight evening sky and shadowed cliff silhouette with NO bright "
            "lights, forming a clean empty dark band for painted serif cover lettering later. "
            "Zero words, letters, numbers, labels, signs, or writing anywhere in the picture.",
        ),
    },
    "C": {
        "stem": "hos_128_thumb_C_high_voltage_plate01",
        "hook": "HIGH / VOLTAGE",
        "refs": [HOUSE_REF_ATOM, EXPLORER_REF],
        "prompt": still_tool.still_prompt(
            LOOK_WORKSHOP,
            "Classic History of Science hero-object composition on the right two-thirds of the frame, whole and "
            "uncovered with clean margin on every side: resting monumentally on a polished dark oak Victorian laboratory "
            "workbench sits ONE GIANT 1886 antique closed-core ring transformer — a heavy dark iron torus ring tightly "
            "wound on both opposite sides with thick gleaming polished copper wire coils and ornate turned-brass "
            "binding posts on top. A vivid, crisp warm golden-white and luminous pale-blue electric arc leaps cleanly "
            "between the top brass terminals, casting dramatic golden rim light across the coils and illuminating "
            "softly blurred vintage glass Edison filament bulbs on warm mahogany shelves in the Victorian laboratory "
            "background. Keep the extreme bottom-right corner calm dark shaded polished oak desk, clear of the coils, "
            "for the YouTube duration badge. "
            "Lower left: the Explorer from the second attached character reference (teal coat, round gold glasses, "
            "brown waistcoat, leather satchel), SMALL — about half the frame height, his whole figure fully in frame "
            "from the top of his hair down to both boots standing on the dark wooden floorboards with visible floor "
            "below his boots, top of his hair sitting just below the vertical middle of the frame, standing to the left "
            "of the workbench with a clear gap of dark workshop between him and the transformer, looking up and right "
            "in wide-eyed wonder at the glowing electric arc. "
            "Upper left: calm, softly darkened mahogany laboratory bookcase and dark wall with NO bright lamps or "
            "windows, forming a clean empty dark band for painted serif cover lettering later. "
            "Zero words, letters, numbers, dial markings, labels, or signs anywhere in the picture.",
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
    return int(
        page.evaluate(
            """() => [...document.querySelectorAll('img')].filter(i => {
          const r = i.getBoundingClientRect();
          if (r.width < 24 || r.height < 24 || r.width > 160 || r.height > 160) return false;
          return /ingredient image/i.test(i.alt || '');
        }).length"""
        )
        or 0
    )


def safe_clear_prompt_attachments(page) -> None:
    """Clear prior ingredient chips inside a project editor without clicking Remove command or Delete."""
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


def mint_one(arm: str, log: dict) -> None:
    cfg = CONCEPTS[arm]
    for ref in cfg["refs"]:
        if not ref.is_file():
            raise SystemExit(f"missing style reference: {ref}")
    SCRATCH_ASSETS.mkdir(parents=True, exist_ok=True)
    log["styleRefs"][arm] = [str(r) for r in cfg["refs"]]
    png_dest = SCRATCH_ASSETS / f"{cfg['stem']}.png"
    jpg_dest = SCRATCH_ASSETS / f"{cfg['stem']}.jpg"
    evidence_path = HERE / f"{cfg['stem']}.create.json"
    if evidence_path.exists():
        raise SystemExit(f"STOP immutable create evidence already exists: {evidence_path}")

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
            if "/project/" in page.url:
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
            if "creditsStart" not in log:
                log["creditsStart"] = before
            log["liability"] = state["liability"]

            print(f"\n=== Concept {arm} credits_before={before} ===", flush=True)
            t0 = time.time()

            row = guard.Row(
                index=0,
                row_id=f"J6864-thumb-{arm}-v01",
                part=0,
                plate_id=f"thumb_{arm}",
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
                    reservation="J6864",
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
                media_root=SCRATCH_ASSETS,
                replace_prompt=False,
                exact_ref_count=True,
            )
            after = guard.read_live_balance(page)
            used = max(0, before - after)
            elapsed = round(time.time() - t0, 1)
            print(f"  credits_after={after} used={used} elapsed={elapsed}s", flush=True)
            if used > 0:
                raise SystemExit(f"STOP still {arm} v01 spent {used} Flow credits")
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
    print(f"PLATE {arm} v01 MINTED AT 0 FLOW CREDITS", flush=True)


def main() -> int:
    arms = sys.argv[1:] or ["A", "B", "C"]
    log = (
        json.loads(LOG_PATH.read_text())
        if LOG_PATH.exists()
        else {
            "film": "128",
            "job": "J6864",
            "engine": "Flow Image Nano Banana 2.1 16:9 x1 High via the open Flow tab",
            "price": "0 credits",
            "styleRefs": {},
            "plates": {},
        }
    )
    for arm in arms:
        mint_one(arm, log)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
