#!/usr/bin/env python3
"""J6497 independent non-producer re-verification of HOS PR #1222 after J6496 (codex).

Pinned revised PR #1222 head: c798d69de1f46d7d95c9c415cf5e85d134d3062a (codex/J6476-controller).
Pinned prior reviewed head:   eeb89106ba9917d8916adc96ebc799349ea54988 (J6476 initial / J6478).
Pinned checkpoint commit:     fba6ee7c39818a45fbd15b3ec76536e72f79c252 (J6496 incomplete).
Pinned branch base:           941c3978147bfbc19dd4926961a39f1ad824ed9d (J6472 merge).
Pinned J5989 accepted head:   7c7677d4ca9370982d6d8affa1d60493528c6e36.

Synthetic local fixtures and read-only git objects only: zero NAS access, zero production
execution/copy, zero deletion, zero deployment, zero mount/hold/date change, zero spend.
"""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import tarfile
import tempfile
import time
from unittest.mock import patch

PR_HEAD = 'c798d69de1f46d7d95c9c415cf5e85d134d3062a'
PRIOR_HEAD = 'eeb89106ba9917d8916adc96ebc799349ea54988'
CHECKPOINT_COMMIT = 'fba6ee7c39818a45fbd15b3ec76536e72f79c252'
EXPECTED_BASE = '941c3978147bfbc19dd4926961a39f1ad824ed9d'
EXPECTED_J5989 = '7c7677d4ca9370982d6d8affa1d60493528c6e36'
HOS011_MANIFEST = '02_Video-Projects/011_Surgery-Before-Anaesthesia/11_Upload-Package/PACKAGE_MANIFEST.json'


def git_out(repo: Path, *args: str) -> bytes:
    return subprocess.check_output(['git', '-C', str(repo), *args])


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def make_fixture(prefix: str = 'J6476-fixture-') -> tuple[Path, dict]:
    root = Path(tempfile.mkdtemp(prefix=prefix, dir='/private/tmp'))
    (root / 'SYNTHETIC_ONLY').write_text('J6476 local fixture\n')
    for name in ('source', 'archive', 'evidence'):
        (root / name).mkdir()
    (root / 'source' / 'payload.txt').write_text('synthetic payload\n')
    (root / 'mount-token').write_text('fixture-mount-v1')
    cfg = dict(fixture=str(root), now='2026-12-20T02:00:00+00:00', budget=10, reserve=300)
    cfg['probes'] = {
        n: dict(
            exit=0, complete=True, clear=True, scope='whole-studio',
            at=cfg['now'], pagination_exhausted=True, all_references=True,
            quarantine_commit_map_origin=True, exact_file_only=True,
        )
        for n in ('ps', 'lsof', 'tmux', 'launchd', 'queue', 'prs', 'preservation', 'file_pins')
    }
    (root / 'probes.json').write_text(json.dumps(cfg['probes']))
    return root, cfg


def load_controller(sandbox: Path):
    j6476_dir = sandbox / 'jobs' / 'reviews' / 'J6476'
    sys.path.insert(0, str(j6476_dir))
    spec = importlib.util.spec_from_file_location('j6476_controller_j6497', str(j6476_dir / 'controller.py'))
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules['j6476_controller_j6497'] = mod
    spec.loader.exec_module(mod)
    return mod


