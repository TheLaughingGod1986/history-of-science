#!/usr/bin/env python3
"""J6201 v04 PROPOSED (offline, disabled): J6158_S1_v03 plus one fail-closed active-generation check call in submit() (active_generation.py), otherwise byte-identical. Previous docstring: J6158-S1 successor adapter v04 (offline, disabled): J6140 v03 with only identity/path/receipt bindings and prior-batch discovery changed (J6158 DECISION). J6140 v03 was J6127 v02 byte-identical except its docstring line; the only change is the sibling attrib.py scroll restore (J6132 Option A). J6127 corrected J6115 adapter v02 (style-ref binding only; J6126). Lineage: J6009 versioned correction of the J6115 offline driver (HOS PR #1120 @4e960a2d), per J6008 FIX of the J5978 review.
Only submit() and three new helpers (quarantine_path, quarantine, post_create_guarded) plus create_and_attribute differ:
every exception from Create through the durable attribution evidence quarantines any saved still under
.REJECTED_ATTRIBUTION.png (never overwriting) and stops with no success receipt and no retry.
submit is disabled pending independent review and separate Create authority."""
import hashlib, importlib.util, json, os, sys, time
from PIL import Image
if sys.flags.optimize: raise SystemExit("STOP: assertions must remain enabled")
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / '02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py'
EDIT011 = Path('02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project')
NASMEDIA = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
WORK = Path('/Volumes/MiniWork/scratch/J6158-S1')  # $STUDIO_SCRATCH/J6158-S1
MEDIA = WORK / 'media'                      # clips_root = MEDIA/04_Generated-Clips
OUT = MEDIA / '04_Generated-Clips/J6158_S1_p3_08b_still_v07'
PRIOR = MEDIA / '04_Generated-Clips/_prior_all_011_before_J6158_S1'
EVID = Path.home() / '_desk/J6158-S1/evidence'
MANIFEST = Path(__file__).resolve().parent / 'PROMPTS_v07.json'  # J6115 v08 manifest, unchanged and pinned below
MANIFEST_FILE_SHA = 'fd9af16a4077ec65bb2829694511b8bbf9ccee3c139128e01ef2c2a6631777b1'
GUIDES = Path.home() / '_desk/J6158-S1/guides'
LOCK_SHA = 'ca602071d87d9735df9ccaac3054ef6bb64b052a462bcbe25b732376c9960bbe'; SUFFIX_SHA = '1c0ad4774592ff98a9e533e0664ebb3b4b27878ba960fad3d0f8d64a92205d0f'
EXPECT_PROMPT = {'P3:08b': 'fbd3900b9c90aa5040a5c84fbf9c55cfa991367f2548edb14fc47ca522bfae08'}
EXPECT_GUIDE = {'P3:08b': 'c1593c582e684d46ab064c763b2d081927fbda9e93fa485e002fc27f0c97766f'}
STYLE_ORDER = ['04_sunny_window_v01.jpg', '10_mint_jar_v01.jpg', 'P3_08b_guide_clean_v07.png']
LIVE_AUTHORIZED = False  # separate, reviewed one-attempt commission must change this; env alone cannot arm
MANIFEST_EXPECT = None
MANIFEST_SHA = None  # filled at runtime and recorded
ROWS = ['P3:08b']
SUBMIT_ENV = 'J6158_S1_STILLS_SUBMIT'
PROJECT = 'https://flow.google.com/project/50cd9bba-f890-4aaa-b37d-b7129beda0d3'

spec = importlib.util.spec_from_file_location('j5730_base', BASE)
if hashlib.sha256(BASE.read_bytes()).hexdigest() != 'aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec':
    raise SystemExit('STOP: shared base changed; review required')
base = importlib.util.module_from_spec(spec); sys.modules[spec.name] = base; spec.loader.exec_module(base)
base.FILM_ID = 'HOS:011'; base.SUBMIT_ENV = SUBMIT_ENV; base.MAX_TOTAL_CREDITS = 0
base.EDIT_REL = EDIT011; base.PLAN_NAME = 'PICTURE_PLAN_v05.json'; base.SCOPE_NAME = '__no_scope__.json'

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def now(): return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
def tag(r): return r.replace(':', '_')

