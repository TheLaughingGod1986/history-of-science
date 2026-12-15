#!/usr/bin/env python3
"""J6044 (config-only copy of the J5945 four-image driver for HOS 011 P3:08b v05: refs = house x2 + accepted P3:08a v02 a2172c31 + CLEAN pure-PIL guide c010a113; prompt = J5946 PROMPTS_v05 resolved_full_prompt 81c5f392 verbatim; Create-guard/recovery functions AST-identical to accepted 9822355d). Previous: J5945 (config + per-row extra-ref-slot + verbatim-prompt copy of the Chief-ACCEPTED J5748 driver 9822355d; receipt/recovery functions byte-identical): ONE zero-credit final Ether Dome descendant start for HOS 011 (J5943 FIX ruling, HOS PR #1108): P3:08b v04 (four images: house x2 + accepted P3:06b v02 8133e3fb + accepted P3:08a v02 a2172c31); prompt = BRIEFS_v04.json full_prompt verbatim; no Explorer on any row. Accepted J5743 doc: J5743 fix of the J5729 driver (pre-Create accounting persisted per row; crash recovery stops). J5729 (copied from the J5718 driver): two zero-credit corrected start stills for HOS 011 (J5717 FIX rows P4:09b, P5:04b), v02 each.
Briefs: ~/_desk/J5729/BRIEFS_v01.json (full literal v03 prompt; contradictory Squire clauses replaced; P5:04b no-paper clause).
NEW stale-tile attribution (J5717 ruling): full virtual-scrolled gallery media-ID snapshot before arming (immutable pre_ids),
Guard refuses Create if any visible tile id is unknown; make_still treats every pre-existing src as old; after Create exactly one new
media id must exist, its =s0 re-encode must equal the saved PNG byte-for-byte, and its Flow detail prompt must equal the submitted prompt.
Any failure: output renamed .REJECTED_ATTRIBUTION, batch stops, no retry.
Rest is the J5718 guarded path unchanged (see J5718 docstring).
usage: still_driver.py dry-run | submit   (submit needs J6044_STILLS_SUBMIT=1)
"""
import hashlib, importlib.util, json, os, sys, time
from PIL import Image
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path('/Users/benjaminoats/YouTube/History Of Science')
BASE = ROOT / '02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py'
EDIT011 = Path('02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project')
NASMEDIA = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
WORK = Path('/Volumes/MiniWork/scratch/J6044')
MEDIA = WORK / 'media'                      # clips_root = MEDIA/04_Generated-Clips
OUT = MEDIA / '04_Generated-Clips/J6044_p3_08b_v05'
PRIOR = MEDIA / '04_Generated-Clips/_prior_J6044'
EVID = Path.home() / '_desk/J6044/evidence'
MANIFEST = Path.home() / '_desk/J6044/BRIEFS_v05.json'
MANIFEST_EXPECT = None
MANIFEST_SHA = None  # filled at runtime and recorded
ROWS = ['P3:08b']
EXPECT_PROMPT = {'P3:08b': '81c5f3922d83abb0f35d5c0a0edaa3dcbe88ce5be164065ee029794d8e52c418'}
EXPECT_ANCHOR = {'P3:08b': 'a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f'}
EXPECT_EXTRA = {'P3:08b': ['a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f', 'c010a113eadde4a3e4bae6208251c634969074fd9b26113551687628d8a81f56']}
STYLE_SHA = ['cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45', '311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720']
NEVER_ATTACH_PREFIX = ('a88a81cc', 'da12bfc5', 'd3057360', '9d5cc385', '8133e3fb', '5d784d0f', 'b0b89ce5', '727acc35', 'ee1bcbd8', 'cc2161ec')  # J6044: never_attach incl. rejected v01-v04, dropped P3:06b v02, labelled guide
DETAIL_PREFIX = {'P3:08b': 'FOUR ATTACHED IMAGES'}
EXPLORER_ROWS = set()
STYLE_ORDER = ['04_sunny_window_v01.jpg', '10_mint_jar_v01.jpg']
SUBMIT_ENV = 'J6044_STILLS_SUBMIT'
PROJECT = 'https://flow.google.com/project/50cd9bba-f890-4aaa-b37d-b7129beda0d3'

