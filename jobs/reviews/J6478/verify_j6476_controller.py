#!/usr/bin/env python3
"""J6478 independent non-producer safeguards review of HOS PR #1222 (J6476 controller).

Pinned producer head: eeb89106ba9917d8916adc96ebc799349ea54988 (branch codex/J6476-controller).
Pinned base / J6472 merge: 941c3978147bfbc19dd4926961a39f1ad824ed9d.
Pinned J5989 accepted head: 7c7677d4ca9370982d6d8affa1d60493528c6e36.

Synthetic local fixtures and read-only git objects only: zero NAS access, zero production
execution/copy, zero deletion, zero deployment, zero mount/hold/date change, zero spend.
"""
from __future__ import annotations

import copy
import datetime as dt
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

PR_HEAD = 'eeb89106ba9917d8916adc96ebc799349ea54988'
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
    return root, cfg


def load_controller(sandbox: Path):
    j6476_dir = sandbox / 'jobs' / 'reviews' / 'J6476'
    sys.path.insert(0, str(j6476_dir))
    spec = importlib.util.spec_from_file_location('j6476_controller', str(j6476_dir / 'controller.py'))
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules['j6476_controller'] = mod
    spec.loader.exec_module(mod)
    return mod


def check_git_and_hashes(repo: Path) -> dict:
    resolved_head = git_out(repo, 'rev-parse', PR_HEAD).decode().strip()
    resolved_base = git_out(repo, 'rev-parse', EXPECTED_BASE).decode().strip()
    resolved_j5989 = git_out(repo, 'rev-parse', EXPECTED_J5989).decode().strip()
    parent = git_out(repo, 'rev-parse', f'{PR_HEAD}^').decode().strip()
    merge_base = git_out(repo, 'merge-base', EXPECTED_BASE, PR_HEAD).decode().strip()

    diff_files = git_out(repo, 'diff', '--name-only', f'{EXPECTED_BASE}..{PR_HEAD}').decode().splitlines()
    outside = [p for p in diff_files if not p.startswith('jobs/reviews/J6476/')]

    bindings_raw = git_out(repo, 'show', f'{PR_HEAD}:jobs/reviews/J6476/BINDINGS.json')
    bindings = json.loads(bindings_raw)
    binding_results = {}
    for rel, expected in bindings['files'].items():
        h_base = sha256_bytes(git_out(repo, 'show', f'{EXPECTED_BASE}:{rel}'))
        h_pr = sha256_bytes(git_out(repo, 'show', f'{PR_HEAD}:{rel}'))
        entry = {
            'expected': expected,
            'matches_base': h_base == expected,
            'matches_pr': h_pr == expected,
        }
        if rel.startswith('jobs/reviews/J5989/'):
            h_j5989 = sha256_bytes(git_out(repo, 'show', f'{EXPECTED_J5989}:{rel}'))
            entry['matches_j5989'] = h_j5989 == expected
        binding_results[rel] = entry

    art_raw = git_out(repo, 'show', f'{PR_HEAD}:jobs/reviews/J6476/ARTIFACT_HASHES.json')
    art = json.loads(art_raw)
    artifact_results = {}
    for name, expected in art.items():
        actual = sha256_bytes(git_out(repo, 'show', f'{PR_HEAD}:jobs/reviews/J6476/{name}'))
        artifact_results[name] = {'expected': expected, 'actual': actual, 'match': actual == expected}

    # Check HOS 011 manifest unchanged
    m_base = git_out(repo, 'show', f'{EXPECTED_BASE}:{HOS011_MANIFEST}')
    m_pr = git_out(repo, 'show', f'{PR_HEAD}:{HOS011_MANIFEST}')
    m_json = json.loads(m_base)
    ops_diff = git_out(repo, 'diff', '--name-only', f'{EXPECTED_BASE}..{PR_HEAD}', '--', '07_Content-Ops').decode().splitlines()

    # Privacy scan across all 10 PR files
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

    # Audit plan 13/4 partition vs roots_r2.json and local_status.json
    r2 = json.loads(git_out(repo, 'show', f'{EXPECTED_BASE}:jobs/reviews/J4981/roots_r2.json'))
    ls = json.loads(git_out(repo, 'show', f'{EXPECTED_BASE}:jobs/reviews/J5926/local_status.json'))
    audit_md = git_out(repo, 'show', f'{PR_HEAD}:jobs/reviews/J6476/AUDIT_PLAN.md').decode()
    retained_expected = [(i, r['root'], s['worker_status']) for i, (r, s) in enumerate(zip(r2, ls), 1) if s['worker_status'] != 'moved']
    removed_expected = [(i, r['root'], s['worker_status']) for i, (r, s) in enumerate(zip(r2, ls), 1) if s['worker_status'] == 'moved']
    retained_in_doc = re.findall(r'^\| (\d+) \| `([^`]+)` \| ([^|]+) \|$', audit_md, re.M)
    removed_in_doc = re.findall(r'^\| (\d+) \| `([^`]+)` \|$', audit_md, re.M)
    collisions = [i for i, r in enumerate(r2, 1) if r.get('metadata_collision')]
    file_only_rows = [i for i, r in enumerate(r2, 1) if r.get('file_only')]

    return {
        'resolved_head': resolved_head,
        'resolved_base': resolved_base,
        'resolved_j5989': resolved_j5989,
        'head_parent': parent,
        'merge_base': merge_base,
        'pr_file_count': len(diff_files),
        'pr_files': diff_files,
        'outside_j6476_files': outside,
        'bindings_base_match': bindings['base'] == EXPECTED_BASE,
        'bindings_accepted_head_match': bindings['accepted_head'] == EXPECTED_J5989,
        'bindings_files': binding_results,
        'all_bindings_match': all(
            v['matches_base'] and v['matches_pr'] and (v.get('matches_j5989', True))
            for v in binding_results.values()
        ),
        'artifact_hashes': artifact_results,
        'all_artifact_hashes_match': all(v['match'] for v in artifact_results.values()),
        'artifact_hashes_json_sha256': sha256_bytes(art_raw),
        'hos011_manifest_unchanged': m_base == m_pr,
        'hos011_manifest_schedule': m_json.get('schedule'),
        'hos011_manifest_sha256': sha256_bytes(m_base),
        'content_ops_diff': ops_diff,
        'privacy_hits': privacy_hits,
        'audit_plan_check': {
            'roots_r2_count': len(r2),
            'local_status_count': len(ls),
            'retained_count_doc': len(retained_in_doc),
            'removed_count_doc': len(removed_in_doc),
            'retained_exact_match': [(int(i), r, s.strip()) for i, r, s in retained_in_doc] == retained_expected,
            'removed_exact_match': [(int(i), r) for i, r in removed_in_doc] == [(i, r) for i, r, _ in removed_expected],
            'metadata_collision_rows': collisions,
            'file_only_rows': file_only_rows,
        },
    }