def load_rows():
    assert sha(MANIFEST) == MANIFEST_FILE_SHA, 'manifest changed'
    d = json.loads(MANIFEST.read_text())
    assert len(d['rows']) == 1 and d['rows'][0]['row_id'] == 'P3:08b'
    r = d['rows'][0]
    p = r['resolved_full_prompt']
    assert digest(p) == r['resolved_full_prompt_sha256'] == EXPECT_PROMPT['P3:08b']
    assert r['n_images'] == 3 and r['exact_ref_count'] is True
    assert p.startswith('THREE ATTACHED IMAGES.')
    return [dict(row_id='P3:08b', anchor_row='CLEAN_GUIDE_v07',
        anchor_file=str(GUIDES / 'P3_08b_guide_clean_v07.png'),
        anchor_sha256=EXPECT_GUIDE['P3:08b'], brief=p, brief_sha256=digest(p))]

_GC = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips')
PRIOR_SRC = sorted(d for d in _GC.iterdir() if d.is_dir() and not d.name.startswith(('_prior', '._', 'J6158_S1')) and any(f.suffix == '.png' and not f.name.startswith('._') for f in d.iterdir()))
J6115_OUT = Path('/Volumes/MiniWork/scratch/J6115/media/04_Generated-Clips/J6115_p3_08b_still_v07')  # read-only prior source, never written
PRIOR_SRC += [J6115_OUT] if J6115_OUT.is_dir() and any(f.suffix == '.png' and not f.name.startswith('._') for f in J6115_OUT.iterdir()) else []
assert all(any(d.name == n for d in PRIOR_SRC) for n in ('J5752_guided_stills_v03', 'J5895_guided_stills_v04', 'J5931_guided_stills_v05'))
def stage_prior():
    import shutil
    n = 0
    for src in PRIOR_SRC:
        dd = PRIOR / src.name; dd.mkdir(parents=True, exist_ok=True)
        for f in src.glob('*.png'):
            if f.name.startswith('._'): continue
            t = dd / f.name
            if not t.exists(): shutil.copy2(f, t)
            n += 1
    assert n >= 30, n
    return n

def patch_settle(st):
    orig = st.all_img_srcs
    state = {'armed': False}
    def settled(page):
        if not state['armed']: return orig(page)
        state['armed'] = False
        prev = orig(page); stable = 0; t0 = time.time()
        while stable < 3 and time.time() - t0 < 40:
            page.wait_for_timeout(2000); cur = orig(page)
            stable = stable + 1 if cur == prev else 0; prev = cur
        prev = set(prev) | set(state.get('extra', ()))
        print(f'  settle before-snapshot n={len(prev)} stable={stable} {int(time.time()-t0)}s (incl. full-gallery srcs)', flush=True)
        return prev
    st.all_img_srcs = settled
    return state

class R:  # minimal Row stand-in for still_prompt_for_row / verify_style_references
    def __init__(self, d): self.row_id = d['row_id']; self.plate_id = tag(d['row_id']); self.prompt = d['brief']; self.explorer = False; self.part = int(d['row_id'][1])

def prompt_for(d):
    """J5895: the literal resolved_full_prompt, verbatim (no house wrapper); hash re-checked on every call."""
    p = d['brief']
    if hashlib.sha256(p.encode()).hexdigest() != EXPECT_PROMPT[d['row_id']]: raise SystemExit(f"STOP: prompt hash mismatch {d['row_id']}")
    return p

def setup_paths():
    sys.path.insert(0, str(ROOT / '04_Audio/tools'))
    sys.path.insert(0, str(ROOT / '02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project'))

def digest(v):
    return hashlib.sha256(v if isinstance(v, bytes) else v.encode()).hexdigest()