spec = importlib.util.spec_from_file_location('j5729_base', BASE)
base = importlib.util.module_from_spec(spec); sys.modules[spec.name] = base; spec.loader.exec_module(base)
base.FILM_ID = 'HOS:011'; base.SUBMIT_ENV = SUBMIT_ENV; base.MAX_TOTAL_CREDITS = 0
base.EDIT_REL = EDIT011; base.PLAN_NAME = 'PICTURE_PLAN_v05.json'; base.SCOPE_NAME = '__no_scope__.json'

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def now(): return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
def tag(r): return r.replace(':', '_')

def load_rows():
    d = json.loads(MANIFEST.read_text()); by = {r['row_id']: r for r in d['rows']}
    out = []
    for rid in ROWS:
        r = by[rid]
        assert hashlib.sha256(r['brief'].encode()).hexdigest() == r['brief_sha256'], rid
        if rid not in EXPLORER_ROWS: assert '[EXPLORER]' not in r['brief'] and 'Explorer' not in r['brief'] and 'Explorer' not in r['full_prompt'], rid  # J5945: no-Explorer assert on every row (EXPLORER_ROWS empty), brief AND full prompt
        assert hashlib.sha256(r['full_prompt'].encode()).hexdigest() == r['full_prompt_sha256'] == EXPECT_PROMPT[rid], rid
        assert sha(r['anchor_file']) == r['anchor_sha256'] == EXPECT_ANCHOR[rid], rid
        assert [sha(x['file']) for x in r['extra_refs']] == [x['sha256'] for x in r['extra_refs']] == EXPECT_EXTRA[rid], rid
        assert r['full_prompt'].startswith(DETAIL_PREFIX[rid] + '.') and r['n_images'] == 2 + len(r['extra_refs']), rid
        assert r['taped_count'] == 0 and r['exact_ref_count'] is True and r['n_images'] == 4, rid  # J6044: taped-count-zero + exact four refs
        assert 'NO EXPLORER' in r['full_prompt'] and 'Do not reproduce schematic lines' in r['full_prompt'], rid  # J6044: anti-leakage + no-Explorer clauses present
        assert not any(x['sha256'].startswith(NEVER_ATTACH_PREFIX) for x in r['extra_refs']) and not any(n in x['file'] for x in r['extra_refs'] for n in ('warren_1855', 'L0018234', 'P3_08b_guide_v05.png')), rid  # J6044: never_attach
        out.append(dict(row_id=rid, anchor_row=r['anchor_row'], anchor_file=r['anchor_file'], anchor_sha256=r['anchor_sha256'], extra_refs=r['extra_refs'], brief=r['brief'], brief_sha256=r['brief_sha256'],
                        full_prompt=r['full_prompt'], full_prompt_sha256=r['full_prompt_sha256']))
    return out

