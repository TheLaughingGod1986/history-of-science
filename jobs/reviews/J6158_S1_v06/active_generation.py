"""J6219 v06 PROPOSED (offline, disabled; different-family independent review and separate non-producer Chief decision
required). v05 plus the J6213 FIX, as commissioned by J6214:
  - BOTH scroll ancestors (.cdk-virtual-scrollable containing cdk-virtual-scroll-viewport) must exist; either missing
    is virtualized, so unknown. Exactly one .virtual-scroll-container.
  - recognised rows are validated, not trusted by class: a date-header must have no element content; a tile must be
    exactly flow-grid-tile-container > flow-tile-container > flow-image-tile > img[data-media-id] (tile_unrecognised
    otherwise, so never inactive); every tile must sit in a tile-row that is a direct gallery child.
  - every VIDEO and every [data-media-id] outside a tile is orphan media, with or without an ID; video readiness is
    checked document-wide.
  - outside the gallery, elements whose tag, class or role names activity are unrecognised.
INSPECTION_BOUNDARY (below) states what these selectors can and cannot see. They do NOT detect arbitrary unknown
activity; that remains the job of a verified source in COVERAGE_SOURCES, which is still EMPTY, so every otherwise-idle
check still STOPs unknown.

Previous docstring: J6207 v05 PROPOSED (offline, disabled; independent review and separate Chief decision required). J6201 v04 guard
plus the J6203 FIX: whole-project coverage must be PROVED, video must be READY, unrecognised markup and partial views
STOP unknown. J6206 observed no authoritative whole-project activity/completeness source, so COVERAGE_SOURCES is empty
and every live check STOPs unknown (missing condition reported in evidence). A stable set of mounted IDs is never proof.

Previous docstring: J6201 PROPOSED (offline, disabled; independent review and separate Chief decision required).

Fail-closed, read-only, current-project active-generation check for the J6158-S1 successor. It runs INSIDE the
second `with base.SharedFlowAccounting() as acc` block of submit(), after the Flow page is on the pinned project and
BEFORE preupload() closes overlays, clears or attaches any reference. It never clicks, types, uploads, reloads or
creates; its only page actions are page.evaluate reads plus the accepted attrib.restore_top scroll-to-top.

The ONLY outcome that lets submit continue is state == 'inactive'. Every other outcome raises ActiveGenerationStop
(a SystemExit, so nothing upstream can catch it as a retryable RuntimeError) after the evidence callback has been given
the full reading:
  lock_lost    the same SharedFlowAccounting object is not held (checked before, between and after the reads)
  ledger       pending charge or any active reservation in the shared ledger under that lock
  wrong_project page URL is not exactly the pinned project
  unknown      gallery container missing, zero tiles, or the DOM read failed / returned a malformed shape
  active       any progress bar, aria-busy region, percentage, or generating/queued/processing text in a tile or
               anywhere as role=progressbar / role=status text (the "Generating will use N credits" price line is
               the only excluded text, and only as an exact whole-line match)
  incomplete   any tile without a loaded media element carrying data-media-id: in-flight work that has NOT yet
               produced a completed gallery ID (the case a completed-ID set comparison cannot see)
  failed       any tile with failure text (ambiguous: a failed tile may still be settling)
  ambiguous    two reads READ_GAP_MS apart disagree in any field
J6207 additions (each checked on every read, before and in addition to the v04 states):
  unknown      the gallery is virtualized/scrollable (mounted tiles are a slice, J6206: 33 of 84), the 'All media'
               filter is not the pressed one, any [data-media-id] outside a tile, or any element in the gallery that
               is not the recognised row/tile structure (unrecognised markup may be in-flight work)
  incomplete   a VIDEO counts as completed media only when readyState>=2, no error, a non-empty currentSrc and a
               finite positive duration; an IMG only when complete with naturalWidth>0
  unknown      after two agreeing DOM-inactive reads, no VERIFIED whole-project activity/completeness proof from a
               source in COVERAGE_SOURCES (empty: J6206 NOT OBSERVED). This is the J6203 missing condition.
A completed-ID set alone is never accepted as proof of inactivity.
"""
import re

