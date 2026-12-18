#!/usr/bin/env python3
"""J5895 (copied from the J5752 driver; v04: sends each row's literal PROMPTS_v03.json resolved_full_prompt VERBATIM, no base still_prompt wrapper; clean v03 guide = Image 3). J5752 doc: (copied from the J5730 driver + J5754 durable pre-Create receipt from HOS PR1060 e5afdfee): four zero-credit guide-assisted v03 stills for HOS 011 (P4:08a P4:09a P5:07b P5:15a); the matching CLEAN v02 geometry guide is attached as the third image input (exact hash) via the anchor slot. Original J5730 doc follows:
: three zero-credit sibling start stills for HOS 011 (P3:03b, P3:04b from accepted P3:03a; P3:06a from accepted P3:05a), v01 each; accepted anchor attached as the third image input (exact hash).
Briefs: ~/_desk/J5752/BRIEFS_v01.json (full literal v03 prompt + one continuity clause). Anchors pre-uploaded with NO Create by preupload.py so the upload is in the pre-Create media-ID snapshot.
NEW stale-tile attribution (J5717 ruling): full virtual-scrolled gallery media-ID snapshot before arming (immutable pre_ids),
Guard refuses Create if any visible tile id is unknown; make_still treats every pre-existing src as old; after Create exactly one new
media id must exist, its =s0 re-encode must equal the saved PNG byte-for-byte, and its Flow detail prompt must equal the submitted prompt.
Any failure: output renamed .REJECTED_ATTRIBUTION, batch stops, no retry.
Rest is the J5718 guarded path unchanged (see J5718 docstring).
usage: still_driver.py dry-run | submit   (submit needs J5895_STILLS_SUBMIT=1)
"""
import hashlib, importlib.util, json, os, sys, time
from PIL import Image
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path('/Users/benjaminoats/YouTube/History Of Science')
BASE = ROOT / '02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py'
EDIT011 = Path('02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project')
NASMEDIA = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
WORK = Path('/Volumes/MiniWork/scratch/J5895')
MEDIA = WORK / 'media'                      # clips_root = MEDIA/04_Generated-Clips
OUT = MEDIA / '04_Generated-Clips/J5895_guided_stills_v04'
PRIOR = MEDIA / '04_Generated-Clips/_prior_J5711_to_J5752'
EVID = Path.home() / '_desk/J5895/evidence'
MANIFEST = Path.home() / '_desk/J5895/PROMPTS_v03.json'
MANIFEST_FILE_SHA = '4d58e44bdd47db30d538c3fb19edbaf278a16d0af27b6d56353a881599e208d4'
GUIDES = Path.home() / '_desk/J5895/guides'
LOCK_SHA = 'f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929'; SUFFIX_SHA = '15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6'
EXPECT_PROMPT = {'P4:08a': '213aff1afa38eba3188d193edb632df64a6cb88cdd237dbff60725461c56ce97', 'P4:09a': '227126c43be1b5409c486c15a65dcd5e5b8c717b2560716b5662016c9a2dbc83',
                 'P5:07b': '06e0f13c3de5398cebda976ddc1f059645260feb9c8b8ffc51cd5505053dd676', 'P5:15a': '8cad51250ab9f3d0ad5e5985233eca6a99c5349aa01196d063b7d229c10f35d7'}
EXPECT_GUIDE = {'P4:08a': '62c1f360b19340929c358b107ce64a602955c3b44c15e589cc35c43565c3d9cf', 'P4:09a': '9d8da20df1478725368bd81f8d5aed94d2c30532337b99adc8f3c4c9cadc4b62',
                'P5:07b': 'c5ba8e5fb0d0b09178cf9a2edf7f8e243c81903a2c336d1ef429cde2b8d78497', 'P5:15a': '32dbd862d7ccfef3da32c578b3241b36bbdb587d7746e76d648eed80b044ad71'}
STYLE_ORDER = ['04_sunny_window_v01.jpg', '10_mint_jar_v01.jpg']
MANIFEST_EXPECT = None
MANIFEST_SHA = None  # filled at runtime and recorded
ROWS = 'P4:08a P4:09a P5:07b P5:15a'.split()
SUBMIT_ENV = 'J5895_STILLS_SUBMIT'
PROJECT = 'https://flow.google.com/project/50cd9bba-f890-4aaa-b37d-b7129beda0d3'

