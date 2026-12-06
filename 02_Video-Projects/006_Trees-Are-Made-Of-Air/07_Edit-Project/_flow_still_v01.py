#!/usr/bin/env python3
"""HOS 006: one Flow Image (Nano Banana 2) 16:9 start still per plate, on CDP :9222.

Chief style call J0140 (desk #180 6134444292, option 1): Flow text-to-video came
out near-photoreal, so each plate gets an Animistry 3D cartoon start still made in
Flow Image first (0 credits on Ultra), then Veo 3.1 image-to-video from it.
Parts 03-04 Vertex stills ride along as style ingredients.

Reuses the HOS 004 Flow Image helpers (`_mint_covers_live_v02_stills_cdp.py`):
image-mode pill, ingredient attach, Start generation, gallery srcs. Only the
ratio (16:9, not 9:16) and the landscape grab differ.

The caller checks credits before and after: a still that costs anything stops
the batch (the Chief's pass priced stills at 0).
"""
from __future__ import annotations

import hashlib
import importlib.util
import io
import json
import re
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
V02 = REPO / "02_Video-Projects/004_Whats-Really-Inside-An-Atom/10_Shorts/_mint_covers_live_v02_stills_cdp.py"
_spec = importlib.util.spec_from_file_location("hos004_flow_stills", V02)
v02 = importlib.util.module_from_spec(_spec)
assert _spec and _spec.loader
_spec.loader.exec_module(v02)

def infer_media_root(dest: Path, media_root: Path | None = None) -> Path:
    if media_root is not None:
        return Path(media_root)
    for candidate in (dest, *dest.parents):
        if candidate.name == "04_Generated-Clips":
            return candidate.parent
    raise RuntimeError(f"cannot infer film media root from {dest}; pass media_root")


def infer_clips_root(dest: Path, media_root: Path | None = None) -> Path:
    root = infer_media_root(dest, media_root)
    return root if root.name == "04_Generated-Clips" else root / "04_Generated-Clips"


def style_refs_from_plan(plan_path: Path, media_root: Path) -> list[Path]:
    """Load relative style_refs from the film's plan JSON and resolve under media_root."""
    plan_file = Path(plan_path)
    if not plan_file.is_file():
        raise RuntimeError(f"film plan not found: {plan_file}")
    payload = json.loads(plan_file.read_text())
    raw_refs = payload.get("style_refs") if isinstance(payload, dict) else None
    if not isinstance(raw_refs, list) or not raw_refs or not all(isinstance(r, str) and r.strip() for r in raw_refs):
        raise RuntimeError(f"film plan {plan_file} is missing non-empty style_refs")
    base = Path(media_root)
    if base.name == "04_Generated-Clips":
        base = base.parent
    resolved: list[Path] = []
    for raw in raw_refs:
        rel = Path(raw.strip())
        if rel.is_absolute():
            raise RuntimeError(f"plan style_ref must be relative to film media root: {raw!r}")
        candidate = (base / rel).resolve()
        if base.resolve() not in candidate.parents:
            raise RuntimeError(f"plan style_ref escapes film media root: {raw!r}")
        resolved.append(candidate)
    return resolved


def resolve_style_refs(
    dest: Path,
    *,
    style_refs=None,
    plan_path: Path | None = None,
    media_root: Path | None = None,
) -> list[Path]:
    if style_refs is not None:
        base = Path(media_root) if media_root is not None else None
        if base is not None and base.name == "04_Generated-Clips":
            base = base.parent
        refs = [
            (base / Path(p)).resolve() if base is not None and not Path(p).is_absolute() else Path(p)
            for p in style_refs
        ]
    elif plan_path is not None:
        refs = style_refs_from_plan(Path(plan_path), infer_media_root(dest, media_root))
    else:
        raise RuntimeError("style_refs not configured; pass plan_path or style_refs from the film's plan")
    if not refs:
        raise RuntimeError("style_refs list is empty")
    missing = [str(ref) for ref in refs if not ref.is_file() or ref.stat().st_size == 0]
    if missing:
        raise RuntimeError("missing style reference image(s): " + ", ".join(missing))
    return refs

STYLE_LOCK = (
    "STYLE LOCK from the attached stills: the same premium Animistry-class 3D cartoon "
    "look, rounded stylised shapes, soft finished materials, warm sunlit cinematic light. "
    "Use them for look only; do not copy their objects or layout."
)
HARD_REJECT = (
    "HARD REJECT: photoreal photo, live-action, flat 2D, letterbox bars, watermark, text, "
    "captions, signs, UI, logos, Orbit orange robot, DNA helix."
)


