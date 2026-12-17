"""J6207 regression tests for the J6203 FIX, run against the actual v05 active_generation.py. The ShippedDefault
cases run WITHOUT any coverage fixture: the module as shipped must STOP unknown. The ActualJS cases execute the real
STATE_JS in a throwaway local headless Chrome on data: pages (offline context, no profile, no network, no Flow),
using structures from the sanitized J6206 FIXTURES.json (HOS PR #1177). No attachment, Create, credit or NAS access."""
import importlib.util, unittest
from pathlib import Path
from unittest.mock import Mock
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('j6207_ag', HERE / 'active_generation.py')
AG = importlib.util.module_from_spec(spec); spec.loader.exec_module(AG)

URL = 'https://flow.google.com/project/' + AG.PROJECT_ID
GIF = 'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'


def tile(mid, inner=None):
    inner = inner or f'<flow-image-tile><img class="image fluid-image" data-media-id="{mid}" src="{GIF}"></flow-image-tile>'
    return (f'<flow-grid-tile-container role="group" aria-label="tile {mid}"><flow-tile-container>{inner}'
            f'</flow-tile-container></flow-grid-tile-container>')


def page_html(rows, height=None, content=None, all_media='true', extra=''):
    """J6206 observed hierarchy. height=None: viewport tall enough to show every row (not virtualized)."""
    h = height or 4000
    c = content or 300
    body = ''.join(f'<div class="tile-row virtual-item-container" style="height:250px">{r}</div>'
                   if not r.startswith('<div class="date') and not r.startswith('!') else r.lstrip('!') for r in rows)
    return ('<div class="cdk-virtual-scrollable page-container no-header" style="overflow-y:auto;height:%dpx">'
            '<div class="content-container"><flow-media-filter-bar>'
            '<button aria-label="All media" aria-pressed="%s">dashboard</button>'
            '<button aria-label="Images" aria-pressed="false">image</button></flow-media-filter-bar>'
            '<cdk-virtual-scroll-viewport class="tiles-container" style="display:block;overflow:visible">'
            '<div class="cdk-virtual-scroll-content-wrapper"><div class="virtual-scroll-container" style="min-height:%dpx">'
            '<div class="date-header virtual-item-container" style="height:40px"></div>%s</div></div>'
            '</cdk-virtual-scroll-viewport></div></div><div aria-live="polite"></div>%s') % (h, all_media, c, body, extra)


class Lock:
    def __init__(self): self.handle = Mock(closed=False)


class Acc:
    def __init__(self): self.held = True; self.lock = Lock()
    def snapshot(self): return dict(pending=0, reservations={}, liability=0)


class FakePage:
    def __init__(self, r): self.r = r; self.url = URL
    def evaluate(self, js):
        assert js == AG.STATE_JS; return dict(self.r)
    def wait_for_timeout(self, ms): pass
    def __getattr__(self, n): raise AssertionError(f'mutating or unexpected page call: {n}')


def idle_read(**kw):
    r = dict(container=True, tiles=2, complete_ids=['a', 'b'], incomplete=0, busy=[], failed=[], progressbars=0,
             aria_busy=0, url=URL, virtualized=False, all_media_pressed=True, orphan_media=0, unrecognised=[],
             video_unready=0, tile_unrecognised=[])
    r.update(kw); return r


def stop_state(r):
    recs = []
    with_ = AG.check
    try:
        with_(FakePage(r), Acc(), Mock(), recs.append)
    except AG.ActiveGenerationStop as e:
        assert len(recs) == 1 and recs[0]['state'] == e.state
        return e.state, recs[0]
    raise AssertionError('check returned inactive')


