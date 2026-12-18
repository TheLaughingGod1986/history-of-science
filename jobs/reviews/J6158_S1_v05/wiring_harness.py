"""J6163 offline harness for PROPOSED_WIRING.diff (J6162 required next work).
J6171 copy: runs against the COMMITTED wired v03 driver; see the marked "J6171 wiring adaptation" in patched_source().

Applies PROPOSED_WIRING.diff with `patch` to a TEMPORARY copy of still_driver.py, executes that patched copy as an
in-memory module (its __file__ is set to this directory so its pinned base/manifest bindings resolve read-only), and
drives submit() against synthetic temp fixtures with stubbed accounting, browser and Flow modules. The committed
still_driver.py is never modified; LIVE_AUTHORIZED is set True only on the in-memory patched module object.

Demonstrates, for the clean control and for every mismatch case:
  * both predecessor checks run with the shared writer lock HELD (phase 1 before the attempt record exists; phase 2 in
    the explicit successor_attempt mode at the (fixture) successor EVID);
  * the phase-2 check runs before sync_playwright is entered, inside the same lock that then covers browser connection;
  * on any mismatch submit stops with PredecessorMismatch before sync_playwright is entered and before any browser
    connection, attachment or Create (phase-1 mismatches also before the attempt record is written).
The fake browser's connect_over_cdp raises BrowserReached, so even the clean control stops before any page exists.
No real browser, network, attachment, Create, credit, ledger write or NAS write. Prints JSON; exit 0 only if every
case behaves as expected."""
import contextlib, hashlib, importlib.util, json, os, shutil, subprocess, sys, tempfile, types
from pathlib import Path

HERE = Path(__file__).resolve().parent


class BrowserReached(Exception):
    pass


def patched_source(tmp):
    # J6171 wiring adaptation: v03 commits the wired driver. The harness re-derives it by applying the accepted
    # J6158_S1_v02/PROPOSED_WIRING.diff to the accepted v02 driver copy and requires byte equality with the committed
    # v03 driver, then executes the COMMITTED v03 driver (was: execute the temp patched copy of this directory's driver).
    V02 = HERE.parent / 'J6158_S1_v02'
    assert hashlib.sha256((V02 / 'still_driver.py').read_bytes()).hexdigest() == 'b0267a6ff260eb5d5ff0494a47a1653fe0d7d1ac4e274b2f83fa05c2fe13c909'
    src = tmp / 'still_driver.py'; shutil.copyfile(V02 / 'still_driver.py', src)
    out = tmp / 'still_driver.patched.py'
    r = subprocess.run(['patch', '-s', '-o', str(out), str(src), str(V02 / 'PROPOSED_WIRING.diff')],
                       capture_output=True, text=True)
    if r.returncode: raise SystemExit(f'patch failed: {r.stdout}{r.stderr}')
    assert out.read_bytes() == (HERE / 'still_driver.py').read_bytes()  # committed v03 = v02 + accepted diff, exactly
    path = HERE / 'still_driver.py'; text = path.read_text()
    assert 'predecessor_check.checked(acc, successor_attempt=attempt_id)' in text
    assert 'LIVE_AUTHORIZED = False' in text  # wiring does not arm anything
    return path, text


def load_patched(path, text):
    m = types.ModuleType('j6158_s1_wired'); m.__file__ = str(HERE / 'still_driver.py')
    sys.modules['j6158_s1_wired'] = m
    exec(compile(text, str(path), 'exec'), m.__dict__)
    return m