def style_refs():
    d = json.loads(MANIFEST.read_text())
    items = d['rows'][0]['attachment_order']
    assert [Path(i['file']).name for i in items] == STYLE_ORDER
    assert [(i['slot'], i['sha256']) for i in items] == [
        (1, 'cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45'),
        (2, '311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720'),
        (3, 'c1593c582e684d46ab064c763b2d081927fbda9e93fa485e002fc27f0c97766f')]
    refs = []
    for i in items:
        path = GUIDES / Path(i['file']).name if i['slot'] == 3 else _GC / '_style_refs' / Path(i['file']).name
        assert sha(path) == i['sha256']
        refs.append(dict(path=str(path), sha256=i['sha256']))
    return refs

def dry_run():
    # Pure offline: no accounting lock, staging, browser import, upload or live arming.
    rows = load_rows(); refs = style_refs()
    print(json.dumps(dict(mode='OFFLINE ONLY', manifest_sha256=sha(MANIFEST),
        base_sha256=sha(BASE), refs=refs, prompt_sha256=digest(prompt_for(rows[0])),
        live_authorized=LIVE_AUTHORIZED, creates=0, attachments=0), indent=1))

CHIPS_JS = """()=>[...document.querySelectorAll('img')].filter(i=>{
 const r=i.getBoundingClientRect();return r.width>=24&&r.height>=24&&r.width<=160&&r.height<=160&&
 (/ingredient image/i.test(i.alt||'')||r.y>window.innerHeight*.65);
}).sort((a,b)=>a.getBoundingClientRect().x-b.getBoundingClientRect().x).map(i=>({
 media_id:i.getAttribute('data-media-id'),src:i.currentSrc||i.src}))"""

def rgb_identity(raw):
    import io
    im = Image.open(io.BytesIO(raw)).convert('RGB')
    return im.size, digest(im.tobytes())

def verify_chips(page, refs):
    # Exact RGB identity at original size, not similarity or filename inference.
    # Thumbnail-only/changed upload encoding is ambiguous and stops for review.
    import re
    chips = page.evaluate(CHIPS_JS)
    if len(chips) != len(refs): raise base.GuardError('wrong chip count')
    for chip, ref in zip(chips, refs):
        if sha(ref['path']) != ref['sha256']: raise base.GuardError('input changed')
        src = re.sub(r'(?<!Signature)=s\d+', '=s0', chip['src'])
        response = page.request.get(src, timeout=60_000)
        if not response.ok or rgb_identity(response.body()) != rgb_identity(Path(ref['path']).read_bytes()):
            raise base.GuardError('chip order/identity ambiguous or wrong')
    return chips

def preupload(page, st, refs, attrib, acc):
    # Snapshot BEFORE any upload; warm all refs before the generation pre_ids snapshot.
    before = attrib.snapshot(page); balance = base.read_live_balance(page)
    base.immutable_bytes(EVID / 'preupload_before.json', (json.dumps(before)+'\n').encode())
    st.v02.close_overlays(page); st.select_image_16x9(page); st.v02.clear_prompt_attachments(page)
    for i, ref in enumerate(refs):
        if not st.attach_completed_style_ref(page, Path(ref['path'])):
            raise base.GuardError('preupload attachment failed')
        verify_chips(page, refs[:i+1])
    chips = verify_chips(page, refs)
    st.v02.clear_prompt_attachments(page)
    if st.v02.ingredient_chip_count(page) != 0: raise base.GuardError('chips not cleared')
    page.reload(wait_until='domcontentloaded'); page.wait_for_timeout(3000)
    after = attrib.snapshot(page)
    if base.read_live_balance(page) != balance: raise base.GuardError('preupload balance changed')
    base.immutable_bytes(EVID / 'preupload.json', (json.dumps(dict(before=before,after=after,
        chips=chips,creates=0,credits=0,accounting=acc.snapshot()))+'\n').encode())


def _sync_fd(fd):
    """J5754: fsync, plus F_FULLFSYNC on macOS (plain fsync there does not flush the drive cache). Errors propagate."""
    os.fsync(fd)
    import fcntl
    if hasattr(fcntl, 'F_FULLFSYNC'): fcntl.fcntl(fd, fcntl.F_FULLFSYNC)

