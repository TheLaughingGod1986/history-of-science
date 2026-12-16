"""J6140 new regression tests for the J6132 scroll-hidden-header stop (Option A), run against the actual
J6140/still_driver.py and its sibling J6140/attrib.py. Fake pages and synthetic identities only (example.test);
temp dirs only; no Flow, attachment, Create, credit, account change or NAS write. The optional DOM fixture runs a
throwaway headless Chrome on a local data: page with no network and no profile."""
import hashlib, importlib.util, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import Mock, patch
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('j6158_s1', HERE / 'still_driver.py')
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
import attrib as A
assert Path(D.__file__).resolve() == (HERE / 'still_driver.py').resolve()
assert Path(A.__file__).resolve() == (HERE / 'attrib.py').resolve()
base = D.base
BASE_SHA = 'aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec'

GOOD = 'studio.fixture@example.test'; WRONG = 'someone.else@example.test'; FORBIDDEN = 'forbidden.fixture@example.test'
def h(e): return hashlib.sha256(e.encode()).hexdigest()
SYNTH = dict(REQUIRED_ACCOUNT_SHA256=h(GOOD), FORBIDDEN_ACCOUNT_SHA256=h(FORBIDDEN))


class FlowFake:
    """Fake Flow project page. Header (account trigger + identity) is visibility:hidden whenever the gallery
    is scrolled down, as observed in J6132. Gallery = pages of tiles revealed by scrolling."""
    def __init__(self, pages=3, container=True, header_never_visible=False, unstable=False, account=GOOD, triggers=1):
        self.pages = [[(f'm{p}{i}', f'src{p}{i}', f'tile {p}{i}') for i in range(4)] for p in range(pages)]
        self.pos = 0; self.container = container; self.never = header_never_visible; self.unstable = unstable
        self.account = account; self.trig = triggers; self.passes = 0; self.log = []; self.waits = []
        self.mouse = Mock(); self.balance_reads = []
    @property
    def header_visible(self): return self.pos == 0 and not self.never
    def evaluate(self, js, arg=None):
        if js == A.JS:
            tiles = list(self.pages[self.pos])
            if self.unstable and self.passes >= 2: tiles = tiles + [('extra', 'x', 'x')]
            return tiles
        if js == A.RESTORE_JS:
            self.log.append('restore')
            if not self.container: return False
            self.pos = 0; return True
        if js == A.HEADER_JS:
            self.log.append(('header', self.pos))
            if not self.header_visible: return dict(triggers=0, ids=0)
            ids = len({a.lower() for a in ([self.account] if isinstance(self.account, str) else self.account) if a})
            return dict(triggers=self.trig, ids=ids)
        if 'window.scrollTo(0,0)' in js and 'scrollTop=0' in js:   # snapshot's own pass start
            self.passes += 1; self.pos = 0; return None
        if 'scrollTop=b+e.clientHeight*0.8' in js:                 # snapshot's downward step
            if self.container and self.pos < len(self.pages) - 1: self.pos += 1; return True
            return False
        if js == base.BALANCE_EVIDENCE_JS:
            self.balance_reads.append(self.pos)
            acc = [] if not self.header_visible else ([self.account.lower()] if isinstance(self.account, str) else [a.lower() for a in self.account])
            return dict(host=base.FLOW_HOST, accounts=acc, balances=[42], ultra=True)
        raise AssertionError(f'unexpected evaluate: {js[:80]}')
    def wait_for_timeout(self, ms): self.waits.append(ms)
    def reload(self, **k): self.log.append('reload'); self.pos = 0