def still_prompt(look: str, core: str) -> str:
    return (f"{STYLE_LOCK}\nLANDSCAPE 16:9 wide single still frame, the opening frame of a shot.\n"
            f"{look}\n{core}\n{HARD_REJECT}")


def _pill_is_image_wide(pill: str) -> bool:
    if not pill or not re.search(r"Nano Banana|Banana|\bImage\b", pill, re.I):
        return False
    # J4806: exact 16:9 and x1 only; crop_landscape is 4:3.
    return bool(re.search(r"16:9|crop_16_9", pill, re.I)) and bool(re.search(r"\bx1\b", pill))


def select_image_16x9(page) -> str:
    # A landscape pill says nothing about output count; always set both controls.
    import orbit_flow_veo_ui as flow
    flow._open_prompt_settings_pill(page)
    page.wait_for_timeout(600)
    # Live Flow names the mode radio "image Image" (icon ligature + label); accept only that or "Image".
    image = page.get_by_role("radio", name=re.compile(r"^(image )?Image$"))
    if image.count() != 1:
        raise RuntimeError("unknown or ambiguous Flow Image mode control")
    image.click()
    page.wait_for_timeout(300)
    trigger = page.locator('button[aria-label^="Aspect ratio:"]')
    if trigger.count() != 1:
        raise RuntimeError("unknown or ambiguous Flow aspect dropdown")
    trigger.click()
    option = page.get_by_role("menuitemradio", name="16:9 Widescreen", exact=True)
    if option.count() != 1:
        raise RuntimeError("unknown or ambiguous Flow 16:9 option")
    option.click()
    for name in ("x1", "High"):
        radio = page.get_by_role("radio", name=name, exact=True)
        if radio.count() != 1:
            raise RuntimeError(f"unknown or ambiguous Flow {name} control")
        radio.click()
    controls = page.evaluate(STILL_SETTINGS_JS)
    if controls != {"aspects": ["16:9"], "outputs": ["x1"], "qualities": ["High"]}:
        raise RuntimeError("Flow exact 16:9, x1 and High readback failed")
    page.keyboard.press("Escape")
    pill = v02.pill_text(page)
    if not _pill_is_image_wide(pill):
        raise RuntimeError("Flow Image 16:9 pill readback failed")
    return pill


STILL_SETTINGS_JS = r"""() => {
  const visible = e => { const r=e.getBoundingClientRect(); const s=getComputedStyle(e);
    return r.width>0 && r.height>0 && s.visibility!=='hidden' && s.display!=='none'; };
  const enabled = e => !e.disabled && e.getAttribute('aria-disabled')!=='true';
  const aspects = [...document.querySelectorAll('button[aria-label^="Aspect ratio:"]')]
    .filter(visible).filter(enabled).map(e => {
      const label=e.getAttribute('aria-label').replace('Aspect ratio: ', '');
      const value=(e.innerText||'').trim().replace(/\s+arrow_drop_down$/, '');
      return label===value ? value : null;
    });
  const outputs = [...document.querySelectorAll('[role="radio"][aria-checked="true"]')]
    .filter(visible).filter(enabled).map(e=>(e.innerText||'').trim()).filter(t=>/^x[1234]$/.test(t));
  const qualities = [...document.querySelectorAll('[role="radio"][aria-checked="true"]')]
    .filter(visible).filter(enabled).map(e=>(e.innerText||'').trim()).filter(t=>/^(Low|Medium|High)$/.test(t));
  return {aspects, outputs, qualities};
}"""


def canonical_src(src: str) -> str:
    """Flow may resize old gallery URLs; a new size is not a new image."""
    return re.sub(r"(?<!Signature)=s\d+[^?&]*", "=s0", src)


def assert_unique_still(dest: Path, refs_root: Path) -> str:
    """Refuse another plate's saved still before any paid i2v submission."""
    digest = hashlib.sha256(dest.read_bytes()).hexdigest()
    plate = re.sub(r"_t\d+$", "", dest.stem.removesuffix(".candidate"))
    for other in refs_root.rglob("*.png"):
        if other.resolve() == dest.resolve() or other.stem.endswith(".armed"):
            continue
        if other.parent == dest.parent and re.sub(r"_t\d+$", "", other.stem) == plate:
            continue
        if hashlib.sha256(other.read_bytes()).hexdigest() == digest:
            raise RuntimeError(f"stale still matches another plate: {other}")
    return digest


