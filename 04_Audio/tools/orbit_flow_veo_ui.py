#!/usr/bin/env python3
"""Orbit CG via Google Flow Veo UI (Ultra plan — default picture path).

Uses Playwright against labs.google/fx/tools/flow so Google One → AI Ultra
Flow credits apply (**Veo 3.1** only — never Omni Flash / Nano Banana for Orbit CG).
Prefer this over AI Studio (needs billed API key) and over GEMINI_API_KEY (separate billing).

Channel VO stays on ElevenLabs TTS → Ben Orbit Narrator (see orbit_voice.py).

One-time auth (headed) — same Google profile as AI Studio works:
  python3 04_Audio/tools/orbit_flow_veo_ui.py --login

Generate:
  python3 04_Audio/tools/orbit_flow_veo_ui.py --probe
  python3 04_Audio/tools/orbit_flow_veo_ui.py \\
    --prompt "Orbit floats beside JWST…" --out /tmp/orbit_test.mp4

Fallbacks (only if Flow UI is broken):
  python3 04_Audio/tools/orbit_aistudio_veo_ui.py --probe
  python3 04_Audio/tools/orbit_gemini_veo.py --probe
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.parse import urljoin

REPO = Path(__file__).resolve().parents[2]
TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))

import orbit_gemini_veo as veo  # noqa: E402 — shared prompt lock / strip_audio

# Flow home moved off labs.google (still redirects, but native host is flow.google.com).
FLOW_HOME = "https://flow.google.com/"
DEFAULT_PROFILE = Path(
    os.environ.get(
        "ORBIT_FLOW_PROFILE",
        os.environ.get(
            "ORBIT_AISTUDIO_PROFILE",
            str(Path.home() / "code" / "youtube" / ".playwright-aistudio-profile"),
        ),
    )
)
FLOW_CUTOVER_DATE = "2026-12-05"
MODEL_VEO_QUALITY = "Veo 3.1 - Quality"
MODEL_VEO_FAST = "Veo 3.1 - Fast"
MODEL_VEO_LITE = "Veo 3.1 - Lite"
MODEL_VEO_LITE_LOWER_PRIORITY = "Veo 3.1 - Lite [Lower Priority]"
MODEL_OMNI_1_2_FLASH = "Omni 1.2 Flash"
POST_CUTOVER_DEFAULT_MODEL = MODEL_VEO_LITE
RETIRED_FLOW_MODELS = (
    MODEL_VEO_FAST,
    MODEL_VEO_QUALITY,
    "Omni 1.1 Flash",
)
# Keep existing pre-cutover default safe until 5 Dec 2026 cutover; override via
# ORBIT_FLOW_VEO_MODEL or --model.
DEFAULT_MODEL = os.environ.get("ORBIT_FLOW_VEO_MODEL", MODEL_VEO_QUALITY)
# Flow video models: Veo 3.x (including Ultra 20x 0-credit Lower Priority) and
# opt-in Flow Omni 1.2 Flash (post-5 Dec 2026 HOS higher-tier option at 720p).
# Orbit CG stays Veo-only (allow_omni_1_2=False by default).
VEO3_MODEL_RE = re.compile(
    r"^Veo\s*3(\.\d+)?\s*-\s*(Lite(?:\s*\[Lower Priority\])?|Fast|Quality)$",
    re.I,
)
OMNI_1_2_MODEL_RE = re.compile(r"^Omni\s*1\.2\s*Flash$", re.I)
FORBIDDEN_VIDEO_MODELS = ("Omni 1.1", "Omni Flash", "Nano Banana", "Nano Banana 2")
FLOW_MODEL_ALIASES = {
    "quality": MODEL_VEO_QUALITY,
    "veo-quality": MODEL_VEO_QUALITY,
    "veo 3.1 - quality": MODEL_VEO_QUALITY,
    "fast": MODEL_VEO_FAST,
    "veo-fast": MODEL_VEO_FAST,
    "veo 3.1 - fast": MODEL_VEO_FAST,
    "lite": MODEL_VEO_LITE,
    "veo-lite": MODEL_VEO_LITE,
    "veo 3.1 - lite": MODEL_VEO_LITE,
    "lite-lp": MODEL_VEO_LITE_LOWER_PRIORITY,
    "lite-low": MODEL_VEO_LITE_LOWER_PRIORITY,
    "veo-lite-lp": MODEL_VEO_LITE_LOWER_PRIORITY,
    "veo 3.1 - lite [lower priority]": MODEL_VEO_LITE_LOWER_PRIORITY,
    "omni-1.2": MODEL_OMNI_1_2_FLASH,
    "omni 1.2": MODEL_OMNI_1_2_FLASH,
    "omni 1.2 flash": MODEL_OMNI_1_2_FLASH,
    "omni flash 1.2": MODEL_OMNI_1_2_FLASH,
}
OMNI_1_2_MIN_S = 3
OMNI_1_2_MAX_S = 15
VEO3_DURATIONS_S = (4, 6, 8)
ALLOWED_ASPECTS = ("16:9", "9:16")
MEDIA_REDIRECT_RE = re.compile(r"media\.getMediaUrlRedirect\?name=([a-f0-9\-]+)", re.I)

# Flow Agent invents a near-miss redesign unless the Orbit identity still is
# attached IN the prompt. CG = Flow Veo (not Seedance). Never use plates under
# 05_Seedance-References/_Rejected/ (white-chest two-sphere fake "canonical").
ORBIT_AGENT_INSTRUCTION = (
    "ORBIT IDENTITY LOCK (always): Match the attached Orbit identity reference "
    "exactly. Orbit is ONE continuous matte orange sphere/egg body (head and torso "
    "are the same piece — no neck, no two stacked spheres), NO legs, soft orange "
    "underside glow only, large black curved visor with TWO cream/white circular "
    "eyes with dark pupils, integrated side nubs (not headphones), single thin "
    "antenna with glowing bulb tip, solid orange chest (tiny vents OK — NO large "
    "white chest disc). Short stubby orange arms with dark three-finger hands may "
    "appear in motion. HARD REJECTS — never generate: large white/pale chest disc, "
    "glowing white belly plate, separate head on neck, ear rings/headphones/side "
    "discs, white helmet, legs, slit eyes, blank visor, HUD text. For video: "
    "IMAGE-TO-VIDEO animate the attached Orbit reference exactly — do not invent "
    "a new robot species."
)

FLOW_I2V_PREFACE = (
    "IMAGE-TO-VIDEO of the attached Orbit identity reference. Animate THIS exact "
    "single continuous orange sphere character — black curved visor, cream circular "
    "eyes, integrated side nubs, single antenna, solid orange chest. Do NOT redesign. "
    "Reject white chest disc, ear rings/headphones, two-sphere head/body split."
)


def profile_path(override: Path | None = None) -> Path:
    p = override or DEFAULT_PROFILE
    p.mkdir(parents=True, exist_ok=True)
    return p


def launch_context(playwright, *, headed: bool, profile: Path, slow_mo: int = 0):
    args = [
        "--disable-blink-features=AutomationControlled",
        "--no-first-run",
        "--no-default-browser-check",
    ]
    kwargs = {
        "user_data_dir": str(profile),
        "headless": not headed,
        "viewport": {"width": 1440, "height": 900},
        "accept_downloads": True,
        "args": args,
        "slow_mo": slow_mo or 0,
        "permissions": ["clipboard-read", "clipboard-write"],
    }
    # Prefer installed Chrome (matches Ultra Google session better)
    try:
        ctx = playwright.chromium.launch_persistent_context(channel="chrome", **kwargs)
    except Exception:
        ctx = playwright.chromium.launch_persistent_context(**kwargs)
    page = ctx.pages[0] if ctx.pages else ctx.new_page()
    try:
        for origin in (
            "https://labs.google",
            "https://flow.google.com",
        ):
            try:
                ctx.grant_permissions(
                    ["clipboard-read", "clipboard-write"], origin=origin
                )
            except Exception:
                pass
    except Exception:
        pass
    return ctx, page


# Playwright/Flow races that usually recover on a fresh project hop.
_TRANSIENT_UI_MARKERS = (
    "execution context was destroyed",
    "most likely because of a navigation",
    "target closed",
    "target page, context or browser has been closed",
    "frame was detached",
    "cannot find context with specified id",
    "page crashed",
    "net::err_",
    "err_internet_disconnected",
    "timeout",
    "could not find new project",
    "agent prompt editor not visible",
    "not in flow project",
    "settings save/back not found",
    "orbit prompt chip missing",
    "flow video not ready",
    "flow generation failed",
    "download too small",
)


def is_transient_ui_error(exc: BaseException) -> bool:
    msg = str(exc).lower()
    return any(m in msg for m in _TRANSIENT_UI_MARKERS)


def settle_after_nav(page, wait_ms: int = 1200) -> None:
    """Wait out Flow SPA navigations so page.evaluate won't race a destroy."""
    try:
        page.wait_for_load_state("domcontentloaded", timeout=20_000)
    except Exception:
        pass
    try:
        page.wait_for_load_state("networkidle", timeout=8_000)
    except Exception:
        pass
    page.wait_for_timeout(wait_ms)


def safe_evaluate(page, script: str, *args, retries: int = 4, pause_ms: int = 700):
    """page.evaluate with retries when Flow navigates mid-call."""
    last: BaseException | None = None
    for attempt in range(1, retries + 1):
        try:
            return page.evaluate(script, *args)
        except Exception as e:
            last = e
            if attempt >= retries or not is_transient_ui_error(e):
                raise
            print(
                f"  evaluate race (retry {attempt}/{retries}): {e}",
                flush=True,
            )
            settle_after_nav(page, wait_ms=pause_ms)
    assert last is not None
    raise last


def recover_flow_home(page) -> None:
    """Best-effort return to Flow home after a UI break."""
    try:
        page.goto(FLOW_HOME, wait_until="domcontentloaded", timeout=120_000)
        settle_after_nav(page, wait_ms=2000)
        dismiss_banners(page)
    except Exception as e:
        print(f"  recover_flow_home skipped: {e}", flush=True)


def dismiss_banners(page) -> None:
    try:
        hit = safe_evaluate(
            page,
            """() => {
              const want = [/^(Agree|I agree|Accept all|Accept)$/i, /^(No thanks|Reject|Decline)$/i, /^close$|^Dismiss$|^Got it$/i];
              for (const re of want) {
                for (const b of document.querySelectorAll('button')) {
                  const t = (b.innerText || '').trim().split('\\n')[0];
                  if (re.test(t)) {
                    try { b.click(); return t; } catch (e) {}
                  }
                }
              }
              return null;
            }""",
        )
        if hit:
            print(f"  dismissed banner via {hit!r}", flush=True)
    except Exception:
        pass
    page.wait_for_timeout(400)


def looks_logged_in(page) -> bool:
    url = (page.url or "").lower()
    if "accounts.google.com" in url and ("signin" in url or "servicelogin" in url):
        return False
    # Project URLs on the multi-login slot are a hard login signal even when
    # body text is mid-hydration after cookie Agree.
    if "flow.google.com" in url and "/project/" in url:
        return True
    try:
        body = page.locator("body").inner_text(timeout=5000)[:3000]
    except Exception:
        # Transient — treat /u/N/ Flow home as logged-in enough to continue.
        return "flow.google.com" in url and ("/u/" in url or url.rstrip("/").endswith("flow.google.com"))
    low = body.lower()
    if "sign in" in low and "google flow" in low and "ultra" not in low:
        return False
    # Flow now serves from flow.google.com (labs.google/fx/tools/flow redirects).
    on_flow = ("labs.google" in url) or ("flow.google.com" in url)
    return on_flow and (
        "ultra" in low
        or "new project" in low
        or "/project/" in url
        or "create a character" in low
        or "create characters" in low
        or "flow music" in low
        or "try the google flow agent" in low
        or "what do you want to create" in low
        or "all media" in low
    )


def visible_button(page, *needles: str):
    """Return first visible button whose inner_text contains all needles."""
    needles_l = [n.lower() for n in needles]
    buttons = page.locator("button")
    for i in range(buttons.count()):
        b = buttons.nth(i)
        try:
            box = b.bounding_box()
            if not box or box["width"] < 2 or box["height"] < 2:
                continue
            text = (b.inner_text(timeout=400) or "").lower().replace("\n", " ")
            if all(n in text for n in needles_l):
                return b
        except Exception:
            continue
    return None


def click_visible(page, *needles: str, timeout: int = 8000) -> bool:
    b = visible_button(page, *needles)
    if not b:
        return False
    b.click(timeout=timeout)
    return True


def editor_box(page) -> dict | None:
    """Locate the Flow create prompt box (Slate legacy or 2026 textarea/contenteditable)."""
    try:
        return safe_evaluate(
            page,
            """() => {
              const cands = [];
              const push = (el) => {
                if (!el) return;
                const r = el.getBoundingClientRect();
                if (r.width < 80 || r.height < 16) return;
                if (r.bottom < 0 || r.top > (window.innerHeight || 900)) return;
                cands.push({el, r, score: r.width * Math.min(Math.max(r.height, 18), 120) + (r.y > 200 ? 5000 : 0) + (r.y > 600 ? 8000 : 0)});
              };
              push(document.querySelector('[data-slate-editor="true"]'));
              for (const el of document.querySelectorAll(
                'textarea, [contenteditable="true"], [role="textbox"]'
              )) push(el);
              cands.sort((a, b) => b.score - a.score);
              if (!cands.length) return null;
              const r = cands[0].r;
              return {w: r.width, h: r.height, x: r.x, y: r.y};
            }""",
            retries=3,
            pause_ms=500,
        )
    except Exception:
        return None


def editor_usable(page) -> bool:
    """True when the agent prompt editor is on-screen and wide enough to type."""
    box = editor_box(page)
    if not box or box["w"] < 50:
        return False
    # Closed session leaves a 0×0 or off-viewport editor node in the DOM
    try:
        vw = page.viewport_size["width"] if page.viewport_size else 1440
        vh = page.viewport_size["height"] if page.viewport_size else 900
    except Exception:
        vw, vh = 1440, 900
    return 0 <= box["x"] < vw - 40 and 0 <= box["y"] < vh - 20


def ensure_agent_session(page) -> None:
    """Make sure the right-hand agent session + prompt bar are open."""
    if editor_usable(page):
        return
    # Prefer JS clicks — Playwright locator clicks often hang on Flow overlays.
    try:
        safe_evaluate(
            page,
            """() => {
              const clickMatch = (re) => {
                for (const el of document.querySelectorAll('button,div,[role="button"]')) {
                  const t = (el.innerText || '').trim().replace(/\\n/g, ' ');
                  if (re.test(t)) { el.click(); return t.slice(0, 60); }
                }
                return null;
              };
              clickMatch(/history/i);
              // session row
              for (const el of document.querySelectorAll('button,div,[role="button"]')) {
                const t = (el.innerText || '').trim();
                const r = el.getBoundingClientRect();
                if (r.width > 120 && r.height > 24 && r.x > 900 &&
                    /untitled|session|orbit|video|cinematic/i.test(t) && t.length < 80) {
                  el.click(); return;
                }
              }
              clickMatch(/new session|edit_square/i);
            }""",
        )
    except Exception as e:
        print(f"  ensure_agent_session race: {e}", flush=True)
        settle_after_nav(page, wait_ms=800)
    page.wait_for_timeout(1200)
    if editor_usable(page):
        return
    try:
        safe_evaluate(
            page,
            """() => {
              for (const b of document.querySelectorAll('button')) {
                const t = (b.innerText || '').trim().replace(/\\n/g, ' ');
                if (/new session|untitled session/i.test(t)) { b.click(); return; }
              }
            }""",
        )
    except Exception:
        pass
    page.wait_for_timeout(1200)


def _ensure_project_once(page) -> str:
    """Single attempt to land inside a Flow project editor."""
    if "/project/" not in (page.url or ""):
        page.goto(FLOW_HOME, wait_until="domcontentloaded", timeout=120_000)
        settle_after_nav(page, wait_ms=2000)
        dismiss_banners(page)
        if not looks_logged_in(page):
            raise RuntimeError(
                "Not logged into Google Flow.\n"
                "Run once with --login on the Ultra Google account:\n"
                "  python3 04_Audio/tools/orbit_flow_veo_ui.py --login"
            )
        clicked_new = click_visible(page, "new project")
        if not clicked_new:
            # Material button often renders as "add\nNew project"
            clicked_new = bool(
                page.evaluate(
                    """() => {
                      for (const b of document.querySelectorAll('button')) {
                        const t = (b.innerText || '').replace(/\n/g, ' ').trim();
                        if (/^add\\s*new project$/i.test(t) || /^new project$/i.test(t)) {
                          b.click(); return true;
                        }
                      }
                      return false;
                    }"""
                )
            )
        if not clicked_new:
            # Open most recent project card
            href = safe_evaluate(
                page,
                """() => {
                  const a = document.querySelector('a[href*="/project/"]');
                  return a ? a.href : null;
                }""",
            )
            if not href:
                raise RuntimeError("Could not find New project or existing Flow project")
            page.goto(href, wait_until="domcontentloaded", timeout=120_000)
        else:
            page.wait_for_url("**/project/**", timeout=60_000)
        settle_after_nav(page, wait_ms=2000)
    else:
        page.wait_for_timeout(800)
    dismiss_banners(page)
    # Wait for agent prompt
    deadline = time.time() + 45
    while time.time() < deadline:
        try:
            ensure_agent_session(page)
        except Exception as e:
            if not is_transient_ui_error(e):
                raise
            settle_after_nav(page, wait_ms=800)
        if editor_usable(page):
            break
        page.wait_for_timeout(500)
    if "/project/" not in (page.url or ""):
        raise RuntimeError(f"Not in Flow project: {page.url}")
    if not editor_usable(page):
        raise RuntimeError(
            "Flow agent prompt editor not visible — open a session in the UI"
        )
    return page.url


