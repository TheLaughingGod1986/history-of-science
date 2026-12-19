#!/usr/bin/env python3
"""Mint HOS 013 long thumbnail plates A, B, and C at 0 Flow credits (J6304).

Flow Image, Nano Banana 2.1, 16:9, x1, High via CDP :9222 (cdp_tabs.reuse_page).
Create runs only when the live page shows "Generating will use 0 credits" and
the shared Flow writer lock is held. Raw media plates save directly to the NAS
studio-live directory; immutable create receipts and the mint log save in git.
Lettering is added later by `_compose_hos_013_thumbs_v01.py`.
No Vertex, no video, £0 cash, 0 Flow credits.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
FILM = HERE.parent
REPO = FILM.parents[1]
REPO_ASSETS = HERE / "_assets_v01"
NAS_DIR = Path("/Volumes/data/studio-live/History Of Science/02_Video-Projects/013_Darwin-Wallace-Evolution/08_Thumbnails")
NAS_ASSETS = NAS_DIR / "_assets_v01"
LOG_PATH = HERE / "FLOW_MINT_LOG_J6304_v01.json"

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

LOOK_STUDY = (
    "Warm 1858 Victorian Down House naturalist study period palette. Golden amber candlelight and sunlit window "
    "glow on the right, softly darkened warm brown mahogany bookcase and shadow wall in the upper left. "
    "Painted 3D cartoon in the exact History of Science style, not a photograph, not a diagram, not a flat graphic. "
    "No saturation push."
)

LOOK_GALAPAGOS = (
    "Warm 1835-1837 Victorian naturalist museum study period palette bathed in rich golden sunlight streaming from "
    "a tall arched window on the far right, softly darkened warm brown wooden library wall and dark shelves in the "
    "upper left. Painted 3D cartoon in the exact History of Science style, not a photograph, not a diagram, "
    "not a flat graphic. No saturation push."
)

CONCEPTS = [
    {
        "arm": "A",
        "stem": "hos_013_thumb_A_break_the_seal_plate01",
        "hook": "BREAK / THE SEAL?",
        "prompt": still_tool.still_prompt(
            LOOK_STUDY,
            "Hero macro composition occupying the right two-thirds of the frame, whole and uncovered: propped upright "
            "at a dramatic angle on a rich dark oak Victorian study desk sits one giant, thick folded cream-parchment "
            "overseas mail packet tied neatly with rustic brown hemp twine and fastened dead-center with a massive, "
            "thick, gleaming crimson-red wax seal catching bright golden candle rim-light. The cream paper packet and "
            "the smooth glossy crimson wax seal are completely blank with zero words, zero handwriting, zero stamps, "
            "and zero postmarks. Resting softly behind the packet on the far right edge are a gleaming antique brass "
            "magnifying glass and the curved wooden rim of a vintage globe glowing in warm amber window light. "
            "Keep the extreme bottom-right corner calm dark shaded oak desk, clear of any key object, for the YouTube "
            "duration badge. "
            "Lower left: the Explorer from the attached character reference, small, about a third of the frame height, "
            "wearing his teal coat, round gold glasses, waistcoat and leather satchel, leaning forward in the lower-left "
            "corner gazing right in wide-eyed wonder at the giant crimson wax-sealed packet. He stays strictly in the "
            "lower-left third, never overlapping the packet or upper left. "
            "Upper left: calm, softly darkened warm brown shadowed study bookcase and dark wall forming a clean, "
            "empty dark band with no bright lamps or windows, leaving clear room for painted serif cover lettering later. "
            "No words, letters, numbers, stamps, postmarks, dates, handwriting, or signs anywhere in the picture.",
        ),
    },
    {
        "arm": "B",
        "stem": "hos_013_thumb_B_same_finch_plate01",
        "hook": "SAME / FINCH?",
        "prompt": still_tool.still_prompt(
            LOOK_GALAPAGOS,
            "Hero macro composition occupying the right two-thirds of the frame, whole and uncovered: perched side by "
            "side in crisp side-profile facing each other on a weathered gnarled branch mounted on a warm Victorian "
            "naturalist's oak desk are TWO giant, richly painted 3D cartoon dark-brown Galapagos finches showing an "
            "unmistakable dramatic contrast in beak shape. The left-side hero finch (just right of frame center) has "
            "an enormous, heavy, thick parrot-like nut-cracking beak gripping a thick golden-brown hard seed; the "
            "right-side hero finch beside it has a sleek, long, razor-thin needle-like probing beak reaching toward "
            "a single warm golden cactus flower bloom. Both birds have glossy dark-brown and warm charcoal feathers "
            "lit by rich golden amber sunlight from an arched study window behind them on the right, with a gleaming "
            "brass magnifying lens resting softly below the perch. Keep the extreme bottom-right corner calm dark "
            "shaded mahogany wood, clear of key objects, for the YouTube duration badge. "
            "Lower left: the Explorer from the attached character reference, small, about a third of the frame height, "
            "wearing his teal coat, round gold glasses, waistcoat and leather satchel, standing in the lower-left "
            "corner looking right in amazed curiosity at the two contrasting finch beaks. He stays strictly in the "
            "lower-left third, never overlapping the birds or upper left. "
            "Upper left: calm, softly darkened warm brown shadowed wooden library shelves and dark wall forming a "
            "clean, empty dark band with no bright windows or lamps, leaving clear room for painted serif cover "
            "lettering later. "
            "No words, letters, numbers, specimen tags, paper labels, or signs anywhere in the picture.",
        ),
    },
    {
        "arm": "B2",
        "stem": "hos_013_thumb_B_same_finch_plate02",
        "hook": "SAME / FINCH?",
        "prompt": still_tool.still_prompt(
            LOOK_GALAPAGOS,
            "Hero macro composition occupying the right two-thirds of the frame, whole and uncovered: perched side by "
            "side in crisp side-profile facing each other on a weathered gnarled dark-wood branch rising over a clean "
            "BARE polished dark-oak naturalist desk are TWO giant, richly painted 3D cartoon dark-brown Galapagos "
            "finches showing an unmistakable dramatic contrast in beak shape. The left-side hero finch (just right of "
            "frame center) has an enormous, heavy, thick parrot-like nut-cracking beak gripping a large warm-gold hard "
            "seed; the right-side hero finch beside it has a sleek, long, razor-thin needle-like probing beak reaching "
            "toward a single bright golden cactus flower bloom. Both birds have glossy dark-brown and warm charcoal "
            "feathers lit by rich golden amber sunlight streaming from an arched window on the far right. On the bare "
            "polished dark-oak desk surface below the branch rests ONLY one antique brass magnifying glass — strictly "
            "NO papers, NO parchment sheets, NO notebooks, NO labels, NO tags, and NO books on the desk. Keep the "
            "extreme bottom-right corner calm dark shaded mahogany wood, clear of key objects, for the YouTube "
            "duration badge. "
            "Lower left: the Explorer from the attached character reference, small, about a third of the frame height, "
            "wearing his teal coat, round gold glasses, waistcoat and leather satchel, standing in the lower-left "
            "corner looking right in amazed curiosity at the two contrasting finch beaks. He stays strictly in the "
            "lower-left third, never overlapping the birds or upper left. "
            "Upper left: calm, softly darkened warm brown shadowed wooden library shelves and dark wall forming a "
            "clean, empty dark band with no bright windows or lamps, leaving clear room for painted serif cover "
            "lettering later. "
            "No words, letters, numbers, handwriting, squiggles, paper sheets, specimen tags, or signs anywhere in "
            "the picture.",
        ),
    },
    {
        "arm": "C",
        "stem": "hos_013_thumb_C_locked_in_1844_plate01",
        "hook": "LOCKED / IN 1844",
        "prompt": still_tool.still_prompt(
            LOOK_STUDY,
            "Hero macro composition occupying the right two-thirds of the frame, whole and uncovered: a richly carved "
            "Victorian mahogany study desk drawer pulled slightly ajar, secured across its front with a giant gleaming "
            "heavy antique brass padlock and a thick ornate brass skeleton key hanging beside it, catching bright warm "
            "golden candlelight. Rising out of the open wooden drawer and angled cleanly toward the camera is a thick "
            "leather-bound naturalist's field notebook lying open to warm cream parchment pages glowing in amber light, "
            "with ONLY one bold, simple dark-ink branching evolutionary tree sketch drawn cleanly on the right page "
            "(pure clean dark-brown branching lines dividing from one trunk into twigs, with completely blank parchment "
            "around it — strictly zero words, zero letters, zero handwriting, zero numbers anywhere on the pages). "
            "A brass feather quill rests beside the drawer rim. Keep the extreme bottom-right corner calm dark shaded "
            "mahogany shadow, clear of key objects, for the YouTube duration badge. "
            "Lower left: the Explorer from the attached character reference, small, about a third of the frame height, "
            "wearing his teal coat, round gold glasses, waistcoat and leather satchel, peering in from the lower-left "
            "corner looking right in wide-eyed awe at the giant brass padlock and glowing branching-tree notebook. "
            "He stays strictly in the lower-left third, never overlapping the padlock, notebook, or upper left. "
            "Upper left: calm, softly darkened warm brown shadowed study bookcase and dark wall forming a clean, "
            "empty dark band with no bright lamps or windows, leaving clear room for painted serif cover lettering later. "
            "No words, letters, numbers, dates, handwriting, book titles, or signs anywhere in the picture.",
        ),
    },
]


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
    """Count only active prompt-bar Ingredient image chips (ignore chat-history 32px thumbs & profile avatar)."""
    return int(
        page.evaluate(
            """() => {
              const h = window.innerHeight || 900;
              return [...document.querySelectorAll('img')].filter(i => {
                const r = i.getBoundingClientRect();
                if (r.y < h * 0.55) return false;
                if (r.width < 36 || r.height < 36 || r.width > 160 || r.height > 160) return false;
                return /ingredient image/i.test(i.alt || '');
              }).length;
            }"""
        )
        or 0
    )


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


def ensure_flow_project(page) -> None:
    """Open a Flow project page on flow.google.com (Dec-2026 UI) if currently on home."""
    if "/project/" in (page.url or ""):
        return
    try:
        page.get_by_text("Projects", exact=True).first.click(timeout=5000)
        page.wait_for_timeout(1500)
    except Exception:
        pass
    clicked = bool(
        page.evaluate(
            """() => {
              for (const b of document.querySelectorAll('button')) {
                const t = (b.innerText || '').replace(/\\n/g, ' ').trim();
                if (/^(add\\s+)?new project$/i.test(t)) { b.click(); return true; }
              }
              return false;
            }"""
        )
    )
    if clicked:
        for _ in range(30):
            if "/project/" in (page.url or ""):
                page.wait_for_timeout(1500)
                return
            page.wait_for_timeout(500)
    href = page.evaluate(
        """() => {
          const a = document.querySelector('a[href*="/project/"]');
          return a ? a.href : null;
        }"""
    )
    if not href:
        raise RuntimeError(f"Could not open or create a Flow project from {page.url}")
    page.goto(href, wait_until="domcontentloaded", timeout=120_000)
    page.wait_for_timeout(2000)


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
    only_arms = set(sys.argv[1:]) if len(sys.argv) > 1 else None
    for ref in STYLE_REFS:
        if not ref.is_file():
            raise SystemExit(f"missing style reference: {ref}")
    REPO_ASSETS.mkdir(parents=True, exist_ok=True)
    NAS_ASSETS.mkdir(parents=True, exist_ok=True)

    log = (
        json.loads(LOG_PATH.read_text())
        if LOG_PATH.exists()
        else {
            "film": "013",
            "slug": "013_Darwin-Wallace-Evolution",
            "job": "J6304",
            "engine": "Flow Image Nano Banana 2.1 16:9 x1 High via CDP :9222 (cdp_tabs.reuse_page)",
            "price": "0 credits",
            "styleRefs": [str(ref.relative_to(REPO)) for ref in STYLE_REFS],
            "nasAssetsDir": str(NAS_ASSETS),
            "plates": {},
        }
    )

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
            ensure_flow_project(page)
            start_bal = guard.read_live_balance(page)
            print(f"GATE credits={start_bal} liability={state['liability']}", flush=True)
            log.setdefault("creditsStart", start_bal)
            log["liability"] = state["liability"]

            for idx, cfg in enumerate(CONCEPTS):
                arm = cfg["arm"]
                if only_arms and arm not in only_arms:
                    continue
                png_dest = NAS_ASSETS / f"{cfg['stem']}.png"
                jpg_dest = NAS_ASSETS / f"{cfg['stem']}.jpg"
                evidence_path = REPO_ASSETS / f"{cfg['stem']}.create.json"
                if evidence_path.exists() and jpg_dest.exists():
                    print(f"SKIP Arm {arm}: already minted ({jpg_dest.name})", flush=True)
                    continue
                if evidence_path.exists():
                    raise SystemExit(f"STOP immutable create evidence already exists: {evidence_path}")

                before = guard.read_live_balance(page)
                print(f"\n=== Arm {arm} ({cfg['hook']}) credits_before={before} ===", flush=True)
                t0 = time.time()

                row = guard.Row(
                    index=idx,
                    row_id=f"J6304-thumb-{arm}",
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
                        reservation="J6304",
                        row=row,
                        evidence_path=evidence_path,
                        floor=0,
                        balance=known_balance,
                    )

                if idx > 0 or strict_prompt_chip_count(page) > 0:
                    page.reload(wait_until="domcontentloaded", timeout=120_000)
                    page.wait_for_timeout(2500)
                    flow.dismiss_banners(page)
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
                    media_root=NAS_ASSETS,
                    replace_prompt=False,
                    exact_ref_count=True,
                )
                after = guard.read_live_balance(page)
                used = max(0, before - after)
                elapsed = round(time.time() - t0, 1)
                print(f"  Arm {arm}: credits_after={after} used={used} elapsed={elapsed}s", flush=True)
                if used > 0:
                    raise SystemExit(f"STOP still {arm} spent {used} Flow credits")

                im = Image.open(png_dest).convert("RGB")
                if im.size != (1280, 720):
                    im = im.resize((1280, 720), Image.Resampling.LANCZOS)
                im.save(jpg_dest, "JPEG", quality=94, optimize=True, subsampling=1)
                shutil.copy2(evidence_path, NAS_ASSETS / evidence_path.name)

                log["plates"][arm] = {
                    "hook": cfg["hook"],
                    "png": png_dest.name,
                    "jpg": jpg_dest.name,
                    "nasPng": str(png_dest),
                    "nasJpg": str(jpg_dest),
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
                shutil.copy2(LOG_PATH, NAS_DIR / LOG_PATH.name)

    print("ALL REQUESTED HOS 013 PLATES MINTED AT 0 FLOW CREDITS", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