def _fetch_new_landscape(page, dest: Path, before: set[str], *, clips_root: Path | None = None) -> bool:
    from PIL import Image

    refs_root = clips_root or infer_clips_root(dest)
    urls = page.evaluate(
        """(beforeList) => {
          const before = new Set(beforeList || []);
          return [...document.querySelectorAll('img')].map(i => {
            const r = i.getBoundingClientRect(); const src = i.currentSrc || i.src || '';
            return {src, area: r.width*r.height, wide: r.width > r.height*1.3, w: r.width};
          }).filter(i => i.src && !before.has(i.src) && i.wide && i.w > 120)
            .sort((a,b) => b.area - a.area).map(i => i.src);
        }""", list(before)) or []
    old_sources = {canonical_src(src) for src in before}
    for url in urls[:6]:
        if canonical_src(url) in old_sources:
            continue
        try:
            resp = page.request.get(re.sub(r"(?<!Signature)=s\d+", "=s0", url), timeout=60_000)
            if not resp.ok or len(resp.body()) < 40_000:
                continue
            im = Image.open(io.BytesIO(resp.body())).convert("RGB")
            w, h = im.size
            if w < 1000 or abs(w / h - 16 / 9) > 0.08:
                print(f"  skip {w}x{h}", flush=True)
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            candidate = dest.with_suffix(".candidate.png")
            im.save(candidate, format="PNG")
            try:
                assert_unique_still(candidate, refs_root)
            except RuntimeError:
                candidate.unlink()
                raise
            candidate.replace(dest)
            print(f"  still ok {w}x{h} -> {dest.name}", flush=True)
            return True
        except Exception as e:
            print(f"  fetch warn: {e}", flush=True)
    return False


def all_img_srcs(page) -> set[str]:
    """Every img src on the page: v02.gallery_media_srcs skips tiles above y=80, the top row in a small viewport."""
    return set(page.evaluate("() => [...document.querySelectorAll('img')].map(i => i.currentSrc || i.src || '').filter(s => s.length >= 20)") or [])


def safe_close_overlays(page) -> None:
    """Close menus/modals with Escape and exit gallery image-edit mode without clicking gallery tiles."""
    for _ in range(3):
        try:
            page.keyboard.press("Escape")
        except Exception:
            pass
        page.wait_for_timeout(120)
    try:
        done = page.locator('button[aria-label="Finished editing"]')
        if done.count() and done.first.is_visible():
            done.first.click(timeout=2000)
            page.wait_for_timeout(400)
    except Exception:
        pass


def prompt_pill_text(page) -> str:
    """Read the prompt-bar Settings trigger pill, ignoring the left sidebar 'image Images' tab."""
    return page.evaluate(
        """() => {
          for (const b of document.querySelectorAll('button')) {
            const aria = (b.getAttribute('aria-label') || '').trim();
            const t = (b.innerText || '').trim().replace(/\\n+/g, ' ');
            const r = b.getBoundingClientRect();
            if (r.width <= 40 || r.height <= 16) continue;
            if (/Settings trigger/i.test(aria)) return t.slice(0, 160);
            if (r.y > 400 && /Nano Banana|Video ·|Omni Flash|Omni 1|Veo 3|crop_/i.test(t)) return t.slice(0, 160);
          }
          return '';
        }"""
    ) or ""


def safe_open_ingredients_panel(page) -> None:
    """Open the Add-ingredients menu without toggling it closed if already open."""
    loc = page.locator('button[aria-label*="Add ingredients" i]')
    if loc.count():
        txt = (loc.first.inner_text() or "").strip().lower()
        if "close" in txt:
            return
        loc.first.click(force=True, timeout=5000)
        page.wait_for_timeout(800)
        return
    v02.open_ingredients_panel(page)


def prompt_chip_count(page) -> int:
    """Count only real attached prompt-bar ingredient chips (alt='Ingredient image' or y > 0.65*h),
    never the 40x40 asset rows inside the open Ingredients modal."""
    return int(page.evaluate(
        """() => [...document.querySelectorAll('img')].filter(i => {
          const r = i.getBoundingClientRect();
          if (r.width < 24 || r.height < 24 || r.width > 160 || r.height > 160) return false;
          return /ingredient image/i.test(i.alt || '') || r.y > (window.innerHeight || 900) * 0.65;
        }).length"""
    ) or 0)