def ensure_project(page, *, attempts: int = 3) -> str:
    """Land inside a Flow project editor. Retries transient SPA races."""
    last: BaseException | None = None
    for attempt in range(1, attempts + 1):
        try:
            return _ensure_project_once(page)
        except Exception as e:
            last = e
            if "not logged into google flow" in str(e).lower():
                raise
            if attempt >= attempts or not is_transient_ui_error(e):
                raise
            print(
                f"  ensure_project retry {attempt}/{attempts}: {e}",
                flush=True,
            )
            recover_flow_home(page)
    assert last is not None
    raise last


def is_omni_model(model: str) -> bool:
    """True when the model label refers to Flow Omni 1.2 Flash."""
    return bool(OMNI_1_2_MODEL_RE.match((model or "").strip()))


def is_retired_model(model: str) -> bool:
    """True when the model is scheduled for Google Flow retirement on 5 Dec 2026."""
    low = (model or "").strip().lower()
    return any(low == m.lower() for m in RETIRED_FLOW_MODELS)


def normalize_flow_model_label(raw: str) -> str:
    """Strip Flow dropdown chrome (icons, arrow_drop_down, 'Leaving 5 Dec' badge)."""
    text = (raw or "").strip()
    if not text:
        return ""
    first = text.splitlines()[0].strip()
    first = re.sub(r"\s*arrow_drop_down\s*", " ", first, flags=re.I)
    first = re.sub(r"^volume_up\s*", "", first, flags=re.I)
    first = re.sub(r"\s*\|\s*Leaving\s+.*$", "", first, flags=re.I)
    first = re.sub(r"\s+Leaving\s+\d+\s+[A-Za-z]+.*$", "", first, flags=re.I)
    return " ".join(first.split())


def resolve_flow_model(
    model: str,
    *,
    lower_priority: bool = False,
    allow_omni_1_2: bool = False,
) -> str:
    """Normalize aliases, apply --lower-priority, and validate against Flow lineup."""
    raw = normalize_flow_model_label(model)
    canonical = FLOW_MODEL_ALIASES.get(raw.lower(), raw)
    if lower_priority:
        if canonical.lower() in (
            MODEL_VEO_LITE.lower(),
            MODEL_VEO_LITE_LOWER_PRIORITY.lower(),
        ):
            canonical = MODEL_VEO_LITE_LOWER_PRIORITY
        else:
            raise RuntimeError(
                f"--lower-priority is only available for {MODEL_VEO_LITE!r} "
                f"({MODEL_VEO_LITE_LOWER_PRIORITY!r}), not {canonical!r}"
            )
    return assert_veo3_model(canonical, allow_omni_1_2=allow_omni_1_2)


def assert_veo3_model(model: str, *, allow_omni_1_2: bool = False) -> str:
    """Validate a Flow video model label (Veo 3.x, or opt-in Omni 1.2 Flash).

    Keeps Orbit CG strictly Veo-only by default (allow_omni_1_2=False) while
    supporting Veo 3.1 - Lite [Lower Priority] and HOS post-5 Dec Omni 1.2 Flash
    when allow_omni_1_2=True. Always refuses Omni 1.1 Flash and Nano Banana.
    """
    label = normalize_flow_model_label(model)
    if OMNI_1_2_MODEL_RE.match(label):
        if allow_omni_1_2:
            return MODEL_OMNI_1_2_FLASH
        raise RuntimeError(
            f"Refusing {label!r} without explicit opt-in (allow_omni_1_2=True / --allow-omni). "
            f"Default video path requires Veo 3.x (e.g. {MODEL_VEO_LITE!r} or {MODEL_VEO_QUALITY!r})."
        )
    if any(bad.lower() in label.lower() for bad in FORBIDDEN_VIDEO_MODELS) or re.search(
        r"\bomni\b", label, re.I
    ):
        raise RuntimeError(
            f"Refusing forbidden/retired video model {label!r}. Use Veo 3.x "
            f"(e.g. {MODEL_VEO_LITE!r}, {MODEL_VEO_LITE_LOWER_PRIORITY!r}, {MODEL_VEO_QUALITY!r}) "
            f"or opt-in {MODEL_OMNI_1_2_FLASH!r} (--allow-omni)."
        )
    m = VEO3_MODEL_RE.match(label)
    if not m:
        raise RuntimeError(
            f"Expected a Veo 3 model like {MODEL_VEO_LITE!r}, "
            f"{MODEL_VEO_LITE_LOWER_PRIORITY!r}, or {MODEL_VEO_QUALITY!r}, got {label!r}"
        )
    ver = m.group(1) or ""
    tier_raw = " ".join(m.group(2).split())
    low_tier = tier_raw.lower()
    if low_tier.startswith("lite") and "lower priority" in low_tier:
        return f"Veo 3{ver} - Lite [Lower Priority]"
    return f"Veo 3{ver} - {tier_raw.capitalize()}"


# Clear alias for post-5 Dec callers that allow both Veo 3.1 and Omni 1.2 Flash.
assert_flow_video_model = assert_veo3_model


def read_selected_video_model(page) -> str | None:
    """Read the currently selected Flow video-generation model label."""
    raw = page.evaluate(
        """() => {
          const clean = (txt) => {
            const first = String(txt || '').trim().split('\\n')[0].trim();
            return first
              .replace(/\\s*arrow_drop_down\\s*/i, '')
              .replace(/^volume_up\\s*/i, '')
              .trim();
          };
          const direct = document.querySelector('button[aria-label="Select model family"]');
          if (direct) {
            const c = clean(direct.innerText || '');
            if (c) return c;
          }
          for (const b of document.querySelectorAll('button')) {
            const t = (b.innerText || '').trim().replace(/\\n/g, ' ');
            if (/Veo 3|Omni\\b/i.test(t) && /arrow_drop_down/.test(t)) {
              return clean(b.innerText || '');
            }
          }
          // Closed pill may show "Video · 720p · 8s" — open state is authoritative.
          return null;
        }"""
    )
    return normalize_flow_model_label(raw) if raw else None


def _ensure_create_prompt_mode(page) -> None:
    """Ensure Create generates Veo video — not Agent chat.

    Sep 2026 Flow UI: the prompt-bar ``Agent`` chip
    (``agent-mode-chip`` / ``agent-mode-chip-checked``) routes arrow_forward
    into chat. Progress can hit 100% with zero media. For scenery/I2V mint
    we must leave Agent OFF so ``Start generation`` runs Veo.
    """
    for _ in range(3):
        state = page.evaluate(
            """() => {
              const chips = [...document.querySelectorAll('button.agent-mode-chip, button')];
              for (const b of chips) {
                const t = (b.innerText || '').trim();
                if (t !== 'Agent') continue;
                const checked = b.classList.contains('agent-mode-chip-checked')
                  || b.getAttribute('aria-pressed') === 'true';
                return {
                  found: true,
                  checked,
                  cls: (b.className || '').toString(),
                };
              }
              return {found: false, checked: false, cls: ''};
            }"""
        )
        if not state.get("found"):
            print("  create-mode: Agent chip not found (ok if UI variant)", flush=True)
            return
        if not state.get("checked"):
            # Confirm Video settings trigger is present (Create/Veo mode).
            has_video = page.evaluate(
                """() => [...document.querySelectorAll('button')].some(b => {
                  const t = (b.innerText || '').replace(/\\n/g, ' ');
                  const a = b.getAttribute('aria-label') || '';
                  return /Settings trigger/i.test(a) || /Video\\s*·/i.test(t) || /Veo/i.test(t);
                })"""
            )
            print(
                f"  create-mode: Agent OFF video_settings={bool(has_video)}",
                flush=True,
            )
            return
        print("  create-mode: Agent ON → clicking chip to disable", flush=True)
        page.evaluate(
            """() => {
              for (const b of document.querySelectorAll('button')) {
                if ((b.innerText || '').trim() !== 'Agent') continue;
                b.click();
                return true;
              }
              return false;
            }"""
        )
        page.wait_for_timeout(700)
    raise RuntimeError(
        "Flow Agent chip stayed ON — Create would chat instead of minting Veo. "
        "Turn Agent off manually on Mini, then retry."
    )


def _open_agent_settings_drawer(page) -> None:
    """Open the right-rail Agent settings drawer (tune / aria-label=Settings)."""
    opened = page.evaluate(
        r"""() => {
          for (const b of document.querySelectorAll('button')) {
            const a = (b.getAttribute('aria-label') || '').trim();
            const t = (b.innerText || '').trim();
            if (a === 'Settings' || t === 'tune') { b.click(); return a || t; }
          }
          return null;
        }"""
    )
    if not opened:
        raise RuntimeError("Flow Settings (tune) button not found")
    page.wait_for_timeout(900)
    ok = page.evaluate(
        r"""() => /Agent settings|Video generation default|Image generation default/i
          .test(document.body.innerText || '')"""
    )
    if not ok:
        raise RuntimeError("Flow Agent settings drawer did not open")


def _lock_veo_in_agent_settings(
    page, model: str, *, allow_omni_1_2: bool = False
) -> str:
    """In Agent settings: Never confirm, pick requested model under Video generation default, Save."""
    model = assert_veo3_model(model, allow_omni_1_2=allow_omni_1_2)
    _open_agent_settings_drawer(page)

    page.evaluate(
        r"""() => {
          for (const el of document.querySelectorAll('button,label,div,span')) {
            const t = (el.innerText || '').trim();
            if (t === 'Never') { el.click(); return true; }
          }
          return false;
        }"""
    )
    page.wait_for_timeout(250)

    page.evaluate(
        r"""() => {
          const labels = [...document.querySelectorAll('span,div')].filter(
            el => (el.innerText || '').trim() === 'Video generation default'
          );
          if (!labels.length) return false;
          const y0 = labels[0].getBoundingClientRect().y;
          let best = null;
          for (const b of document.querySelectorAll('button')) {
            const t = (b.innerText || '').replace(/\n/g, ' ');
            const r = b.getBoundingClientRect();
            if (r.y < y0 || r.y > y0 + 120) continue;
            if (/crop_16_9|\b16:9\b/.test(t)) {
              if (!best || r.y < best.y) best = {b, y: r.y};
            }
          }
          if (best) { best.b.click(); return true; }
          return false;
        }"""
    )
    page.wait_for_timeout(200)

    page.evaluate(
        r"""() => {
          const labels = [...document.querySelectorAll('span,div')].filter(
            el => (el.innerText || '').trim() === 'Video generation default'
          );
          if (!labels.length) return false;
          const y0 = labels[0].getBoundingClientRect().y;
          for (const b of document.querySelectorAll('button')) {
            const t = (b.innerText || '').trim();
            const r = b.getBoundingClientRect();
            if (r.y < y0 + 40 || r.y > y0 + 200) continue;
            if (t === 'x1') { b.click(); return true; }
          }
          return false;
        }"""
    )
    page.wait_for_timeout(200)

    opened = page.evaluate(
        r"""() => {
          const labels = [...document.querySelectorAll('span,div')].filter(
            el => (el.innerText || '').trim() === 'Video generation default'
          );
          if (!labels.length) return 'no-label';
          const y0 = labels[0].getBoundingClientRect().y;
          let best = null;
          for (const b of document.querySelectorAll('button')) {
            const t = (b.innerText || '').replace(/\n/g, ' ').trim();
            const r = b.getBoundingClientRect();
            if (r.y < y0 || r.y > y0 + 220) continue;
            if (/Omni|Veo|arrow_drop_down/i.test(t)) {
              if (!best || r.y > best.y) best = {b, t, y: r.y};
            }
          }
          if (!best) return 'no-dropdown';
          best.b.click();
          return best.t;
        }"""
    )
    print(f"  video model dropdown: {opened!r}", flush=True)
    page.wait_for_timeout(700)

    selected = page.evaluate(
        r"""(target) => {
          const needle = String(target || '').trim().toLowerCase();
          for (const b of document.querySelectorAll('[role=menuitem], [role=option], button')) {
            const first = (b.innerText || '').trim().split('\n')[0]
              .replace(/^volume_up\s*/i, '')
              .replace(/\s*arrow_drop_down\s*/i, '')
              .trim();
            if (first.toLowerCase() === needle) {
              b.click();
              return first;
            }
          }
          return null;
        }""",
        model,
    )
    if not selected:
        raise RuntimeError(f"Could not select exact video model {model!r} in Agent settings")
    print(f"  video model selected: {selected}", flush=True)
    page.wait_for_timeout(400)

    saved = page.evaluate(
        r"""() => {
          for (const b of document.querySelectorAll('button')) {
            if ((b.innerText || '').trim() === 'Save') { b.click(); return true; }
          }
          return false;
        }"""
    )
    if not saved:
        raise RuntimeError("Flow Agent settings Save button not found")
    page.wait_for_timeout(900)
    return selected


def _prompt_settings_popover_open(page) -> bool:
    """Return True iff Flow's prompt-bar settings popover is visibly open."""
    return bool(
        page.evaluate(
            r"""() => {
              const visible = e => {
                const r = e.getBoundingClientRect();
                const s = getComputedStyle(e);
                return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
              };
              const shown = q => [...document.querySelectorAll(q)].filter(visible);
              if (shown('button[aria-label="Select model family"]').length > 0) return true;
              const modeCtrls = shown('button[role=tab], button[role=radio], [role=tab], [role=radio]')
                .filter(b => {
                  const aria = (b.getAttribute('aria-label') || '').trim();
                  if (/Settings trigger/i.test(aria)) return false;
                  const r = b.getBoundingClientRect();
                  const t = (b.innerText || '').trim().replace(/\n/g, ' ');
                  return r.width > 20 && r.height > 10 && /\bImage\b|\bVideo\b/i.test(t);
                });
              if (modeCtrls.length > 0) return true;
              return shown('button').some(b => {
                const aria = (b.getAttribute('aria-label') || '').trim();
                if (/Settings trigger/i.test(aria)) return false;
                const t = (b.innerText || '').trim().replace(/\n/g, ' ');
                return /arrow_drop_down/i.test(t) && /Veo 3|Omni|Nano Banana/i.test(t);
              });
            }"""
        )
    )


def _has_prompt_settings_pill(page) -> bool:
    """Return True if a visible prompt-bar Settings trigger / settings pill exists."""
    return bool(
        page.evaluate(
            r"""() => {
              const visible = e => {
                const r = e.getBoundingClientRect();
                const s = getComputedStyle(e);
                return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
              };
              const buttons = [...document.querySelectorAll('button')].filter(visible);
              if (buttons.some(b =>
                (b.getAttribute('aria-label') || '').trim() === 'Settings trigger' &&
                !b.disabled && b.getAttribute('aria-disabled') !== 'true'
              )) {
                return true;
              }
              return buttons.some(b => {
                const r = b.getBoundingClientRect();
                return r.width > 40 && r.height > 16
                  && !b.disabled && b.getAttribute('aria-disabled') !== 'true'
                  && /Nano Banana|Video ·|Omni Flash|Omni 1|Veo 3|crop_16_9/.test(b.innerText || '');
              });
            }"""
        )
    )


def _open_prompt_settings_pill(page) -> None:
    """Click the prompt-bar settings pill (preferring aria-label='Settings trigger') and verify it opened."""
    if _prompt_settings_popover_open(page):
        return
    box = page.evaluate(
        r"""() => {
          const visible = e => {
            const r = e.getBoundingClientRect();
            const s = getComputedStyle(e);
            return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
          };
          const enabled = e => !e.disabled && e.getAttribute('aria-disabled') !== 'true';
          const buttons = [...document.querySelectorAll('button')].filter(visible).filter(enabled);
          const trigger = buttons.find(b => (b.getAttribute('aria-label') || '').trim() === 'Settings trigger');
          const target = trigger || buttons.find(b => {
            const r = b.getBoundingClientRect();
            return r.width > 40 && r.height > 16
              && /Nano Banana|Video ·|Omni Flash|Omni 1|Veo 3|crop_16_9/.test(b.innerText || '');
          });
          if (!target) return null;
          const r = target.getBoundingClientRect();
          const x = (r.x ?? r.left) + r.width / 2;
          const y = (r.y ?? r.top) + r.height / 2;
          return { x, y, t: (target.innerText || '').trim().slice(0, 80) };
        }"""
    )
    if not box:
        raise RuntimeError("Flow prompt settings pill not found")
    page.mouse.click(box["x"], box["y"])
    page.wait_for_timeout(900)
    if not _prompt_settings_popover_open(page):
        raise RuntimeError("Flow prompt settings popover did not open")


def _select_video_tab(page) -> None:
    """Select the Video tab inside the prompt settings popover (not Image/Nano Banana)."""
    # Sep 2026 Flow: Image/Video controls are often role=radio (not role=tab).
    tabs = page.evaluate(
        """() => [...document.querySelectorAll(
          'button[role=tab], button[role=radio], [role=tab], [role=radio]'
        )].map(b => {
          const r = b.getBoundingClientRect();
          return {
            t: (b.innerText || '').trim().replace(/\\n/g, ' '),
            sel: b.getAttribute('aria-selected') || b.getAttribute('aria-checked'),
            x: r.x + r.width / 2,
            y: r.y + r.height / 2,
            w: r.width,
            h: r.height,
          };
        }).filter(b => b.w > 20 && b.h > 10 && /\\bImage\\b|\\bVideo\\b/i.test(b.t))"""
    )
    video = next((t for t in (tabs or []) if re.search(r"\bVideo\b", t["t"], re.I)), None)
    if not video:
        # Popover may already be on video-only chrome (Omni/Veo dropdown visible)
        if page.locator("button").filter(has_text="Omni Flash").count() or page.locator(
            "button"
        ).filter(has_text="Veo 3").count() or page.locator("button").filter(
            has_text="Video ·"
        ).count():
            return
        raise RuntimeError("Flow Image/Video tabs not found in settings popover")
    if video.get("sel") not in {"true", "True"}:
        # JS click often fails to flip aria-selected — use mouse.
        page.mouse.click(video["x"], video["y"])
        page.wait_for_timeout(900)