def check_git_hashes_and_scope(repo: Path) -> dict:
    resolved_head = git_out(repo, 'rev-parse', PR_HEAD).decode().strip()
    resolved_prior = git_out(repo, 'rev-parse', PRIOR_HEAD).decode().strip()
    resolved_checkpoint = git_out(repo, 'rev-parse', CHECKPOINT_COMMIT).decode().strip()
    resolved_base = git_out(repo, 'rev-parse', EXPECTED_BASE).decode().strip()
    resolved_j5989 = git_out(repo, 'rev-parse', EXPECTED_J5989).decode().strip()
    resolved_main = git_out(repo, 'rev-parse', 'origin/main').decode().strip()

    p1 = git_out(repo, 'rev-parse', f'{PR_HEAD}^').decode().strip()
    p2 = git_out(repo, 'rev-parse', f'{PR_HEAD}^^').decode().strip()
    p3 = git_out(repo, 'rev-parse', f'{PR_HEAD}^^^').decode().strip()
    merge_base_main = git_out(repo, 'merge-base', 'origin/main', PR_HEAD).decode().strip()

    diff_files = git_out(repo, 'diff', '--name-only', f'{EXPECTED_BASE}..{PR_HEAD}').decode().splitlines()
    outside = [p for p in diff_files if not p.startswith('jobs/reviews/J6476/')]
    revision_diff_files = git_out(repo, 'diff', '--name-only', f'{PRIOR_HEAD}..{PR_HEAD}').decode().splitlines()

    unchanged_from_prior = {}
    for rel in ('jobs/reviews/J6476/AUDIT_PLAN.md', 'jobs/reviews/J6476/BINDINGS.json', 'jobs/reviews/J6476/PREFLIGHT_RESULTS.txt'):
        b_old = git_out(repo, 'show', f'{PRIOR_HEAD}:{rel}')
        b_new = git_out(repo, 'show', f'{PR_HEAD}:{rel}')
        unchanged_from_prior[rel] = (b_old == b_new)

    bindings_raw = git_out(repo, 'show', f'{PR_HEAD}:jobs/reviews/J6476/BINDINGS.json')
    bindings = json.loads(bindings_raw)
    binding_results = {}
    for rel, expected in bindings['files'].items():
        h_base = sha256_bytes(git_out(repo, 'show', f'{EXPECTED_BASE}:{rel}'))
        h_main = sha256_bytes(git_out(repo, 'show', f'origin/main:{rel}'))
        h_pr = sha256_bytes(git_out(repo, 'show', f'{PR_HEAD}:{rel}'))
        entry = {
            'expected': expected,
            'matches_base': h_base == expected,
            'matches_origin_main': h_main == expected,
            'matches_pr': h_pr == expected,
        }
        if rel.startswith('jobs/reviews/J5989/'):
            h_j5989 = sha256_bytes(git_out(repo, 'show', f'{EXPECTED_J5989}:{rel}'))
            entry['matches_j5989'] = h_j5989 == expected
        binding_results[rel] = entry

    art_raw = git_out(repo, 'show', f'{PR_HEAD}:jobs/reviews/J6476/ARTIFACT_HASHES.json')
    art = json.loads(art_raw)
    expected_non_self = sorted(
        p.removeprefix('jobs/reviews/J6476/')
        for p in diff_files
        if p != 'jobs/reviews/J6476/ARTIFACT_HASHES.json'
    )
    artifact_results = {}
    for name, expected in art.items():
        actual = sha256_bytes(git_out(repo, 'show', f'{PR_HEAD}:jobs/reviews/J6476/{name}'))
        artifact_results[name] = {'expected': expected, 'actual': actual, 'match': actual == expected}

    m_base = git_out(repo, 'show', f'{EXPECTED_BASE}:{HOS011_MANIFEST}')
    m_main = git_out(repo, 'show', f'origin/main:{HOS011_MANIFEST}')
    m_pr = git_out(repo, 'show', f'{PR_HEAD}:{HOS011_MANIFEST}')
    m_json = json.loads(m_base)
    ops_diff = git_out(repo, 'diff', '--name-only', f'{EXPECTED_BASE}..{PR_HEAD}', '--', '07_Content-Ops').decode().splitlines()

    patterns = {
        'private_ipv4': re.compile(r'\b(?:10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+)\b'),
        'dot_local': re.compile(r'\b[\w-]+\.local\b'),
        'smb_or_afp': re.compile(r'\b(?:smb|afp|nfs)://'),
        'users_home': re.compile(r'/Users/[A-Za-z0-9._-]+'),
        'real_email': re.compile(r'[A-Za-z0-9._%+-]+@(?!example\.invalid\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}'),
    }
    privacy_hits = {k: [] for k in patterns}
    for rel in diff_files:
        text = git_out(repo, 'show', f'{PR_HEAD}:{rel}').decode('utf-8', errors='replace')
        for k, pat in patterns.items():
            found = pat.findall(text)
            if found:
                privacy_hits[k].append({'file': rel, 'matches': found[:5]})

    r2 = json.loads(git_out(repo, 'show', f'{EXPECTED_BASE}:jobs/reviews/J4981/roots_r2.json'))
    ls = json.loads(git_out(repo, 'show', f'{EXPECTED_BASE}:jobs/reviews/J5926/local_status.json'))
    audit_md = git_out(repo, 'show', f'{PR_HEAD}:jobs/reviews/J6476/AUDIT_PLAN.md').decode()
    retained_expected = [(i, r['root'], s['worker_status']) for i, (r, s) in enumerate(zip(r2, ls), 1) if s['worker_status'] != 'moved']
    removed_expected = [(i, r['root'], s['worker_status']) for i, (r, s) in enumerate(zip(r2, ls), 1) if s['worker_status'] == 'moved']
    retained_in_doc = re.findall(r'^\| (\d+) \| `([^`]+)` \| ([^|]+) \|$', audit_md, re.M)
    removed_in_doc = re.findall(r'^\| (\d+) \| `([^`]+)` \|$', audit_md, re.M)

    return {
        'resolved_head': resolved_head,
        'resolved_prior_head': resolved_prior,
        'resolved_checkpoint': resolved_checkpoint,
        'resolved_base': resolved_base,
        'resolved_origin_main': resolved_main,
        'resolved_j5989': resolved_j5989,
        'commit_chain_exact': (p1 == resolved_checkpoint and p2 == resolved_prior and p3 == resolved_base),
        'merge_base_with_origin_main': merge_base_main,
        'pr_file_count': len(diff_files),
        'pr_files': diff_files,
        'revision_diff_files': revision_diff_files,
        'outside_j6476_files': outside,
        'unchanged_from_prior': unchanged_from_prior,
        'bindings_base_match': bindings['base'] == EXPECTED_BASE,
        'bindings_accepted_head_match': bindings['accepted_head'] == EXPECTED_J5989,
        'bindings_files': binding_results,
        'all_bindings_match': all(
            v['matches_base'] and v['matches_origin_main'] and v['matches_pr'] and v.get('matches_j5989', True)
            for v in binding_results.values()
        ),
        'artifact_hashes_complete_coverage': sorted(art.keys()) == expected_non_self,
        'artifact_hashes': artifact_results,
        'all_artifact_hashes_match': all(v['match'] for v in artifact_results.values()),
        'artifact_hashes_json_sha256': sha256_bytes(art_raw),
        'hos011_manifest_unchanged': (m_base == m_main == m_pr),
        'hos011_manifest_schedule': m_json.get('schedule'),
        'hos011_manifest_sha256': sha256_bytes(m_base),
        'content_ops_diff': ops_diff,
        'privacy_hits': privacy_hits,
        'privacy_clean': all(not v for v in privacy_hits.values()),
        'audit_plan_check': {
            'retained_count': len(retained_in_doc),
            'removed_count': len(removed_in_doc),
            'retained_exact_match': [(int(i), r, s.strip()) for i, r, s in retained_in_doc] == retained_expected,
            'removed_exact_match': [(int(i), r) for i, r in removed_in_doc] == [(i, r) for i, r, _ in removed_expected],
        },
    }