v02.close_overlays = safe_close_overlays
v02.pill_text = prompt_pill_text
v02.open_ingredients_panel = safe_open_ingredients_panel
v02.ingredient_chip_count = prompt_chip_count


def attach_completed_style_ref(page, ref: Path, timeout_s: float = 120) -> bool:
    """Upload once if needed, then select the completed library asset-item (role=option) and Add to prompt."""
    safe_close_overlays(page)
    page.wait_for_timeout(400)
    before = prompt_chip_count(page)
    deadline = time.monotonic() + timeout_s
    uploaded = False
    while time.monotonic() < deadline:
        if prompt_chip_count(page) > before:
            safe_close_overlays(page)
            page.wait_for_timeout(400)
            return True
        safe_open_ingredients_panel(page)
        tile = page.locator(
            'button.asset-item, button[role="option"]',
            has_text=re.compile(re.escape(ref.name), re.I),
        )
        if tile.count() >= 1 and tile.first.is_visible():
            tile.first.click(timeout=3000)
            page.wait_for_timeout(500)
            if v02.click_add_to_prompt(page):
                page.wait_for_timeout(900)
                if prompt_chip_count(page) > before:
                    safe_close_overlays(page)
                    page.wait_for_timeout(400)
                    return True
        elif not uploaded:
            if v02.attach_style_ref_image_mode(page, ref) and prompt_chip_count(page) > before:
                safe_close_overlays(page)
                page.wait_for_timeout(400)
                return True
            uploaded = True
        page.wait_for_timeout(2000)
    safe_close_overlays(page)
    page.wait_for_timeout(400)
    return False


def make_still(
    page,
    prompt: str,
    dest: Path,
    timeout_s: float = 300,
    *,
    create_guard=None,
    style_refs=None,
    plan_path: Path | None = None,
    media_root: Path | None = None,
    replace_prompt: bool = False,
    diagnostic_path: Path | None = None,
    exact_ref_count: bool = False,
) -> Path:
    """Arm Flow Image 16:9 with the style refs and prompt, Create once, save the new still."""
    if create_guard is None:
        raise RuntimeError(
            "Flow still generation requires an explicit create_guard owning the shared Flow accounting lock (~/_desk/state/flow/shared)"
        )
    refs = resolve_style_refs(dest, style_refs=style_refs, plan_path=plan_path, media_root=media_root)
    clips_root = infer_clips_root(dest, media_root)
    import orbit_flow_veo_ui as flow

    if "/project/" not in (page.url or ""):
        flow.ensure_project(page)
        page.wait_for_timeout(2000)
        flow.dismiss_banners(page)
    v02.close_overlays(page)
    for _ in range(10):
        if v02.pill_text(page):
            break
        page.wait_for_timeout(500)
    select_image_16x9(page)
    v02.clear_prompt_attachments(page)
    attached = sum(1 for ref in refs if ref.exists() and attach_completed_style_ref(page, ref))
    chips = v02.ingredient_chip_count(page)
    print(f"  style refs attached={attached} chips={chips}", flush=True)
    if attached != len(refs) or chips < len(refs) or (exact_ref_count and chips != len(refs)):
        raise RuntimeError("style refs not attached; refusing Create before upload/selection completes")
    make_still.refs_attached = chips
    box = flow.editor_box(page)
    if not box:
        raise RuntimeError("prompt editor missing")
    page.mouse.click(box["x"] + min(box["w"] - 40, 200), box["y"] + max(8, box["h"] / 2))
    if replace_prompt:
        flow.set_prompt(page, prompt)
    else:
        page.keyboard.press("End")
        page.keyboard.insert_text(prompt)
    page.wait_for_timeout(400)
    if len(flow._editor_prompt_text(page) or "") < 80:
        raise RuntimeError("still prompt not armed")
    before = all_img_srcs(page)
    dest.parent.mkdir(parents=True, exist_ok=True)
    screenshot = diagnostic_path if diagnostic_path is not None else dest.with_suffix(".armed.png")
    screenshot.parent.mkdir(parents=True, exist_ok=True)
    page.screenshot(path=str(screenshot))
    v02.submit_create(page, create_guard=create_guard)
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        page.wait_for_timeout(4000)
        new = all_img_srcs(page) - before
        print(f"  still poll new={len(new)} elapsed={int(time.time() - t0)}s", flush=True)
        if new and time.time() - t0 > 15 and _fetch_new_landscape(page, dest, before, clips_root=clips_root):
            return dest
    raise RuntimeError(f"timed out waiting for a new 16:9 still -> {dest}")