def _select_veo_from_dropdown(
    page, model: str, *, allow_omni_1_2: bool = False
) -> str:
    """Open Flow video model dropdown and pick the exact requested model."""
    model = assert_veo3_model(model, allow_omni_1_2=allow_omni_1_2)
    dd = page.locator("button").filter(has_text="arrow_drop_down")
    # Prefer Flow's explicit model-family picker button first (verified 25 Nov 2026).
    model_dd = page.locator('button[aria-label="Select model family"]')
    if model_dd.count() == 0:
        model_dd = page.locator("button").filter(has_text="Veo 3").filter(
            has_text="arrow_drop_down"
        )
    if model_dd.count() == 0:
        model_dd = page.locator("button").filter(has_text="Omni").filter(
            has_text="Flash"
        ).filter(has_text="arrow_drop_down")
    if model_dd.count() == 0:
        model_dd = dd
    if model_dd.count() == 0:
        raise RuntimeError("Flow video model dropdown not found")

    current = normalize_flow_model_label(model_dd.last.inner_text() or "")
    if current.lower() != model.lower():
        model_dd.last.click(timeout=5000, force=True)
        page.wait_for_timeout(800)
        # Match the exact first line (stripping any 'Leaving 5 Dec' badge) so
        # 'Veo 3.1 - Lite' never collides with 'Veo 3.1 - Lite [Lower Priority]'.
        clicked = page.evaluate(
            """(model) => {
              const needle = String(model || '').trim().toLowerCase();
              const clean = (txt) => String(txt || '').trim().split('\\n')[0]
                .replace(/^volume_up\\s*/i, '')
                .replace(/\\s*arrow_drop_down\\s*/i, '')
                .trim();
              const items = [...document.querySelectorAll('[role=menuitem], [role=option], [role=menuitemradio]')];
              for (const el of items) {
                const first = clean(el.innerText || '');
                if (first.toLowerCase() === needle) {
                  el.click();
                  return first;
                }
              }
              return null;
            }""",
            model,
        )
        if not clicked:
            raise RuntimeError(f"Flow video model menu item not found: {model!r}")
        page.wait_for_timeout(500)

    selected = read_selected_video_model(page) or ""
    if not selected:
        selected = normalize_flow_model_label(model_dd.last.inner_text() or "")
    if selected.lower() != model.lower():
        raise RuntimeError(
            f"Flow video model mismatch: expected {model!r}, got {selected!r}"
        )
    return selected


def _set_video_aspect_and_outputs(
    page,
    *,
    frames_mode: bool = False,
    ingredients_mode: bool = False,
    aspect: str = "16:9",
    duration_s: int = 8,
    resolution: str = "720p",
    model: str = DEFAULT_MODEL,
) -> None:
    """Configure Flow video mode (Frames/Ingredients), aspect, resolution/duration, and x1.

    Mouse-click radio buttons — JS el.click() often fails to flip aria-checked here
    (same bug as the Image/Video tab).
    """
    if aspect not in ALLOWED_ASPECTS:
        raise ValueError(f"Unsupported aspect {aspect!r}; expected one of {ALLOWED_ASPECTS}")
    duration_i = int(duration_s)
    omni = is_omni_model(model)
    if omni:
        if resolution != "720p":
            raise ValueError(
                f"Refusing Omni 1.2 Flash resolution {resolution!r}; HOS requires '720p'"
            )
        if not (OMNI_1_2_MIN_S <= duration_i <= OMNI_1_2_MAX_S):
            raise ValueError(
                f"Omni 1.2 Flash duration must be {OMNI_1_2_MIN_S}-{OMNI_1_2_MAX_S}s, got {duration_i}s"
            )
    else:
        if duration_i not in VEO3_DURATIONS_S:
            raise ValueError(
                f"Veo 3.1 duration must be one of {VEO3_DURATIONS_S}s, got {duration_i}s"
            )

    def _mouse_click_match(kind: str) -> str | None:
        box = page.evaluate(
            """(kind) => {
              for (const b of document.querySelectorAll('button,[role=radio]')) {
                const aria = (b.getAttribute('aria-label') || '').trim();
                if (/Settings trigger/i.test(aria)) continue;
                const t = (b.innerText || '').trim().replace(/\\n/g, ' ');
                let ok = false;
                if (kind === 'frames') ok = /crop_free|\\bFrames\\b/i.test(t) && t.length < 40;
                else if (kind === 'ingredients') ok = /Ingredients|chrome_extension/i.test(t) && t.length < 50;
                else if (kind === '16:9') ok = (/crop_16_9/.test(t) || /\\b16:9\\b/.test(t)) && t.length < 30;
                else if (kind === '9:16') ok = (/crop_9_16/.test(t) || /\\b9:16\\b/.test(t)) && t.length < 30;
                else if (kind === '720p') ok = /^720p$/i.test(t);
                else if (kind === '4s' || kind === '6s' || kind === '8s') ok = t === kind;
                else if (kind === 'x1') ok = t === 'x1';
                if (!ok) continue;
                const r = b.getBoundingClientRect();
                if (r.width < 8 || r.height < 8) continue;
                return { x: r.x + r.width / 2, y: r.y + r.height / 2, t };
              }
              return null;
            }""",
            kind,
        )
        if not box:
            return None
        page.mouse.click(box["x"], box["y"])
        page.wait_for_timeout(350)
        return box.get("t")

    if frames_mode:
        _mouse_click_match("frames")
    elif ingredients_mode:
        _mouse_click_match("ingredients")

    _mouse_click_match(aspect)
    if omni:
        res_clicked = _mouse_click_match("720p")
        if res_clicked is None:
            raise RuntimeError("Omni 1.2 Flash 720p resolution control not found")
        slider_val = duration_i - OMNI_1_2_MIN_S
        set_len = page.evaluate(
            """(targetVal) => {
              const s = document.querySelector('input[type="range"][aria-label="Length"]');
              if (!s) return null;
              const setter = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype, 'value'
              )?.set;
              if (setter) setter.call(s, String(targetVal));
              else s.value = String(targetVal);
              s.dispatchEvent(new Event('input', { bubbles: true }));
              s.dispatchEvent(new Event('change', { bubbles: true }));
              return { value: s.value, min: s.min, max: s.max };
            }""",
            slider_val,
        )
        if not set_len:
            raise RuntimeError("Omni 1.2 Flash Length slider (aria-label='Length') not found")
        page.wait_for_timeout(300)
        print(
            f"  omni settings resolution={res_clicked!r} length={duration_i}s (slider={set_len})",
            flush=True,
        )
    else:
        _mouse_click_match(f"{duration_i}s")
    clicked_x1 = _mouse_click_match("x1")
    print(f"  outputs clicked x1={clicked_x1!r}", flush=True)


def configure_veo_settings(
    page,
    *,
    model: str = DEFAULT_MODEL,
    frames_mode: bool = False,
    ingredients_mode: bool = False,
    aspect: str = "16:9",
    duration_s: int = 8,
    resolution: str = "720p",
    lower_priority: bool = False,
    allow_omni: bool = False,
) -> None:
    """Lock Flow Create settings to the requested video model, aspect, duration and x1.

    Supports pre-cutover Veo 3.1 Fast/Quality and post-5 Dec 2026 Veo 3.1 Lite,
    Veo 3.1 Lite [Lower Priority], and opt-in Omni 1.2 Flash (720p).
    """
    model = resolve_flow_model(
        model, lower_priority=lower_priority, allow_omni_1_2=allow_omni
    )
    dismiss_banners(page)
    _ensure_create_prompt_mode(page)

    # --- Primary prompt-bar Settings trigger popover path (post-5 Dec Flow) ---
    # Try prompt-bar Settings trigger BEFORE any Agent settings / tune fallback:
    # top-right button[aria-label="Settings"] now opens workspace view settings whose
    # backdrop intercepts Settings trigger clicks (J4640 / J5252).
    if _prompt_settings_popover_open(page) or _has_prompt_settings_pill(page):
        try:
            _open_prompt_settings_pill(page)
            _select_video_tab(page)
            selected = _select_veo_from_dropdown(
                page, model, allow_omni_1_2=allow_omni
            )
            _set_video_aspect_and_outputs(
                page,
                frames_mode=frames_mode,
                ingredients_mode=ingredients_mode,
                aspect=aspect,
                duration_s=duration_s,
                resolution=resolution,
                model=selected,
            )
            print(f"  video model locked: {selected}", flush=True)
            page.keyboard.press("Escape")
            page.wait_for_timeout(500)
            print("  settings closed via escape (prompt pill)", flush=True)
            return
        except ValueError:
            raise
        except Exception as e:
            print(f"  prompt-pill settings path failed ({e}); trying legacy fallbacks…", flush=True)
            try:
                page.keyboard.press("Escape")
            except Exception:
                pass
            page.wait_for_timeout(400)

    # --- Legacy Sep 2026 Agent settings drawer fallback (only if prompt pill absent/failed) ---
    # Skip Agent drawer when non-default aspect/duration/Omni needs prompt popover.
    if aspect == "16:9" and duration_s == 8 and not is_omni_model(model):
        try:
            selected = _lock_veo_in_agent_settings(
                page, model, allow_omni_1_2=allow_omni
            )
            print(f"  video model locked via Agent settings: {selected}", flush=True)
            return
        except ValueError:
            raise
        except Exception as e:
            print(f"  Agent settings path failed ({e}); trying legacy tune…", flush=True)
            try:
                page.keyboard.press("Escape")
            except Exception:
                pass
            page.wait_for_timeout(400)

    # --- Legacy Agent tune/Settings path ---
    # Enter Agent mode if tune is only available there
    if not visible_button(page, "tune") and not visible_button(page, "settings"):
        page.evaluate(
            """() => {
              for (const b of document.querySelectorAll('button')) {
                if ((b.innerText || '').trim() === 'Agent') { b.click(); return; }
              }
            }"""
        )
        page.wait_for_timeout(800)
    if not click_visible(page, "tune"):
        if not click_visible(page, "settings"):
            raise RuntimeError("Flow Settings (tune) button not found")
    page.wait_for_timeout(900)

    # Never auto-spend confirmations (JS avoids header intercepts)
    page.evaluate(
        """() => {
          for (const b of document.querySelectorAll('button')) {
            const t = (b.innerText || '').trim().replace(/\\n/g, ' ');
            if (/Never/.test(t) && /confirm|credits|Agent will generate/i.test(t)) {
              b.click(); return true;
            }
          }
          for (const el of document.querySelectorAll('span,label,div')) {
            if ((el.innerText || '').trim() === 'Never') { el.click(); return true; }
          }
          return false;
        }"""
    )
    page.wait_for_timeout(200)

    # Video defaults: 16:9 + x1 (video section is lower in the panel)
    page.evaluate(
        """() => {
          for (const b of document.querySelectorAll('button')) {
            const t = (b.innerText || '').trim().replace(/\\n/g, ' ');
            const r = b.getBoundingClientRect();
            if (r.y > 500 && t.includes('16:9')) b.click();
          }
          const x1 = [...document.querySelectorAll('button')].filter(
            (b) => (b.innerText || '').trim() === 'x1'
          );
          if (x1.length >= 2) x1[1].click();
          else if (x1.length === 1) x1[0].click();
        }"""
    )
    page.wait_for_timeout(200)

    selected = _select_veo_from_dropdown(
        page, model, allow_omni_1_2=allow_omni
    )
    print(f"  video model locked: {selected}", flush=True)

    # JS click — Playwright click() can hang forever if the Save control is obscured.
    # Save often triggers a navigation; settle before any follow-up evaluate.
    saved = safe_evaluate(
        page,
        """() => {
          for (const b of document.querySelectorAll('button')) {
            const t = (b.innerText || '').trim();
            if (t === 'Save' || t.startsWith('Save')) { b.click(); return 'save'; }
          }
          for (const b of document.querySelectorAll('button')) {
            const t = (b.innerText || '').trim();
            if (t === 'Back' || /arrow_back/i.test(t)) { b.click(); return 'back'; }
          }
          return null;
        }""",
    )
    if not saved:
        page.keyboard.press("Escape")
        saved = "escape"
    print(f"  settings closed via {saved}", flush=True)
    settle_after_nav(page, wait_ms=900)

    # Legacy path may leave us in Agent mode — return to Create pill mode
    try:
        _ensure_create_prompt_mode(page)
    except Exception:
        pass

    box = editor_box(page)
    if not box or box["w"] < 50:
        if page.get_by_text("Confirm before generating").count():
            try:
                safe_evaluate(
                    page,
                    """() => {
                      for (const b of document.querySelectorAll('button')) {
                        const t = (b.innerText || '').trim();
                        if (/arrow_back|Back/i.test(t)) { b.click(); return; }
                      }
                    }""",
                )
            except Exception:
                pass
            settle_after_nav(page, wait_ms=600)


def upload_orbit_ref(page, ref: Path) -> bool:
    """Upload Orbit reference into the project media library (backup)."""
    if not ref.exists():
        raise FileNotFoundError(ref)
    if not click_visible(page, "add media"):
        raise RuntimeError("Add Media button not found")
    page.wait_for_timeout(600)
    up = page.locator('button:has-text("Upload media")')
    if up.count():
        with page.expect_file_chooser(timeout=10_000) as fc:
            up.first.click()
        fc.value.set_files(str(ref))
    else:
        fi = page.locator('input[type="file"]')
        if fi.count() == 0:
            raise RuntimeError("No Upload media control / file input")
        fi.first.set_input_files(str(ref))
    page.wait_for_timeout(3500)
    page.keyboard.press("Escape")
    page.wait_for_timeout(400)
    return True


def _prompt_attachment_count(page) -> int:
    """Count image chips near the agent prompt editor (not the whole page)."""
    if "/edit/" in (getattr(page, "url", "") or ""):
        return 0
    return page.evaluate(
        """() => {
          if (typeof location !== 'undefined' && String(location.pathname || '').includes('/edit/')) return 0;
          const ed = document.querySelector('[data-slate-editor="true"]');
          if (!ed) return 0;
          const er = ed.getBoundingClientRect();
          // Attachment chips sit just above the slate editor in the composer.
          return [...document.querySelectorAll('img')].filter(i => {
            if (typeof i.closest === 'function' && i.closest(
              'flow-image-tile,flow-tile-container,flow-grid-tile-container,.cdk-overlay-pane,[role="dialog"]'
            )) return false;
            const r = i.getBoundingClientRect();
            if (r.width < 24 || r.height < 24 || r.width > 200) return false;
            // Exclude avatar / header chrome
            if (r.y < 60) return false;
            const nearY = r.y >= er.y - 280 && r.bottom <= er.bottom + 100;
            const nearX = r.x >= er.x - 60 && r.x <= er.right + 60;
            const src = i.currentSrc || i.src || '';
            const isMedia = /media\\.getMediaUrlRedirect|\\/asb\\/|blob:|data:image|flow-content\\.google|googleusercontent/i.test(src);
            return nearY && nearX && isMedia;
          }).length;
        }"""
    )


def _start_frame_present(page) -> bool:
    """True if Ingredients chip OR Frames Start preview is wired near the prompt."""
    if "/edit/" in (getattr(page, "url", "") or ""):
        return False
    if _prompt_attachment_count(page) >= 1:
        return True
    return bool(
        page.evaluate(
            """() => {
              if (typeof location !== 'undefined' && String(location.pathname || '').includes('/edit/')) return false;
              const h = window.innerHeight || 800;
              // Frames Start thumb often sits mid/lower composer; gallery tiles are higher.
              const imgs = [...document.querySelectorAll('img')].filter(i => {
                if (typeof i.closest === 'function' && i.closest(
                  'flow-image-tile,flow-tile-container,flow-grid-tile-container,.cdk-overlay-pane,[role="dialog"]'
                )) return false;
                const r = i.getBoundingClientRect();
                const src = i.currentSrc || i.src || '';
                if (r.width < 28 || r.height < 28 || r.width > 420) return false;
                if (r.y < 80) return false;
                // Prefer lower-half (Start slot / chip); allow mid for taller windows.
                if (r.y < h * 0.35) return false;
                return /flow-content\\.google|\\/asb\\/|googleusercontent|blob:|media\\.getMediaUrlRedirect/i.test(src);
              });
              return imgs.length > 0;
            }"""
        )
    )


def _assert_orbit_identity_ref(ref: Path) -> Path:
    """Refuse quarantine / redesign plates as Orbit identity refs."""
    p = ref.resolve()
    bad_markers = ("_rejected", "orbit-cg-canonical", "flow-ingredient-plain")
    low = str(p).lower()
    if any(m in low for m in bad_markers):
        raise RuntimeError(
            f"Refused off-model Orbit plate: {p}\n"
            "Use orbit-seedance-reference-16x9-v01.png (legacy filename — "
            "identity still only; CG engine is Flow Veo, not Seedance)."
        )
    if "seedance-reference" not in low and "orbit-seedance" not in low:
        print(
            f"  warn: unexpected Orbit identity ref name: {p.name}",
            flush=True,
        )
    return p