def extract_sandbox(repo: Path) -> Path:
    sandbox = Path(tempfile.mkdtemp(prefix='J6497-sandbox-', dir='/private/tmp'))
    paths = [
        'jobs/reviews/J6476',
        'jobs/reviews/J5989',
        'jobs/reviews/J4981',
        'jobs/reviews/J5926',
        'jobs/reviews/J6472',
    ]
    tar_bytes = git_out(repo, 'archive', '--format=tar', PR_HEAD, *paths)
    with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode='r:') as tf:
        tf.extractall(sandbox)
    return sandbox


def run_targeted_suites(sandbox: Path) -> dict:
    j6476 = sandbox / 'jobs' / 'reviews' / 'J6476'
    j5989 = sandbox / 'jobs' / 'reviews' / 'J5989'
    j4981 = sandbox / 'jobs' / 'reviews' / 'J4981'

    r_ctrl = subprocess.run(
        [sys.executable, '-m', 'unittest', 'test_controller.py', '-v'],
        cwd=j6476, capture_output=True, text=True,
    )
    r_j5989 = subprocess.run(
        [sys.executable, '-m', 'unittest', 'discover', '-s', '.', '-p', 'test_*.py', '-v'],
        cwd=j5989, capture_output=True, text=True,
    )
    r_pf = subprocess.run(
        [sys.executable, str(j4981 / 'r2_preflight.py'), 'selftest'],
        cwd=j4981, capture_output=True, text=True,
    )

    def ran_count(txt: str) -> int | None:
        m = re.search(r'Ran (\d+) tests', txt)
        return int(m.group(1)) if m else None

    return {
        'controller_tests': {
            'returncode': r_ctrl.returncode,
            'ran': ran_count(r_ctrl.stderr + r_ctrl.stdout),
            'ok': r_ctrl.returncode == 0 and 'OK' in (r_ctrl.stderr + r_ctrl.stdout),
        },
        'accepted_j5989_tests': {
            'returncode': r_j5989.returncode,
            'ran': ran_count(r_j5989.stderr + r_j5989.stdout),
            'ok': r_j5989.returncode == 0 and 'OK' in (r_j5989.stderr + r_j5989.stdout),
        },
        'j4981_preflight_selftest': {
            'returncode': r_pf.returncode,
            'last_line': (r_pf.stdout.strip().splitlines() or [''])[-1],
            'ok': r_pf.returncode == 0 and '"failed": []' in r_pf.stdout,
        },
    }


