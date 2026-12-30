#!/usr/bin/env python3
"""Mint HOS 011 long thumbnail plates A, B, C at 0 Flow credits (J7375).

Guarded Flow Image Nano Banana 2.1 driver (16:9, x1, High, fresh project per run,
no clearing outside /project/). Create runs ONLY when the live Flow page confirms
"Generating will use 0 credits" and the shared Flow writer lock is held.
Lettering is composited in Python by `_compose_hos_011_thumbs_v01.py`.
No Vertex, no video, no cash (£0, 0 Flow credits).

Usage:
  python3 _mint_hos_011_thumbs_flow_v01.py A [B C ...]
  python3 _mint_hos_011_thumbs_flow_v01.py A:plate02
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
SCRATCH_ASSETS = Path("/Volumes/MiniWork/scratch/J7375-assets-v01")
LOG_PATH = HERE / "FLOW_MINT_LOG_J7375_v01.json"

sys.path.insert(0, str(REPO / "04_Audio/tools"))
sys.path.insert(0, str(REPO / "02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project"))
sys.path.insert(0, str(REPO / "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project"))

import _flow_still_v01 as still_tool  # noqa: E402
import _mint_flow_v01_pass1 as guard  # noqa: E402
import orbit_flow_veo_ui as flow  # noqa: E402

LOOK_THEATRE_CHAIR = (
    "Warm 1840s London wooden operating theatre period palette: rich walnut brown, aged leather, burnished brass, "
    "and warm dusty tall-window daylight illuminating the right two-thirds, with softly darkened plain dark walnut "
    "wood panelling in deep shadow across the upper left. Painted 3D cartoon in the exact History of Science house "
    "style, rich tactile wood grain, brass and cloth; not a photograph, not a diagram, not a flat graphic, not a "
    "split panel. No saturation push, no gore, no blood, no blades, no pocket watches."
)

LOOK_ETHER_GLOBE = (
    "Warm 1846 Boston Ether Dome period palette: luminous daylight pouring down from a domed skylight onto clear "
    "hand-blown glass, golden-lit porous sponge, warm brass, cream plaster, and deep period green-walnut benches "
    "on the right two-thirds, with softly darkened plain shadowed plaster and walnut theatre wall in the upper left. "
    "Painted 3D cartoon in the exact History of Science house style, rich tactile glass reflections, brass and warm "
    "wood; not a photograph, not a diagram, not a flat graphic, not a split panel. No saturation push, no visible "
    "smoke or cartoon vapour clouds, no blood, no blades."
)

LOOK_FIRST_OPERATION = (
    "Warm 1846 Boston amphitheatre period palette: golden-amber domed-skylight beams illuminating warm walnut "
    "benches, linen, clear glass, and aged brass on the right two-thirds, with softly darkened plain dark walnut "
    "panelling in deep shadow across the upper left. Painted 3D cartoon in the exact History of Science house style, "
    "expressive stylized 3D cartoon characters (generic unnamed period figures, never real historical portraits), "
    "rich tactile wood, fabric, and glass; not a photograph, not a diagram, not a flat graphic, not a split panel. "
    "No saturation push, no gore, no blood, no surgical blades, no pocket watches, no visible vapour."
)

EXPLORER_REF = REPO / "01_Character/05_Generation-References/hos-explorer-reference-v01.jpg"
HOUSE_REF_GERMS = REPO / "00_Brand/Channel-Setup/style/long/001_how_did_we_discover_germs.jpg"
HOUSE_REF_TABLE = REPO / "00_Brand/Channel-Setup/style/long/002_how_did_we_discover_the_periodic_table.jpg"

CONCEPTS = {
    "A": {
        "stem": "hos_011_thumb_A_wide_awake_plate01",
        "hook": "WIDE / AWAKE",
        "refs": [HOUSE_REF_GERMS, EXPLORER_REF],
        "prompt": still_tool.still_prompt(
            LOOK_THEATRE_CHAIR,
            "One unified 3D painted scene (NOT a split screen, NOT two panels): classic History of Science hero "
            "composition filling the right two-thirds of the frame, whole and uncovered with clean margin on every "
            "side. Inside a steep curved wooden 1840s operating theatre lit by warm dusty tall-window sunbeams, "
            "positioned large and clear right of centre stands an EMPTY heavy weathered wooden 1840s operating chair "
            "with thick worn brown leather restraint straps and antique brass buckles hanging loose from both wooden "
            "armrests. Standing slightly behind and to the right of the chair, an unnamed stylized 3D cartoon medical "
            "attendant in a dark 1840s frock coat holds up a small round two-necked clear glass ether inhaler globe "
            "with a golden-lit sponge inside (strictly NO pocket watch, NO watch chain, NO surgical knife or blade, "
            "NO blood, NO visible vapour). Above and behind in soft warm depth-of-field blur, rows of stylized 1840s "
            "medical students in dark coats lean forward over a curved wooden gallery rail. Keep the extreme "
            "bottom-right corner calm dark shaded wooden floorboards and shadow, clear of bright details, for the "
            "YouTube duration badge. "
            "Lower left: the Explorer from the second attached character reference (young boy with messy wavy brown "
            "hair, round thin gold wire-rim glasses, teal-blue long overcoat, tan waistcoat, brown bow tie, brown "
            "leather satchel, rolled trousers, lace-up boots), SMALL — about half the frame height, his whole figure "
            "fully in frame from the top of his hair down to both boots standing on dark wooden floorboards with "
            "visible floor below his boots, top of his hair sitting just below the vertical middle of the frame, "
            "holding a small glowing antique brass lantern slightly raised, looking right in wide-eyed awe at the "
            "empty strapped chair, with a clear dark gap between him and the chair. "
            "Upper left: calm, softly darkened plain dark walnut wood panelling in deep shadow with NO bright "
            "windows, rails, or faces, forming a clean empty dark band for painted serif cover lettering later. "
            "Zero words, letters, numbers, labels, signs, pocket watches, blades, or blood anywhere in the picture.",
        ),
    },
    "B": {
        "stem": "hos_011_thumb_B_ether_1846_plate01",
        "hook": "ETHER / 1846",
        "refs": [HOUSE_REF_GERMS, EXPLORER_REF],
        "prompt": still_tool.still_prompt(
            LOOK_ETHER_GLOBE,
            "One unified 3D painted scene (NOT a split screen, NOT two panels): classic History of Science giant "
            "hero-object composition filling the right two-thirds of the frame, whole and uncovered with clean "
            "margin on every side. Dramatic close-up of a dark-wool-sleeved hand reaching gently up from the lower "
            "mid-right holding a GIANT luminous round two-necked clear glass 1846 ether inhaler globe (two short "
            "glass necks: one top opening with a small cork-and-brass stopper, one side brass-collared mouthpiece "
            "tube, with a glowing golden-amber soaked natural sea sponge clearly visible inside the clear glass "
            "sphere; strictly NO visible smoke, NO cartoon vapour clouds, NO droplets of text). Bright warm golden "
            "daylight pours down from a tall domed skylight directly above the glass globe, catching brilliant warm "
            "highlights on the curved glass, matching the opening scene of an 1846 Boston operating theatre. Behind "
            "the giant globe, softly out of focus, steep curved wooden amphitheatre benches packed with stylized "
            "1840s doctors in dark frock coats watch intently. Keep the extreme bottom-right corner calm dark shaded "
            "walnut bench shadow, clear of the glass globe and hand, for the YouTube duration badge. "
            "Lower left: the Explorer from the second attached character reference — a young boy with messy wavy brown "
            "hair, WEARING CLEAR UNMISTAKABLE ROUND THIN GOLD WIRE-RIM GLASSES ON HIS FACE (never without glasses), "
            "teal-blue long overcoat with tiny gold atom lapel pin, tan waistcoat, brown bow tie, brown leather "
            "satchel with brass compass on the strap, rolled brown trousers, lace-up boots — SMALL, about half the "
            "frame height, his whole figure fully in frame from the top of his hair down to both boots standing on "
            "dark floorboards with visible floor below his boots, top of his hair sitting just below the vertical "
            "middle of the frame, holding a completely plain blank open cream-paper notebook (zero words or drawings "
            "on the pages), looking up and right through his round gold glasses in wide-eyed wonder at the giant "
            "glowing glass ether globe, with a clear dark gap between him and the globe. "
            "Upper left: calm, softly darkened plain shadowed plaster and walnut theatre wall with NO bright "
            "skylight panes or bright figures, forming a clean empty dark band for painted serif cover lettering later. "
            "Zero words, letters, numbers, labels, signs, smoke, vapour, blades, or blood anywhere in the picture.",
        ),
    },
    "C": {
        "stem": "hos_011_thumb_C_feel_nothing_plate01",
        "hook": "FEEL / NOTHING?",
        "refs": [HOUSE_REF_TABLE, EXPLORER_REF],
        "prompt": still_tool.still_prompt(
            LOOK_FIRST_OPERATION,
            "One unified 3D painted scene (NOT a split screen, NOT two panels): classic History of Science hero "
            "storytelling composition filling the right two-thirds of the frame, whole and uncovered with clean "
            "margin on every side. Inside the sunlit 1846 wooden amphitheatre beneath a tall domed skylight, the "
            "hushed moment right before the first public ether operation: right of centre, an ordinary unnamed "
            "stylized 3D cartoon young man (generic period character, NOT any real historical portrait; plain open-collar "
            "cream linen shirt and dark trousers, sitting upright in a weathered wooden operating chair, leaning "
            "slightly forward with wide tense hopeful eyes) stares intently at a gleaming round two-necked clear "
            "glass ether inhaler globe (porous sponge visible inside, brass-collared mouthpiece, NO visible vapour) "
            "held gently near him from the right by a dark-coated attendant's gloved hand and arm. Behind and above "
            "them, tiers of stylized 1840s doctors and observers in dark coats lean eagerly forward over curved "
            "wooden gallery rails in hushed anticipation. Strictly NO blood, NO surgical knife or blade anywhere, "
            "NO wound, NO pocket watch. Keep the extreme bottom-right corner calm dark shaded wooden floor and "
            "bench shadow, clear of bright details, for the YouTube duration badge. "
            "Lower left: the Explorer from the second attached character reference (young boy with messy wavy brown "
            "hair, round thin gold wire-rim glasses, teal-blue long overcoat, tan waistcoat, brown bow tie, brown "
            "leather satchel, rolled trousers, lace-up boots), SMALL — about half the frame height, his whole figure "
            "fully in frame from the top of his hair down to both boots standing on dark wooden floorboards with "
            "visible floor below his boots, top of his hair sitting just below the vertical middle of the frame, "
            "leaning forward with both hands clasped in suspense as he looks right at the patient and glass globe, "
            "with a clear dark gap between him and the operating chair. "
            "Upper left: calm, softly darkened plain dark walnut amphitheatre wood panelling in deep shadow with NO "
            "bright skylight panes or faces, forming a clean empty dark band for painted serif cover lettering later. "
            "Zero words, letters, numbers, labels, signs, pocket watches, blades, or blood anywhere in the picture.",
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


def mint_one(arm: str, log: dict, plate_tag: str = "plate01") -> None:
    cfg = CONCEPTS[arm]
    for ref in cfg["refs"]:
        if not ref.is_file():
            raise SystemExit(f"missing style reference: {ref}")
    SCRATCH_ASSETS.mkdir(parents=True, exist_ok=True)
    log["styleRefs"][arm] = [str(r) for r in cfg["refs"]]
    stem = cfg["stem"] if plate_tag == "plate01" else cfg["stem"].replace("plate01", plate_tag)
    png_dest = SCRATCH_ASSETS / f"{stem}.png"
    jpg_dest = SCRATCH_ASSETS / f"{stem}.jpg"
    evidence_path = HERE / f"{stem}.create.json"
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

            print(f"\n=== Concept {arm} ({plate_tag}) credits_before={before} ===", flush=True)
            t0 = time.time()

            row = guard.Row(
                index=0,
                row_id=f"J7375-thumb-{arm}-{plate_tag}",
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
                    reservation="J7375",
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
                raise SystemExit(f"STOP still {arm} ({plate_tag}) spent {used} Flow credits")
            im = Image.open(png_dest).convert("RGB")
            if im.size != (1280, 720):
                im = im.resize((1280, 720), Image.Resampling.LANCZOS)
            im.save(jpg_dest, "JPEG", quality=94, optimize=True, subsampling=1)
            rec = {
                "hook": cfg["hook"],
                "plateTag": plate_tag,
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
            if plate_tag == "plate01":
                log["plates"][arm] = rec
            else:
                log.setdefault("remints", []).append({"arm": arm, **rec})
                log["plates"][arm] = rec
            log["creditsEnd"] = after
            log["totalCreditsUsed"] = sum(p.get("creditsUsed", 0) for p in log["plates"].values()) + sum(
                r.get("creditsUsed", 0) for r in log.get("remints", [])
            )
            LOG_PATH.write_text(json.dumps(log, indent=2) + "\n")
    print(f"PLATE {arm} ({plate_tag}) MINTED AT 0 FLOW CREDITS", flush=True)


def main() -> int:
    raw_args = sys.argv[1:] or ["A", "B", "C"]
    log = (
        json.loads(LOG_PATH.read_text())
        if LOG_PATH.exists()
        else {
            "film": "011",
            "job": "J7375",
            "engine": "Flow Image Nano Banana 2.1 16:9 x1 High via the open Flow tab",
            "price": "0 credits",
            "styleRefs": {},
            "plates": {},
        }
    )
    for item in raw_args:
        if ":" in item:
            arm, tag = item.split(":", 1)
        else:
            arm, tag = item, "plate01"
        mint_one(arm, log, plate_tag=tag)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