def _sync_dir(d):
    """J5754: open the directory itself and sync it, so entries created in it survive a machine crash. Errors propagate."""
    fd = os.open(str(d), os.O_RDONLY | getattr(os, 'O_DIRECTORY', 0))
    try: _sync_fd(fd)
    finally: os.close(fd)

def ensure_durable_dir(d):
    """J5754: establish the evidence directory durably. Any still-missing components are created one at a time and each
    new entry's parent is synced; then the whole existing chain on the same filesystem is synced, from d upwards. This
    covers directories made earlier by a plain mkdir (submit()'s EVID.mkdir, or base.immutable_bytes' mkdir(parents=True)),
    because each directory's entry lives in its parent, which is in the chain."""
    d = Path(os.path.abspath(d))
    missing = []
    p = d
    while not p.exists():
        missing.append(p); p = p.parent
    for m in reversed(missing):
        os.mkdir(m)            # FileExistsError (race) propagates: treated as a stop, never a retry
        _sync_dir(m.parent)
    dev = os.stat(d).st_dev
    p = d
    while True:
        _sync_dir(p)
        if p.parent == p or os.stat(p.parent).st_dev != dev: break
        p = p.parent

def durable_new_file(path, data):
    """J5754: no-clobber create via the shared base.immutable_bytes (unchanged; opens 'xb' = O_EXCL, writes, flushes,
    fsyncs), then F_FULLFSYNC of the file contents and a sync of the parent directory so the new name is durable.
    Any existing file (identical or not) is a conflict: it is left untouched and GuardError is raised (the helper alone
    would silently accept identical bytes without syncing). A partial file left by a failure is NOT removed:
    recovery_check() then stops the next run for review."""
    if os.path.lexists(path):
        raise base.GuardError(f'pre-Create accounting snapshot already exists (no clobber, review required): {path}')
    base.immutable_bytes(path, data)
    fd = os.open(str(path), os.O_RDONLY)
    try: _sync_fd(fd)
    finally: os.close(fd)
    _sync_dir(path.parent)

def persist_pre_create(t, snap):
    """J5743/J5754: write the shared-accounting snapshot durably before EACH Create. Raises GuardError on any failure, so
    no Create runs. Order: no-clobber check -> O_EXCL create + write + fsync (shared helper) -> F_FULLFSYNC file ->
    sync parent dir -> sync evidence-dir chain -> byte readback. The file is written before the directory syncs so that
    any later sync failure leaves the receipt on disk as a trace: recovery_check() then stops the next run for review."""
    path = EVID / f'{t}.pre_create_accounting.json'
    data = (json.dumps(dict(snap, row_tag=t, written_at=now())) + '\n').encode()
    try:
        durable_new_file(path, data)
        ensure_durable_dir(EVID)
        back = path.read_bytes()
        if back != data or json.loads(back).get('read_at') != snap['read_at']:
            raise base.GuardError(f'pre-Create accounting snapshot readback mismatch: {path}')
    except base.GuardError: raise
    except BaseException as e:
        raise base.GuardError(f'pre-Create accounting snapshot write failed: {e!r}')
    return path

def gated_create(t, snap, create):
    """J5743: Create runs only after the pre-Create accounting snapshot is durable on disk."""
    persist_pre_create(t, snap)
    return create()

def recovery_check(t):
    """J5743 crash recovery: any trace of an earlier attempt for this row without a receipt stops the batch (no retry)."""
    if (EVID / f'{t}.receipt.json').exists(): return 'done'
    traces = [n for n in (f'{t}.attempt.json', f'{t}.pre_ids.json', f'{t}.pre_create_accounting.json', f'{t}.create_evidence.json')
              if (EVID / n).exists()]
    if traces: raise SystemExit(f'STOP: {t} has {traces} without receipt; crash recovery is Chief review, no retry')
    return 'fresh'