class World:
    """Temp fixture + event log + fake base/accounting/playwright."""
    def __init__(self, root, P):
        self.P = P; self.events = []; self.held = False; self.acquires = 0; self.inject = {}
        self.snap = dict(reservations={}, charges={}, unposted=0, remaining_reservations=0, liability=0, pending=False)
        t = root
        self.evid = t / 'J6115/evidence'; self.evid.mkdir(parents=True)
        self.attempt_old = self.evid / 'P3_08b.attempt.json'; self.attempt_old.write_bytes(b'{"row_id":"P3:08b"}\n')
        self.log = t / 'logs/J6115-still-v07.log'; self.log.parent.mkdir(); self.log.write_bytes(b'GuardError\n')
        self.armed = t / 'armed/still_driver.py'; self.armed.parent.mkdir(); self.armed.write_bytes(b'# armed\n')
        self.done = t / 'logs/J6115-still-v07.done'; self.done.write_bytes(b'1\n')
        self.out = t / 'scratch/J6115/J6115_p3_08b_still_v07'; self.out.mkdir(parents=True)
        self.s1e = t / 'J6158-S1/evidence'; self.s1o = t / 'scratch/J6158-S1/J6158_S1_p3_08b_still_v07'
        self.t = t

    def bind(self, D):
        P = self.P
        P.PINNED = {p: P._sha(p) for p in (self.attempt_old, self.log, self.armed)}
        P.J6115_DONE, P.J6115_EVID, P.J6115_OUT, P.S1_EVID, P.S1_OUT = self.done, self.evid, self.out, self.s1e, self.s1o
        real_verify = P.verify
        def verify(snap, **kw):
            self.events.append(('verify', kw.get('successor_attempt') and 'successor_attempt' or 'fresh', self.held))
            try: r = real_verify(snap, **kw)
            except P.PredecessorMismatch as e:
                self.events.append(('mismatch', str(e).split(': ', 1)[-1][:300])); raise
            self.events.append(('verify_ok',)); return r
        P.verify = verify
        w = self
        class Acc:
            def __enter__(self):
                w.acquires += 1; w.held = True; w.events.append(('lock_acquire', w.acquires))
                f = w.inject.get(w.acquires)
                if f: f(w); w.events.append(('injected_after_acquire', w.acquires))
                return self
            def __exit__(self, *a):
                w.held = False; w.events.append(('lock_release',))
            def snapshot(self):
                if not w.held: raise RuntimeError('snapshot without held lock')
                return json.loads(json.dumps(w.snap))
        def immutable_bytes(p, b):
            with open(p, 'xb') as fh: fh.write(b)
            w.events.append(('write', Path(p).name, w.held))
        def open_flow_page(*a): raise AssertionError('page opened')
        D.base = types.SimpleNamespace(SharedFlowAccounting=Acc, immutable_bytes=immutable_bytes,
                                       open_flow_page=open_flow_page, GuardError=RuntimeError)
        D.EVID, D.OUT = self.s1e, self.s1o
        D.LIVE_AUTHORIZED = True  # in-memory patched copy only
        D.setup_paths = lambda: None; D.stage_prior = lambda: None; D.patch_settle = lambda st: {}
        D.style_refs = lambda: ['a.jpg', 'b.jpg', 'c.png']; D.prompt_for = lambda d: 'PROMPT'
        D.load_rows = lambda: [dict(row_id='P3:08b', brief_sha256='0' * 64, anchor_file='guide.png', anchor_sha256='1' * 64)]

    @contextlib.contextmanager
    def fake_modules(self):
        w = self
        class Chromium:
            def connect_over_cdp(self, url):
                w.events.append(('browser_connect', w.held)); raise BrowserReached(url)
        @contextlib.contextmanager
        def sync_playwright():
            w.events.append(('sync_playwright_enter', w.held))
            yield types.SimpleNamespace(chromium=Chromium())
        pw = types.ModuleType('playwright'); api = types.ModuleType('playwright.sync_api'); api.sync_playwright = sync_playwright
        fakes = {'playwright': pw, 'playwright.sync_api': api, 'orbit_flow_veo_ui': types.ModuleType('orbit_flow_veo_ui'),
                 '_flow_still_v01': types.ModuleType('_flow_still_v01')}
        saved = {k: sys.modules.get(k) for k in fakes}
        sys.modules.update(fakes)
        try: yield
        finally:
            for k, v in saved.items():
                if v is None: sys.modules.pop(k, None)
                else: sys.modules[k] = v


def moved_link(p, dir_=False):
    real = p.with_name(p.name + '.moved'); p.rename(real); p.symlink_to(real, target_is_directory=dir_)


def _add(p, b=b'{}\n'): Path(p).write_bytes(b)


CASES = {  # name -> (lock acquire number at which the mutation is injected, mutation)
    'clean_control': (None, None),
    'p1_predecessor_attempt_changed': (1, lambda w: _add(w.attempt_old, b'{"reset":true}\n')),
    'p1_stop_log_changed': (1, lambda w: _add(w.log, b'edited\n')),
    'p1_exit_record_symlink_to_moved': (1, lambda w: moved_link(w.done)),
    'p1_exit_record_dangling_link': (1, lambda w: (w.done.unlink(), w.done.symlink_to(w.t / 'nowhere'))),
    'p1_predecessor_evidence_dir_symlink_to_moved': (1, lambda w: moved_link(w.evid, True)),
    'p1_predecessor_parent_component_symlink': (1, lambda w: moved_link(w.t / 'J6115', True)),
    'p1_predecessor_extra_artefact': (1, lambda w: _add(w.evid / 'P3_08b.pre_ids.json')),
    'p1_predecessor_output_symlink': (1, lambda w: moved_link(w.out, True)),
    'p1_successor_evidence_regular_file': (1, lambda w: (w.s1e.rmdir(), _add(w.s1e))),
    'p1_successor_output_regular_file': (1, lambda w: (w.s1o.rmdir(), _add(w.s1o))),
    'p1_successor_evidence_dangling_link': (1, lambda w: (w.s1e.rmdir(), w.s1e.symlink_to(w.t / 'nowhere'))),
    'p1_successor_output_symlink_to_empty_dir': (1, lambda w: (w.s1o.rmdir(), (w.t / 'e').mkdir(), w.s1o.symlink_to(w.t / 'e', True))),
    'p1_successor_parent_component_symlink': (1, lambda w: moved_link(w.t / 'J6158-S1', True)),
    'p1_successor_evidence_not_empty': (1, lambda w: _add(w.s1e / 'P3_08b.receipt.json')),
    'p1_ledger_pending': (1, lambda w: w.snap.update(pending=True)),
    'p1_ledger_active_reservation': (1, lambda w: w.snap.update(reservations={'x:unknown': dict(active=True)})),
    'p1_ledger_j6115_key': (1, lambda w: w.snap.update(charges={'J6115:P3_08b': dict(amount=0)})),
    'p2_attempt_bytes_changed': (2, lambda w: _add(w.s1e / 'P3_08b.attempt.json', b'{"edited":1}\n')),
    'p2_attempt_replaced_by_link': (2, lambda w: (lambda a: (a.rename(w.t / 'outside.json'), a.symlink_to(w.t / 'outside.json')))(w.s1e / 'P3_08b.attempt.json')),
    'p2_extra_successor_evidence': (2, lambda w: _add(w.s1e / 'P3_08b.pre_ids.json')),
    'p2_attempt_missing': (2, lambda w: (w.s1e / 'P3_08b.attempt.json').unlink()),
    'p2_successor_evidence_dir_symlink_to_moved': (2, lambda w: moved_link(w.s1e, True)),
    'p2_successor_output_regular_file': (2, lambda w: (w.s1o.rmdir(), _add(w.s1o))),
    'p2_successor_output_not_empty': (2, lambda w: _add(w.s1o / 'P3_08b_still_v07.png', b'png')),
    'p2_predecessor_log_changed': (2, lambda w: _add(w.log, b'edited\n')),
    'p2_exit_record_symlink_to_moved': (2, lambda w: moved_link(w.done)),
    'p2_predecessor_evidence_dir_symlink_to_moved': (2, lambda w: moved_link(w.evid, True)),
    'p2_ledger_active_reservation': (2, lambda w: w.snap.update(reservations={'x:unknown': dict(active=True)})),
    'p2_ledger_liability': (2, lambda w: w.snap.update(liability=1)),
}