spec = importlib.util.spec_from_file_location('j5730_base', BASE)
base = importlib.util.module_from_spec(spec); sys.modules[spec.name] = base; spec.loader.exec_module(base)
base.FILM_ID = 'HOS:011'; base.SUBMIT_ENV = SUBMIT_ENV; base.MAX_TOTAL_CREDITS = 0
base.EDIT_REL = EDIT011; base.PLAN_NAME = 'PICTURE_PLAN_v05.json'; base.SCOPE_NAME = '__no_scope__.json'

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def now(): return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
def tag(r): return r.replace(':', '_')

def load_rows():
    assert sha(MANIFEST) == MANIFEST_FILE_SHA, 'PROMPTS_v03.json hash changed'
    d = json.loads(MANIFEST.read_text()); by = {r['row_id']: r for r in d['rows']}
    assert hashlib.sha256(d['guided_style_lock'].encode()).hexdigest() == LOCK_SHA
    assert hashlib.sha256(d['chief_suffix_verbatim'].encode()).hexdigest() == SUFFIX_SHA
    out = []
    for rid in ROWS:
        r = by[rid]; p = r['resolved_full_prompt']
        assert hashlib.sha256(p.encode()).hexdigest() == r['resolved_full_prompt_sha256'] == EXPECT_PROMPT[rid], rid
        assert d['guided_style_lock'] in p and d['chief_suffix_verbatim'] in p, rid
        assert '[EXPLORER]' not in p and 'Explorer' not in p, rid
        assert 'clean' in r['clean_guide'] and r['clean_guide'] == f"{tag(rid)}_guide_clean_v03.png", rid
        g = GUIDES / r['clean_guide']
        assert sha(g) == r['clean_guide_sha256'] == EXPECT_GUIDE[rid], rid
        out.append(dict(row_id=rid, anchor_row='CLEAN_GUIDE_v03', anchor_file=str(g), anchor_sha256=EXPECT_GUIDE[rid], brief=p, brief_sha256=EXPECT_PROMPT[rid]))
    return out