# Back-compat alias
_assert_seedance_ref = _assert_orbit_identity_ref


def _open_create_picker(page) -> None:
    """Open the prompt '+' / Create asset picker."""
    ensure_agent_session(page)
    clicked = page.evaluate(
        """() => {
          const ed = document.querySelector('[data-slate-editor="true"]');
          const er = ed ? ed.getBoundingClientRect() : {y: 700, bottom: 900};
          for (const i of document.querySelectorAll('i.google-symbols, span.google-symbols')) {
            const t = (i.textContent || '').trim();
            if (t !== 'add_2' && t !== 'add') continue;
            const b = i.closest('button');
            if (!b) continue;
            const r = b.getBoundingClientRect();
            if (r.y >= er.y - 160 && r.y <= er.bottom + 120) {
              b.click();
              return true;
            }
          }
          return false;
        }"""
    )
    if not clicked:
        btn = page.locator('button:has-text("add_2")')
        if btn.count():
            btn.first.click(timeout=5000)
    page.wait_for_timeout(700)


def _wait_add_to_prompt_enabled(page, *, timeout_s: float = 90) -> bool:
    """Wait until Flow finishes processing the upload and enables Add to Prompt."""
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        st = page.evaluate(
            """() => {
              const btns = [...document.querySelectorAll('button')].filter(b =>
                /^Add to Prompt$/i.test((b.innerText || '').trim())
              );
              if (!btns.length) return {found: false};
              const b = btns[btns.length - 1];
              const disabled =
                b.disabled ||
                b.getAttribute('aria-disabled') === 'true' ||
                /disabled/i.test(b.className || '');
              return {found: true, disabled};
            }"""
        )
        if st.get("found") and not st.get("disabled"):
            return True
        page.wait_for_timeout(1500)
    return False


# One visible overlay option whose own filename token is exactly the stem. Zero or several refuse.
EXACT_ASSET_JS = r"""(stem) => {
  const hits = [...document.querySelectorAll('button[role="option"],[role="option"]')].filter(o => {
    const r = o.getBoundingClientRect();
    if (!(r.width > 0 && r.height > 0)) return false;
    if (!o.closest('.cdk-overlay-pane,[role="dialog"],[role="listbox"],[role="menu"]')) return false;
    const t = ((o.innerText || '') + ' ' + (o.getAttribute('aria-label') || '')).toLowerCase();
    return t.split(/[\s,;]+/).some(w => w.replace(/\.(png|jpe?g|webp)$/, '') === stem);
  });
  if (hits.length !== 1) return 'matches:' + hits.length;
  hits[0].click();
  return 'exact';
}"""


def attach_image_to_prompt(page, ref: Path, *, exact_identity: bool = False) -> bool:
    """Attach an arbitrary still to the Flow agent prompt (HOS start-frame I2V).

    Same upload path as Orbit identity attach, without Orbit filename asserts.

    exact_identity (guarded callers): select only the complete, unique filename
    stem; never a truncated match, an already-active/newest/first asset, or Animate.
    """
    ref = Path(ref).resolve()
    if not ref.exists():
        raise FileNotFoundError(ref)
    ensure_agent_session(page)
    before = _prompt_attachment_count(page)
    print(f"  attaching start frame: {ref.name}", flush=True)

    def _dump_picker(tag: str) -> None:
        try:
            texts = page.evaluate(
                """() => [...document.querySelectorAll('button,[role="button"],[role="tab"]')]
                  .map(b => (b.innerText || b.getAttribute('aria-label') || '').trim())
                  .filter(t => t && t.length < 80)
                  .slice(0, 60)"""
            )
            print(f"  picker[{tag}] buttons={texts[:40]}", flush=True)
        except Exception as e:
            print(f"  picker[{tag}] dump failed: {e}", flush=True)

    def _find_upload_control():
        """Find the control that opens the OS file chooser (not Add/library)."""
        # Prefer accessible name match — Upload first (never bare Add).
        for pattern in (
            r"^Upload media$",
            r"^upload\s*Upload$",
            r"Upload media",
            r"^Upload$",
            r"Upload (image|file|photo|from device)",
            r"From (device|computer)",
        ):
            loc = page.get_by_role("button", name=re.compile(pattern, re.I))
            if loc.count():
                print(f"  found upload role button name={pattern!r}", flush=True)
                return loc.last
        # Visible text / icon fallbacks
        for label in ("Upload media", "Upload", "From device", "From computer"):
            loc = page.locator(f'button:has-text("{label}")')
            if loc.count():
                print(f"  found upload text button {label!r}", flush=True)
                return loc.last
        loc = page.locator(
            'button[aria-label*="Upload" i], button:has(i:text-is("upload")), '
            'button:has(span:text-is("upload")), button:has-text("cloud_upload"), '
            'button:has(i:text-is("cloud_upload"))'
        )
        if loc.count():
            print("  found upload icon control", flush=True)
            return loc.last
        return None

    def _open_media_library_if_needed() -> None:
        """Sep 2026 Flow: + Create often opens a library; Upload lives inside it."""
        if _find_upload_control() is not None:
            return
        # Click Add / create entry points that reveal Upload.
        for pattern in (
            r"^Add$",
            r"Add (media|image|file|to prompt)",
            r"^Create$",
        ):
            loc = page.get_by_role("button", name=re.compile(pattern, re.I))
            if not loc.count():
                continue
            try:
                print(f"  opening media library via {pattern!r}", flush=True)
                loc.last.click(force=True, timeout=4000)
                page.wait_for_timeout(700)
            except Exception:
                continue
            if _find_upload_control() is not None:
                return
        # Material icon-only add buttons
        add_icon = page.locator(
            'button:has(i:text-is("add")), button:has(span:text-is("add")), '
            'button:has-text("add")'
        )
        if add_icon.count():
            try:
                print("  opening media library via add icon", flush=True)
                add_icon.last.click(force=True, timeout=4000)
                page.wait_for_timeout(700)
            except Exception:
                pass

    _open_create_picker(page)
    page.wait_for_timeout(500)

    uploads_tab = page.locator('button:has-text("Uploads")')
    if uploads_tab.count():
        try:
            uploads_tab.first.click(timeout=3000)
            page.wait_for_timeout(400)
        except Exception:
            pass

    _open_media_library_if_needed()
    up = _find_upload_control()
    if up is None:
        page.keyboard.press("Escape")
        page.wait_for_timeout(400)
        _open_create_picker(page)
        page.wait_for_timeout(700)
        uploads_tab = page.locator('button:has-text("Uploads")')
        if uploads_tab.count():
            try:
                uploads_tab.first.click(timeout=3000)
                page.wait_for_timeout(400)
            except Exception:
                pass
        _open_media_library_if_needed()
        up = _find_upload_control()
    if up is None:
        _dump_picker("no-upload")
        fi = page.locator('input[type="file"]')
        if fi.count() == 0:
            raise RuntimeError("Upload media not found in Create picker")
        print("  using hidden file input (no Upload button)", flush=True)
        fi.last.set_input_files(str(ref))
    else:
        try:
            print("  clicking Upload for file chooser…", flush=True)
            with page.expect_file_chooser(timeout=15_000) as fc:
                up.click(force=True)
            fc.value.set_files(str(ref))
        except Exception:
            # Upload click sometimes opens a nested panel; try again.
            page.wait_for_timeout(600)
            up2 = _find_upload_control()
            try:
                if up2 is not None:
                    with page.expect_file_chooser(timeout=12_000) as fc:
                        up2.click(force=True)
                    fc.value.set_files(str(ref))
                else:
                    raise RuntimeError("no upload control on retry")
            except Exception:
                fi = page.locator('input[type="file"]')
                if fi.count() == 0:
                    _dump_picker("chooser-fail")
                    raise RuntimeError("Could not upload start frame to Create picker")
                print("  using hidden file input after Upload click", flush=True)
                fi.last.set_input_files(str(ref))

    print("  uploaded — waiting for Add to Prompt…", flush=True)
    # Upload consent dialog (Sep 2026 Flow): Cancel / I agree — or shorter Agree
    # May stack with cookie "Agree / No thanks" — clear until gone.
    for _ in range(8):
        agree = page.get_by_role(
            "button", name=re.compile(r"^(I agree|Agree|Accept)$", re.I)
        )
        if agree.count() == 0:
            agree = page.locator(
                'button:has-text("I agree"), button:has-text("Agree"), '
                'button:has-text("Accept")'
            )
        if agree.count():
            try:
                label = (agree.last.inner_text(timeout=1000) or "Agree").strip()[:40]
                print(f"  clicking upload consent {label!r}", flush=True)
                agree.last.click(force=True, timeout=3000)
                page.wait_for_timeout(900)
                continue
            except Exception:
                break
        break
    # Give Flow more time to finish processing the still before Add to Prompt.
    page.wait_for_timeout(2500)
    if _prompt_attachment_count(page) > before:
        print("  start frame auto-attached after upload", flush=True)
        ensure_agent_session(page)
        print(
            f"  prompt attachment visible=True (was {before})",
            flush=True,
        )
        return True

    # Prefer selecting the just-uploaded asset by filename stem inside an open picker overlay only
    # (never click a background flow-image-tile on the project canvas, which navigates to /edit/).
    project_url = getattr(page, "_orbit_flow_project_url", None) or (
        page.url if "/edit/" not in (getattr(page, "url", "") or "") else None
    )
    stem = ref.stem.lower() if exact_identity else ref.stem.lower()[:24]
    if not exact_identity:
      page.evaluate(
        """(stem) => {
          const inOverlay = el => typeof el.closest === 'function' &&
            !!el.closest('.cdk-overlay-pane,[role="dialog"],[role="listbox"],[role="menu"]') &&
            !el.closest('flow-image-tile,flow-tile-container,flow-grid-tile-container');
          for (const el of document.querySelectorAll('div,button,li,[role="option"],img')) {
            if (!inOverlay(el)) continue;
            if (el.classList && el.classList.contains('asset-item-active')) return true;
            const t = ((el.innerText || el.getAttribute('alt') || el.getAttribute('aria-label') || '') + '').trim().toLowerCase();
            if (stem && t.includes(stem) && t.length < 200) {
              try { el.click(); } catch (e) {}
              return true;
            }
          }
          // Fallback: click the newest media thumbnail inside an open picker overlay only.
          const imgs = [...document.querySelectorAll('img')].filter(i => {
            if (!inOverlay(i)) return false;
            const r = i.getBoundingClientRect();
            const src = i.currentSrc || i.src || '';
            return r.width > 36 && r.height > 36 && r.y > 80 &&
              (/flow-content\\.google|\\/asb\\/|googleusercontent|blob:/i.test(src) || r.width > 120);
          });
          if (imgs.length) {
            try { imgs[imgs.length - 1].click(); return true; } catch (e) {}
          }
          return false;
        }""",
        stem,
    )
    page.wait_for_timeout(500)
    if project_url and "/edit/" in (getattr(page, "url", "") or ""):
        page.goto(project_url, wait_until="domcontentloaded", timeout=60_000)
        page.wait_for_timeout(1200)

    # Sep 2026 HOS: Ingredients "Add to Prompt" often never enables.
    # Prefer Frames Start slot FIRST (proven on Mini), then Animate, then chip.
    print("  trying Frames Start slot first…", flush=True)
    try:
        configure_veo_settings(
            page,
            model=os.environ.get("ORBIT_FLOW_VEO_MODEL", DEFAULT_MODEL),
            frames_mode=True,
            ingredients_mode=False,
        )
    except Exception as e:
        print(f"  frames settings warn: {e}", flush=True)
    start_btn = page.get_by_role("button", name=re.compile(r"^Start$", re.I))
    if start_btn.count() == 0:
        start_btn = page.locator('button:text-is("Start")')
    if start_btn.count():
        try:
            start_btn.last.click(force=True, timeout=4000)
            page.wait_for_timeout(700)
        except Exception:
            pass
    clicked = page.evaluate(EXACT_ASSET_JS, stem) if exact_identity else page.evaluate(
        """(stem) => {
          const inOverlay = el => typeof el.closest === 'function' &&
            !!el.closest('.cdk-overlay-pane,[role="dialog"],[role="listbox"],[role="menu"]') &&
            !el.closest('flow-image-tile,flow-tile-container,flow-grid-tile-container');
          const opts = [...document.querySelectorAll('button[role="option"],[role="option"]')].filter(inOverlay);
          if (opts.some(o => o.classList && o.classList.contains('asset-item-active'))) return 'already-active';
          for (const o of opts) {
            const t = ((o.innerText || o.getAttribute('aria-label') || '') + '').trim().toLowerCase();
            if (stem && t.includes(stem)) {
              try { o.click(); return true; } catch (e) {}
            }
          }
          if (opts.length) {
            try { opts[0].click(); return true; } catch (e) {}
          }
          const imgs = [...document.querySelectorAll('img')].filter(i => {
            if (!inOverlay(i)) return false;
            const r = i.getBoundingClientRect();
            const src = i.currentSrc || i.src || '';
            return r.width > 36 && r.height > 36 &&
              /flow-content\\.google|\\/asb\\/|googleusercontent|blob:/i.test(src);
          });
          if (!imgs.length) return false;
          try { imgs[imgs.length - 1].click(); return true; } catch (e) { return false; }
        }""",
        stem,
    )
    print(f"  frames tile click={clicked}", flush=True)
    if exact_identity and clicked != "exact":
        raise RuntimeError(f"Exact start-frame asset not uniquely selectable: {clicked!r}")
    page.wait_for_timeout(800)
    if project_url and "/edit/" in (getattr(page, "url", "") or ""):
        page.goto(project_url, wait_until="domcontentloaded", timeout=60_000)
        page.wait_for_timeout(1200)
    for pattern in (
        r"Add to Prompt",
        r"Use as start",
        r"Set as start",
        r"Use selected",
        r"^Use$",
        r"^Add$",
    ):
        loc = page.get_by_role("button", name=re.compile(pattern, re.I))
        if loc.count():
            try:
                # Only click enabled Add to Prompt
                if "Add to Prompt" in pattern:
                    st = page.evaluate(
                        """() => {
                          const btns = [...document.querySelectorAll('button')].filter(b =>
                            /Add to Prompt/i.test((b.innerText || '').trim())
                          );
                          if (!btns.length) return {found:false, disabled:true};
                          const b = btns[btns.length-1];
                          return {
                            found:true,
                            disabled: !!(b.disabled || b.getAttribute('aria-disabled')==='true')
                          };
                        }"""
                    )
                    if not st.get("found") or st.get("disabled"):
                        continue
                loc.last.click(force=True, timeout=3000)
                page.wait_for_timeout(1200)
                print(f"  clicked frames CTA {pattern!r}", flush=True)
                break
            except Exception:
                continue
    if _start_frame_present(page) or _prompt_attachment_count(page) > before:
        ensure_agent_session(page)
        print("  start frame wired via Frames Start", flush=True)
        return True

    # Sep 2026: uploads can sit in "processing" for >90s before Add enables.
    enabled = _wait_add_to_prompt_enabled(page, timeout_s=30)
    add = page.locator('button:has-text("Add to Prompt")')
    if add.count() == 0:
        add = page.get_by_role(
            "button",
            name=re.compile(
                r"Add to Prompt|Add to prompt|Insert|Use selected|Use as start|"
                r"Add to (scene|project)|Attach",
                re.I,
            ),
        )
    if add.count() and enabled:
        try:
            add.last.click(force=True)
            page.wait_for_timeout(1500)
            if _prompt_attachment_count(page) > before or _start_frame_present(page):
                ensure_agent_session(page)
                print("  prompt attachment via Add to Prompt", flush=True)
                return True
        except Exception:
            pass

    if exact_identity:
        raise RuntimeError("Exact start frame not wired; no Animate fallback")
    print("  trying gallery right-click Animate…", flush=True)
    if try_context_animate(page):
        page.wait_for_timeout(1500)
        if _start_frame_present(page) or _prompt_attachment_count(page) > before:
            ensure_agent_session(page)
            print("  start frame wired via context Animate", flush=True)
            return True
        print("  Animate clicked but start frame not detected", flush=True)

    for _ in range(2):
        body = ""
        try:
            body = page.locator("body").inner_text(timeout=2000)[:2500]
        except Exception:
            pass
        if "Add to Prompt" in body or "Search assets" in body or "Upload media" in body:
            page.keyboard.press("Escape")
            page.wait_for_timeout(500)
        else:
            break

    ensure_agent_session(page)
    attached = _prompt_attachment_count(page) > before or _start_frame_present(page)
    print(f"  prompt attachment visible={attached} (was {before})", flush=True)
    if not attached:
        _dump_picker("post-upload")
        raise RuntimeError(
            "Flow never enabled Add to Prompt after start-frame upload"
        )
    return True