def attribution_ok(new_ids, bind):
    return (len(new_ids) == 1 and bind.get('tile_reencoded_sha256') is not None
        and bind.get('tile_reencoded_sha256') == bind.get('saved_sha256')
        and bind.get('prompt_exact') is True)

def reject_duplicate(dest, prior):
    hx = sha(dest)
    for f in prior.rglob('*.png'):
        if sha(f) == hx: raise SystemExit(f'STOP: output is byte-identical to prior {f}')

QUARANTINE_SUFFIX = '.REJECTED_ATTRIBUTION.png'

def quarantine_path(dest):
    return dest.with_name(dest.stem + QUARANTINE_SUFFIX)

def quarantine(t, dest, reason):
    """J6009: move an unverified post-Create still out of its ordinary name. Never overwrites (hard link = O_EXCL
    semantics, then unlink), never deletes bytes, never raises. If the quarantine name already exists or any step
    fails, both paths are left as they are and the record says QUARANTINE_FAILED. The record is written no-clobber to
    EVID/<t>.quarantine.json; if that write fails too, the error is kept in the returned record for the STOP line."""
    rej = quarantine_path(dest)
    rec = dict(at=now(), row_tag=t, dest=str(dest), quarantine=str(rej), reason=reason)
    try:
        if not os.path.lexists(dest):
            rec['state'] = 'NO_OUTPUT'
        else:
            rec['dest_sha256'] = sha(dest)
            if os.path.lexists(rej):
                raise FileExistsError(f'quarantine destination already exists (never overwritten): {rej}')
            os.link(dest, rej)          # FileExistsError on a race: existing file untouched
            if sha(rej) != rec['dest_sha256']: raise base.GuardError('quarantine copy differs')
            os.unlink(dest)
            _sync_dir(dest.parent)
            rec['state'] = 'QUARANTINED'
    except BaseException as e:
        rec.update(state='QUARANTINE_FAILED', error=repr(e))
    rec.update(dest_exists=os.path.lexists(dest), quarantine_exists=os.path.lexists(rej))
    if rec['quarantine_exists'] and 'quarantine_sha256' not in rec:
        try: rec['quarantine_sha256'] = sha(rej)
        except BaseException as e: rec['quarantine_sha256_error'] = repr(e)
    try:
        durable_new_file(EVID / f'{t}.quarantine.json', (json.dumps(rec) + '\n').encode())
    except BaseException as e:
        rec['evidence_error'] = repr(e)
    return rec

def post_create_guarded(t, dest, step):
    """J6009: run Create plus every post-Create check exactly once. Any exception (GuardError, SystemExit, timeout,
    decode error, KeyboardInterrupt) quarantines dest and stops: no success receipt, no retry, traces kept."""
    try:
        return step()
    except BaseException as e:
        rec = quarantine(t, dest, repr(e))
        raise SystemExit(f"STOP: post-Create check failed for {t}: {e!r}; quarantine {rec['state']} "
                         f"(dest={rec['dest']} quarantine={rec['quarantine']}); no receipt, no retry, Chief review") from e

