"""J6201 negative tests for the proposed fail-closed active-generation check, run against the actual v04
still_driver.py and its sibling active_generation.py. Fake pages, fake locks and temp dirs only: no Flow, browser,
attachment, Create, credit, account, ledger or NAS access."""
import ast, importlib.util, os, sys, tempfile, types, unittest
from pathlib import Path
from unittest.mock import Mock, patch
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('j6201_v04', HERE / 'still_driver.py')
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
import active_generation as AG
assert Path(AG.__file__).resolve() == (HERE / 'active_generation.py').resolve()

V03_DOC_PREFIX = '"""J6158-S1 successor adapter v04 (offline, disabled): '
V04_DOC_PREFIX = ('"""J6201 v04 PROPOSED (offline, disabled): J6158_S1_v03 plus one fail-closed active-generation check call in '
                  'submit() (active_generation.py), otherwise byte-identical. Previous docstring: J6158-S1 successor adapter v04 (offline, disabled): ')
INSERT = """            # J6201 PROPOSED (disabled; review + separate Chief decision): fail-closed read-only current-project
            # active-generation check under this SAME held `acc` lock, BEFORE preupload clears or attaches anything.
            # Anything but 'inactive' raises ActiveGenerationStop (SystemExit) after durable evidence: no retry.
            import active_generation
            active_generation.check(page, acc, attrib, now=now,
                record=lambda ev: base.immutable_bytes(EVID / f'{t}.active_generation.json', (json.dumps(ev) + '\\n').encode()))
"""

def strip_v04(drv):
    """v04 text minus the documented docstring prefix and the one insertion (each must occur exactly once)."""
    assert drv.count(V04_DOC_PREFIX) == 1 and drv.count(INSERT) == 1, 'v04 differs from the documented change'
    return drv.replace(V04_DOC_PREFIX, V03_DOC_PREFIX).replace(INSERT, '')

URL = 'https://flow.google.com/project/' + AG.PROJECT_ID

# J6207 adaptation (V04_V05_TESTS.diff): the preserved v04 cases model a page whose whole-project coverage IS proved,
# via a TEST-ONLY fixture source installed for this module and removed afterwards. The shipped module has no source
# (COVERAGE_SOURCES == ()) and STOPs unknown: see test_coverage_v05.py, which runs without this fixture.
_SAVED = {}
def setUpModule():
    _SAVED.update(src=AG.COVERAGE_SOURCES, fn=AG.coverage_proof)
    AG.COVERAGE_SOURCES = ('test-fixture-only',)
    AG.coverage_proof = lambda page, reads: dict(source='test-fixture-only', verified=True, active=0,
                                                 total=reads[1]['tiles'], ids=reads[1]['complete_ids'])
def tearDownModule():
    AG.COVERAGE_SOURCES = _SAVED['src']; AG.coverage_proof = _SAVED['fn']
def read(**kw):
    r = dict(container=True, tiles=3, complete_ids=['a', 'b', 'c'], incomplete=0, busy=[], failed=[],
             progressbars=0, aria_busy=0, url=URL,
             virtualized=False, all_media_pressed=True, orphan_media=0, unrecognised=[], video_unready=0, tile_unrecognised=[])
    r.update(kw); return r

class Lock:
    def __init__(self): self.handle = Mock(closed=False)
class Acc:
    def __init__(self, pending=0, reservations=None, snap_error=None):
        self.held = True; self.lock = Lock(); self.pending = pending; self.res = reservations or {}; self.err = snap_error
    def snapshot(self):
        if self.err: raise self.err
        return dict(pending=self.pending, reservations=self.res, liability=0)
class Page:
    def __init__(self, reads, url=URL, on_read=None):
        self.reads = list(reads); self.url = url; self.calls = []; self.on_read = on_read
    def evaluate(self, js):
        self.calls.append('evaluate')
        if js != AG.STATE_JS: raise AssertionError('unexpected script')
        r = self.reads.pop(0)
        if self.on_read: self.on_read(len(self.calls))
        if isinstance(r, Exception): raise r
        return r
    def wait_for_timeout(self, ms): self.calls.append(('wait', ms))
    def __getattr__(self, name):  # any click/fill/reload/goto/upload/locator etc. is a mutation: fail the test
        raise AssertionError(f'mutating or unexpected page call: {name}')

def run(reads, acc=None, url=URL, on_read=None, attrib=None):
    acc = acc or Acc(); page = Page(reads, url, on_read); recs = []
    attrib = attrib or Mock()
    out = AG.check(page, acc, attrib, recs.append)
    return out, recs, page