PRIOR_SRC = [Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5711_start_stills_v01'),
             Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5717_anchor_starts_v01'),
             Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5718_corrected_starts_v02'),
             Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5729_recovered_P2_08a_v02'),
             Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5729_corrected_starts_v02'),
             Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5730_sibling_starts_v01'),
             Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5752_guided_stills_v03')]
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

def style_refs():
    v = base.verify_style_references(ROOT, NASMEDIA, [], check_scope_hashes=False)
    refs = v['house']
    assert [Path(r['path']).name for r in refs] == STYLE_ORDER, [r['path'] for r in refs]
    return refs

def dry_run():
    setup_paths(); rows = load_rows(); refs = style_refs()
    plan = dict(at=now(), manifest=str(MANIFEST), manifest_sha256=sha(MANIFEST), base=str(BASE), base_sha256=sha(BASE), prior_staged=stage_prior(),
                style_refs=refs, rows=[dict(r, prompt=prompt_for(r), prompt_sha256=hashlib.sha256(prompt_for(r).encode()).hexdigest(),
                dest=str(OUT / f'{tag(r["row_id"])}_still_v04.png')) for r in rows])
    with base.SharedFlowAccounting() as acc:
        s = acc.snapshot()
    plan['accounting_snapshot'] = dict(pending=s['pending'], liability=s['liability'],
        active_reservations={k: v for k, v in s['reservations'].items() if v.get('active')})
    EVID.mkdir(parents=True, exist_ok=True)
    (EVID / 'PLAN.json').write_text(json.dumps(plan, indent=1))
    print(json.dumps({k: plan[k] for k in ('manifest_sha256', 'base_sha256', 'accounting_snapshot')}, indent=1))
    print(len(plan['rows']), 'rows;', [r['path'] for r in refs])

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

def submit():
    if os.environ.get(SUBMIT_ENV) != '1': raise SystemExit('not armed')
    setup_paths(); rows = load_rows(); refs = style_refs(); EVID.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    import orbit_flow_veo_ui as flow, _flow_still_v01 as st
    stage_prior(); settle = patch_settle(st)
    from playwright.sync_api import sync_playwright
    for d in rows:
        t = tag(d['row_id']); receipt = EVID / f'{t}.receipt.json'; attempt = EVID / f'{t}.attempt.json'
        if recovery_check(t) == 'done': print('skip', t, 'receipt present', flush=True); continue
        dest = OUT / f'{t}_still_v04.png'
        if dest.exists(): raise SystemExit(f'STOP: output exists without receipt {dest}')
        prompt = prompt_for(d)
        base.immutable_bytes(attempt, (json.dumps(dict(at=now(), row_id=d['row_id'], prompt=prompt,
            prompt_sha256=hashlib.sha256(prompt.encode()).hexdigest(), brief_sha256=d['brief_sha256'],
            style_refs=refs, anchor_file=d['anchor_file'], anchor_sha256=d['anchor_sha256'], dest=str(dest))) + '\n').encode())
        with base.SharedFlowAccounting() as acc, sync_playwright() as pw:
            browser = pw.chromium.connect_over_cdp(os.environ.get('ORBIT_FLOW_CDP', 'http://127.0.0.1:9222'))
            page = base.open_flow_page(browser, flow.FLOW_HOME, lambda c, u: c.goto(u, wait_until='domcontentloaded', timeout=120_000))
            import attrib
            if '/project/50cd9bba' not in page.url:
                page.goto(PROJECT, wait_until='domcontentloaded', timeout=120_000); page.wait_for_timeout(6000)
            pre = attrib.snapshot(page)
            base.immutable_bytes(EVID / f'{t}.pre_ids.json', (json.dumps(dict(at=now(), url=page.url, n=len(pre), media=pre)) + '\n').encode())
            page.evaluate("()=>{document.querySelectorAll('*').forEach(e=>{if(e.scrollHeight>e.clientHeight+5&&e.scrollTop)e.scrollTop=0})}"); page.wait_for_timeout(1500)
            settle['extra'] = [v['src'] for v in pre.values()]
            ev = {}; snap = {}
            def guard(p):
                vis = [m for m, _s, _l in p.evaluate(attrib.JS)]
                stray = [m for m in vis if m not in pre]
                if stray: raise base.GuardError(f'unknown tile ids present before Create: {stray}')
                live = base.read_live_balance(p)
                s = acc.snapshot()
                snap.update(pending=s['pending'], liability=s['liability'], live_balance=live,
                            active_reservations={k: v for k, v in s['reservations'].items() if v.get('active')}, read_at=now())
                if s['pending'] or live - s['liability'] < 0:
                    raise base.GuardError('pending charge or reservations exceed live balance')
                ev.update(gated_create(t, snap, lambda: base.guarded_still_create(p, acc, reservation='none:J5895-zero-credit-still', row=R(d),
                          evidence_path=EVID / f'{t}.create_evidence.json', floor=0, balance=live)))
            settle['armed'] = True
            st.make_still(page, prompt, dest, timeout_s=300, create_guard=guard, style_refs=[r['path'] for r in refs] + [d['anchor_file']], media_root=MEDIA, exact_ref_count=True,
                          diagnostic_path=EVID / f'{t}.armed.png')
            after = base.read_live_balance(page)
            before = ev['ui']['balances'][0]
            if after < before: raise SystemExit(f'STOP: balance fell {before}->{after} on {t}')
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
            bind['ok'] = len(new) == 1 and bind.get('tile_reencoded_sha256') == bind.get('saved_sha256') and bind.get('prompt_exact') is True
            base.immutable_bytes(EVID / f'{t}.attribution.json', (json.dumps(bind) + '\n').encode())
            if not bind['ok']:
                rej = dest.with_name(dest.stem + '.REJECTED_ATTRIBUTION.png'); dest.replace(rej)
                raise SystemExit(f'STOP: attribution failed for {t}: {bind}')
        w, h = Image.open(dest).size
        hx = sha(dest)
        for f in PRIOR.rglob('*.png'):
            if sha(f) == hx: raise SystemExit(f'STOP: {t} output is byte-identical to prior {f}')
        rec = dict(at=now(), row_id=d['row_id'], dest=str(dest), sha256=sha(dest), bytes=dest.stat().st_size, size=[w, h],
                   balance_before=before, balance_after=after, credits=0, accounting_before_create=snap,
                   attribution=json.loads((EVID / f'{t}.attribution.json').read_text()), anchor_sha256_attached=d['anchor_sha256'],
                   status='PENDING_INDEPENDENT_REVIEW')
        base.immutable_bytes(receipt, (json.dumps(rec) + '\n').encode())
        print('done', t, rec['sha256'], w, h, before, after, flush=True)
    print('ALL_DONE', flush=True)

if __name__ == '__main__':
    {'dry-run': dry_run, 'submit': submit}[sys.argv[1]]()
