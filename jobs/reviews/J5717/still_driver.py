#!/usr/bin/env python3
"""J5717: seven zero-credit reference-bound character anchor starts for HOS 011 (J5713 scope).
Copied from J5711 still_driver.py; rows/prompts come from the accepted J5712 v03 supplement
(HOS PR1053 f6866ed4) prompt_v03 plus a literal GEOMETRY clause the producer wrote after reading
the cached reference images (not attached; no archive pixels).

Reuses the HOS 013 pass-1 guarded still path unchanged (shared writer lock, fresh Account
ULTRA/balance read, Settings read requiring Nano Banana 2.1 / x1 / 16:9 / High and the exact
line "Generating will use 0 credits", pending + headroom vs all active reservations, trusted
click only after an immutable evidence record, balance-after check). The only thing omitted is
SharedFlowAccounting.reserve(): it refuses cap 0 and J5707 authorises 0 credits, so no reservation
is created. One attempt per row; any failure stops the whole batch (no retries).
usage: still_driver.py dry-run | submit   (submit needs J5717_STILLS_SUBMIT=1)
"""
import hashlib, importlib.util, json, os, sys, time
from pathlib import Path

ROOT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path('/Users/benjaminoats/YouTube/History Of Science')
BASE = ROOT / '02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py'
EDIT011 = Path('02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project')
NASMEDIA = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
WORK = Path('/Volumes/MiniWork/scratch/J5717')
MEDIA = WORK / 'media'                      # clips_root = MEDIA/04_Generated-Clips
OUT = MEDIA / '04_Generated-Clips/J5717_anchor_starts_v01'
EVID = Path.home() / '_desk/J5717/evidence'
MANIFEST = Path.home() / '_desk/J5717/BINDINGS_v03_f6866ed.json'
MANIFEST_EXPECT = None
GEOM = Path.home() / '_desk/J5717/GEOMETRY_v01.json'
MANIFEST_SHA = None  # filled at runtime and recorded
ROWS = 'P2:08a P3:03a P3:05a P4:04a P4:05b P4:09b P5:04b'.split()
SUBMIT_ENV = 'J5717_STILLS_SUBMIT'

spec = importlib.util.spec_from_file_location('j5717_base', BASE)
base = importlib.util.module_from_spec(spec); sys.modules[spec.name] = base; spec.loader.exec_module(base)
base.FILM_ID = 'HOS:011'; base.SUBMIT_ENV = SUBMIT_ENV; base.MAX_TOTAL_CREDITS = 0
base.EDIT_REL = EDIT011; base.PLAN_NAME = 'PICTURE_PLAN_v05.json'; base.SCOPE_NAME = '__no_scope__.json'

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def now(): return time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
def tag(r): return r.replace(':', '_')

def load_rows():
    d = json.loads(MANIFEST.read_text()); by = {r['row_id']: r for r in d['rows']}
    g = json.loads(GEOM.read_text())['rows']
    out = []
    for rid in ROWS:
        r = by[rid]
        assert r['image_inputs_at_still_call'] == [], rid          # archive refs never attached
        assert r['sibling_of_anchor_rows'] == [], rid               # group anchors / singles only
        assert '[EXPLORER]' not in r['prompt_v03'] and 'Explorer' not in r['prompt_v03'], rid
        brief = r['prompt_v03'] + ((' ' + g[rid]['clause']) if g.get(rid, {}).get('clause') else '')
        out.append(dict(row_id=rid, prompt_v03_sha256=hashlib.sha256(r['prompt_v03'].encode()).hexdigest(),
                        geometry_clause=g.get(rid, {}).get('clause', ''), geometry_refs=g.get(rid, {}).get('refs', []),
                        brief=brief, brief_sha256=hashlib.sha256(brief.encode()).hexdigest()))
    return out

class R:  # minimal Row stand-in for still_prompt_for_row / verify_style_references
    def __init__(self, d): self.row_id = d['row_id']; self.plate_id = tag(d['row_id']); self.prompt = d['brief']; self.explorer = False; self.part = int(d['row_id'][1])

def prompt_for(d):
    import _flow_still_v01 as st
    return base.still_prompt_for_row(st, R(d))

def setup_paths():
    sys.path.insert(0, str(ROOT / '04_Audio/tools'))
    sys.path.insert(0, str(ROOT / '02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project'))

def style_refs():
    v = base.verify_style_references(ROOT, NASMEDIA, [], check_scope_hashes=False)
    return v['house']

