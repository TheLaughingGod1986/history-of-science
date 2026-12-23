def chip_count(page) -> int:
    return int(page.evaluate("""() => [...document.querySelectorAll('img')].filter(i => {
        const r = i.getBoundingClientRect();
        if (r.width < 20 || r.height < 20 || r.width > 180 || r.height > 180) return false;
        const alt = (i.alt || '').toLowerCase();
        return alt.includes('ingredient') || (r.y > (window.innerHeight || 900) * 0.55 && i.closest('.chip-container, [class*="chip"], [class*="ingredient"]'));
    }).length""") or 0)


def attach_ref_file(page, ref_path: Path) -> None:
    before = chip_count(page)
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
        # Wait for the newly uploaded file button to appear in the popover
        t0 = time.time()
        while time.time() - t0 < 25:
            if item_loc.count() >= 1:
                page.wait_for_timeout(2000)
                break
            if chip_count(page) > before:
                break
            page.wait_for_timeout(400)

    if chip_count(page) == before:
        require(item_loc.count() >= 1, f"uploaded asset row not found for {ref_path.name}")
        for _ in range(3):
            item_loc.first.click(force=True)
            page.wait_for_timeout(600)
            if chip_count(page) > before:
                break
            atp = page.locator("button", has_text="Add to prompt")
            if atp.count() >= 1:
                atp.last.click(force=True)
                page.wait_for_timeout(1200)
            if chip_count(page) > before:
                break

    t0 = time.time()
    while time.time() - t0 < 10:
        if chip_count(page) > before:
            break
        page.wait_for_timeout(300)
    after = chip_count(page)
    page.keyboard.press("Escape")
    page.wait_for_timeout(300)
    require(after == before + 1, f"expected {before + 1} ingredient chips after attaching {ref_path.name}, got {after}")
    print(f"  attached {ref_path.name} (chips {before} -> {after})", flush=True)


def configure_image_mode(page, aspect: str) -> str:
    require(aspect in ("16:9", "9:16"), f"unsupported aspect {aspect}")
    page.keyboard.press("Escape")
    page.wait_for_timeout(200)
    if page.locator('button[aria-label="Remove command"]').count() == 0:
        ed = page.locator('[contenteditable="true"], textarea').first
        ed.click()
        page.wait_for_timeout(200)
        page.keyboard.type("/")
        page.wait_for_timeout(800)
        opt = page.locator('[role="option"]', has_text="/image")
        require(opt.count() >= 1, "/image option missing")
        opt.first.click()
        page.wait_for_timeout(800)

    pill = page.locator('button[aria-label="Settings trigger"]')
    require(pill.count() == 1, "Settings trigger missing")
    pill.click()
    page.wait_for_timeout(600)

    # Select Nano Banana 2.1
    mbtn = page.get_by_role("button", name=re.compile("Select model|Nano Banana", re.I))
    require(mbtn.count() >= 1, "image model selector missing")
    if "Nano Banana 2.1" not in (mbtn.last.inner_text() or ""):
        mbtn.last.click()
        page.wait_for_timeout(500)
        nb21 = page.locator('[role="menuitem"], [role="menuitemradio"], [role="option"]', has_text="Nano Banana 2.1")
        require(nb21.count() == 1, f"Nano Banana 2.1 not uniquely available (count={nb21.count()})")
        nb21.first.click()
        page.wait_for_timeout(600)

    # Select exact aspect ratio
    aspect_opt_name = "16:9 Widescreen" if aspect == "16:9" else "9:16 Stories"
    trig = page.locator('button[aria-label^="Aspect ratio:"]')
    require(trig.count() == 1, "Aspect ratio dropdown missing")
    if f"Aspect ratio: {aspect}" != (trig.get_attribute("aria-label") or "").strip():
        trig.click()
        page.wait_for_timeout(400)
        opt = page.get_by_role("menuitemradio", name=aspect_opt_name, exact=True)
        require(opt.count() == 1, f"aspect option {aspect_opt_name!r} missing")
        opt.click()
        page.wait_for_timeout(400)

    # Select x1 and High
    for name in ("x1", "High"):
        r = page.get_by_role("radio", name=name, exact=True)
        require(r.count() == 1, f"radio {name} missing")
        if r.get_attribute("aria-checked") != "true":
            r.click()
            page.wait_for_timeout(300)
        require(r.get_attribute("aria-checked") == "true", f"radio {name} not checked")

    page.keyboard.press("Escape")
    page.wait_for_timeout(300)
    pill_txt = re.sub(r"\s+", " ", pill.inner_text()).strip()
    expected_crop = "crop_16_9" if aspect == "16:9" else "crop_9_16"
    require("Nano Banana 2.1" in pill_txt and expected_crop in pill_txt and "x1" in pill_txt, f"bad image pill: {pill_txt!r}")
    return pill_txt


def all_img_srcs(page) -> set[str]:
    return set(page.evaluate("""() => [...document.querySelectorAll('img')]
        .map(i => i.currentSrc || i.src || '')
        .filter(s => s.length >= 20)""") or [])


def canonical_src(src: str) -> str:
    return re.sub(r"(?<!Signature)=s\d+[^?&]*", "=s0", src)


def download_generated_still(page, dest: Path, before_srcs: set[str], aspect: str, timeout_s: int = 180) -> dict:
    old_canon = {canonical_src(s) for s in before_srcs}
    target_ratio = (16 / 9) if aspect == "16:9" else (9 / 16)
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        # Check for policy/error banners
        body_low = (page.evaluate("() => document.body.innerText || ''") or "").lower()
        if "we noticed some unusual activity" in body_low:
            raise RuntimeError("Flow session block banner detected")
        urls = page.evaluate("""(beforeList) => {
            const before = new Set(beforeList || []);
            return [...document.querySelectorAll('img')].map(i => {
                const r = i.getBoundingClientRect();
                const src = i.currentSrc || i.src || '';
                const alt = (i.alt || '').toLowerCase();
                return {src, alt, w: r.width, h: r.height, area: r.width * r.height, nw: i.naturalWidth, nh: i.naturalHeight};
            }).filter(i => i.src && !before.has(i.src) && !i.alt.includes('ingredient') && i.w > 120 && i.h > 120)
              .sort((a, b) => b.area - a.area);
        }""", list(before_srcs)) or []
        for item in urls[:6]:
            src = item["src"]
            if canonical_src(src) in old_canon:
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
                    "provider_src": src.split("?")[0],
                    "width": w,
                    "height": h,
                    "bytes": dest.stat().st_size,
                    "sha256": sha256_file(dest),
                }
            except Exception as exc:
                print(f"  still fetch retry: {exc}", flush=True)
        time.sleep(3)
    raise RuntimeError(f"timed out waiting for generated still ({aspect}) after {timeout_s}s")