def pid_alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False


def verify_f1_to_f5(c) -> dict:
    out = {}

    # === F1: hung-copy enters kernel.prepare_copy() and copy_once(); descendant killed ===
    root1, cfg1 = make_fixture()
    cfg1.update(budget=0.6, fault='hung-copy')
    killpg_calls_f1 = []
    real_killpg = os.killpg
    def track_killpg_f1(pgid, sig):
        killpg_calls_f1.append((pgid, int(sig)))
        return real_killpg(pgid, sig)
    with patch.object(c.os, 'killpg', side_effect=track_killpg_f1):
        res1 = c.supervise(cfg1)
    hc_meta = json.loads((root1 / 'evidence' / 'hung-copy.json').read_text())
    term1 = json.loads((root1 / 'evidence' / 'TERMINAL.json').read_text())
    time.sleep(0.05)
    dest1 = root1 / 'archive' / '2026-12-20' / 'J5296-stale-readers-r2' / 'fixture-row'
    dest1_files = sorted(p.name for p in dest1.iterdir()) if dest1.exists() else None

    # Direct in-process proof that fault='hung-copy' invokes copy_once passed to kernel.prepare_copy
    root1b, cfg1b = make_fixture()
    cfg1b.update(budget=10, fault='hung-copy')
    f1_spy = {}
    orig_prep = c.kernel.prepare_copy
    def spy_prep_f1(row, dest, archive, hooks, **kw):
        f1_spy['entered_prepare_copy'] = True
        f1_spy['has_copy_once'] = callable(kw.get('copy_once'))
        def intercepted_copy_once(r, d, t):
            f1_spy['copy_once_called_from_prepare_copy'] = True
            f1_spy['copy_once_budget_arg'] = t
            raise c.Stop('intercepted inside prepare_copy copy_once')
        kw['copy_once'] = intercepted_copy_once
        return orig_prep(row, dest, archive, hooks, **kw)
    with patch.object(c.kernel, 'prepare_copy', side_effect=spy_prep_f1):
        try:
            c.worker(cfg1b)
        except c.Stop as exc:
            f1_spy['stop_msg'] = str(exc)

    # Also verify hung-verification still enters verify after copy + SHA256SUMS.txt
    root1v, cfg1v = make_fixture()
    cfg1v.update(budget=0.6, fault='hung-verification')
    res1v = c.supervise(cfg1v)
    dest1v = root1v / 'archive' / '2026-12-20' / 'J5296-stale-readers-r2' / 'fixture-row'
    dest1v_files = sorted(p.name for p in dest1v.iterdir()) if dest1v.exists() else None

    out['F1_hung_copy_through_prepare_copy'] = {
        'supervise_return': res1,
        'terminal_status': term1['status'],
        'terminal_error': term1.get('error'),
        'hung_copy_receipt': hc_meta,
        'entered_prepare_copy_flag': hc_meta.get('entered_prepare_copy') is True,
        'worker_alive_after_stop': pid_alive(hc_meta['worker']),
        'descendant_alive_after_stop': pid_alive(hc_meta['descendant']),
        'killpg_call_count': len(killpg_calls_f1),
        'dest_files_on_hung_copy': dest1_files,
        'no_sums_on_hung_copy': dest1_files == [],
        'no_worker_result': not (root1 / 'evidence' / 'worker-result.json').exists(),
        'in_process_prepare_copy_spy': f1_spy,
        'hung_verification_return': res1v,
        'hung_verification_dest_files': dest1v_files,
    }

    # === F2: post-exit cutoff (300s & 600s), clock(elapsed) in probes, and anchored lease ===
    f2 = {}
    for label, res_s, jump_h, jump_m in [
        ('cutoff_0555_r300', 300, 5, 55),
        ('cutoff_0550_r600', 600, 5, 50),
    ]:
        r2f, cfg2 = make_fixture()
        cfg2['reserve'] = res_s
        def make_wall(root_ref, cfg_ref, h, m):
            def wall(elapsed):
                if (root_ref / 'evidence' / 'worker-result.json').exists():
                    return c.utc(cfg_ref).replace(hour=h, minute=m, second=0)
                return c.utc(cfg_ref, elapsed)
            return wall
        kcalls = []
        with patch.object(c.os, 'killpg', side_effect=lambda *a: kcalls.append(a)):
            ret = c.supervise(cfg2, wall_now=make_wall(r2f, cfg2, jump_h, jump_m))
        term = json.loads((r2f / 'evidence' / 'TERMINAL.json').read_text())
        f2[label] = {
            'return': ret,
            'error': term.get('error'),
            'killpg_calls': len(kcalls),
        }

    # Post-exit clock(elapsed) used for probes(): jump clock +31s on exit (still inside window 02:00:31)
    r2c, cfg2c = make_fixture()
    def wall_plus_31s_on_exit(elapsed):
        if (r2c / 'evidence' / 'worker-result.json').exists():
            return c.utc(cfg2c, 31)
        return c.utc(cfg2c, elapsed)
    ret_31 = c.supervise(cfg2c, wall_now=wall_plus_31s_on_exit)
    term_31 = json.loads((r2c / 'evidence' / 'TERMINAL.json').read_text())
    f2['post_exit_probes_uses_clock_elapsed'] = {
        'return': ret_31,
        'error': term_31.get('error'),
    }

    # Post-exit lease replacement
    r2l, cfg2l = make_fixture()
    class ExitedZero:
        returncode = 0
        def poll(self): return 0
    def launch_replace_lease(*a, **kw):
        (r2l / 'evidence' / 'worker-result.json').write_text(json.dumps(dict(status='synthetic_verified_only')))
        (c.CONTROL / c.LEASE).rename(r2l / 'swapped-lease')
        (c.CONTROL / c.LEASE).touch()
        return ExitedZero()
    with patch.object(c.subprocess, 'Popen', side_effect=launch_replace_lease), \
         patch.object(c, 'kill_group') as mock_kg:
        ret_l = c.supervise(cfg2l)
        kg_called = mock_kg.called
    term_l = json.loads((r2l / 'evidence' / 'TERMINAL.json').read_text())
    f2['post_exit_lease_replaced'] = {
        'return': ret_l,
        'error': term_l.get('error'),
        'kill_group_called': kg_called,
    }
    out['F2_post_exit_cutoff_lease_clock'] = f2

    # === F3: no double kill_group, no signal after reap, TimeoutExpired lease+diagnostics, worker stderr ===
    f3 = {}
    # 3a: normal success -> 0 killpg calls
    r3a, cfg3a = make_fixture()
    k3a = []
    with patch.object(c.os, 'killpg', side_effect=lambda *a: (k3a.append(a), real_killpg(*a))[1]):
        ret3a = c.supervise(cfg3a)
    f3['normal_success'] = {'return': ret3a, 'killpg_calls': len(k3a)}

    # 3b: nonzero worker exit (literal ._) -> 0 killpg calls + worker-stderr preserved + TERMINAL error
    r3b, cfg3b = make_fixture()
    (r3b / 'source' / '._').write_text('x')
    k3b = []
    with patch.object(c.os, 'killpg', side_effect=lambda *a: (k3b.append(a), real_killpg(*a))[1]):
        ret3b = c.supervise(cfg3b)
    term3b = json.loads((r3b / 'evidence' / 'TERMINAL.json').read_text())
    stderr3b = (r3b / 'evidence' / 'worker-stderr.txt').read_text()
    f3['nonzero_worker_exit'] = {
        'return': ret3b,
        'killpg_calls': len(k3b),
        'terminal_error': term3b.get('error'),
        'stderr_contains_dotunderscore': 'literal dotunderscore' in stderr3b,
    }

    # 3c: TimeoutExpired on kill_group wait -> 1 killpg call, diagnostics+causes recorded, lease released
    r3c, cfg3c = make_fixture()
    cfg3c['budget'] = 0.02
    class MockHung:
        pid = 99999998
        returncode = None
        def poll(self): return None
        def wait(self, timeout): raise subprocess.TimeoutExpired('synthetic', timeout)
    k3c = []
    with patch.object(c.subprocess, 'Popen', return_value=MockHung()), \
         patch.object(c.os, 'killpg', side_effect=lambda *a: k3c.append(a)):
        ret3c = c.supervise(cfg3c)
    term3c = json.loads((r3c / 'evidence' / 'TERMINAL.json').read_text())
    with c.pp.Anchor(str(c.CONTROL)) as a, c.pp.lease(a, c.LEASE):
        reacquired = True
    f3['timeout_expired_in_kill_group'] = {
        'return': ret3c,
        'killpg_calls': len(k3c),
        'terminal_error': term3c.get('error'),
        'terminal_causes': term3c.get('causes'),
        'lease_released_per_j6496': reacquired,
        'worker_stderr_exists': (r3c / 'evidence' / 'worker-stderr.txt').exists(),
    }
    out['F3_kill_group_timeout_diagnostics'] = f3

    # === F4: live probes.json re-open, no static fallback, strict UTC/naive/missing/future Stop, 30s freshness ===
    f4 = {}
    r4, cfg4 = make_fixture()
    # Missing probes.json must fail closed despite cfg4['probes'] existing in dict
    (r4 / 'probes.json').rename(r4 / 'moved-probes.json')
    try:
        c.probes(cfg4, c.utc(cfg4))
        f4['missing_probes_file'] = 'UNEXPECTED_PASS'
    except Exception as exc:
        f4['missing_probes_file'] = f'{type(exc).__name__}: {exc}'
    (r4 / 'moved-probes.json').rename(r4 / 'probes.json')

    # Live mutation on disk detected on next call
    c.probes(cfg4, c.utc(cfg4))
    mutated = copy.deepcopy(cfg4['probes'])
    mutated['queue']['clear'] = False
    (r4 / 'probes.json').write_text(json.dumps(mutated))
    try:
        c.probes(cfg4, c.utc(cfg4))
        f4['live_disk_mutation'] = 'UNEXPECTED_PASS'
    except Exception as exc:
        f4['live_disk_mutation'] = f'{type(exc).__name__}: {exc}'

    # Timestamp edge cases -> all must raise Stop (never TypeError/ValueError/KeyError)
    ts_cases = {
        'non_utc_offset': '2026-12-20T03:00:00+01:00',
        'naive_datetime': '2026-12-20T02:00:00',
        'date_only': '2026-12-20',
        'future_1s': '2026-12-20T02:00:01+00:00',
        'stale_31s': '2026-12-20T01:59:29+00:00',
        'none_val': None,
        'garbage_str': 'not-a-timestamp',
    }
    ts_results = {}
    for k, stamp in ts_cases.items():
        d = copy.deepcopy(cfg4['probes'])
        d['ps']['at'] = stamp
        try:
            c.probes(cfg4, c.utc(cfg4), lambda _: d)
            ts_results[k] = 'UNEXPECTED_PASS'
        except Exception as exc:
            ts_results[k] = {'exc_type': type(exc).__name__, 'is_stop': isinstance(exc, c.Stop), 'msg': str(exc)}
    # Missing 'at' key
    d_miss = copy.deepcopy(cfg4['probes'])
    d_miss['ps'].pop('at')
    try:
        c.probes(cfg4, c.utc(cfg4), lambda _: d_miss)
        ts_results['missing_key'] = 'UNEXPECTED_PASS'
    except Exception as exc:
        ts_results['missing_key'] = {'exc_type': type(exc).__name__, 'is_stop': isinstance(exc, c.Stop), 'msg': str(exc)}
    f4['timestamp_cases'] = ts_results

    # Refreshed probes at elapsed 31s with budget=120 passes
    cfg4_long = copy.deepcopy(cfg4)
    cfg4_long['budget'] = 120
    now_31 = c.utc(cfg4_long, 31)
    for p in cfg4_long['probes'].values():
        p['at'] = now_31.isoformat()
    (r4 / 'probes.json').write_text(json.dumps(cfg4_long['probes']))
    c.admission(cfg4_long)
    c.probes(cfg4_long, now_31)
    f4['refreshed_at_31s_with_120s_budget_passes'] = True
    f4['freshness_documented_in_code'] = 'evidence freshness' in (c.fixture_probes.__doc__ or '').lower()
    out['F4_live_probes_utc_freshness'] = f4

    # === F5: reserve & budget wired to kernel.prepare_copy + window/preservation fail-closed callbacks ===
    f5 = {}
    r5, cfg5 = make_fixture()
    cfg5.update(budget=120, reserve=600)
    captured5 = {}
    def spy_prep_f5(row, dest, archive, hooks, **kw):
        captured5['timeout'] = kw.get('timeout')
        captured5['latest_start_s'] = kw.get('latest_start_s')
        captured5['row_budget'] = kw.get('row_budget')
        captured5['window_ok_in_window'] = hooks['window']() is True
        # Test window enforces reserve=600 (05:50:00 -> Stop)
        orig_utc = c.utc
        with patch.object(c, 'utc', return_value=orig_utc(cfg5).replace(hour=5, minute=50)):
            try:
                hooks['window']()
                captured5['window_at_0550_r600'] = 'UNEXPECTED_PASS'
            except Exception as exc:
                captured5['window_at_0550_r600'] = f'{type(exc).__name__}: {exc}'
        # Test preservation checks live probes.json for both preservation & file_pins
        captured5['preservation_clear_returns_empty'] = hooks['preservation'](row, row['root']) == []
        for probe_name, field in [
            ('preservation', 'quarantine_commit_map_origin'),
            ('preservation', 'clear'),
            ('file_pins', 'exact_file_only'),
            ('file_pins', 'clear'),
        ]:
            bad = copy.deepcopy(cfg5['probes'])
            bad[probe_name][field] = False
            (r5 / 'probes.json').write_text(json.dumps(bad))
            try:
                hooks['preservation'](row, row['root'])
                captured5[f'pres_{probe_name}_{field}_false'] = 'UNEXPECTED_PASS'
            except Exception as exc:
                captured5[f'pres_{probe_name}_{field}_false'] = f'{type(exc).__name__}: {exc}'
        (r5 / 'probes.json').write_text(json.dumps(cfg5['probes']))
        return orig_prep(row, dest, archive, hooks, **kw)
    with patch.object(c.kernel, 'prepare_copy', side_effect=spy_prep_f5):
        c.worker(cfg5)
    f5['budget_120_reserve_600'] = captured5
    f5['worker_result_created'] = (r5 / 'evidence' / 'worker-result.json').exists()
    out['F5_reserve_budget_and_callbacks'] = f5

    # === Standing invariants: sub/._, retry blocked, no import side effects ===
    r_sub, cfg_sub = make_fixture()
    (r_sub / 'source' / 'sub').mkdir()
    (r_sub / 'source' / 'sub' / '._').write_text('literal')
    res_sub = c.supervise(cfg_sub)
    stderr_sub = (r_sub / 'evidence' / 'worker-stderr.txt').read_text()
    try:
        c.supervise(cfg_sub)
        retry_err = 'UNEXPECTED_PASS'
    except Exception as exc:
        retry_err = f'{type(exc).__name__}: {exc}'
    out['standing_invariants'] = {
        'sub_dotunderscore_return': res_sub,
        'sub_dotunderscore_archive_empty': not list((r_sub / 'archive').iterdir()),
        'sub_dotunderscore_stderr_exact': 'literal dotunderscore STOP before copy' in stderr_sub,
        'retry_blocked_by_stop_json': retry_err,
    }
    return out


def main() -> int:
    repo = Path(__file__).resolve().parents[3]
    git_res = check_git_hashes_and_scope(repo)
    sandbox = extract_sandbox(repo)
    suites = run_targeted_suites(sandbox)
    ctrl = load_controller(sandbox)
    probes = verify_f1_to_f5(ctrl)

    result = {
        'review_job': 'J6497',
        'reviewed_pr': 1222,
        'reviewer': 'gemini',
        'git_hashes_and_scope': git_res,
        'targeted_suites': suites,
        'f1_to_f5_verification': probes,
    }
    out_path = Path(__file__).resolve().parent / 'VERIFICATION_RESULTS.json'
    out_path.write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