def dry_run():
    setup_paths(); rows = load_rows(); refs = style_refs()
    plan = dict(at=now(), manifest=str(MANIFEST), manifest_sha256=sha(MANIFEST), geometry=str(GEOM), geometry_sha256=sha(GEOM), base=str(BASE), base_sha256=sha(BASE),
                style_refs=refs, rows=[dict(r, prompt=prompt_for(r), prompt_sha256=hashlib.sha256(prompt_for(r).encode()).hexdigest(),
                dest=str(OUT / f'{tag(r["row_id"])}_start_v01.png')) for r in rows])
    with base.SharedFlowAccounting() as acc:
        s = acc.snapshot()
    plan['accounting_snapshot'] = dict(pending=s['pending'], liability=s['liability'],
        active_reservations={k: v for k, v in s['reservations'].items() if v.get('active')})
    EVID.mkdir(parents=True, exist_ok=True)
    (EVID / 'PLAN.json').write_text(json.dumps(plan, indent=1))
    print(json.dumps({k: plan[k] for k in ('manifest_sha256', 'base_sha256', 'accounting_snapshot')}, indent=1))
    print(len(plan['rows']), 'rows;', [r['path'] for r in refs])

def submit():
    if os.environ.get(SUBMIT_ENV) != '1': raise SystemExit('not armed')
    setup_paths(); rows = load_rows(); refs = style_refs(); EVID.mkdir(parents=True, exist_ok=True); OUT.mkdir(parents=True, exist_ok=True)
    import orbit_flow_veo_ui as flow, _flow_still_v01 as st
    from playwright.sync_api import sync_playwright
    for d in rows:
        t = tag(d['row_id']); receipt = EVID / f'{t}.receipt.json'; attempt = EVID / f'{t}.attempt.json'
        if receipt.exists(): print('skip', t, 'receipt present', flush=True); continue
        if attempt.exists(): raise SystemExit(f'STOP: attempt without receipt for {t}; no retry allowed')
        dest = OUT / f'{t}_start_v01.png'
        if dest.exists(): raise SystemExit(f'STOP: output exists without receipt {dest}')
        prompt = prompt_for(d)
        base.immutable_bytes(attempt, (json.dumps(dict(at=now(), row_id=d['row_id'], prompt=prompt,
            prompt_sha256=hashlib.sha256(prompt.encode()).hexdigest(), brief_sha256=d['brief_sha256'],
            style_refs=refs, dest=str(dest))) + '\n').encode())
        with base.SharedFlowAccounting() as acc, sync_playwright() as pw:
            browser = pw.chromium.connect_over_cdp(os.environ.get('ORBIT_FLOW_CDP', 'http://127.0.0.1:9222'))
            page = base.open_flow_page(browser, flow.FLOW_HOME, lambda c, u: c.goto(u, wait_until='domcontentloaded', timeout=120_000))
            ev = {}; snap = {}
            def guard(p):
                live = base.read_live_balance(p)
                s = acc.snapshot()
                snap.update(pending=s['pending'], liability=s['liability'], live_balance=live,
                            active_reservations={k: v for k, v in s['reservations'].items() if v.get('active')}, read_at=now())
                if s['pending'] or live - s['liability'] < 0:
                    raise base.GuardError('pending charge or reservations exceed live balance')
                ev.update(base.guarded_still_create(p, acc, reservation='none:J5717-zero-credit-still', row=R(d),
                          evidence_path=EVID / f'{t}.create_evidence.json', floor=0, balance=live))
            st.make_still(page, prompt, dest, timeout_s=300, create_guard=guard, style_refs=[r['path'] for r in refs], media_root=MEDIA,
                          diagnostic_path=EVID / f'{t}.armed.png')
            after = base.read_live_balance(page)
            before = ev['ui']['balances'][0]
            if after < before: raise SystemExit(f'STOP: balance fell {before}->{after} on {t}')
        from PIL import Image
        w, h = Image.open(dest).size
        rec = dict(at=now(), row_id=d['row_id'], dest=str(dest), sha256=sha(dest), bytes=dest.stat().st_size, size=[w, h],
                   balance_before=before, balance_after=after, credits=0, accounting_before_create=snap,
                   status='PENDING_INDEPENDENT_REVIEW')
        base.immutable_bytes(receipt, (json.dumps(rec) + '\n').encode())
        print('done', t, rec['sha256'], w, h, before, after, flush=True)
    print('ALL_DONE', flush=True)

if __name__ == '__main__':
    {'dry-run': dry_run, 'submit': submit}[sys.argv[1]]()