def create_and_attribute(page, st, attrib, d, t, prompt, dest, pre, guard, ev):
    """J5972 Create + attribution block, unchanged in substance; failures now raise instead of renaming in place."""
    st.make_still(page, prompt, dest, timeout_s=300, create_guard=guard, style_refs=[r['path'] for r in style_refs()], media_root=MEDIA, exact_ref_count=True,
                  diagnostic_path=EVID / f'{t}.armed.png', replace_prompt=True)
    after = base.read_live_balance(page)
    before = ev['ui']['balances'][0]
    if after < before: raise base.GuardError(f'balance fell {before}->{after} on {t}')
    page.wait_for_timeout(3000)
    if '/project/50cd9bba' not in page.url:
        page.goto(PROJECT, wait_until='domcontentloaded', timeout=120_000); page.wait_for_timeout(6000)
    post = attrib.snapshot(page); new = attrib.new_ids(pre, post)
    import io, re as _re
    bind = dict(at=now(), pre_n=len(pre), post_n=len(post), new_ids=new)
    if len(new) == 1:
        raw = page.request.get(_re.sub(r"(?<!Signature)=s\d+", "=s0", post[new[0]]['src']), timeout=60_000).body()
        buf = io.BytesIO(); Image.open(io.BytesIO(raw)).convert('RGB').save(buf, format='PNG')
        bind.update(media_id=new[0], label=post[new[0]]['label'], tile_reencoded_sha256=hashlib.sha256(buf.getvalue()).hexdigest(), saved_sha256=sha(dest))
        attrib.click_tile(page, new[0]); page.wait_for_timeout(5000)
        bind['edit_url'] = page.url
        txt = page.evaluate('()=>document.body.innerText')
        try: shown = txt[txt.index('THREE ATTACHED IMAGES'):txt.index('keyboard_return')].strip()
        except ValueError: shown = ''
        bind['prompt_exact'] = shown == prompt.strip(); bind['shown_prompt_sha256'] = hashlib.sha256(shown.encode()).hexdigest()
        page.goto(PROJECT, wait_until='domcontentloaded', timeout=120_000); page.wait_for_timeout(4000)
    bind['ok'] = attribution_ok(new, bind)
    base.immutable_bytes(EVID / f'{t}.attribution.json', (json.dumps(bind) + '\n').encode())
    if not bind['ok']: raise base.GuardError(f'attribution failed for {t}: {bind}')
    return before, after