def run_case(name, path, text):
    phase, mut = CASES[name]
    with tempfile.TemporaryDirectory() as td:
        root = Path(td).resolve()
        D = load_patched(path, text)
        import predecessor_check as P; P = importlib.reload(P)  # this directory's v02 module, fresh and unwrapped each case
        assert Path(P.__file__).resolve() == HERE / 'predecessor_check.py'
        w = World(root, P); w.bind(D)
        if mut: w.inject[phase] = mut
        os.environ[D.SUBMIT_ENV] = '1'
        try:
            with w.fake_modules():
                try: D.submit(); outcome = 'COMPLETED'
                except BrowserReached: outcome = 'BROWSER_REACHED'
                except P.PredecessorMismatch: outcome = 'PREDECESSOR_STOP'
                except BaseException as e: outcome = f'OTHER {e.__class__.__name__}: {e}'
        finally:
            os.environ.pop(D.SUBMIT_ENV, None)
        ev = w.events
        verifies = [e for e in ev if e[0] == 'verify']
        entered = any(e[0] == 'sync_playwright_enter' for e in ev)
        connected = any(e[0] == 'browser_connect' for e in ev)
        attempt_written = any(e[0] == 'write' and e[1] == 'P3_08b.attempt.json' for e in ev)
        checks = dict(all_verifies_lock_held=all(v[2] for v in verifies))
        if mut is None:
            i_v2 = ev.index(('verify', 'successor_attempt', True)); i_pw = ev.index(('sync_playwright_enter', True))
            checks.update(outcome_ok=outcome == 'BROWSER_REACHED', two_verifies=[v[1] for v in verifies] == ['fresh', 'successor_attempt'],
                          phase2_before_playwright=i_v2 < i_pw, same_lock_until_connect=('browser_connect', True) in ev and not any(e[0] == 'lock_release' for e in ev[i_v2:ev.index(('browser_connect', True))]),
                          attempt_after_phase1=ev.index(('write', 'P3_08b.attempt.json', False)) > ev.index(('verify_ok',)))
        else:
            checks.update(outcome_ok=outcome == 'PREDECESSOR_STOP', no_playwright=not entered, no_browser_connect=not connected,
                          stopped_in_expected_phase=len(verifies) == phase and verifies[-1][1] == ('fresh' if phase == 1 else 'successor_attempt'),
                          attempt_written=attempt_written == (phase == 2),
                          no_other_successor_writes=not any(e[0] == 'write' and e[1] != 'P3_08b.attempt.json' for e in ev))
        return dict(case=name, outcome=outcome, ok=all(checks.values()), checks=checks, events=ev)


def main():
    with tempfile.TemporaryDirectory() as td:
        path, text = patched_source(Path(td))
        results = [run_case(n, path, text) for n in CASES]
        patched_sha = hashlib.sha256(text.encode()).hexdigest()
    summary = dict(patched_driver_sha256=patched_sha, cases=len(results), passed=sum(r['ok'] for r in results),
                   committed_driver_sha256=hashlib.sha256((HERE / 'still_driver.py').read_bytes()).hexdigest())
    print(json.dumps(dict(summary=summary, results=results), indent=1, default=str))
    return 0 if summary['passed'] == summary['cases'] else 1


if __name__ == '__main__':
    sys.exit(main())