def attach_orbit_to_prompt(page, ref: Path) -> bool:
    """Attach Orbit identity still into the agent prompt (required for identity).

    CG engine is Google Flow Veo — not Seedance. The still file may still be
    named orbit-seedance-reference-*.png (legacy path only).

    Flow path that works (2026-08):
      + Create → Upload media → wait until thumbnail ready → **Add to Prompt**

    Library-only / header Add Media is not enough. Aborts if no prompt chip.
    """
    ref = _assert_orbit_identity_ref(ref)
    if not ref.exists():
        raise FileNotFoundError(ref)
    ensure_agent_session(page)
    before = _prompt_attachment_count(page)
    print(f"  attaching Orbit ref: {ref.name}", flush=True)

    _open_create_picker(page)

    uploads_tab = page.locator('button:has-text("Uploads")')
    if uploads_tab.count():
        try:
            uploads_tab.first.click(timeout=3000)
            page.wait_for_timeout(400)
        except Exception:
            pass

    up = page.locator('button:has-text("Upload media")')
    if up.count() == 0:
        # Picker may not have opened — retry once
        page.keyboard.press("Escape")
        page.wait_for_timeout(400)
        _open_create_picker(page)
        page.wait_for_timeout(600)
        up = page.locator('button:has-text("Upload media")')
    if up.count() == 0:
        up = page.locator('button:has-text("Upload")')
    if up.count() == 0:
        # Last resort: any visible file input after forcing Add Media header
        try:
            upload_orbit_ref(page, ref)
        except Exception:
            pass
        _open_create_picker(page)
        page.wait_for_timeout(800)
        up = page.locator('button:has-text("Upload media")')
    if up.count() == 0:
        raise RuntimeError("Upload media not found in Create picker")

    try:
        with page.expect_file_chooser(timeout=12_000) as fc:
            up.last.click(force=True)
        fc.value.set_files(str(ref))
    except Exception:
        fi = page.locator('input[type="file"]')
        if fi.count() == 0:
            raise RuntimeError("Could not upload Orbit to Create picker")
        fi.last.set_input_files(str(ref))

    print("  uploaded — waiting for Add to Prompt…", flush=True)
    if not _wait_add_to_prompt_enabled(page, timeout_s=90):
        raise RuntimeError(
            "Flow never enabled Add to Prompt after Orbit upload "
            "(thumbnail still processing?)"
        )

    page.evaluate(
        """() => {
          const name = 'orbit-seedance';
          for (const el of document.querySelectorAll('div,button,li,[role="option"]')) {
            const t = (el.innerText || '').trim();
            if (t.toLowerCase().includes(name) && t.length < 160) {
              try { el.click(); } catch (e) {}
              return true;
            }
          }
          return false;
        }"""
    )
    page.wait_for_timeout(400)
    add = page.locator('button:has-text("Add to Prompt")')
    if add.count() == 0:
        raise RuntimeError("Add to Prompt button missing")
    add.last.click(force=True)
    page.wait_for_timeout(1500)

    for _ in range(2):
        body = ""
        try:
            body = page.locator("body").inner_text(timeout=2000)[:2500]
        except Exception:
            pass
        if "Add to Prompt" in body or "Search assets" in body or "Upload media" in body:
            page.keyboard.press("Escape")
            page.wait_for_timeout(500)
        else:
            break

    ensure_agent_session(page)
    attached = _prompt_attachment_count(page) > before
    if not attached:
        page.wait_for_timeout(2000)
        attached = _prompt_attachment_count(page) > before

    print(f"  prompt attachment visible={attached} (was {before})", flush=True)
    if not attached:
        raise RuntimeError(
            "Orbit identity reference did not attach to the Flow prompt — aborting "
            "to avoid off-model mascot generation. Confirm Add to Prompt produced "
            "an image chip above the prompt before Create."
        )
    return True


def ensure_orbit_agent_instruction(page) -> None:
    """Install a persistent Agent Instruction for Orbit identity (once per session)."""
    ensure_agent_session(page)
    opened = page.evaluate(
        """() => {
          for (const b of document.querySelectorAll('button,[role="button"]')) {
            const t = (b.innerText || '').trim().replace(/\\n/g, ' ');
            if (/agent instructions|article_spark/i.test(t)) { b.click(); return t.slice(0,40); }
          }
          return null;
        }"""
    )
    if not opened:
        print("  warn: Agent Instructions not found", flush=True)
        return
    print(f"  agent instructions open ({opened!r})", flush=True)
    page.wait_for_timeout(800)
    body = ""
    try:
        body = page.locator("body").inner_text(timeout=3000)
    except Exception:
        pass
    if "ORBIT IDENTITY LOCK" in body:
        page.evaluate(
            """() => {
              for (const b of document.querySelectorAll('button')) {
                const t = (b.innerText || '').trim();
                if (/^Done$/i.test(t) || /^Close$/i.test(t)) { b.click(); return; }
              }
            }"""
        )
        page.wait_for_timeout(400)
        print("  Orbit Agent Instruction already present", flush=True)
        return

    added = page.evaluate(
        """() => {
          for (const b of document.querySelectorAll('button')) {
            const t = (b.innerText || '').trim().replace(/\\n/g, ' ');
            if (/add instruction/i.test(t)) { b.click(); return true; }
          }
          return false;
        }"""
    )
    if not added:
        print("  warn: Add Instruction not found", flush=True)
        page.keyboard.press("Escape")
        return
    page.wait_for_timeout(500)
    # Paste is much faster/safer than keyboard.type for long locks
    page.keyboard.insert_text(ORBIT_AGENT_INSTRUCTION)
    page.wait_for_timeout(300)
    page.evaluate(
        """() => {
          for (const b of document.querySelectorAll('button')) {
            const t = (b.innerText || '').trim();
            if (/^Done$/i.test(t)) { b.click(); return; }
          }
        }"""
    )
    page.wait_for_timeout(600)
    print("  Orbit Agent Instruction saved", flush=True)


def flow_prompt(
    scene_prompt: str,
    *,
    scenery_only: bool = False,
    start_frame_i2v: bool = False,
) -> str:
    """Wrap a scene prompt for Flow.

    Keep this short — Agent Instruction already holds the full identity lock.
    Long typed prompts stall Playwright and desync the Create picker.
    """
    body = scene_prompt.strip()
    if "IMAGE-TO-VIDEO" in body or "ORBIT IDENTITY LOCK" in body:
        return body
    if start_frame_i2v:
        return (
            f"IMAGE-TO-VIDEO of the attached start frame. Animate THIS exact scene — "
            f"keep composition, characters, and lighting. Continuous camera/subject "
            f"motion through the final frame. {body} Silent picture only. No text, no logos."
        )
    if scenery_only:
        return (
            f"{body} "
            "SCENERY ONLY — no characters, no robots, no mascots, no text. "
            "Silent picture only."
        )
    return (
        f"{FLOW_I2V_PREFACE} {body} "
        "Match the attached Orbit identity image exactly. Silent picture only."
    )


_PLACEHOLDER_RE = re.compile(
    r"^what do you want to create\??$|^describe|^enter a prompt|^prompt$",
    re.I,
)


def _editor_prompt_text(page) -> str:
    """Return real editor text. Flow placeholder text must not count as a prompt."""
    raw = page.evaluate(
        """() => {
          const cands = [];
          const push = (el) => {
            if (!el) return;
            const r = el.getBoundingClientRect();
            if (r.width < 80 || r.height < 16) return;
            if (r.bottom < 0 || r.top > (window.innerHeight || 900)) return;
            cands.push({el, score: r.width * Math.min(Math.max(r.height, 18), 120) + (r.y > 200 ? 5000 : 0) + (r.y > 600 ? 8000 : 0)});
          };
          push(document.querySelector('[data-slate-editor="true"]'));
          for (const el of document.querySelectorAll(
            'textarea, [contenteditable="true"], [role="textbox"]'
          )) push(el);
          cands.sort((a, b) => b.score - a.score);
          const ed = cands.length ? cands[0].el : null;
          if (!ed) return '';
          if (ed.tagName === 'TEXTAREA' || ed.tagName === 'INPUT') {
            return (ed.value || '').trim();
          }
          return (ed.innerText || '').trim();
        }"""
    ) or ""
    low = raw.strip().lower()
    if not low:
        return ""
    if low.startswith("what do you want") or low.startswith("what would you like"):
        return ""
    if _PLACEHOLDER_RE.match(raw.strip()):
        return ""
    return raw.strip()


def _clear_editor(page) -> None:
    """Wipe placeholder + leftover editor text. Do not click the image chip."""
    page.evaluate(
        """() => {
          const cands = [];
          const push = (el) => {
            if (!el) return;
            const r = el.getBoundingClientRect();
            if (r.width < 80 || r.height < 16) return;
            cands.push({el, score: r.width * Math.min(Math.max(r.height, 18), 120) + (r.y > 200 ? 5000 : 0) + (r.y > 600 ? 8000 : 0)});
          };
          push(document.querySelector('[data-slate-editor="true"]'));
          for (const el of document.querySelectorAll(
            'textarea, [contenteditable="true"], [role="textbox"]'
          )) push(el);
          cands.sort((a, b) => b.score - a.score);
          const ed = cands.length ? cands[0].el : null;
          if (!ed) return;
          ed.focus();
          if (ed.tagName === 'TEXTAREA' || ed.tagName === 'INPUT') {
            ed.value = '';
            ed.dispatchEvent(new Event('input', {bubbles: true}));
            return;
          }
          const sel = window.getSelection();
          if (!sel) return;
          const range = document.createRange();
          range.selectNodeContents(ed);
          sel.removeAllRanges();
          sel.addRange(range);
        }"""
    )
    for combo in (("Meta+A", "Backspace"), ("Control+A", "Backspace")):
        page.keyboard.press(combo[0])
        page.keyboard.press(combo[1])
        page.wait_for_timeout(80)
    leftover = _editor_prompt_text(page).lower()
    if leftover.startswith("what do you want") or leftover.startswith("what would you like"):
        page.keyboard.press("Meta+A")
        page.keyboard.press("Backspace")
        page.wait_for_timeout(80)