class Restore(unittest.TestCase):
    def test_snapshot_restores_top_and_preserves_ids(self):
        p = FlowFake(); got = A.snapshot(p)
        self.assertEqual(p.pos, 0); self.assertTrue(p.header_visible)
        want = {m: dict(src=s, label=l) for pg in p.pages for m, s, l in pg}
        self.assertEqual(got, want)                              # every gallery id/src/label kept across restoration
        self.assertEqual(p.log.count('restore'), 1)
        self.assertEqual(p.log.index('restore'), 0)              # restore issued once, after both passes

    def test_unstable_gallery_still_rejected_before_restore(self):
        p = FlowFake(unstable=True)
        with self.assertRaisesRegex(RuntimeError, 'gallery snapshot unstable'): A.snapshot(p)
        self.assertNotIn('restore', p.log)

    def test_missing_container_stops(self):
        p = FlowFake(container=False)
        with self.assertRaisesRegex(RuntimeError, 'scroll container missing'): A.snapshot(p)
        self.assertFalse(any(isinstance(x, tuple) for x in p.log))   # no header probe, no click path

    def test_visibility_timeout_is_bounded_and_explicit(self):
        p = FlowFake(header_never_visible=True); p.passes = 0
        with self.assertRaisesRegex(RuntimeError, r'account header not uniquely visible after scroll restore \(3000 ms\)'):
            A.restore_top(p)
        self.assertLessEqual(sum(p.waits), 3000); self.assertEqual(A.HEADER_WAIT_MS, 3000)

    def test_ambiguous_or_missing_trigger_never_passes_wait(self):
        for kw in (dict(triggers=2), dict(triggers=0), dict(account=[GOOD, WRONG]), dict(account='')):
            p = FlowFake(**kw)
            with self.assertRaisesRegex(RuntimeError, 'not uniquely visible'): A.restore_top(p)

    def test_helper_is_read_only(self):
        for js in (A.RESTORE_JS, A.HEADER_JS):
            for bad in ('click', 'dispatchEvent', 'focus(', 'innerText', 'textContent', 'localStorage'):
                self.assertNotIn(bad, js)


class Preupload(unittest.TestCase):
    """Actual D.preupload (AST-identical to J6127) around the actual attrib.snapshot on the fake page."""
    def run_pre(self, page):
        st = Mock(); st.v02.ingredient_chip_count.return_value = 0
        with tempfile.TemporaryDirectory() as td, patch.object(D, 'EVID', Path(td)), \
             patch.object(D, 'verify_chips', return_value=[]), patch.multiple(base, **SYNTH):
            try: D.preupload(page, st, [], A, Mock(snapshot=lambda: {}))
            finally: self.st = st

    def test_both_balance_calls_see_restored_visible_header(self):
        p = FlowFake(); self.run_pre(p)
        self.assertEqual(p.balance_reads, [0, 0])             # both base.read_live_balance calls at top, header visible

    def test_timeout_stops_before_balance_and_attachments(self):
        p = FlowFake(header_never_visible=True)
        with self.assertRaisesRegex(RuntimeError, 'not uniquely visible'): self.run_pre(p)
        self.assertEqual(p.balance_reads, []); self.st.attach_completed_style_ref.assert_not_called()

    def test_missing_container_stops_before_attachments(self):
        p = FlowFake(container=False)
        with self.assertRaisesRegex(RuntimeError, 'container missing'): self.run_pre(p)
        self.assertEqual(p.balance_reads, []); self.st.attach_completed_style_ref.assert_not_called()

    def test_wrong_and_forbidden_account_rejected_after_restore(self):
        for acct, msg in ((WRONG, 'not the studio Ultra account'), (FORBIDDEN, 'not the studio Ultra account')):
            p = FlowFake(account=acct)
            with self.assertRaisesRegex(base.GuardError, msg): self.run_pre(p)
            self.st.attach_completed_style_ref.assert_not_called()