def submit():
    if not LIVE_AUTHORIZED or os.environ.get(SUBMIT_ENV) != '1':
        raise SystemExit('STOP: offline preparation only; independent review and separate Create authority required')
    setup_paths(); rows = load_rows(); refs = style_refs(); EVID.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    import orbit_flow_veo_ui as flow, _flow_still_v01 as st
    stage_prior(); settle = patch_settle(st)
    from playwright.sync_api import sync_playwright
    for d in rows:
        t = tag(d['row_id']); receipt = EVID / f'{t}.receipt.json'; attempt = EVID / f'{t}.attempt.json'
        if recovery_check(t) == 'done': print('skip', t, 'receipt present', flush=True); continue
        dest = OUT / f'{t}_still_v07.png'
        if dest.exists(): raise SystemExit(f'STOP: output exists without receipt {dest}')
        if os.path.lexists(quarantine_path(dest)): raise SystemExit(f'STOP: quarantined output exists {quarantine_path(dest)}; Chief review, no retry')
        prompt = prompt_for(d)
        # J6158-S1 PROPOSED v02 (disabled; Chief review): first predecessor check under the held shared writer lock,
        # BEFORE this scope's attempt record exists. Any mismatch raises PredecessorMismatch (SystemExit): nothing
        # written, no retry. No overrides: the real J6115 pins and the real successor EVID/OUT are checked.
        import predecessor_check
        with base.SharedFlowAccounting() as acc0:
            pred0 = predecessor_check.verify(acc0.snapshot())
        attempt_bytes = (json.dumps(dict(at=now(), row_id=d['row_id'], prompt=prompt,
            prompt_sha256=hashlib.sha256(prompt.encode()).hexdigest(), brief_sha256=d['brief_sha256'],
            style_refs=refs, anchor_file=d['anchor_file'], anchor_sha256=d['anchor_sha256'], dest=str(dest))) + '\n').encode()
        base.immutable_bytes(attempt, attempt_bytes)
        attempt_id = dict(name=attempt.name, sha256=hashlib.sha256(attempt_bytes).hexdigest())
        # J6158-S1 PROPOSED v02: second check in the reviewed successor_attempt mode at the REAL successor EVID (exactly
        # this no-clobber attempt, these bytes, nothing else). checked() is entered after the writer lock and BEFORE
        # sync_playwright, all in one `with`, so the same held lock covers the check, browser connection, attachments
        # and Create, and a mismatch stops before any browser is started.
        with base.SharedFlowAccounting() as acc, predecessor_check.checked(acc, successor_attempt=attempt_id) as pred, \
                sync_playwright() as pw:
            base.immutable_bytes(EVID / f'{t}.predecessor_check.json', (json.dumps(dict(before_attempt=pred0, under_lock=pred)) + '\n').encode())
            browser = pw.chromium.connect_over_cdp(os.environ.get('ORBIT_FLOW_CDP', 'http://127.0.0.1:9222'))
            page = base.open_flow_page(browser, flow.FLOW_HOME, lambda c, u: c.goto(u, wait_until='domcontentloaded', timeout=120_000))
            import attrib
            if '/project/50cd9bba' not in page.url:
                page.goto(PROJECT, wait_until='domcontentloaded', timeout=120_000); page.wait_for_timeout(6000)
            # J6201 PROPOSED (disabled; review + separate Chief decision): fail-closed read-only current-project
            # active-generation check under this SAME held `acc` lock, BEFORE preupload clears or attaches anything.
            # Anything but 'inactive' raises ActiveGenerationStop (SystemExit) after durable evidence: no retry.
            import active_generation
            active_generation.check(page, acc, attrib, now=now,
                record=lambda ev: base.immutable_bytes(EVID / f'{t}.active_generation.json', (json.dumps(ev) + '\n').encode()))
            preupload(page, st, refs, attrib, acc)
            pre = attrib.snapshot(page)
            base.immutable_bytes(EVID / f'{t}.pre_ids.json', (json.dumps(dict(at=now(), url=page.url, n=len(pre), media=pre)) + '\n').encode())
            page.evaluate("()=>{document.querySelectorAll('*').forEach(e=>{if(e.scrollHeight>e.clientHeight+5&&e.scrollTop)e.scrollTop=0})}"); page.wait_for_timeout(1500)
            settle['extra'] = [v['src'] for v in pre.values()]
            ev = {}; snap = {}
            def guard(p):
                vis = [m for m, _s, _l in p.evaluate(attrib.JS)]
                stray = [m for m in vis if m not in pre]
                if stray: raise base.GuardError(f'unknown tile ids present before Create: {stray}')
                chips = verify_chips(p, refs)
                actual_prompt = flow._editor_prompt_text(p)
                if actual_prompt != prompt: raise base.GuardError('armed literal prompt mismatch')
                base.immutable_bytes(EVID / f'{t}.chips.json', (json.dumps(chips)+'\n').encode())
                p.screenshot(path=str(EVID / f'{t}.chips.png'))
                live = base.read_live_balance(p)
                s = acc.snapshot()
                snap.update(pending=s['pending'], liability=s['liability'], live_balance=live,
                            active_reservations={k: v for k, v in s['reservations'].items() if v.get('active')}, read_at=now())
                if s['pending'] or live - s['liability'] < 0:
                    raise base.GuardError('pending charge or reservations exceed live balance')
                ev.update(gated_create(t, snap, lambda: base.guarded_still_create(p, acc, reservation='none:J6158-S1-zero-credit-still', row=R(d),
                          evidence_path=EVID / f'{t}.create_evidence.json', floor=0, balance=live)))
            settle['armed'] = True
            before, after = post_create_guarded(t, dest, lambda: create_and_attribute(page, st, attrib, d, t, prompt, dest, pre, guard, ev))
        w, h = Image.open(dest).size
        hx = sha(dest)
        reject_duplicate(dest, PRIOR)
        rec = dict(at=now(), row_id=d['row_id'], dest=str(dest), sha256=sha(dest), bytes=dest.stat().st_size, size=[w, h],
                   balance_before=before, balance_after=after, credits=0, accounting_before_create=snap,
                   attribution=json.loads((EVID / f'{t}.attribution.json').read_text()), anchor_sha256_attached=d['anchor_sha256'],
                   status='PENDING_INDEPENDENT_REVIEW')
        base.immutable_bytes(receipt, (json.dumps(rec) + '\n').encode())
        print('done', t, rec['sha256'], w, h, before, after, flush=True)
    print('ALL_DONE', flush=True)

if __name__ == '__main__':
    {'dry-run': dry_run, 'submit': submit}[sys.argv[1]]()