PRIOR_SRC = [Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5711_start_stills_v01'),
             Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5717_anchor_starts_v01'),
             Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5718_corrected_starts_v02'),
             Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J5729_recovered_P2_08a_v02')]
PRIOR_SRC += [Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/'+n) for n in ('J5729_corrected_starts_v02','J5730_sibling_starts_v01','J5724_lite_starts_v01','J5752_guided_stills_v03','J5895_guided_stills_v04','J5744_simpson_cravat_v03','J5747_morton_entry_v02','J5897_simpson_sibling_p5_05a_v01','J5898_morton_globe_descendants_v01','J5903_simpson_sibling_p5_05b_v01','J5905_p3_06b_v02','J5912_abbott_descendants_v01','J5920_abbott_descendants_v02')]  # J5924: duplicate-byte rejection vs all earlier 011 still batches
_GC = PRIOR_SRC[0].parent
PRIOR_SRC += sorted(d for d in _GC.iterdir() if d.is_dir() and d not in PRIOR_SRC and not d.name.startswith(('_prior', '._', 'J6044')) and any(f.suffix == '.png' and not f.name.startswith('._') for f in d.iterdir()))  # J5941/J5943/J5945: + J5924_p3_08b_v01 (rejected v01), J5941_p3_08b_v02 (rejected v02), J5943_p3_08b_v03 (rejected v03) and every other HOS 011 04_Generated-Clips folder with PNGs
assert all(any(d.name == n for d in PRIOR_SRC) for n in ('J5924_p3_08b_v01', 'J5941_p3_08b_v02', 'J5943_p3_08b_v03', 'J5945_p3_08b_v04'))  # J6044: rejected v01-v04 in duplicate rejection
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
    assert n >= 27, n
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
    """J6044: the literal BRIEFS_v05 (J5946 PROMPTS_v05) full_prompt (four-image wrapper), verbatim; hash re-checked on every call."""
    p = d['full_prompt']
    if hashlib.sha256(p.encode()).hexdigest() != EXPECT_PROMPT[d['row_id']]: raise SystemExit(f"STOP: prompt hash mismatch {d['row_id']}")
    return p

def setup_paths():
    sys.path.insert(0, str(ROOT / '04_Audio/tools'))
    sys.path.insert(0, str(ROOT / '02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project'))

def style_refs():
    v = base.verify_style_references(ROOT, NASMEDIA, [], check_scope_hashes=False)
    refs = v['house']
    assert [Path(r['path']).name for r in refs] == STYLE_ORDER, [r['path'] for r in refs]
    assert [sha(r['path']) for r in refs] == STYLE_SHA, [r['path'] for r in refs]  # J6044
    return refs

def dry_run():
    setup_paths(); rows = load_rows(); refs = style_refs()
    plan = dict(at=now(), manifest=str(MANIFEST), manifest_sha256=sha(MANIFEST), base=str(BASE), base_sha256=sha(BASE), prior_staged=stage_prior(),
                style_refs=refs, rows=[dict(r, prompt=prompt_for(r), prompt_sha256=hashlib.sha256(prompt_for(r).encode()).hexdigest(),
                dest=str(OUT / f'{tag(r["row_id"])}_start_v05.png')) for r in rows])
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
        dest = OUT / f'{t}_start_v05.png'
        if dest.exists(): raise SystemExit(f'STOP: output exists without receipt {dest}')
        prompt = prompt_for(d)
        base.immutable_bytes(attempt, (json.dumps(dict(at=now(), row_id=d['row_id'], prompt=prompt,
            prompt_sha256=hashlib.sha256(prompt.encode()).hexdigest(), brief_sha256=d['brief_sha256'],
            style_refs=refs, anchor_file=d['anchor_file'], anchor_sha256=d['anchor_sha256'], extra_refs=d['extra_refs'], dest=str(dest))) + '\n').encode())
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
                ev.update(gated_create(t, snap, lambda: base.guarded_still_create(p, acc, reservation='none:J6044-zero-credit-still', row=R(d),
                          evidence_path=EVID / f'{t}.create_evidence.json', floor=0, balance=live)))
            settle['armed'] = True
            st.make_still(page, prompt, dest, timeout_s=300, create_guard=guard, style_refs=[r['path'] for r in refs] + [x['file'] for x in d['extra_refs']], media_root=MEDIA, exact_ref_count=True,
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
                try: shown = txt[txt.index(DETAIL_PREFIX[d['row_id']]):txt.index('keyboard_return')].strip()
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
                   balance_before=before, balance_after=after, credits=0,
                   accounting_before_create=json.loads((EVID / f'{t}.pre_create_accounting.json').read_text()),
                   attribution=json.loads((EVID / f'{t}.attribution.json').read_text()), anchor_sha256_attached=d['anchor_sha256'], extra_refs_attached=[x['sha256'] for x in d['extra_refs']],
                   status='PENDING_INDEPENDENT_REVIEW')
        base.immutable_bytes(receipt, (json.dumps(rec) + '\n').encode())
        print('done', t, rec['sha256'], w, h, before, after, flush=True)
    print('ALL_DONE', flush=True)

if __name__ == '__main__':
    {'dry-run': dry_run, 'submit': submit}[sys.argv[1]]()