class BaseUnchanged(unittest.TestCase):
    def setUp(self): self.p = patch.multiple(base, **SYNTH); self.p.start()
    def tearDown(self): self.p.stop()
    def page(self, ev):
        pg = Mock(); pg.evaluate.side_effect = lambda js, a=None: ev if js == base.BALANCE_EVIDENCE_JS else True; return pg
    def test_base_pinned(self):
        self.assertEqual(hashlib.sha256(Path(base.__file__).read_bytes()).hexdigest(), BASE_SHA)
    def test_hidden_identity_refused_despite_visible_entitlement(self):
        ev = dict(host=base.FLOW_HOST, accounts=[], balances=[1], ultra=True)
        with self.assertRaisesRegex(base.GuardError, 'missing or ambiguous'): base.read_live_balance(self.page(ev))
    def test_signed_out_missing_ambiguous_wrong_forbidden(self):
        H = base.FLOW_HOST
        cases = [(dict(host=H, accounts=[], balances=[], ultra=False), 'host or ULTRA'),
                 (dict(host=H, accounts=[GOOD, WRONG], balances=[1], ultra=True), 'missing or ambiguous'),
                 (dict(host=H, accounts=[WRONG], balances=[1], ultra=True), 'not the studio Ultra'),
                 (dict(host=H, accounts=[FORBIDDEN], balances=[1], ultra=True), 'not the studio Ultra')]
        for ev, msg in cases:
            with self.assertRaisesRegex(base.GuardError, msg): base.read_live_balance(self.page(ev))
    def test_good_synthetic_account_passes(self):
        self.assertEqual(base.read_live_balance(self.page(dict(host=base.FLOW_HOST, accounts=[GOOD], balances=[7], ultra=True))), 7)


DOM = """<html><body style="margin:0"><div id="outer" style="height:400px;overflow-y:auto">
<flow-tile-view-header><header id="hdr" style="position:sticky;top:0;height:60px">
<div role="button" aria-label="Account details" style="width:56px;height:56px"><a role="button" aria-label="Google Account: Fixture (studio.fixture@example.test)" style="display:block;width:40px;height:40px"></a></div></header></flow-tile-view-header>
<div class="virtual-scroll-container" style="height:3000px"></div></div>
<script>const o=document.getElementById('outer');o.addEventListener('scroll',()=>{document.getElementById('hdr').style.visibility=o.scrollTop>0?'hidden':'visible'})</script></body></html>"""

class DomFixture(unittest.TestCase):
    """Real CSS inheritance + scrolling in a throwaway local headless Chrome (data: URL, no network, no profile)."""
    def test_inherited_visibility_and_restore(self):
        try:
            from playwright.sync_api import sync_playwright
            pw = sync_playwright().start(); b = pw.chromium.launch(channel='chrome', headless=True, timeout=30_000)
        except Exception as e: self.skipTest(f'no local browser: {e}')
        try:
            ctx = b.new_context(offline=True); pg = ctx.new_page()
            pg.goto('data:text/html,' + DOM.replace('#', '%23'))
            self.assertEqual(pg.evaluate(A.HEADER_JS), dict(triggers=1, ids=1))
            pg.evaluate("()=>{document.getElementById('outer').scrollTop=900}")
            pg.wait_for_function("()=>getComputedStyle(document.getElementById('hdr')).visibility==='hidden'", timeout=5000)
            self.assertEqual(pg.evaluate(A.HEADER_JS), dict(triggers=0, ids=0))       # inherited visibility:hidden
            self.assertEqual(pg.evaluate(base.BALANCE_EVIDENCE_JS, None)['accounts'], [])  # base sees no account
            A.restore_top(pg)
            self.assertEqual(pg.evaluate("()=>document.getElementById('outer').scrollTop"), 0)
            self.assertEqual(pg.evaluate(base.BALANCE_EVIDENCE_JS, None)['accounts'], [GOOD])
            pg.evaluate("()=>{document.querySelector('.virtual-scroll-container').remove()}")
            with self.assertRaisesRegex(RuntimeError, 'container missing'): A.restore_top(pg)
        finally:
            b.close(); pw.stop()

if __name__ == '__main__': unittest.main(verbosity=2)