PROJECT_ID = '50cd9bba-f890-4aaa-b37d-b7129beda0d3'
PROJECT_URL_RE = re.compile(r'^https://(?:labs\.google/fx/tools/flow|flow\.google\.com)/project/' + PROJECT_ID + r'(?:[/?#].*)?$')
READ_GAP_MS = 2000
PRICE_LINE_RE = re.compile(r'^Generating will use \d+ credits$')

STATE_JS = r"""()=>{
const out={container:!!document.querySelector('.virtual-scroll-container'),tiles:0,complete_ids:[],incomplete:0,
 busy:[],failed:[],progressbars:0,aria_busy:0,url:location.href,
 virtualized:true,all_media_pressed:false,orphan_media:0,unrecognised:[],video_unready:0,tile_unrecognised:[]};
const busyRe=/(^|\s)(\d{1,3}\s?%|generating|queued|in progress|processing|pending|starting)(\s|$|\.|…)/i;
const failRe=/(failed|couldn.?t|could not|error|something went wrong|try again)/i;
const priceRe=/^Generating will use \d+ credits$/;
const vscs=[...document.querySelectorAll('.virtual-scroll-container')];
const vsc=vscs.length===1?vscs[0]:null;
if(vscs.length>1) out.unrecognised.push('multiple.virtual-scroll-container:'+vscs.length);
const scr=vsc&&vsc.closest('.cdk-virtual-scrollable');
const vp=vsc&&vsc.closest('cdk-virtual-scroll-viewport');
// J6219: the verified hierarchy needs BOTH scroll ancestors (scrollable outside viewport); either missing fails closed.
const hier=!!(vsc&&scr&&vp&&scr!==vp&&scr.contains(vp));
out.virtualized=!hier||[scr,vp].some(e=>e.scrollHeight>e.clientHeight+1);
const am=[...document.querySelectorAll('button[aria-label="All media"]')];
out.all_media_pressed=am.length===1&&am[0].getAttribute('aria-pressed')==='true';
const tiles=[...document.querySelectorAll('flow-grid-tile-container')];
out.tiles=tiles.length;
const inTile=e=>!!e.closest('flow-grid-tile-container');
// J6219: every media element and every VIDEO (with or without an ID) outside a tile is orphan media.
for(const m of document.querySelectorAll('[data-media-id],video')) if(!inTile(m)) out.orphan_media++;
// J6219: a tile counts only as the direct child of a tile-row that is a direct child of the single gallery.
for(const t of tiles){const row=t.parentElement;
  if(!vsc||!row||row.parentElement!==vsc||!row.classList.contains('tile-row')||(t.parentElement&&t.parentElement.closest('flow-grid-tile-container')))
    out.unrecognised.push('tile-outside-gallery-row')}
if(vsc){for(const row of vsc.children){
  const ok=row.tagName==='DIV'&&row.classList.contains('virtual-item-container')&&
   (row.classList.contains('date-header')!==row.classList.contains('tile-row'));
  if(!ok){out.unrecognised.push(row.tagName.toLowerCase()+'.'+[...row.classList].join('.'));continue}
  // J6219: a date-header has no element content in the observed hierarchy; anything inside it is unrecognised.
  if(row.classList.contains('date-header')){for(const c of row.querySelectorAll('*')) out.unrecognised.push('date-header>'+c.tagName.toLowerCase());continue}
  for(const c of row.children)
    if(c.tagName!=='FLOW-GRID-TILE-CONTAINER') out.unrecognised.push(c.tagName.toLowerCase());
}}
// J6219: recognised row contents are validated, not trusted from the class. Only the J6206-observed shape
// flow-grid-tile-container > flow-tile-container > flow-image-tile > img[data-media-id] (one each, nothing else) passes.
for(const t of tiles){
  const a=t.children, b=a.length===1&&a[0].tagName==='FLOW-TILE-CONTAINER'?a[0].children:null;
  const c=b&&b.length===1&&b[0].tagName==='FLOW-IMAGE-TILE'?b[0].children:null;
  const ok=c&&c.length===1&&c[0].tagName==='IMG'&&c[0].hasAttribute('data-media-id')&&c[0].children.length===0;
  if(!ok) out.tile_unrecognised.push((t.getAttribute('aria-label')||'tile').slice(0,80));
}
// J6219: outside the gallery, any element whose tag/class/role names activity is unrecognised (bounded name
// inspection only; it cannot detect arbitrary unknown activity, see INSPECTION_BOUNDARY).
const actRe=/(pending|progress|generat|queue|loading|spinner|busy|in-?flight|processing)/i;
for(const e of document.querySelectorAll('body *')){
  if((vsc&&vsc.contains(e))||e.matches('[role=progressbar],progress,[aria-busy=true]')) continue;
  const nm=e.tagName+' '+(typeof e.className==='string'?e.className:'')+' '+(e.getAttribute('role')||'');
  if(actRe.test(nm)) out.unrecognised.push('outside-gallery:'+e.tagName.toLowerCase());
}
const vidOk=v=>v.readyState>=2&&!v.error&&!!v.currentSrc&&isFinite(v.duration)&&v.duration>0;
for(const t of tiles){
  const all=[...t.querySelectorAll('[data-media-id]')];
  const media=all.filter(m=>(m.tagName==='IMG'&&m.complete&&m.naturalWidth>0)||(m.tagName==='VIDEO'&&vidOk(m)));
  if(media.length===1&&all.length===1) out.complete_ids.push(media[0].getAttribute('data-media-id')); else out.incomplete++;
  const txt=[t.innerText||'',t.getAttribute('aria-label')||''].join(' ').trim();
  if(t.querySelector('[role=progressbar],progress,[aria-busy=true]')||busyRe.test(txt)) out.busy.push(txt.slice(0,80));
  if(failRe.test(txt)) out.failed.push(txt.slice(0,80));
}
for(const v of document.querySelectorAll('video')) if(!vidOk(v)) out.video_unready++;
out.progressbars=document.querySelectorAll('[role=progressbar],progress').length;
out.aria_busy=document.querySelectorAll('[aria-busy=true]').length;
for(const s of document.querySelectorAll('[role=status],[aria-live]')){
  for(const line of (s.innerText||'').split('\n').map(x=>x.trim()).filter(Boolean)){
    if(!priceRe.test(line)&&busyRe.test(line)) out.busy.push(line.slice(0,80));
  }
}
out.complete_ids.sort();
return out}"""