class ShippedDefault(unittest.TestCase):
    """No fixture: the module exactly as it would be bound."""
    def test_no_coverage_source_recognised(self):
        self.assertEqual(AG.COVERAGE_SOURCES, ())
        self.assertIsNone(AG.coverage_proof(None, ()))

    def test_fully_idle_stable_reads_stop_unknown_with_missing_condition(self):
        st, ev = stop_state(idle_read())
        self.assertEqual(st, 'unknown'); self.assertEqual(ev['missing'], AG.MISSING)
        self.assertEqual(len(ev['reads']), 2)

    def test_forged_proof_from_unrecognised_source_still_unknown(self):
        orig = AG.coverage_proof
        try:
            AG.coverage_proof = lambda p, r: dict(source='dom-guess', verified=True, active=0, total=2, ids=['a', 'b'])
            self.assertEqual(stop_state(idle_read())[0], 'unknown')
        finally:
            AG.coverage_proof = orig

    def test_proof_mismatch_rejected_even_from_recognised_source(self):
        good = dict(source='s', verified=True, active=0, total=2, ids=['a', 'b'])
        orig = AG.COVERAGE_SOURCES
        try:
            AG.COVERAGE_SOURCES = ('s',)
            self.assertTrue(AG._proof_ok(good, idle_read()))
            for bad in (dict(good, total=3), dict(good, ids=['a']), dict(good, active=1), dict(good, verified='yes'),
                        dict(good, total=True), None, []):
                self.assertFalse(AG._proof_ok(bad, idle_read()), bad)
        finally:
            AG.COVERAGE_SOURCES = orig

    def test_proof_provider_error_stops_unknown(self):
        orig = AG.coverage_proof
        try:
            def boom(p, r): raise RuntimeError('rpc')
            AG.coverage_proof = boom
            st, ev = stop_state(idle_read())
            self.assertEqual(st, 'unknown'); self.assertIn('RuntimeError', ev['error'])
        finally:
            AG.coverage_proof = orig

    def test_new_fields_classify_fail_closed(self):
        for kw, want in [(dict(virtualized=True), 'unknown'), (dict(all_media_pressed=False), 'unknown'),
                         (dict(orphan_media=1), 'unknown'), (dict(unrecognised=['flow-pending-tile']), 'unknown'),
                         (dict(video_unready=1), 'incomplete')]:
            self.assertEqual(AG.classify(idle_read(**kw)), want, kw)
            self.assertEqual(stop_state(idle_read(**kw))[0], want, kw)

    def test_missing_new_field_is_malformed_unknown(self):
        r = idle_read(); del r['virtualized']
        self.assertEqual(stop_state(r)[0], 'unknown')