class Check(unittest.TestCase):
    def stops(self, state, reads, **kw):
        recs = []
        acc = kw.pop('acc', None) or Acc(); page = Page(reads, kw.pop('url', URL), kw.pop('on_read', None))
        with self.assertRaises(AG.ActiveGenerationStop) as cm:
            AG.check(page, acc, kw.pop('attrib', Mock()), recs.append)
        self.assertIsInstance(cm.exception, SystemExit); self.assertNotIsInstance(cm.exception, RuntimeError)
        self.assertEqual(cm.exception.state, state)
        self.assertEqual(len(recs), 1); self.assertEqual(recs[0]['state'], state)  # evidence recorded before STOP
        return recs[0], page

    def test_inactive_passes_with_two_agreeing_reads(self):
        out, recs, page = run([read(), read()])
        self.assertEqual(out['state'], 'inactive'); self.assertEqual(len(recs), 1); self.assertEqual(len(out['reads']), 2)
        self.assertIn(('wait', AG.READ_GAP_MS), page.calls)

    def test_active_progress_text_stops(self):
        self.stops('active', [read(busy=['37%']), read()])
    def test_active_progressbar_outside_tiles_stops(self):
        self.stops('active', [read(progressbars=1), read()])
    def test_active_aria_busy_stops(self):
        self.stops('active', [read(aria_busy=1), read()])
    def test_active_seen_only_on_second_read_stops(self):
        self.stops('active', [read(), read(busy=['Generating'])])

    def test_active_work_without_new_completed_ids_stops(self):
        # The completed-ID set is identical to the idle project; one extra tile has no loaded media yet.
        self.stops('incomplete', [read(tiles=4, incomplete=1), read(tiles=4, incomplete=1)])
    def test_id_count_mismatch_stops(self):
        self.stops('incomplete', [read(tiles=4), read(tiles=4)])

    def test_unknown_container_missing(self):
        self.stops('unknown', [read(container=False), read()])
    def test_unknown_zero_tiles(self):
        self.stops('unknown', [read(tiles=0, complete_ids=[]), read()])
    def test_unknown_duplicate_ids(self):
        self.stops('unknown', [read(complete_ids=['a', 'a', 'c']), read()])
    def test_unknown_malformed_read(self):
        bad = read(); bad.pop('aria_busy')
        self.stops('unknown', [bad, read()])
    def test_unknown_wrong_types(self):
        self.stops('unknown', [read(tiles='3'), read()])
    def test_unknown_evaluate_error(self):
        self.stops('unknown', [RuntimeError('Target closed'), read()])
    def test_unknown_header_restore_failure(self):
        a = Mock(); a.restore_top.side_effect = RuntimeError('account header not uniquely visible')
        ev, page = self.stops('unknown', [read(), read()], attrib=a)
        self.assertEqual(page.calls, [])

    def test_wrong_project_url_stops_before_any_read(self):
        ev, page = self.stops('wrong_project', [read(), read()], url='https://flow.google.com/project/00000000-0000-0000-0000-000000000000')
        self.assertEqual(page.calls, [])
    def test_wrong_project_prefix_lookalike(self):
        self.stops('wrong_project', [read(), read()], url=URL + 'ff')
    def test_wrong_project_in_dom_read(self):
        self.stops('wrong_project', [read(url='https://flow.google.com/project/other'), read()])
    def test_project_home_is_wrong_project(self):
        self.stops('wrong_project', [read(), read()], url='https://flow.google.com/')

    def test_failed_tile_stops(self):
        self.stops('failed', [read(failed=['Something went wrong']), read(failed=['Something went wrong'])])
    def test_reads_disagree_stops(self):
        self.stops('ambiguous', [read(), read(complete_ids=['a', 'b', 'd'])])

    def test_lock_lost_before(self):
        acc = Acc(); acc.held = False
        ev, page = self.stops('lock_lost', [read(), read()], acc=acc); self.assertEqual(page.calls, [])
    def test_lock_handle_closed_before(self):
        acc = Acc(); acc.lock.handle = None
        self.stops('lock_lost', [read(), read()], acc=acc)
    def test_lock_lost_between_reads(self):
        acc = Acc()
        def drop(n): acc.held = False
        ev, page = self.stops('lock_lost', [read(), read()], acc=acc, on_read=drop)
        self.assertEqual(ev['where'], 'between'); self.assertEqual(page.calls.count('evaluate'), 1)
    def test_lock_lost_after_reads(self):
        acc = Acc()
        def drop(n):
            if page_reads[0] == 1: acc.lock.handle.closed = True
            page_reads[0] += 1
        page_reads = [0]
        ev, _ = self.stops('lock_lost', [read(), read()], acc=acc, on_read=drop)
        self.assertEqual(ev['where'], 'after')
    def test_ledger_unreadable_is_lock_lost(self):
        self.stops('lock_lost', [read(), read()], acc=Acc(snap_error=RuntimeError('shared Flow writer lock is not held')))
    def test_ledger_pending_stops(self):
        self.stops('ledger', [read(), read()], acc=Acc(pending=20))
    def test_ledger_active_reservation_stops(self):
        self.stops('ledger', [read(), read()], acc=Acc(reservations={'r1': dict(active=True)}))

    def test_price_line_excluded_only_as_exact_line(self):
        self.assertIn("priceRe.test(line)", AG.STATE_JS)
        self.assertTrue(AG.PRICE_LINE_RE.match('Generating will use 0 credits'))
        self.assertFalse(AG.PRICE_LINE_RE.match('Generating 37% will use 0 credits'))