KEYS = {'container': bool, 'tiles': int, 'complete_ids': list, 'incomplete': int, 'busy': list, 'failed': list,
        'progressbars': int, 'aria_busy': int, 'url': str,
        'virtualized': bool, 'all_media_pressed': bool, 'orphan_media': int, 'unrecognised': list, 'video_unready': int,
        'tile_unrecognised': list}

# Recognised authoritative whole-project activity/completeness sources. EMPTY: J6206 (HOS PR #1177) found no DOM
# count/sentinel, no in-flight markup and only opaque positional batchexecute RPCs. Adding a source needs live
# read-only evidence of both idle AND in-flight states, independent review and a separate Chief decision.
COVERAGE_SOURCES = ()

# J6219: explicit inspection boundary of STATE_JS. Nothing outside it is claimed.
INSPECTION_BOUNDARY = (
    'STATE_JS inspects: the single .virtual-scroll-container and its full subtree against the J6206-observed '
    'row/tile allowlist; document-wide [data-media-id], VIDEO, IMG readiness inside tiles, [role=progressbar], '
    'progress, [aria-busy=true], [role=status]/[aria-live] text, and tag/class/role names matching an activity word '
    'outside the gallery. It cannot see unmounted virtual rows, shadow DOM, iframes, canvas, server-side or '
    'queued work with no DOM, or activity markup with neutral names outside the gallery. Those are outside the '
    'boundary and remain the responsibility of a separately verified COVERAGE_SOURCES entry (none exists).')