def set_prompt(page, prompt: str) -> None:
    """Type into the Flow agent editor without wiping an attached image chip.

    Slate only arms Create when it sees real input events. execCommand/DOM
    writes look filled but leave Create disabled.
    """
    ensure_agent_session(page)
    box = editor_box(page)
    if not box or not editor_usable(page):
        raise RuntimeError("Flow prompt editor not visible (open agent session)")
    # Click toward the right of the editor so we don't focus/remove the chip
    page.mouse.click(box["x"] + min(box["w"] - 40, 180), box["y"] + max(6, box["h"] / 2))
    page.wait_for_timeout(150)
    page.keyboard.press("Meta+A")
    page.keyboard.press("Backspace")
    page.keyboard.press("Control+A")
    page.keyboard.press("Backspace")
    page.wait_for_timeout(80)
    # Playwright insert_text fires beforeinput insertText — Slate consumes this.
    page.keyboard.insert_text(prompt)
    page.wait_for_timeout(300)
    got = _editor_prompt_text(page)
    dirty = got.lower().startswith("what do you want")
    ok = bool(got and (not dirty) and len(got) >= min(24, max(12, len(prompt) // 8)))
    print(f"  set_prompt insert_text chars={len(got)} dirty={dirty}", flush=True)
    if not ok:
        page.keyboard.press("Meta+A")
        page.keyboard.press("Backspace")
        page.wait_for_timeout(80)
        page.keyboard.type(prompt, delay=2)
        page.wait_for_timeout(200)
        got = _editor_prompt_text(page)
        dirty = got.lower().startswith("what do you want")
        ok = bool(got and (not dirty) and len(got) >= min(24, max(12, len(prompt) // 8)))
    if not ok:
        raise RuntimeError(
            f"Flow prompt editor not armed after input events head={got[:80]!r}"
        )
    print(f"  set_prompt ok head={got[:60]!r}", flush=True)


def _flow_info_tooltip(page) -> str:
    """Hover the orange info chip next to Create and return tooltip / title."""
    try:
        tip = page.evaluate(
            """() => {
              const btns = [...document.querySelectorAll('button,[role="button"],[aria-label]')];
              for (const b of btns) {
                const t = (b.innerText || b.getAttribute('aria-label') || '')
                  .trim().replace(/\\n/g, ' ');
                if (/^info$|priority_high|error/i.test(t) && t.length < 40) {
                  const r = b.getBoundingClientRect();
                  if (r.y > 500) {
                    return {
                      t,
                      title: b.getAttribute('title') || b.getAttribute('aria-label') || '',
                      x: r.x + r.width / 2,
                      y: r.y + r.height / 2,
                    };
                  }
                }
              }
              return null;
            }"""
        )
        if not tip:
            return ""
        page.mouse.move(tip["x"], tip["y"])
        page.wait_for_timeout(600)
        extra = page.evaluate(
            """() => {
              const els = [...document.querySelectorAll(
                '[role="tooltip"],[data-state="open"],div[class*="tooltip"]'
              )];
              return els.map(e => (e.innerText || '').trim()).filter(Boolean).join(' | ');
            }"""
        )
        return " | ".join(x for x in (tip.get("t"), tip.get("title"), extra) if x)
    except Exception as e:
        return f"tooltip-err {e}"


def _dismiss_asset_search_modal(page) -> None:
    """Close Flow's Search assets / empty Uploads overlay that steals Create."""
    for _ in range(10):
        body = ""
        try:
            body = page.locator("body").inner_text(timeout=1500)[:4000]
        except Exception:
            pass
        open_picker = any(
            s in body
            for s in (
                "Asset Search",
                "Search assets",
                "Add to Prompt",
                "No results found",
            )
        )
        if not open_picker:
            return
        closed = page.evaluate(
            """() => {
              const labels = /^(close|cancel|done|dismiss)$/i;
              for (const b of document.querySelectorAll('button,[aria-label]')) {
                const t = (b.innerText || b.getAttribute('aria-label') || '')
                  .trim().replace(/\\n/g, ' ');
                if (labels.test(t) && t.length < 24) {
                  try { b.click(); return t.slice(0, 24); } catch (e) {}
                }
              }
              return null;
            }"""
        )
        if closed:
            print(f"  closed asset picker via {closed!r}", flush=True)
        else:
            page.keyboard.press("Escape")
            # Click the canvas (not the prompt plus) so the overlay loses focus
            try:
                page.mouse.click(720, 220)
            except Exception:
                pass
        page.wait_for_timeout(350)


def submit_create(page, *, create_guard=None) -> None:
    """Click the prompt-bar send (arrow_forward). Never click add_2 (asset picker)."""
    if create_guard is None:
        raise RuntimeError(
            "Flow Create requires an explicit create_guard owning the shared Flow accounting lock (~/_desk/state/flow/shared)"
        )
    _dismiss_asset_search_modal(page)
    # Hard gate: Agent chip ON → chat, not Veo. Always force Create mode first.
    _ensure_create_prompt_mode(page)
    # The guard owns the exact click after settings and prompt preparation.
    # No later coordinate/selector fallback may bypass its decision.
    create_guard(page)
    return

    deadline = time.time() + 45
    while time.time() < deadline:
        _dismiss_asset_search_modal(page)
        state = page.evaluate(
            """() => {
              const pick = (preferArrow) => {
                const hits = [];
                for (const b of document.querySelectorAll('button')) {
                  const t = (b.innerText || '').trim().replace(/\\n/g, ' ');
                  if (/error|cancel|add_2/i.test(t)) continue;
                  const isArrow = /arrow_forward/i.test(t);
                  const isCreate = /^Create$/i.test(t);
                  if (preferArrow && !isArrow) continue;
                  if (!preferArrow && !isCreate) continue;
                  if (!isArrow && !isCreate) continue;
                  const disabled =
                    b.disabled || b.getAttribute('aria-disabled') === 'true';
                  const r = b.getBoundingClientRect();
                  if (r.width < 8 || r.height < 8) continue;
                  hits.push({
                    disabled,
                    x: r.x + r.width / 2,
                    y: r.y + r.height / 2,
                    t: t.slice(0, 40),
                    arrow: isArrow,
                  });
                }
                return hits.find(h => h.arrow) || hits[0] || null;
              };
              const send = pick(true) || pick(false);
              if (send) return send;
              for (const b of document.querySelectorAll('button')) {
                const t = (b.innerText || '').trim().replace(/\\n/g, ' ');
                if (/^info$|^error$|priority_high|error\\s*cancel/i.test(t) &&
                    b.getBoundingClientRect().y > 700) {
                  return { disabled: true, blocked: t.slice(0, 40) };
                }
              }
              return null;
            }"""
        )
        if state and state.get("blocked"):
            tip = _flow_info_tooltip(page)
            raise RuntimeError(
                f"Flow Create blocked ({state['blocked']!r} tooltip={tip!r})"
            )
        if state and not state.get("disabled"):
            print(f"  clicking Flow send ({state.get('t')!r})", flush=True)
            clicked = page.evaluate(
                """() => {
                  const ranked = [];
                  for (const b of document.querySelectorAll('button')) {
                    const t = (b.innerText || '').trim().replace(/\\n/g, ' ');
                    if (/error|cancel|add_2|new project/i.test(t)) continue;
                    if (!/arrow_forward/i.test(t)) continue;
                    if (b.disabled || b.getAttribute('aria-disabled') === 'true') continue;
                    ranked.push(b);
                  }
                  if (ranked.length) {
                    ranked[ranked.length - 1].click();
                    return 'arrow_forward';
                  }
                  return null;
                }"""
            )
            if clicked:
                page.wait_for_timeout(800)
                return
            page.mouse.click(state["x"], state["y"])
            page.wait_for_timeout(800)
            return
        page.wait_for_timeout(500)

    tip = _flow_info_tooltip(page)
    raise RuntimeError(
        f"Flow arrow_forward send not found or never enabled tooltip={tip!r}"
    )


def dismiss_soft_prompts(page) -> None:
    """Click safe confirmations (not blanket Yes).

    Flow Ultra often shows a post-Create approval card
    ("I'm going to generate… Veo 3.1… N credits") that must be confirmed
    before generation actually starts — without this, wait only sees the
    uploaded start-frame JPEG forever.
    """
    page.evaluate(
        """() => {
          const re = /Got it|I understand|Continue|Agree|Accept|Dismiss|^OK$|Generate (the )?video|Create video|Try again|Retry|Regenerate|^Confirm$|^Generate$|^Approve$|Use \\d+ credits|Spend credits|Yes,? generate/i;
          for (const b of document.querySelectorAll('button,[role="button"],[role="menuitem"]')) {
            const t = (b.innerText || b.getAttribute('aria-label') || '')
              .trim().replace(/\\n/g, ' ');
            if (
              re.test(t) &&
              t.length < 120 &&
              !/new project|settings|add media|ultra|agent instructions|view settings|save|close|never/i.test(t)
            ) {
              try { b.click(); } catch (e) {}
            }
          }
        }"""
    )


def confirm_generation_spend(page, *, timeout_s: float = 12.0) -> bool:
    """Click the post-Create Ultra credit / model confirmation if it appears."""
    settle_after_nav(page, wait_ms=800)
    deadline = time.time() + timeout_s
    clicked = False
    script = """() => {
              const body = (document.body && document.body.innerText) || '';
              const needs =
                /going to generate|Veo 3\\.1|credits|high demand|in the queue/i.test(body);
              const labels = [
                /^Confirm$/i, /^Generate$/i, /^Approve$/i, /^Continue$/i,
                /Generate (the )?video/i, /Create video/i, /Use \\d+ credits/i,
                /Spend .*credits/i, /Yes,? generate/i, /^OK$/i,
              ];
              for (const b of document.querySelectorAll('button,[role="button"]')) {
                const t = (b.innerText || b.getAttribute('aria-label') || '')
                  .trim().replace(/\\n/g, ' ');
                if (!t || t.length > 80) continue;
                if (/never|cancel|dismiss|close|settings/i.test(t)) continue;
                for (const re of labels) {
                  if (re.test(t)) {
                    try { b.click(); return t.slice(0, 60); } catch (e) {}
                  }
                }
              }
              // Agent chat may expose a single primary action near "credits"
              if (needs) {
                for (const b of document.querySelectorAll('button')) {
                  const t = (b.innerText || '').trim().replace(/\\n/g, ' ');
                  const r = b.getBoundingClientRect();
                  if (r.width > 40 && r.height > 24 &&
                      /arrow_forward|send|check/i.test(t) &&
                      !b.disabled) {
                    try { b.click(); return 'arrow:' + t.slice(0, 40); } catch (e) {}
                  }
                }
              }
              return null;
            }"""
    while time.time() < deadline:
        try:
            hit = safe_evaluate(page, script, retries=3, pause_ms=900)
        except Exception as e:
            if is_transient_ui_error(e):
                print(f"  confirm spend skipped race: {e}", flush=True)
                settle_after_nav(page, wait_ms=1000)
                continue
            raise
        if hit:
            print(f"  confirmed generation spend via {hit!r}", flush=True)
            clicked = True
            page.wait_for_timeout(600)
            # One pass is usually enough; keep looping briefly for stacked dialogs
        else:
            page.wait_for_timeout(400)
            if clicked:
                break
    return clicked


def try_context_animate(page) -> bool:
    """Right-click the latest uploaded/project still and choose Animate (HOS Flow path)."""
    hit = page.evaluate(
        """() => {
          const imgs = [...document.querySelectorAll('img,video,canvas,[role="img"]')]
            .filter((el) => {
              const r = el.getBoundingClientRect();
              return r.width > 80 && r.height > 60 && r.y > 40 && r.y < 900;
            });
          if (!imgs.length) return null;
          const el = imgs[imgs.length - 1];
          const r = el.getBoundingClientRect();
          return { x: r.x + r.width / 2, y: r.y + r.height / 2 };
        }"""
    )
    if not hit:
        return False
    page.mouse.click(hit["x"], hit["y"], button="right")
    page.wait_for_timeout(500)
    animated = page.evaluate(
        """() => {
          for (const el of document.querySelectorAll(
            'button,[role="menuitem"],[role="option"],div,span,li'
          )) {
            const t = (el.innerText || el.getAttribute('aria-label') || '')
              .trim().replace(/\\n/g, ' ');
            if (/^Animate$/i.test(t) || /\\bAnimate\\b/i.test(t) && t.length < 40) {
              try { el.click(); return t.slice(0, 40); } catch (e) {}
            }
          }
          return null;
        }"""
    )
    if animated:
        print(f"  context Animate clicked ({animated!r})", flush=True)
        page.wait_for_timeout(800)
        return True
    page.keyboard.press("Escape")
    return False


def collect_media_ids(page) -> set[str]:
    html = page.content()
    return set(MEDIA_REDIRECT_RE.findall(html))


def collect_gallery_asb_srcs(page) -> list[str]:
    """Flow gallery thumbs live at flow.google.com/asb/… (img and/or video).

    Sep 2026 Create Videos panel often mounts completed clips as ``<video
    src="/asb/…">`` rather than ``<img>``. Collect both.
    """
    try:
        return page.evaluate(
            """() => {
              const out = [];
              const push = (s) => {
                if (s && /\\/asb\\//i.test(s) && !out.includes(s)) out.push(s);
              };
              for (const i of document.querySelectorAll('img')) {
                push(i.currentSrc || i.src || '');
              }
              for (const v of document.querySelectorAll('video')) {
                push(v.currentSrc || v.src || '');
                push(v.poster || '');
              }
              return out;
            }"""
        ) or []
    except Exception:
        return []


def harvest_agent_gallery_mp4(
    page,
    dest: Path,
    captured_videos: list[bytes],
    *,
    before_asb: set[str] | None = None,
) -> str | None:
    """Open a gallery card and save its mp4 (Download, else googlevideo / asb).

    Sep 2026 Flow Create UI often finishes at 100% with zero getMediaUrlRedirect
    ids. Completed clips sit under All media / Videos as /asb/ video thumbs.
    Opening a card shows detail chrome with Download; playing may fire
    flow-content.google/video or googlevideo.
    """
    before_asb = before_asb or set()
    try:
        page.evaluate(
            """() => {
              for (const n of document.querySelectorAll('button,a,[role="button"],[role="tab"]')) {
                const t = ((n.innerText || '') + ' ' + (n.getAttribute('aria-label') || '')).trim();
                if (/^Videos$/i.test(t)) { n.click(); return 'Videos'; }
              }
              for (const n of document.querySelectorAll('button,a,[role="button"],[role="tab"]')) {
                const t = ((n.innerText || '') + ' ' + (n.getAttribute('aria-label') || '')).trim();
                if (/^All media$/i.test(t) || t === 'All media') { n.click(); return 'All media'; }
              }
              return null;
            }"""
        )
        page.wait_for_timeout(900)
    except Exception:
        pass

    thumbs = collect_gallery_asb_srcs(page)
    new_thumbs = [s for s in thumbs if s not in before_asb] or list(thumbs)
    if not new_thumbs:
        # Fallback: any on-page <video> with measurable box
        try:
            fallback = page.evaluate(
                """() => [...document.querySelectorAll('video')]
                  .map(v => {
                    const r = v.getBoundingClientRect();
                    return {
                      src: v.currentSrc || v.src || '',
                      w: r.width, h: r.height, x: r.x, y: r.y
                    };
                  })
                  .filter(v => v.w > 80 && v.h > 60)
                  .map(v => v.src)
                  .filter(Boolean)"""
            ) or []
            new_thumbs = [s for s in fallback if s not in before_asb] or list(fallback)
        except Exception:
            pass
    if not new_thumbs:
        return None
    print(f"  gallery harvest thumbs={len(thumbs)} new={len(new_thumbs)}", flush=True)
    target_src = new_thumbs[-1]

    def _scroll_target() -> dict | None:
        page.evaluate(
            """(src) => {
              const els = [...document.querySelectorAll('img,video')];
              const el = els.find(i => (i.currentSrc || i.src || '') === src)
                || els.find(i => (i.currentSrc || i.src || '').includes('/asb/'));
              if (el) el.scrollIntoView({block:'center', inline:'nearest'});
            }""",
            target_src,
        )
        page.wait_for_timeout(450)
        box = page.evaluate(
            """(src) => {
              const els = [...document.querySelectorAll('img,video')];
              const el = els.find(i => (i.currentSrc || i.src || '') === src)
                || els.find(i => (i.currentSrc || i.src || '').includes('/asb/'));
              if (!el) return null;
              const r = el.getBoundingClientRect();
              return {x:r.x, y:r.y, w:r.width, h:r.height};
            }""",
            target_src,
        )
        if not box or box.get("w", 0) <= 40:
            return None
        vp = page.viewport_size or {"width": 1440, "height": 900}
        cx = box["x"] + box["w"] / 2
        cy = box["y"] + box["h"] / 2
        if not (0 <= cx <= vp["width"] and 0 <= cy <= vp["height"]):
            print(f"  gallery thumb still offscreen cx={cx:.0f} cy={cy:.0f}", flush=True)
            return None
        return {"box": box, "cx": cx, "cy": cy}

    def _save(raw: bytes, via: str) -> str | None:
        if len(raw) < 150_000 or b"ftyp" not in raw[:64]:
            return None
        captured_videos.append(raw)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        print(f"  gallery harvest saved bytes={len(raw)} via={via}", flush=True)
        return f"{via}:{len(raw)}"

    def _click_download() -> bytes | None:
        # Clear leftover menu/backdrop from prior attempts (Sep 2026 Flow).
        try:
            page.keyboard.press("Escape")
            page.wait_for_timeout(350)
            page.keyboard.press("Escape")
            page.wait_for_timeout(250)
        except Exception:
            pass
        candidates = [
            page.get_by_role("button", name=re.compile(r"download", re.I)),
            page.locator('button[aria-label*="Download" i], [aria-label*="Download" i]'),
            page.locator('button:has-text("download"), button:has-text("Download")'),
            page.locator('text=/^download$/i'),
        ]
        # Capture CDN mp4 if Download navigates away / closes the viewer.
        net_hits: list[bytes] = []

        def _on_resp(resp) -> None:
            try:
                u = (resp.url or "").lower()
                ct = (resp.headers.get("content-type") or "").lower()
                if resp.status != 200:
                    return
                if not (
                    "flow-content.google/video" in u
                    or "googlevideo.com" in u
                    or "videoplayback" in u
                    or ("video" in ct and "mp4" in ct)
                ):
                    return
                body = resp.body()
                if len(body) > 150_000 and b"ftyp" in body[:64]:
                    net_hits.append(body)
            except Exception:
                pass

        def _menu_download_item():
            """Flow 'Download media' opens a mat-menu — pick the video/original row."""
            return page.evaluate(
                """() => {
                  const items = [...document.querySelectorAll(
                    '[role="menuitem"], button, a, mat-menu-item, .mat-mdc-menu-item'
                  )];
                  const scored = [];
                  for (const el of items) {
                    const t = ((el.innerText || '') + ' ' + (el.getAttribute('aria-label') || ''))
                      .trim().replace(/\\n/g, ' ');
                    if (!t || t.length > 80) continue;
                    const r = el.getBoundingClientRect();
                    if (r.width < 20 || r.height < 12) continue;
                    let score = 0;
                    if (/\\bmp4\\b/i.test(t)) score += 5;
                    if (/original|full.?res|video|1080|720|download/i.test(t)) score += 3;
                    if (/image|jpeg|png|gif|still/i.test(t)) score -= 4;
                    if (score > 0) scored.push({score, t: t.slice(0,60), x:r.x+r.width/2, y:r.y+r.height/2});
                  }
                  scored.sort((a,b) => b.score - a.score);
                  if (!scored.length) return null;
                  return scored[0];
                }"""
            )

        page.on("response", _on_resp)
        try:
            for loc in candidates:
                try:
                    if loc.count() < 1:
                        continue
                    target = loc.first
                    if not target.is_visible():
                        continue
                    # Open download menu (often does NOT start a download itself).
                    try:
                        target.click(force=True, timeout=5_000)
                    except Exception:
                        target.click(timeout=5_000)
                    page.wait_for_timeout(500)
                    item = _menu_download_item()
                    if item:
                        print(f"  gallery download menu → {item.get('t')!r}", flush=True)
                        with page.expect_download(timeout=30_000) as di:
                            page.mouse.click(item["x"], item["y"])
                        download = di.value
                    else:
                        # Legacy: button itself triggers download
                        with page.expect_download(timeout=25_000) as di:
                            target.click(force=True, timeout=5_000)
                        download = di.value
                    tmp = dest.with_suffix(".download.tmp")
                    raw = None
                    # Prefer path() first — save_as often races viewer close.
                    try:
                        src = download.path()
                        if src:
                            raw = Path(src).read_bytes()
                    except Exception as e:
                        print(f"  gallery Download path warn: {e}", flush=True)
                    if raw is None:
                        try:
                            download.save_as(str(tmp))
                            raw = tmp.read_bytes()
                            tmp.unlink(missing_ok=True)
                        except Exception as e:
                            print(f"  gallery Download save_as warn: {e}", flush=True)
                            try:
                                sug = download.suggested_filename
                                if sug:
                                    cand = Path(sug)
                                    if cand.exists():
                                        raw = cand.read_bytes()
                            except Exception:
                                pass
                    if raw and len(raw) > 150_000:
                        return raw
                    if net_hits:
                        return net_hits[-1]
                except Exception as e:
                    print(f"  gallery Download miss: {e}", flush=True)
                    try:
                        page.keyboard.press("Escape")
                        page.wait_for_timeout(300)
                    except Exception:
                        pass
                    if net_hits:
                        return net_hits[-1]
        finally:
            try:
                page.remove_listener("response", _on_resp)
            except Exception:
                pass
        return net_hits[-1] if net_hits else None

    def _capture_network(play_click) -> bytes | None:
        def _is_vid(resp) -> bool:
            u = (resp.url or "").lower()
            ct = (resp.headers.get("content-type") or "").lower()
            return resp.status == 200 and (
                "googlevideo.com" in u
                or "videoplayback" in u
                or "flow-content.google/video" in u
                or ("video" in ct and "mp4" in ct)
                or u.endswith(".mp4")
            )

        try:
            with page.expect_response(_is_vid, timeout=45_000) as ri:
                play_click()
            body = ri.value.body()
            if len(body) > 150_000 and b"ftyp" in body[:64]:
                return body
        except Exception as e:
            print(f"  gallery expect_response play err: {e}", flush=True)
        return None

    geo = _scroll_target()
    if not geo:
        return None
    try:
        page.mouse.click(geo["cx"], geo["cy"])
        page.wait_for_timeout(1400)
    except Exception as e:
        print(f"  gallery open click err: {e}", flush=True)

    # Prefer explicit Download (reliable on detail chrome).
    raw = _click_download()
    if raw:
        got = _save(raw, "gallery-download")
        if got:
            try:
                page.keyboard.press("Escape")
            except Exception:
                pass
            return got

    def _play():
        try:
            play = page.get_by_role("button", name=re.compile(r"play", re.I))
            if play.count() > 0 and play.first.is_visible():
                play.first.click(timeout=3_000)
                return
        except Exception:
            pass
        page.mouse.click(geo["cx"], geo["cy"])

    raw = _capture_network(_play)
    if raw is None:
        print("  gallery harvest: retry play for network mp4", flush=True)
        page.wait_for_timeout(800)
        raw = _capture_network(_play)
    try:
        page.keyboard.press("Escape")
        page.wait_for_timeout(400)
    except Exception:
        pass
    if raw is not None:
        return _save(raw, "gallery-network")
    return None


def is_flow_video_url(url: str) -> bool:
    """Reject non-Flow CDNs (Threads/Instagram pollution in shared Chrome profiles)."""
    u = (url or "").lower()
    if not u:
        return False
    bad = (
        "threads.com",
        "instagram.com",
        "cdninstagram.com",
        "facebook.com",
        "fbcdn.net",
        "scontent.",
    )
    if any(b in u for b in bad):
        return False
    return True


def absolute_media_url(name_or_url: str) -> str:
    if name_or_url.startswith("http"):
        return name_or_url
    if name_or_url.startswith("/"):
        return urljoin("https://labs.google", name_or_url)
    return (
        "https://labs.google/fx/api/trpc/media.getMediaUrlRedirect?name="
        + name_or_url
    )


def download_media(page, name_or_url: str, dest: Path) -> int:
    url = absolute_media_url(name_or_url)
    resp = page.request.get(url, timeout=180_000)
    if resp.status != 200:
        raise RuntimeError(f"media download HTTP {resp.status}: {url[:120]}")
    data = resp.body()
    ct = (resp.headers.get("content-type") or "").lower()
    if "video" not in ct and not data[:12].startswith(b"\x00\x00\x00"):
        # Still allow if large enough binary
        if len(data) < 200_000:
            raise RuntimeError(
                f"Unexpected media type {ct!r} size={len(data)} for {url[:120]}"
            )
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return len(data)


def wait_and_download_passive(page, dest: Path, *, before_ids: set[str],
                              timeout_s: int) -> str:
    """Guarded takes only: observe/download, never confirm, retry or resubmit.

    Unknown gallery layouts time out for explicit recovery instead of invoking
    the legacy UI automation, which can cause another charge.
    """
    def _write_exclusive(payload: bytes) -> None:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("xb") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())

    def _allowed_video_url(url: str) -> bool:
        low = (url or "").lower()
        return low.startswith("https://") and any(
            host in low
            for host in (
                "flow.google.com/asb/",
                "labs.google/asb/",
                "flow-content.google",
                "storage.googleapis.com/ai-sandbox-videofx",
                "googlevideo.com",
                "googleusercontent.com",
                "labs.google/fx/api/trpc/media.getmediaurlredirect",
                "flow.google.com/fx/api/trpc/media.getmediaurlredirect",
            )
        )

    def _asb_mp4_url(src: str) -> str | None:
        if not _allowed_video_url(src) or "/asb/" not in src.lower():
            return None
        base = src.split("?", 1)[0]
        idx = base.rfind("/asb/")
        tail = base[idx + 5 :]
        if "=" in tail:
            token = tail.split("=", 1)[0]
            base = base[: idx + 5] + token
        return base + "=mm,22,15"

    def _try_fetch_video(url: str) -> bool:
        if not _allowed_video_url(url):
            return False
        response = page.request.get(url, timeout=60_000)
        data = response.body()
        content_type = (response.headers.get("content-type") or "").lower()
        if not response.ok or ("video" not in content_type and b"ftyp" not in data[:64]):
            return False
        if len(data) < 200_000:
            return False
        _write_exclusive(data)
        return True

    captured: list[tuple[str, bytes]] = []
    listener_attached = False
    before_srcs: set[str] | None = None
    before_thumb_srcs: set[str] | None = None

    def _on_response(resp) -> None:
        try:
            url = resp.url or ""
            if not _allowed_video_url(url) or getattr(resp, "status", 0) != 200:
                return
            ct = ((resp.headers or {}).get("content-type") or "").lower()
            body = resp.body()
            if body and len(body) >= 200_000 and ("video" in ct or b"ftyp" in body[:64]):
                captured.append((url, body))
        except Exception:
            pass

    deadline = time.monotonic() + timeout_s
    try:
        while time.monotonic() < deadline:
            for media_id in sorted(collect_media_ids(page) - before_ids):
                response = page.request.get(absolute_media_url(media_id), timeout=60_000)
                data = response.body()
                content_type = (response.headers.get("content-type") or "").lower()
                if not response.ok or ("video" not in content_type and b"ftyp" not in data[:32]):
                    continue
                if len(data) < 200_000:
                    continue
                # Never replace a previous output or a file from another writer.
                _write_exclusive(data)
                return media_id

            if not listener_attached and callable(getattr(page, "on", None)):
                try:
                    page.on("response", _on_response)
                    listener_attached = True
                except Exception:
                    pass

            if captured:
                url, data = captured[-1]
                _write_exclusive(data)
                return url

            state = page.evaluate(
                """() => ({
                  videos: [...document.querySelectorAll('video')]
                    .map(v => v.currentSrc || v.src).filter(Boolean),
                  thumbs: [...document.querySelectorAll('img[alt*="Generated video" i]')]
                    .map(i => { const r = i.getBoundingClientRect();
                      return {src: i.currentSrc || i.src || '',
                              x: r.left + r.width / 2, y: r.top + r.height / 2,
                              w: r.width, h: r.height}; })
                    .filter(b => b.w > 80 && b.h > 45)
                })"""
            )
            if isinstance(state, dict):
                videos = [u for u in (state.get("videos") or []) if isinstance(u, str)]
                raw_thumbs = [t for t in (state.get("thumbs") or []) if isinstance(t, dict)]
                if before_srcs is None:
                    before_srcs = set(videos)
                if before_thumb_srcs is None:
                    before_thumb_srcs = {
                        str(t.get("src") or "") for t in raw_thumbs if t.get("src")
                    }
                for src in videos:
                    if src in before_srcs:
                        continue
                    if _try_fetch_video(src):
                        return src
                new_thumbs = [
                    t for t in raw_thumbs
                    if not t.get("src") or str(t.get("src")) not in before_thumb_srcs
                ]
                mouse = getattr(page, "mouse", None)
                if new_thumbs and callable(getattr(mouse, "move", None)):
                    top = new_thumbs[0]
                    mouse.move(float(top["x"]), float(top["y"]))
                    page.wait_for_timeout(1500)
                    mounted = page.evaluate(
                        """() => [...document.querySelectorAll('video')]
                          .map(v => v.currentSrc || v.src).filter(Boolean)"""
                    )
                    if isinstance(mounted, list):
                        for src in mounted:
                            if not isinstance(src, str) or src in (before_srcs or set()):
                                continue
                            if _try_fetch_video(src):
                                return src
                if new_thumbs:
                    asb_url = _asb_mp4_url(str(new_thumbs[0].get("src") or ""))
                    if asb_url and _try_fetch_video(asb_url):
                        return asb_url

            page.wait_for_timeout(4000)
    finally:
        if listener_attached and callable(getattr(page, "remove_listener", None)):
            try:
                page.remove_listener("response", _on_response)
            except Exception:
                pass
    raise TimeoutError("Guarded Flow output unavailable; no automatic retry or confirmation")


def wait_and_download(
    page,
    dest: Path,
    *,
    before_ids: set[str],
    timeout_s: int = 900,
    min_elapsed_s: float = 0,
) -> str:
    """Wait for a new Flow media video and download it. Returns media id/url.

    Sep 2026 Create UI often finishes with zero getMediaUrlRedirect ids. Once
    generation is clearly running (or hits 100%), return ``gallery-pending:N``
    so the caller can close Chromium and harvest in a fresh browser.
    """
    t0 = time.time()
    last_status = ""
    asked_status = False
    failed_since: float | None = None
    retry_clicks = 0
    seen_generating = False
    before_asb = set(collect_gallery_asb_srcs(page))
    gallery_tries = 0
    last_gallery_try = 0.0
    # Do NOT permanently blacklist early media ids — Flow often reuses the same
    # getMediaUrlRedirect name from a placeholder/upload into the finished mp4.
    early_gate_s = max(5.0, float(min_elapsed_s or 0) * 0.35)
    while time.time() - t0 < timeout_s:
        dismiss_soft_prompts(page)
        try:
            ids = collect_media_ids(page)
        except Exception as e:
            if is_transient_ui_error(e):
                settle_after_nav(page, wait_ms=800)
                continue
            raise
        new_ids = [i for i in ids if i not in before_ids]
        elapsed = time.time() - t0
        skip_download = elapsed < early_gate_s or elapsed < float(min_elapsed_s or 0)
        # Prefer ids that resolve as video/mp4 (Flow sometimes returns octet-stream)
        for mid in reversed(new_ids):
            if skip_download:
                continue
            url = absolute_media_url(mid)
            try:
                head = page.request.get(url, timeout=60_000)
                ct = (head.headers.get("content-type") or "").lower()
                body = head.body()
                # Skip still-image ingredient uploads that are not videos yet
                if body[:12].find(b"ftyp") < 0 and (
                    ct.startswith("image/")
                    or body[:3] in (b"\xff\xd8\xff", b"\x89PN")
                ):
                    if int(elapsed) % 30 < 5:
                        print(f"  skip image mid={mid[:48]}… ct={ct} n={len(body)}", flush=True)
                    continue
                looks_video = (
                    "video" in ct
                    or "mp4" in ct
                    or "octet-stream" in ct
                    or ct == ""
                    or body[:12].find(b"ftyp") >= 0
                )
                if looks_video and len(body) > 150_000:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(body)
                    print(f"  downloaded mid={mid[:48]}… bytes={len(body)} ct={ct}", flush=True)
                    return mid
                if int(elapsed) % 30 < 5:
                    print(f"  mid not ready mid={mid[:48]}… ct={ct} n={len(body)} video={looks_video}", flush=True)
            except Exception as e:
                if int(elapsed) % 30 < 5:
                    print(f"  mid fetch err {type(e).__name__}: {e}", flush=True)
                continue

        body = ""
        try:
            body = page.locator("body").inner_text(timeout=3000)[:4000]
        except Exception:
            pass
        low = body.lower()
        status = ""
        pct = re.search(r"\b(\d{1,3})\s*%", body)
        for k in (
            "failed",
            "generating",
            "thinking",
            "queue",
            "high demand",
            "creating",
            "scheduled",
            "working",
        ):
            # Avoid false positives from unrelated copy; require a word boundary.
            if k == "failed":
                if re.search(r"\bfailed\b", low):
                    status = k
                    break
                continue
            if k in low:
                status = k
                break
        if pct and not status:
            status = f"{pct.group(1)}%"
        if status in ("generating", "thinking", "creating", "working", "queue", "scheduled") or (
            pct is not None
        ):
            seen_generating = True

        # Create UI: long in-process waits crash Chrome / never emit media ids.
        # Once Create is clearly running, hand off to fresh-browser gallery harvest.
        pct_n = int(pct.group(1)) if pct else None
        if seen_generating and elapsed >= max(12.0, float(min_elapsed_s or 0) * 0.4):
            thumbs_now: list[str] = []
            try:
                thumbs_now = collect_gallery_asb_srcs(page)
            except Exception as e:
                print(f"  early handoff thumb probe failed: {e}", flush=True)
            label = status or (pct.group(0) if pct else "?")
            # Prefer waiting until ~100% / thumbs appear, but do not spin forever.
            gen_done = (
                (pct_n is not None and pct_n >= 95)
                or (status == "" and elapsed >= max(40.0, float(min_elapsed_s or 0)))
                or elapsed >= 55.0
                or bool(thumbs_now and (set(thumbs_now) - before_asb))
            )
            if gen_done or (pct_n is not None and pct_n >= 15 and elapsed >= 18.0):
                new_thumbs = [s for s in thumbs_now if s not in before_asb]
                print(
                    f"  gen running ({label} @ {elapsed:.0f}s) — "
                    f"defer to fresh-browser harvest "
                    f"(thumbs={len(thumbs_now)} new={len(new_thumbs)})",
                    flush=True,
                )
                return f"gallery-pending:{len(new_thumbs) or len(thumbs_now)}"
            if gallery_tries < 6 and (elapsed - last_gallery_try) >= 8.0:
                gallery_tries += 1
                last_gallery_try = elapsed
                print(
                    f"  waiting for gallery thumbs (#{gallery_tries}) "
                    f"pct={pct_n} thumbs={len(thumbs_now)}",
                    flush=True,
                )

        # Also harvest <video src> / blob URLs that never appear as getMediaUrlRedirect
        if elapsed >= max(20.0, float(min_elapsed_s or 0)):
            vsrc = page.evaluate(
                """() => {
                  const vs = [...document.querySelectorAll('video')]
                    .map(v => v.currentSrc || v.src)
                    .filter(Boolean);
                  return vs.length ? vs[vs.length - 1] : null;
                }"""
            )
            if vsrc and (vsrc.startswith("http") or vsrc.startswith("blob:")):
                try:
                    if vsrc.startswith("blob:"):
                        data = page.evaluate(
                            """async (url) => {
                              const r = await fetch(url);
                              const buf = await r.arrayBuffer();
                              const bytes = new Uint8Array(buf);
                              let s = '';
                              const chunk = 0x8000;
                              for (let i = 0; i < bytes.length; i += chunk) {
                                s += String.fromCharCode(...bytes.subarray(i, i + chunk));
                              }
                              return btoa(s);
                            }""",
                            vsrc,
                        )
                        import base64

                        raw = base64.b64decode(data)
                        if len(raw) > 150_000 and raw.find(b"ftyp") >= 0:
                            dest.parent.mkdir(parents=True, exist_ok=True)
                            dest.write_bytes(raw)
                            print(
                                f"  downloaded blob video bytes={len(raw)}",
                                flush=True,
                            )
                            return vsrc
                    else:
                        if not is_flow_video_url(vsrc):
                            if int(elapsed) % 30 < 5:
                                print(
                                    f"  skip non-Flow video src {vsrc[:80]}",
                                    flush=True,
                                )
                            continue
                        head = page.request.get(vsrc, timeout=60_000)
                        body_b = head.body()
                        if len(body_b) > 150_000 and (
                            b"ftyp" in body_b[:64] or "video" in (head.headers.get("content-type") or "")
                        ):
                            dest.parent.mkdir(parents=True, exist_ok=True)
                            dest.write_bytes(body_b)
                            print(
                                f"  downloaded video src bytes={len(body_b)}",
                                flush=True,
                            )
                            return vsrc
                except Exception as e:
                    if int(elapsed) % 30 < 5:
                        print(f"  video-src fetch err {type(e).__name__}: {e}", flush=True)
        line = f"  wait {int(time.time() - t0)}s status={status or '…'} new_media={len(new_ids)} gen={seen_generating}"
        if line != last_status:
            print(line, flush=True)
            last_status = line

        # Flow often flashes "failed" while a usable mp4 is still arriving.
        # Soft-retry the UI; do not abort the whole wait on that banner alone.
        # But do not burn the full timeout once retries are exhausted.
        body_low = (page.inner_text("body") or "").lower()
        if "generation quota for today" in body_low or "reached your generation quota" in body_low:
            raise RuntimeError(
                "Flow daily generation quota reached — stop minting (do not harvest foreign CDNs)"
            )
        if status == "failed":
            if failed_since is None:
                failed_since = time.time()
            elif retry_clicks < 2 and time.time() - failed_since > 45:
                clicked = (
                    click_visible(page, "try again")
                    or click_visible(page, "retry")
                    or click_visible(page, "regenerate")
                )
                retry_clicks += 1
                failed_since = time.time()
                print(
                    f"  Flow failed banner — soft retry click "
                    f"({'hit' if clicked else 'miss'}) #{retry_clicks}",
                    flush=True,
                )
            elif (
                retry_clicks >= 2
                and time.time() - failed_since > 90
                and not new_ids
            ):
                # Only abort if nothing new appeared — new_media often still downloads
                # even while the banner flashes "failed".
                raise RuntimeError(
                    "Flow stuck in failed state after soft retries"
                )
            elif new_ids:
                # Media present — keep polling download; reset stuck timer
                failed_since = time.time()
        else:
            failed_since = None

        # If Create never entered generating, re-confirm spend and dump page text.
        if (
            not seen_generating
            and elapsed > 20
            and int(elapsed) % 30 < 5
        ):
            snippet = (body or "").replace("\n", " | ")
            print(f"  PAGE_SNIPPET gen=False head: {snippet[:700]}", flush=True)
            print(f"  PAGE_SNIPPET gen=False tail: {snippet[-900:]}", flush=True)
            try:
                btns = page.evaluate(
                    """() => [...document.querySelectorAll('button,[role="button"]')]
                      .map(b => (b.innerText || b.getAttribute('aria-label') || '')
                        .trim().replace(/\\n/g,' ')).filter(t => t).slice(0, 80)"""
                )
                print(f"  PAGE_BUTTONS: {btns}", flush=True)
            except Exception as e:
                print(f"  PAGE_BUTTONS err: {e}", flush=True)
            try:
                shot = dest.with_name(dest.stem + "_flow_stall.png")
                page.screenshot(path=str(shot), full_page=False)
                print(f"  stall screenshot {shot}", flush=True)
            except Exception as e:
                print(f"  screenshot skipped: {e}", flush=True)
            try:
                confirm_generation_spend(page, timeout_s=4.0)
                submit_create(page)
            except Exception as e:
                print(f"  reconfirm/resubmit skipped: {e}", flush=True)

        # Agent queued due to demand — ask for status once after ~90s
        if (
            not asked_status
            and time.time() - t0 > 90
            and ("queue" in low or "high demand" in low or "scheduled" in low)
        ):
            try:
                set_prompt(
                    page,
                    "Please check the status of the Orbit video you scheduled and "
                    "share it when ready.",
                )
                submit_create(page)
                asked_status = True
                print("  asked agent for video status", flush=True)
            except Exception as e:
                print(f"  status ask skipped: {e}", flush=True)

        # Click into All Media / videos if present to surface completed clips
        if time.time() - t0 > 60 and int(time.time() - t0) % 45 < 4:
            click_visible(page, "view videos") or click_visible(page, "all media")

        page.wait_for_timeout(4000)

    raise TimeoutError(f"Flow video not ready after {timeout_s}s")



FLOW_TAKE_CREDITS = {"quality": 100, "fast": 10, "lite": 5}
OMNI_1_2_CREDITS_PER_SEC = {"720p": 3, "360p": 1}


def estimate_flow_credits(
    model: str,
    *,
    duration_s: int = 8,
    resolution: str = "720p",
    outputs: int = 1,
) -> int:
    """Estimate Flow Ultra credit spend per submission (verified 25 Nov 2026)."""
    label = normalize_flow_model_label(model)
    low = label.lower()
    if "lower priority" in low or "[low" in low:
        return 0
    if is_omni_model(label):
        rate = OMNI_1_2_CREDITS_PER_SEC.get(resolution.lower(), 3)
        return rate * int(duration_s) * int(outputs)
    tier = label.rsplit("-", 1)[-1].strip().lower()
    return FLOW_TAKE_CREDITS.get(tier, 0) * int(outputs)


def _record_flow_spend(
    dest: Path,
    model: str,
    *,
    duration_s: int = 8,
    resolution: str = "720p",
) -> None:
    """One ai_spend line per Flow take (AI spend month, 8 Oct 2026), written at Create because Flow charges on submit."""
    try:
        from ai_spend_hook import film_of, spend
    except ImportError as e:
        print(f"  ai_spend: not recorded ({e})", flush=True)
        return
    credits = estimate_flow_credits(model, duration_s=duration_s, resolution=resolution)
    spend("flow", credits, film_of(dest), f"Flow take {Path(dest).stem} ({model})")


def _generate_clip_once(
    page,
    prompt: str,
    dest: Path,
    *,
    model: str = DEFAULT_MODEL,
    orbit_ref: Path | None = None,
    start_frame: Path | None = None,
    timeout_s: int = 900,
    reuse_project: bool = False,
    scenery_only: bool = False,
    create_guard=None,
    aspect: str = "16:9",
    duration_s: int = 8,
    resolution: str = "720p",
    lower_priority: bool = False,
    allow_omni: bool = False,
) -> dict:
    """One attempt: generate a silent Veo clip via Google Flow Ultra UI.

    Modes:
      - default: Orbit identity I2V (Orbit With Ben)
      - scenery_only: no attachment chip
      - start_frame: I2V from an arbitrary still (History of Science / custom)
    """
    if create_guard is not None and dest.exists():
        raise FileExistsError(f"Guarded output already exists: {dest}")
    t0 = time.time()
    ref = None
    if start_frame is not None:
        ref = Path(start_frame)
        if not ref.exists():
            raise FileNotFoundError(ref)
        print(f"  start-frame I2V: {ref}", flush=True)
        scenery_only = False
    elif not scenery_only:
        ref = _assert_orbit_identity_ref(orbit_ref or veo.ORBIT_REF)
        print(f"  orbit identity ref: {ref}", flush=True)
    else:
        print("  scenery-only (no Orbit identity ref)", flush=True)

    if reuse_project and "/project/" in (page.url or ""):
        url = page.url
    else:
        page.goto(FLOW_HOME, wait_until="domcontentloaded", timeout=120_000)
        settle_after_nav(page, wait_ms=1500)
        dismiss_banners(page)
        url = ensure_project(page)

    # Pin the Flow project URL immediately — page.url can later drift to
    # Facebook/etc when the shared Playwright profile has polluted tabs.
    if "flow.google.com" in (url or "") and "/project/" in (url or ""):
        page._orbit_flow_project_url = (url or "").split("?")[0].rstrip("/")
        print(f"  pinned project_url={page._orbit_flow_project_url}", flush=True)

    print(f"  flow: {url}", flush=True)
    if not looks_logged_in(page):
        settle_after_nav(page, wait_ms=1500)
        dismiss_banners(page)
    if not looks_logged_in(page):
        raise RuntimeError(
            "Not logged into Google Flow.\n"
            "Run once with --login on the Ultra Google account:\n"
            "  python3 04_Audio/tools/orbit_flow_veo_ui.py --login"
        )

    if lower_priority or allow_omni:
        model = resolve_flow_model(
            model, lower_priority=lower_priority, allow_omni_1_2=allow_omni
        )
    else:
        model = assert_veo3_model(model)
    ensure_agent_session(page)
    before = collect_media_ids(page)
    # HOS start-frame I2V: prefer Frames Start/End slots (Sep 2026).
    # Ingredients chip path is flaky (Add to Prompt never enables).
    use_frames = start_frame is not None
    cfg_kwargs = dict(
        model=model,
        frames_mode=use_frames,
        ingredients_mode=(not use_frames) and ((start_frame is not None) or (not scenery_only)),
    )
    if aspect != "16:9":
        cfg_kwargs["aspect"] = aspect
    if duration_s != 8:
        cfg_kwargs["duration_s"] = duration_s
    if resolution != "720p":
        cfg_kwargs["resolution"] = resolution
    if lower_priority:
        cfg_kwargs["lower_priority"] = True
    if allow_omni:
        cfg_kwargs["allow_omni"] = True
    configure_veo_settings(page, **cfg_kwargs)
    print("  post-settings…", flush=True)
    settle_after_nav(page, wait_ms=600)
    ensure_agent_session(page)
    attached = False
    if start_frame is not None:
        ensure_agent_session(page)
        print("  attaching start frame…", flush=True)
        attached = attach_image_to_prompt(page, ref)
        # Frames Start attach is trusted. Do NOT right-click Animate afterward —
        # it often wipes the Start slot / closes the page (Sep 2026).
        if not attached and not _start_frame_present(page):
            if create_guard is not None:
                raise RuntimeError("Guarded start frame missing; no Animate fallback")
            if try_context_animate(page):
                configure_veo_settings(
                    page,
                    model=model,
                    frames_mode=True,
                    ingredients_mode=False,
                )
                attached = _start_frame_present(page)
        print("  setting start-frame I2V prompt…", flush=True)
        set_prompt(page, flow_prompt(prompt, start_frame_i2v=True))
        present = _start_frame_present(page)
        if not present and not attached:
            print("  start frame missing after prompt paste — re-attaching", flush=True)
            attached = attach_image_to_prompt(page, ref)
            present = _start_frame_present(page)
        if not present and not attached:
            raise RuntimeError("Start-frame prompt chip missing after attach — aborting")
        if not present and attached:
            print(
                "  WARN: start-frame detector unclear after prompt; "
                "trusting prior Frames attach and submitting Create",
                flush=True,
            )
        print("  submitting Create…", flush=True)
        submit_create(page, create_guard=create_guard)
        print("  submitted Create (start-frame I2V)", flush=True)
        if create_guard is None:
            _record_flow_spend(dest, model)
        settle_after_nav(page, wait_ms=1200)
        try:
            if create_guard is None:
                confirm_generation_spend(page)
        except Exception as e:
            if not is_transient_ui_error(e):
                raise
            print(f"  confirm spend race after Create (ok): {e}", flush=True)
            settle_after_nav(page, wait_ms=1500)
    elif scenery_only:
        # Keep agent session healthy, but do NOT attach Orbit identity chip.
        ensure_agent_session(page)
        print("  setting scenery-only prompt (no Orbit chip)…", flush=True)
        set_prompt(page, flow_prompt(prompt, scenery_only=True))
        # Clear any leftover attachment chips if present
        try:
            page.keyboard.press("Escape")
            page.wait_for_timeout(200)
        except Exception:
            pass
        print("  submitting Create…", flush=True)
        submit_create(page, create_guard=create_guard)
        print("  submitted Create (scenery-only, no Orbit ref)", flush=True)
        if create_guard is None:
            _record_flow_spend(dest, model)
        settle_after_nav(page, wait_ms=1200)
        try:
            if create_guard is None:
                confirm_generation_spend(page)
        except Exception as e:
            if not is_transient_ui_error(e):
                raise
            print(f"  confirm spend race after Create (ok): {e}", flush=True)
            settle_after_nav(page, wait_ms=1500)
    else:
        print("  ensuring Orbit agent instruction…", flush=True)
        ensure_orbit_agent_instruction(page)
        ensure_agent_session(page)
        print("  attaching Orbit ref…", flush=True)
        # Bind Orbit identity chip first, then paste prompt text (keeps chip stable).
        attached = attach_orbit_to_prompt(page, ref)
        print("  setting prompt…", flush=True)
        set_prompt(page, flow_prompt(prompt))
        if _prompt_attachment_count(page) < 1:
            print("  chip missing after prompt paste — re-attaching", flush=True)
            attached = attach_orbit_to_prompt(page, ref)
        if _prompt_attachment_count(page) < 1:
            raise RuntimeError("Orbit prompt chip missing after attach — aborting")
        print("  submitting Create…", flush=True)
        submit_create(page, create_guard=create_guard)
        print("  submitted Create (identity-locked, Orbit ref attached)", flush=True)
        if create_guard is None:
            _record_flow_spend(dest, model)
        settle_after_nav(page, wait_ms=1200)
        try:
            if create_guard is None:
                confirm_generation_spend(page)
        except Exception as e:
            if not is_transient_ui_error(e):
                raise
            print(f"  confirm spend race after Create (ok): {e}", flush=True)
            settle_after_nav(page, wait_ms=1500)
    if create_guard is not None:
        media_id = wait_and_download_passive(page, dest, before_ids=before, timeout_s=timeout_s)
    else:
        media_id = wait_and_download(
            page, dest, before_ids=before, timeout_s=timeout_s, min_elapsed_s=25
        )
    proj_url = getattr(page, "_orbit_flow_project_url", None) or ""
    if "flow.google.com" not in proj_url or "/project/" not in proj_url:
        # Fall back carefully — never harvest a non-Flow URL from a polluted profile.
        cur = (page.url or "").split("?")[0].rstrip("/")
        if "flow.google.com" in cur and "/project/" in cur:
            proj_url = cur
            page._orbit_flow_project_url = cur
        else:
            raise RuntimeError(
                f"Lost Flow project URL before harvest (page.url={page.url!r}). "
                "Refuse non-Flow harvest targets."
            )
    if isinstance(media_id, str) and media_id.startswith("gallery-pending:"):
        # Caller closes Chromium, settles, then fresh-browser harvests.
        print(f"  {media_id} — caller must fresh-browser harvest", flush=True)
        return {
            "seconds": round(time.time() - t0, 1),
            "bytes": 0,
            "model": model,
            "engine": "flow-ui-veo",
            "orbit_ref": str(ref) if ref and start_frame is None and not scenery_only else None,
            "start_frame": str(start_frame) if start_frame else None,
            "orbit_attached": attached,
            "identity_lock": (not scenery_only) and start_frame is None,
            "scenery_only": scenery_only,
            "media_id": media_id,
            "url": proj_url,
            "context_closed": False,
            "needs_gallery_harvest": True,
            "project_url": proj_url,
        }
    if not veo.already_done(dest):
        raise RuntimeError(
            f"download too small: {dest} ({dest.stat().st_size if dest.exists() else 0})"
        )
    veo.strip_audio(dest)
    return {
        "seconds": round(time.time() - t0, 1),
        "bytes": dest.stat().st_size,
        "model": model,
        "engine": "flow-ui-veo",
        "orbit_ref": str(ref) if ref and start_frame is None and not scenery_only else None,
        "start_frame": str(start_frame) if start_frame else None,
        "orbit_attached": attached,
        "identity_lock": (not scenery_only) and start_frame is None,
        "scenery_only": scenery_only,
        "media_id": media_id,
        "url": proj_url,
    }


def generate_clip(
    page,
    prompt: str,
    dest: Path,
    *,
    model: str = DEFAULT_MODEL,
    orbit_ref: Path | None = None,
    start_frame: Path | None = None,
    timeout_s: int = 900,
    reuse_project: bool = False,
    scenery_only: bool = False,
    create_guard=None,
    attempts: int = 3,
    aspect: str = "16:9",
    duration_s: int = 8,
    resolution: str = "720p",
    lower_priority: bool = False,
    allow_omni: bool = False,
) -> dict:
    """Generate one silent Veo clip via Google Flow Ultra UI (with soft retries)."""
    if create_guard is None:
        raise ValueError(
            "Flow generation requires an explicit create_guard owning the shared Flow accounting lock (~/_desk/state/flow/shared)"
        )
    if attempts != 1:
        raise ValueError("Guarded Flow calls require attempts=1; no automatic retries")
    last: BaseException | None = None
    use_reuse = reuse_project
    for attempt in range(1, attempts + 1):
        try:
            return _generate_clip_once(
                page,
                prompt,
                dest,
                model=model,
                orbit_ref=orbit_ref,
                start_frame=start_frame,
                timeout_s=timeout_s,
                reuse_project=use_reuse,
                scenery_only=scenery_only,
                create_guard=create_guard,
                aspect=aspect,
                duration_s=duration_s,
                resolution=resolution,
                lower_priority=lower_priority,
                allow_omni=allow_omni,
            )
        except Exception as e:
            last = e
            # Allow one recover when login probe races cookie Agree / project hop.
            if "not logged into google flow" in str(e).lower() and attempt < attempts:
                print(
                    f"  generate_clip soft-retry {attempt}/{attempts}: {e}",
                    flush=True,
                )
                use_reuse = False
                recover_flow_home(page)
                continue
            if "not logged into google flow" in str(e).lower():
                raise
            if attempt >= attempts or not is_transient_ui_error(e):
                raise
            print(
                f"  generate_clip soft-retry {attempt}/{attempts}: {e}",
                flush=True,
            )
            use_reuse = False
            recover_flow_home(page)
    assert last is not None
    raise last


def login_flow(profile: Path) -> None:
    from playwright.sync_api import sync_playwright

    print(f"Profile: {profile}", flush=True)
    print("Opening Google Flow — sign in with the Google One Ultra account…", flush=True)
    with sync_playwright() as p:
        ctx, page = launch_context(p, headed=True, profile=profile, slow_mo=50)
        try:
            page.goto(FLOW_HOME, wait_until="domcontentloaded", timeout=120_000)
            print(
                "\nWhen you see Flow with ULTRA badge (logged in), return here and press Enter.\n",
                flush=True,
            )
            try:
                input()
            except EOFError:
                print("No TTY — waiting up to 5 min for login…", flush=True)
                deadline = time.time() + 300
                while time.time() < deadline:
                    if looks_logged_in(page):
                        break
                    page.wait_for_timeout(3000)
            if not looks_logged_in(page):
                raise SystemExit("Still not logged in — re-run --login")
            print("OK — Flow session saved.", flush=True)
        finally:
            ctx.close()


def dump_probe(page, out_dir: Path) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    shot = out_dir / "flow_probe.png"
    html = out_dir / "flow_probe.html"
    ensure_project(page)
    page.screenshot(path=str(shot), full_page=True)
    html.write_text(page.content(), encoding="utf-8")
    summary = {
        "url": page.url,
        "logged_in": looks_logged_in(page),
        "editor": editor_box(page),
        "editor_usable": editor_usable(page),
        "ultra": page.locator('button:has-text("ULTRA")').count() > 0,
        "screenshot": str(shot),
        "html": str(html),
    }
    (out_dir / "flow_probe.json").write_text(json.dumps(summary, indent=2))
    return summary


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--login", action="store_true", help="Headed Google Ultra login")
    ap.add_argument("--probe", action="store_true", help="One short Orbit test clip")
    ap.add_argument("--prompt", default="", help="Scene action (Orbit-in-scene)")
    ap.add_argument("--out", type=Path, default=Path("/tmp/orbit_flow_veo_probe.mp4"))
    ap.add_argument("--pass-id", default="p0")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument(
        "--lower-priority",
        action="store_true",
        help="Use 0-credit Lower Priority variant (Ultra 20x, Veo 3.1 - Lite only)",
    )
    ap.add_argument(
        "--allow-omni",
        action="store_true",
        help="Allow Flow Omni 1.2 Flash (720p, post-5 Dec HOS higher-tier video option)",
    )
    ap.add_argument("--aspect", choices=ALLOWED_ASPECTS, default="16:9")
    ap.add_argument(
        "--duration",
        type=int,
        default=8,
        help="Clip duration in seconds (4/6/8 for Veo 3.1; 3-15 for Omni 1.2 Flash)",
    )
    ap.add_argument("--resolution", choices=("720p",), default="720p")
    ap.add_argument("--profile", type=Path, default=None)
    ap.add_argument("--headed", action="store_true", help="Show browser (debug)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--dump-ui", type=Path, default=None)
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument(
        "--start-frame",
        type=Path,
        default=None,
        help="I2V from this still (HOS / custom — skips Orbit identity lock)",
    )
    ap.add_argument(
        "--scenery-only",
        action="store_true",
        help="No identity/start-frame attachment",
    )
    args = ap.parse_args()

    profile = profile_path(args.profile)

    if args.login:
        login_flow(profile)
        return

    if args.probe and not args.prompt:
        args.prompt = (
            "Orbit the orange robot floats beside the James Webb Space Telescope, "
            "cream eyes curious, soft underside glow, deep space stars behind."
        )

    prompt = ""
    if args.prompt:
        # HOS / start-frame prompts should stay short and literal — skip Orbit wrapper.
        if args.start_frame or args.scenery_only:
            prompt = args.prompt.strip()
        else:
            prompt = veo.build_prompt(args.prompt, pass_id=args.pass_id)

    resolved_model = resolve_flow_model(
        args.model,
        lower_priority=args.lower_priority,
        allow_omni_1_2=args.allow_omni,
    )
    if is_omni_model(resolved_model):
        if not (OMNI_1_2_MIN_S <= args.duration <= OMNI_1_2_MAX_S):
            ap.error(
                f"Omni 1.2 Flash --duration must be {OMNI_1_2_MIN_S}-{OMNI_1_2_MAX_S}s"
            )
    elif args.duration not in VEO3_DURATIONS_S:
        ap.error(f"Veo 3.1 --duration must be one of {VEO3_DURATIONS_S}")
    est_credits = estimate_flow_credits(
        resolved_model, duration_s=args.duration, resolution=args.resolution
    )

    print(f"Orbit ref: {veo.ORBIT_REF}", flush=True)
    if args.start_frame:
        print(f"start_frame: {args.start_frame}", flush=True)
    print(f"profile={profile}", flush=True)
    print(
        f"model={resolved_model} · aspect={args.aspect} · duration={args.duration}s · "
        f"res={args.resolution} · est_credits={est_credits} · engine=flow-ui",
        flush=True,
    )
    if is_retired_model(resolved_model):
        print(
            f"NOTE: {resolved_model!r} retires on {FLOW_CUTOVER_DATE}; "
            f"post-cutover options: {MODEL_VEO_LITE!r}, "
            f"{MODEL_VEO_LITE_LOWER_PRIORITY!r}, or {MODEL_OMNI_1_2_FLASH!r} (--allow-omni).",
            flush=True,
        )

    if args.dry_run:
        if prompt:
            print(prompt[:500], "…")
        else:
            print("(no prompt — dry-run OK)")
        return

    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        ctx, page = launch_context(
            p, headed=args.headed or bool(args.dump_ui), profile=profile
        )
        try:
            if args.dump_ui:
                page.goto(FLOW_HOME, wait_until="domcontentloaded", timeout=120_000)
                summary = dump_probe(page, args.dump_ui)
                print(json.dumps(summary, indent=2))
                return
            if not args.prompt:
                ap.error("Provide --prompt, --probe, --login, or --dump-ui")
            print(f"out={args.out}", flush=True)
            meta = generate_clip(
                page,
                prompt,
                args.out,
                model=resolved_model,
                timeout_s=args.timeout,
                start_frame=args.start_frame,
                scenery_only=args.scenery_only,
                aspect=args.aspect,
                duration_s=args.duration,
                resolution=args.resolution,
                lower_priority=args.lower_priority,
                allow_omni=args.allow_omni,
            )
            print(json.dumps(meta, indent=2))
            print(f"SAVED {args.out}", flush=True)
        finally:
            ctx.close()


if __name__ == "__main__":
    main()