class ActualJS(unittest.TestCase):
    """Real STATE_JS in a disposable offline headless Chrome."""
    @classmethod
    def setUpClass(cls):
        try:
            from playwright.sync_api import sync_playwright
            cls.pw = sync_playwright().start()
            cls.b = cls.pw.chromium.launch(channel='chrome', headless=True, timeout=30_000)
        except Exception as e:
            raise unittest.SkipTest(f'no local browser: {e}')
        cls.ctx = cls.b.new_context(offline=True)

    @classmethod
    def tearDownClass(cls):
        cls.b.close(); cls.pw.stop()

    def read(self, html, settle=None):
        pg = self.ctx.new_page()
        try:
            pg.set_content(html)
            pg.wait_for_function("()=>[...document.images].every(i=>i.complete)", timeout=5000)
            if settle: pg.wait_for_function(settle, timeout=5000)
            r = pg.evaluate(AG.STATE_JS)
        finally:
            pg.close()
        r['url'] = URL   # set_content page has about:blank; the URL rule is covered by the v04 cases
        self.assertEqual(set(r), set(AG.KEYS))
        return r

    def both(self, r):
        return AG.classify(r), stop_state(r)[0]

    # controls
    def test_idle_control_dom_inactive_but_check_stops_unknown(self):
        r = self.read(page_html([tile('fixture-id-001') + tile('fixture-id-002')]))
        self.assertFalse(r['virtualized']); self.assertEqual(r['complete_ids'], ['fixture-id-001', 'fixture-id-002'])
        self.assertEqual(self.both(r), ('inactive', 'unknown'))

    def test_active_control_progressbar_stops_active(self):
        busy = tile('x', '<div role="progressbar" aria-valuenow="37">37%</div>')
        r = self.read(page_html([tile('fixture-id-001') + busy]))
        self.assertEqual(self.both(r), ('active', 'active'))

    # J6203 FIX regressions
    def test_virtualized_unmounted_inflight_below_viewport_never_inactive(self):
        # J6206 shape: 940 px viewport over a taller gallery; every MOUNTED tile is complete, the in-flight one is not
        # in the DOM at all. Must not be inactive.
        r = self.read(page_html([tile('fixture-id-001') + tile('fixture-id-002')], height=940, content=6849))
        self.assertTrue(r['virtualized']); self.assertEqual(r['incomplete'], 0); self.assertEqual(r['busy'], [])
        self.assertEqual(self.both(r), ('unknown', 'unknown'))

    def test_unrecognised_inflight_custom_element_in_gallery(self):
        r = self.read(page_html([tile('fixture-id-001') + '<flow-pending-tile>working</flow-pending-tile>']))
        self.assertTrue(r['unrecognised'])
        self.assertEqual(self.both(r), ('unknown', 'unknown'))

    def test_unrecognised_row_type_in_gallery(self):
        r = self.read(page_html([tile('fixture-id-001'), '!<div class="pending-row virtual-item-container"></div>']))
        self.assertEqual(self.both(r), ('unknown', 'unknown'))

    def test_orphan_media_outside_tiles(self):
        r = self.read(page_html([tile('fixture-id-001')], extra=f'<img data-media-id="fixture-orphan" src="{GIF}">'))
        self.assertEqual(r['orphan_media'], 1); self.assertEqual(self.both(r), ('unknown', 'unknown'))

    def test_subset_filter_view(self):
        r = self.read(page_html([tile('fixture-id-001')], all_media='false'))
        self.assertEqual(self.both(r), ('unknown', 'unknown'))

    def test_video_unloaded_readystate_0(self):
        v = tile('v', '<video data-media-id="fixture-video" preload="none" src="data:video/mp4;base64,AAAA"></video>')
        r = self.read(page_html([tile('fixture-id-001') + v]))
        self.assertEqual(r['complete_ids'], ['fixture-id-001']); self.assertEqual(r['video_unready'], 1)
        self.assertEqual(self.both(r), ('incomplete', 'incomplete'))

    def test_video_error(self):
        v = tile('v', '<video data-media-id="fixture-video" preload="auto" src="data:video/mp4;base64,AAAA"></video>')
        r = self.read(page_html([tile('fixture-id-001') + v]), settle="()=>!!document.querySelector('video').error")
        self.assertEqual(r['video_unready'], 1); self.assertEqual(self.both(r), ('incomplete', 'incomplete'))

    def test_video_no_source(self):
        v = tile('v', '<video data-media-id="fixture-video"></video>')
        r = self.read(page_html([tile('fixture-id-001') + v]))
        self.assertEqual(r['video_unready'], 1); self.assertEqual(self.both(r), ('incomplete', 'incomplete'))

    def test_unloaded_img_is_incomplete(self):
        u = tile('u', '<flow-image-tile><img class="image fluid-image" data-media-id="fixture-id-unloaded" src=""></flow-image-tile>')
        r = self.read(page_html([tile('fixture-id-001') + u]))
        self.assertEqual(self.both(r), ('incomplete', 'incomplete'))

    def test_j6202_probe_shape_no_longer_inactive(self):
        # J6202 DOM_PROBE: single readyState=0 VIDEO with data-media-id and no busy marker returned inactive in v04.
        v = tile('v', '<video data-media-id="unfinished-video"></video>')
        r = self.read(page_html([v]))
        self.assertNotIn('inactive', self.both(r))


if __name__ == '__main__':
    unittest.main()