class Order(unittest.TestCase):
    def test_v04_is_v03_plus_one_insertion(self):
        import hashlib
        self.assertEqual(hashlib.sha256(strip_v04((HERE / 'still_driver.py').read_text()).encode()).hexdigest(),
                         '5e6818a29b0c11beca824630fbec31ac0aaf4b5acc877c1460d96042cd9b3ce4')
        self.assertIs(D.LIVE_AUTHORIZED, False)

    def test_static_order_inside_same_lock_with(self):
        tree = ast.parse((HERE / 'still_driver.py').read_text())
        sub = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'submit')
        withs = [w for w in ast.walk(sub) if isinstance(w, ast.With)
                 and any(isinstance(i.context_expr, ast.Call) and ast.unparse(i.context_expr) == 'base.SharedFlowAccounting()'
                         and i.optional_vars is not None and i.optional_vars.id == 'acc' for i in w.items)]
        self.assertEqual(len(withs), 1)
        calls = [ast.unparse(s) for s in withs[0].body]
        ci = next(i for i, c in enumerate(calls) if c.startswith('active_generation.check(page, acc,'))
        pi = next(i for i, c in enumerate(calls) if c.startswith('preupload(page'))
        gi = next(i for i, c in enumerate(calls) if 'open_flow_page' in c)
        self.assertLess(gi, ci); self.assertEqual(pi, ci + 1)
        self.assertEqual(sum('active_generation.check' in c for c in calls), 1)

    def _submit(self, check):
        """Run the real v04 submit() with every external effect mocked; record call order."""
        order = []
        tmp = Path(tempfile.mkdtemp(prefix='j6201_'))
        class FakeAcc(Acc):
            def __enter__(s): order.append('lock_enter'); return s
            def __exit__(s, *a): order.append('lock_exit'); s.held = False; return False
        accs = []
        def mk(): a = FakeAcc(); accs.append(a); return a
        class Checked:
            def __init__(s, acc, successor_attempt): pass
            def __enter__(s): return {}
            def __exit__(s, *a): return False
        pw_mod = types.ModuleType('playwright.sync_api')
        class PW:
            def __enter__(s): order.append('browser'); return Mock()
            def __exit__(s, *a): return False
        pw_mod.sync_playwright = PW
        page = Mock(); page.url = URL
        fake_mods = {'playwright': types.ModuleType('playwright'), 'playwright.sync_api': pw_mod,
                     'orbit_flow_veo_ui': Mock(FLOW_HOME='x'), '_flow_still_v01': Mock(), 'attrib': Mock(),
                     'predecessor_check': Mock(verify=Mock(return_value={}), checked=Checked)}
        def pre(p, st, refs, attrib, acc):
            order.append(('preupload', acc is accs[-1], acc.held)); raise KeyboardInterrupt('test stop after preupload')
        row = dict(row_id='P3:08b', brief_sha256='b', anchor_file='a', anchor_sha256='c')
        with patch.dict(sys.modules, fake_mods), patch.object(D, 'LIVE_AUTHORIZED', True), \
             patch.dict(os.environ, {D.SUBMIT_ENV: '1'}), patch.object(D, 'EVID', tmp / 'e'), patch.object(D, 'OUT', tmp / 'o'), \
             patch.object(D, 'setup_paths'), patch.object(D, 'load_rows', return_value=[row]), \
             patch.object(D, 'style_refs', return_value=[]), patch.object(D, 'stage_prior'), \
             patch.object(D, 'patch_settle', return_value={}), patch.object(D, 'recovery_check', return_value=None), \
             patch.object(D, 'prompt_for', return_value='p'), patch.object(D.base, 'SharedFlowAccounting', side_effect=mk), \
             patch.object(D.base, 'open_flow_page', return_value=page), patch.object(D, 'preupload', side_effect=pre), \
             patch.object(AG, 'check', side_effect=lambda pg, acc, attrib, record, now: check(order, acc, record)):
            try: D.submit()
            except (SystemExit, KeyboardInterrupt) as e: order.append(('exit', type(e).__name__))
        return order, tmp

    def test_runtime_stop_prevents_preupload_and_holds_same_lock(self):
        def check(order, acc, record):
            order.append(('check', acc.held)); record(dict(state='active'))
            raise AG.ActiveGenerationStop('active', {})
        order, tmp = self._submit(check)
        self.assertNotIn('preupload', [o[0] if isinstance(o, tuple) else o for o in order])
        i = order.index(('check', True))
        self.assertLess(order.index('browser'), i); self.assertEqual(order[i + 1], 'lock_exit')
        self.assertEqual(order[-1], ('exit', 'ActiveGenerationStop'))  # a SystemExit subclass
        self.assertTrue((tmp / 'e' / 'P3_08b.active_generation.json').exists())  # durable evidence before STOP

    def test_runtime_inactive_then_preupload_under_same_lock(self):
        def check(order, acc, record):
            order.append(('check', acc.held)); record(dict(state='inactive')); return {}
        order, _ = self._submit(check)
        i = order.index(('check', True))
        self.assertEqual(order[i + 1], ('preupload', True, True))  # same acc object, still held
        self.assertEqual(order.count('lock_enter'), 2)  # acc0 phase + the single held phase


if __name__ == '__main__':
    unittest.main()