def extract_sandbox(repo: Path) -> Path:
    sandbox = Path(tempfile.mkdtemp(prefix='J6478-sandbox-', dir='/private/tmp'))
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


def run_adversarial_probes(c) -> dict:
    out = {}

    # Probe A: hung-copy phase coverage + descendant death verification
    root_hc, cfg_hc = make_fixture()
    cfg_hc.update(budget=0.8, fault='hung-copy')
    res_hc = c.supervise(cfg_hc)
    hc_meta = json.loads((root_hc / 'evidence' / 'hung-copy.json').read_text())
    desc_pid = hc_meta['descendant']
    # Wait briefly for kernel reap of descendant
    time.sleep(0.05)
    try:
        os.kill(desc_pid, 0)
        desc_alive = True
    except ProcessLookupError:
        desc_alive = False
    hc_dest = root_hc / 'archive' / '2026-12-20' / 'J5296-stale-readers-r2' / 'fixture-row'
    hc_dest_files = sorted(p.name for p in hc_dest.iterdir()) if hc_dest.exists() else None

    root_hv, cfg_hv = make_fixture()
    cfg_hv.update(budget=0.8, fault='hung-verification')
    res_hv = c.supervise(cfg_hv)
    hv_dest = root_hv / 'archive' / '2026-12-20' / 'J5296-stale-readers-r2' / 'fixture-row'
    hv_dest_files = sorted(p.name for p in hv_dest.iterdir()) if hv_dest.exists() else None

    out['probe_A_hung_phase_coverage'] = {
        'hung_copy_result': res_hc,
        'hung_copy_dest_files': hc_dest_files,
        'hung_copy_entered_prepare_copy': bool(hc_dest_files),
        'hung_copy_descendant_pid_alive_after_stop': desc_alive,
        'hung_verification_result': res_hv,
        'hung_verification_dest_files': hv_dest_files,
        'hung_verification_entered_verify_after_copy_and_sums': hv_dest_files == ['SHA256SUMS.txt', 'payload.txt'],
    }

    # Probe B: post-exit 05:55 wall-clock cutoff bypass
    root_b, cfg_b = make_fixture()
    def wall_jump_on_finish(elapsed):
        if (root_b / 'evidence' / 'worker-result.json').exists():
            return c.utc(cfg_b).replace(hour=5, minute=55, second=0)
        return c.utc(cfg_b, elapsed)
    res_b = c.supervise(cfg_b, wall_now=wall_jump_on_finish)
    term_b = json.loads((root_b / 'evidence' / 'TERMINAL.json').read_text())
    out['probe_B_post_exit_0555_bypass'] = {
        'supervise_return': res_b,
        'terminal_status': term_b['status'],
        'accepted_despite_wall_clock_at_0555_on_exit': res_b == 'synthetic_verified_only',
    }

    # Probe C: double kill_group(process) after process.wait() reap
    root_c, cfg_c = make_fixture()
    killpg_calls = []
    real_killpg = os.killpg
    def track_killpg(pgid, sig):
        killpg_calls.append((pgid, int(sig)))
        return real_killpg(pgid, sig)
    with patch.object(c.os, 'killpg', side_effect=track_killpg):
        res_c = c.supervise(cfg_c)
    out['probe_C_double_kill_group_after_reap'] = {
        'supervise_return': res_c,
        'killpg_call_count': len(killpg_calls),
        'same_pgid_killed_twice': len(killpg_calls) == 2 and killpg_calls[0][0] == killpg_calls[1][0],
    }

    # Probe D: TimeoutExpired in kill_group swallowed -> lease released while worker un-reaped, no reason in TERMINAL.json
    root_d, cfg_d = make_fixture()
    cfg_d['budget'] = 0.4
    cfg_d['fault'] = 'hung-copy'
    orig_kill_group = c.kill_group
    raised_once = []
    def flaky_kill_group(proc):
        # Cleanly kill actual subprocess first so we don't leak a real orphan, then simulate D-state TimeoutExpired
        orig_kill_group(proc)
        if not raised_once:
            raised_once.append(True)
            raise subprocess.TimeoutExpired(cmd='worker', timeout=5)
    with patch.object(c, 'kill_group', side_effect=flaky_kill_group):
        res_d = c.supervise(cfg_d)
    term_d = json.loads((root_d / 'evidence' / 'TERMINAL.json').read_text())
    # Verify lease is released immediately after supervise() returns
    with c.pp.Anchor(str(c.CONTROL)) as a, c.pp.lease(a, c.LEASE):
        lease_reacquired = True
    out['probe_D_timeout_expired_releases_lease_and_swallows_reason'] = {
        'supervise_return': res_d,
        'terminal_json': term_d,
        'has_diagnostic_reason': any(k in term_d for k in ('reason', 'error', 'exception')),
        'lease_released_despite_kill_timeout': lease_reacquired,
    }

    # Probe E: probes() non-UTC aware timestamp, naive timestamp, future timestamp, and >30s static staleness
    _, cfg_e = make_fixture()
    # Non-UTC offset representing same instant (+01:00 -> 03:00)
    cfg_e_tz = copy.deepcopy(cfg_e)
    cfg_e_tz['probes']['ps']['at'] = '2026-12-20T03:00:00+01:00'
    try:
        c.probes(cfg_e_tz, c.utc(cfg_e_tz))
        non_utc_accepted = True
        non_utc_err = None
    except Exception as exc:
        non_utc_accepted = False
        non_utc_err = f'{type(exc).__name__}: {exc}'

    cfg_e_naive = copy.deepcopy(cfg_e)
    cfg_e_naive['probes']['ps']['at'] = '2026-12-20T02:00:00'
    try:
        c.probes(cfg_e_naive, c.utc(cfg_e_naive))
        naive_err = None
    except Exception as exc:
        naive_err = f'{type(exc).__name__}: {exc}'

    cfg_e_future = copy.deepcopy(cfg_e)
    cfg_e_future['probes']['ps']['at'] = '2026-12-20T02:00:05+00:00'
    try:
        c.probes(cfg_e_future, c.utc(cfg_e_future))
        future_err = None
    except Exception as exc:
        future_err = f'{type(exc).__name__}: {exc}'

    try:
        c.probes(cfg_e, c.utc(cfg_e, elapsed=31))
        stale_31s_err = None
    except Exception as exc:
        stale_31s_err = f'{type(exc).__name__}: {exc}'

    out['probe_E_probes_clock_and_static_limits'] = {
        'non_utc_offset_accepted': non_utc_accepted,
        'non_utc_err': non_utc_err,
        'naive_at_exception': naive_err,
        'future_at_exception': future_err,
        'static_probes_fail_at_elapsed_31s': stale_31s_err,
    }

    # Probe F: reserve/budget disconnect into kernel.prepare_copy + larger-reserve admission
    root_f, cfg_f = make_fixture()
    cfg_f.update(budget=120, reserve=600)
    captured = {}
    orig_prep = c.kernel.prepare_copy
    def spy_prep(*args, **kwargs):
        captured['timeout'] = kwargs.get('timeout')
        captured['latest_start_s'] = kwargs.get('latest_start_s')
        captured['row_budget'] = kwargs.get('row_budget')
        probes_arg = args[3]
        captured['window_stub_returns_true'] = probes_arg['window']() is True
        captured['preservation_stub_returns_empty'] = probes_arg['preservation'](None, None) == []
        return orig_prep(*args, **kwargs)
    with patch.object(c.kernel, 'prepare_copy', side_effect=spy_prep):
        c.worker(cfg_f)

    # Check admission at 05:54:55 (budget=10, reserve=300) and 05:49:55 (budget=10, reserve=600)
    adm_checks = {}
    for label, now_s, res_s in [
        ('05:54:55_r300_b10', '2026-12-20T05:54:55+00:00', 300),
        ('05:49:55_r600_b10', '2026-12-20T05:49:55+00:00', 600),
        ('05:49:50_r600_b10', '2026-12-20T05:49:50+00:00', 600),
    ]:
        try:
            val = c.admission(dict(cfg_f, now=now_s, budget=10, reserve=res_s))
            adm_checks[label] = {'admitted': True, 'allowed': val}
        except c.Stop as exc:
            adm_checks[label] = {'admitted': False, 'error': str(exc)}
    out['probe_F_reserve_timeout_disconnect'] = {
        'config_budget': 120,
        'config_reserve': 600,
        'prepare_copy_received': captured,
        'admission_boundary_checks': adm_checks,
    }

    # Probe G: literal sub/._ and root ._ fail closed with exact Stop message before copy
    g_results = {}
    for case_name, rel_path in [('subdir_literal_dotunderscore', 'sub/._'), ('root_literal_dotunderscore', '._')]:
        root_g, cfg_g = make_fixture()
        target = root_g / 'source' / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text('literal dotunderscore payload\n')
        try:
            c.worker(cfg_g)
            g_results[case_name] = {'stopped': False, 'archive_entries': [p.name for p in (root_g / 'archive').iterdir()]}
        except c.Stop as exc:
            g_results[case_name] = {
                'stopped': True,
                'exact_message': str(exc),
                'archive_empty': not list((root_g / 'archive').iterdir()),
            }
    out['probe_G_literal_dotunderscore'] = g_results

    # Probe H: direct --synthetic-worker CLI bypasses STOP.json and held studio lease
    root_h, cfg_h = make_fixture()
    (root_h / 'evidence' / 'config.json').write_text(json.dumps(cfg_h, sort_keys=True) + '\n')
    c.CONTROL.mkdir(mode=0o700, exist_ok=True)
    with c.pp.Anchor(str(c.CONTROL)) as a, c.pp.lease(a, c.LEASE):
        r_direct = subprocess.run(
            [sys.executable, str(Path(c.__file__)), '--synthetic-worker', str(root_h / 'evidence' / 'config.json')],
            capture_output=True, text=True,
        )
    out['probe_H_direct_worker_cli_bypass'] = {
        'returncode': r_direct.returncode,
        'stop_json_existed': (root_h / 'evidence' / 'STOP.json').exists(),
        'worker_result_written_while_lease_held_by_other': (root_h / 'evidence' / 'worker-result.json').exists(),
    }

    # Probe I: pre-existing TERMINAL.json without STOP.json
    root_i, cfg_i = make_fixture()
    (root_i / 'evidence' / 'TERMINAL.json').write_text('{"status": "STOP"}\n')
    try:
        res_i = c.supervise(cfg_i)
        err_i = None
    except Exception as exc:
        res_i = None
        err_i = f'{type(exc).__name__}: {exc}'
    out['probe_I_preexisting_terminal_without_stop'] = {
        'supervise_return': res_i,
        'unhandled_exception': err_i,
        'archive_mutated_before_failure': bool(list((root_i / 'archive').iterdir())),
        'worker_result_written_before_failure': (root_i / 'evidence' / 'worker-result.json').exists(),
    }

    # Probe J: shared archive date sibling stops, worker-side mount change stops, symlink rejected
    root_j1, cfg_j1 = make_fixture()
    (root_j1 / 'archive' / '2026-12-19').mkdir()
    res_j1 = c.supervise(cfg_j1)
    j1_preserved = (root_j1 / 'archive' / '2026-12-19').exists()

    root_j2, cfg_j2 = make_fixture()
    orig_create_edge = c.create_edge
    def mutate_mount_after_edge0(*args):
        res = orig_create_edge(*args)
        if args[3] == 0:
            (root_j2 / 'mount-token').write_text('fixture-mount-v2')
        return res
    try:
        with patch.object(c, 'create_edge', side_effect=mutate_mount_after_edge0):
            c.worker(cfg_j2)
        j2_err = None
    except c.Stop as exc:
        j2_err = str(exc)

    root_j3, cfg_j3 = make_fixture()
    os.symlink('payload.txt', root_j3 / 'source' / 'link.txt')
    try:
        c.worker(cfg_j3)
        j3_err = None
    except c.Stop as exc:
        j3_err = str(exc)

    out['probe_J_shared_archive_worker_mount_and_symlink'] = {
        'shared_archive_sibling_result': res_j1,
        'unrelated_sibling_preserved': j1_preserved,
        'worker_side_mount_change_stop': j2_err,
        'symlink_in_fixture_copier_stop': j3_err,
    }

    return out


def main() -> int:
    repo = Path(__file__).resolve().parents[3]
    git_info = check_git_and_hashes(repo)
    sandbox = extract_sandbox(repo)
    suites = run_targeted_suites(sandbox)
    ctrl = load_controller(sandbox)
    probes = run_adversarial_probes(ctrl)

    report = {
        'review_job': 'J6478',
        'reviewer': 'gemini',
        'reviewed_pr': 1222,
        'git_and_hashes': git_info,
        'targeted_suites': suites,
        'adversarial_probes': probes,
    }
    out_path = Path(__file__).resolve().parent / 'VERIFICATION_RESULTS.json'
    out_path.write_text(json.dumps(report, indent=2, sort_keys=True) + '\n')
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