MISSING = ('verified whole-project activity/completeness proof: J6206 observed no authoritative source '
           '(virtualized gallery 33 of 84 mounted, no count/sentinel, in-flight and VIDEO states NOT OBSERVED)')


def coverage_proof(page, reads):
    """Return a verified whole-project proof dict, or None. No source is recognised, so this returns None and makes
    no page call. A proof must be dict(source in COVERAGE_SOURCES, verified=True, total=int, ids=sorted list,
    active=0) and must match the DOM reads exactly."""
    return None


def _proof_ok(p, r):
    return (isinstance(p, dict) and p.get('source') in COVERAGE_SOURCES and p.get('verified') is True
            and p.get('active') == 0 and type(p.get('total')) is int and p['total'] == r['tiles']
            and p.get('ids') == r['complete_ids'])


class ActiveGenerationStop(SystemExit):
    def __init__(self, state, evidence):
        super().__init__(f'STOP: active-generation check {state}; no attachment, no Create, no retry (Chief review)')
        self.state = state; self.evidence = evidence


def _held(acc):
    # Same object submit() entered; held flag AND the real lock handle must both be live.
    h = getattr(getattr(acc, 'lock', None), 'handle', None)
    return getattr(acc, 'held', False) is True and h is not None and not getattr(h, 'closed', True)


def _read(page):
    r = page.evaluate(STATE_JS)
    if not isinstance(r, dict) or set(r) != set(KEYS) or any(type(r[k]) is not t for k, t in KEYS.items()):
        raise ValueError('malformed active-generation read')
    return r


def classify(r):
    if not PROJECT_URL_RE.match(r['url']): return 'wrong_project'
    if not r['container'] or r['tiles'] == 0: return 'unknown'
    if r['virtualized'] or not r['all_media_pressed'] or r['orphan_media'] or r['unrecognised']: return 'unknown'
    if r['busy'] or r['progressbars'] or r['aria_busy']: return 'active'
    if r['incomplete'] or r['video_unready'] or len(r['complete_ids']) != r['tiles']: return 'incomplete'
    if len(set(r['complete_ids'])) != len(r['complete_ids']): return 'unknown'
    if r['tile_unrecognised']: return 'unknown'
    if r['failed']: return 'failed'
    return 'inactive'


def check(page, acc, attrib, record, now=lambda: None):
    """Return the evidence dict when the current project is provably inactive; otherwise record and STOP."""
    ev = dict(at=now(), project_id=PROJECT_ID, reads=[], state=None)

    def stop(state, **extra):
        ev.update(state=state, **extra)
        record(ev)
        raise ActiveGenerationStop(state, ev)

    if not _held(acc): stop('lock_lost', where='before')
    try:
        s = acc.snapshot()
    except Exception as e:
        stop('lock_lost', where='ledger', error=type(e).__name__)
    active = {k: v for k, v in s['reservations'].items() if v.get('active')}
    if s['pending'] or active:
        stop('ledger', pending=s['pending'], active_reservations=sorted(active))
    try:
        if not PROJECT_URL_RE.match(page.url): stop('wrong_project', url=page.url)
        attrib.restore_top(page)
        first = _read(page)
        ev['reads'].append(first)
        if not _held(acc): stop('lock_lost', where='between')
        page.wait_for_timeout(READ_GAP_MS)
        second = _read(page)
        ev['reads'].append(second)
    except ActiveGenerationStop:
        raise
    except Exception as e:
        stop('unknown', error=f'{type(e).__name__}: {e}'[:200])
    for r in (first, second):
        st = classify(r)
        if st != 'inactive': stop(st)
    if first != second: stop('ambiguous')
    try:
        proof = coverage_proof(page, (first, second))
    except Exception as e:
        stop('unknown', missing=MISSING, error=f'{type(e).__name__}: {e}'[:200])
    if not _proof_ok(proof, second): stop('unknown', missing=MISSING, coverage_proof=proof)
    ev['coverage_proof'] = proof
    if not _held(acc): stop('lock_lost', where='after')
    ev['state'] = 'inactive'
    record(ev)
    return ev
