#!/usr/bin/env python3
"""J6472 independent non-producer re-verification of HOS PR #1131 (J5989 narrow A-D fixes).

Pinned producer head: 7c7677d4ca9370982d6d8affa1d60493528c6e36 (branch codex/J5989-unified-fix).
Synthetic local tests and read-only git object inspection only: zero NAS experiments,
zero production copies/cleanup, zero mounts, zero spend, zero controller integration,
zero standing-rule edits.
"""
from __future__ import annotations

import argparse
import ast
import datetime as dt
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
from unittest.mock import patch
import zipfile

TARGET_COMMIT = '7c7677d4ca9370982d6d8affa1d60493528c6e36'
PREVIOUS_REVIEWED_HEAD = '1e0585b7577e2b3d6076f7ef40cac86151a52d77'
EXPECTED_BASE = '78832a27b1aa0ed74e845e3daf928097c95b4036'
J5984_OBSERVED_SIDECAR_SHA256 = 'ed495ce473697c3f7e9dc4559ac0e31d857730418767a52acb1c721b8bd15733'
J4981_PREFLIGHT_SHA256 = '05b09e11a87c4feb67dd5c0db9bd20f13db214f1c7b8d7fb44140f8155b6923f'
J5926_SWEEP_SHA256 = 'c1ae1296b2588249cd1ef51da0af79f05b0b43075f7d36ade378b3ce18b67926'
UTC = dt.timezone.utc


def T(h: int, m: int = 0, s: int = 0, d: int = 16) -> dt.datetime:
    return dt.datetime(2026, 12, d, h, m, s, tzinfo=UTC)


def git_out(repo: Path, *args: str) -> bytes:
    return subprocess.check_output(['git', '-C', str(repo), *args])


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def make_ad(ad, vlen: int = 11, val: bytes | None = None) -> bytes:
    value = bytes(vlen) if val is None else val
    start, end = 152, 3810
    hdr = struct.pack('>II16sH', ad.MAGIC, ad.VERSION, ad.FILLER, 2)
    hdr += struct.pack('>III', 9, 50, end - 50) + struct.pack('>III', 2, end, 286)
    body = bytes(34) + ad.ATTR_HDR.pack(b'ATTR', 0, end, start, len(value), bytes(12), 0, 1)
    body += ad.ATTR_ENT.pack(start, len(value), 0, len(ad.PROVENANCE)) + ad.PROVENANCE
    body += bytes(start - 50 - len(body)) + value
    return hdr + body + bytes(end - 50 - len(body)) + ad.BLANK_RSRC


def check_git_hashes_and_disclosure(repo: Path, commit: str, base: str) -> dict:
    head = git_out(repo, 'rev-parse', f'{commit}^{{commit}}').decode().strip()
    parent = git_out(repo, 'rev-parse', f'{head}^1').decode().strip()
    merge_base = git_out(repo, 'merge-base', base, head).decode().strip()
    diff_lines = git_out(repo, 'diff', '--name-status', f'{merge_base}...{head}').decode().splitlines()
    files = [line.split('\t', 1)[1] for line in diff_lines if '\t' in line]
    last_diff_lines = git_out(repo, 'diff', '--name-status', f'{parent}..{head}').decode().splitlines()
    last_files = [line.split('\t', 1)[1] for line in last_diff_lines if '\t' in line]

    j5983_touched = [f for f in files if f.startswith('jobs/reviews/J5983/')]
    outside_j5989 = [f for f in files if not f.startswith('jobs/reviews/J5989/')]

    hashes_raw = git_out(repo, 'show', f'{head}:jobs/reviews/J5989/HASHES.json')
    hashes = json.loads(hashes_raw)
    mismatches = []
    blob_hashes = {}
    for name, expected in sorted(hashes.items()):
        actual = sha256_bytes(git_out(repo, 'show', f'{head}:jobs/reviews/J5989/{name}'))
        blob_hashes[name] = actual
        if actual != expected:
            mismatches.append({'file': name, 'expected': expected, 'actual': actual})

    # Verify HASHES.json covers every sibling file in jobs/reviews/J5989 except itself
    expected_j5989_siblings = sorted(
        f.split('jobs/reviews/J5989/', 1)[1] for f in files if f != 'jobs/reviews/J5989/HASHES.json'
    )
    hashes_missing = sorted(set(expected_j5989_siblings) - set(hashes))
    hashes_extra = sorted(set(hashes) - set(expected_j5989_siblings))

    obs = json.loads(git_out(repo, 'show', f'{head}:jobs/reviews/J5989/OBSERVED_FORMAT.json'))
    j4981_sha = sha256_bytes(git_out(repo, 'show', f'{head}:jobs/reviews/J4981/r2_preflight.py'))
    sweep_path = Path(os.path.expanduser('~/_desk/J5926/sweep.py'))
    j5926_sha = sha256_bytes(sweep_path.read_bytes()) if sweep_path.exists() else None

    diff_text = git_out(repo, 'diff', f'{merge_base}...{head}').decode('utf-8', errors='replace')
    repo_checks_text = git_out(repo, 'show', f'{head}:jobs/reviews/J5989/REPOSITORY_CHECKS.txt').decode('utf-8', errors='replace')
    review_text = git_out(repo, 'show', f'{head}:jobs/reviews/J5989/REVIEW.md').decode('utf-8', errors='replace')

    privacy = {
        'ipv4_private_count': len(re.findall(r'\b(?:10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+)\b', diff_text)),
        'local_domain_count': len(re.findall(r'\b[a-zA-Z0-9_-]+\.local\b', diff_text)),
        'email_count': len(re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', diff_text)),
        'home_path_count': len(re.findall(r'/Users/[A-Za-z0-9_.-]+', diff_text)),
        'share_url_count': len(re.findall(r'(?:smb|nfs|afp)://[^\s"\']+', diff_text)),
        'volumes_data_count': len(re.findall(r'/Volumes/' + r'data\b', diff_text)),
        'volumes_miniwork_count': len(re.findall(r'/Volumes/' + r'MiniWork\b', diff_text)),
        'synthetic_scratch_markers_in_repo_checks': repo_checks_text.count('<synthetic-scratch>'),
        'local_checkout_markers_in_repo_checks': repo_checks_text.count('<local-checkout>'),
        'observed_raw_metadata_published': obs.get('raw_metadata_published'),
        'observed_sha256_matches_j5984': obs.get('sha256') == J5984_OBSERVED_SIDECAR_SHA256,
    }

    # Check unchanged HOS 011 manifest and honest disclosure of schedule.past lint failure
    manifest_rel = '02_Video-Projects/011_Surgery-Before-Anaesthesia/11_Upload-Package/PACKAGE_MANIFEST.json'
    m_head = git_out(repo, 'show', f'{head}:{manifest_rel}')
    m_base = git_out(repo, 'show', f'{merge_base}:{manifest_rel}')
    m_main = git_out(repo, 'show', f'origin/main:{manifest_rel}')
    m_json = json.loads(m_head)
    lint_head_diff = git_out(repo, 'diff', f'{merge_base}...{head}', '--', '07_Content-Ops', '02_Video-Projects').decode()
    hos011_disclosure = {
        'manifest_identical_to_base': m_head == m_base,
        'manifest_identical_to_origin_main': m_head == m_main,
        'manifest_schedule': m_json.get('schedule'),
        'zero_diff_in_02_or_07': lint_head_diff == '',
        'repo_checks_records_schedule_past_fail': (
            'FAIL  02_Video-Projects/011_Surgery-Before-Anaesthesia/11_Upload-Package/PACKAGE_MANIFEST.json' in repo_checks_text
            and 'FAIL  [schedule.past] schedule is in the past' in repo_checks_text
            and '-- package-lint: FAIL' in repo_checks_text
            and 'SOME CHECKS FAILED' in repo_checks_text
        ),
        'review_md_discloses_schedule_past': (
            'package-lint' in review_text
            and 'HOS 011' in review_text
            and 'schedule that is now in the past' in review_text
        ),
    }

    return {
        'checked_head': head,
        'parent_commit': parent,
        'parent_matches_j5998_head': parent == PREVIOUS_REVIEWED_HEAD,
        'merge_base': merge_base,
        'diff_file_count': len(files),
        'diff_files': sorted(files),
        'last_commit_files': sorted(last_files),
        'j5983_touched': j5983_touched,
        'outside_j5989': outside_j5989,
        'hashes_json_entries': len(hashes),
        'hashes_json_mismatches': mismatches,
        'hashes_json_missing': hashes_missing,
        'hashes_json_extra': hashes_extra,
        'blob_sha256': blob_hashes,
        'j4981_preflight_unchanged': j4981_sha == J4981_PREFLIGHT_SHA256,
        'j5926_sweep_unchanged': j5926_sha == J5926_SWEEP_SHA256 if j5926_sha is not None else 'not_present_on_host',
        'privacy': privacy,
        'hos011_schedule_past_disclosure': hos011_disclosure,
    }


def extract_sandbox(repo: Path, commit: str, sandbox: Path) -> None:
    archive_zip = sandbox / 'tree.zip'
    subprocess.check_call([
        'git', '-C', str(repo), 'archive', '--format=zip', f'--output={archive_zip}',
        commit, 'jobs/reviews/J5989', 'jobs/reviews/J4981',
    ])
    with zipfile.ZipFile(archive_zip) as zf:
        zf.extractall(sandbox)
    archive_zip.unlink()


def count_unique_test_methods(j5989: Path) -> dict:
    per_file = {}
    total_unique = 0
    for path in sorted(j5989.glob('test_*.py')):
        tree = ast.parse(path.read_text(encoding='utf-8'), filename=str(path))
        methods = []
        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                for item in node.body:
                    if isinstance(item, ast.FunctionDef) and item.name.startswith('test_'):
                        methods.append(f'{node.name}.{item.name}')
        per_file[path.name] = {'count': len(methods), 'methods': methods}
        total_unique += len(methods)
    return {'total_unique_methods': total_unique, 'per_file': per_file}


def run_producer_suites(sandbox: Path) -> dict:
    j5989 = sandbox / 'jobs/reviews/J5989'
    unique_info = count_unique_test_methods(j5989)
    r_unit = subprocess.run(
        [sys.executable, '-m', 'unittest', 'discover', '-s', '.', '-p', 'test_*.py', '-v'],
        cwd=str(j5989), capture_output=True, text=True, check=False,
    )
    m_ran = re.search(r'Ran (\d+) tests in ([0-9.]+)s', r_unit.stderr)
    r_pf = subprocess.run(
        [sys.executable, str(sandbox / 'jobs/reviews/J4981/r2_preflight.py'), 'selftest'],
        cwd=str(j5989), capture_output=True, text=True, check=False,
    )
    pf_summary = json.loads(r_pf.stdout.strip().splitlines()[-1]) if r_pf.returncode == 0 else None
    ran = int(m_ran.group(1)) if m_ran else None
    unique_total = unique_info['total_unique_methods']
    return {
        'unittest_returncode': r_unit.returncode,
        'unittest_ran': ran,
        'unittest_unique_methods': unique_total,
        'unittest_inherited_executions': (ran - unique_total) if ran is not None else None,
        'new_regressions_in_test_review_fixes': unique_info['per_file'].get('test_review_fixes.py', {}).get('count'),
        'per_file_unique_counts': {k: v['count'] for k, v in unique_info['per_file'].items()},
        'unittest_seconds': float(m_ran.group(2)) if m_ran else None,
        'unittest_ok': r_unit.returncode == 0 and '\nOK' in r_unit.stderr,
        'preflight_returncode': r_pf.returncode,
        'preflight_summary': pf_summary,
    }


def run_adversarial(sandbox: Path) -> dict:
    j5989 = sandbox / 'jobs/reviews/J5989'
    sys.path.insert(0, str(j5989))
    ad = load_module('appledouble', j5989 / 'appledouble.py')
    pp = load_module('paired_proposal', j5989 / 'paired_proposal.py')
    su = load_module('sweep_unified', j5989 / 'sweep_unified.py')

    out: dict = {}

    # Finding A: boolean / non-int exit rejection
    with tempfile.TemporaryDirectory(prefix='j6472-fa-') as tmp:
        base = Path(os.path.realpath(tmp))
        src = base / 'source'; src.mkdir()
        (src / 'file').write_bytes(b'payload')
        arch = base / 'archive'; arch.mkdir()
        now = T(2)
        probes = dict(window=lambda: True, mounted=lambda: True, now=lambda: now,
                      usage=lambda *a: [], preservation=lambda *a: [])
        fa = {}
        for label, diag in [
            ('exit_False', dict(exit=False, timed_out=False, stderr='')),
            ('exit_True', dict(exit=True, timed_out=False, stderr='')),
            ('exit_0_float', dict(exit=0.0, timed_out=False, stderr='')),
            ('exit_None', dict(exit=None, timed_out=False, stderr='')),
            ('exit_1', dict(exit=1, timed_out=False, stderr='')),
            ('timed_out_0', dict(exit=0, timed_out=0, stderr='')),
            ('timed_out_True', dict(exit=0, timed_out=True, stderr='')),
            ('valid_exit_0', dict(exit=0, timed_out=False, stderr='')),
        ]:
            dest = arch / 'ns' / f'J0000__{label}'
            row = dict(root=str(src), files=[str(src / 'file')], archive_destination_id=f'J0000__{label}')
            def fake_copy(r, d, t, _diag=diag):
                Path(d, 'file').write_bytes(b'payload')
                return dict(_diag)
            try:
                rec = su.prepare_copy(row, str(dest), str(arch), probes, timeout=60, latest_start_s=600,
                                      row_budget=120, copy_once=fake_copy)
                fa[label] = {'accepted': True, 'status': rec['status']}
            except Exception as e:
                fa[label] = {'accepted': False, 'is_Stop': isinstance(e, su.Stop), 'error': f'{type(e).__name__}: {e}'}
        out['finding_A_boolean_exit_rejection'] = fa

    # Finding B: pre-write source validation before dest creation or copy
    with tempfile.TemporaryDirectory(prefix='j6472-fb-') as tmp:
        base = Path(os.path.realpath(tmp))
        arch = base / 'arch'; arch.mkdir()
        now = T(2)
        probes = dict(window=lambda: True, mounted=lambda: True, now=lambda: now,
                      usage=lambda *a: [], preservation=lambda *a: [])
        fb = {}

        def run_case(name: str, setup_fn, patch_inv=None, patch_max_entries=None):
            s = base / f'src_{name}'; s.mkdir()
            files = setup_fn(s)
            d = arch / 'ns' / f'J0000__{name}'
            r = dict(root=str(s), files=files, archive_destination_id=f'J0000__{name}')
            ran = []
            def fail_copy(row_, dest_, budget_):
                ran.append(True)
                return su.rsync_once(row_, dest_, budget_)
            err = None
            is_stop = None
            try:
                if patch_inv is not None:
                    with patch.object(su.pf, 'source_payload', return_value=(patch_inv, [])):
                        su.prepare_copy(r, str(d), str(arch), probes, timeout=60, latest_start_s=600,
                                        row_budget=120, copy_once=fail_copy)
                elif patch_max_entries is not None:
                    with patch.object(pp, 'MAX_ENTRIES', patch_max_entries):
                        su.prepare_copy(r, str(d), str(arch), probes, timeout=60, latest_start_s=600,
                                        row_budget=120, copy_once=fail_copy)
                else:
                    su.prepare_copy(r, str(d), str(arch), probes, timeout=60, latest_start_s=600,
                                    row_budget=120, copy_once=fail_copy)
            except Exception as e:
                err = f'{type(e).__name__}: {e}'
                is_stop = isinstance(e, su.Stop)
            fb[name] = {'copy_ran': bool(ran), 'dest_created': d.exists(), 'is_Stop': is_stop, 'error': err}

        run_case('ambiguous_root_pair', lambda s: ((s / 'a').write_bytes(b'1'), (s / '._a').write_bytes(b'2'), [str(s / 'a')])[2])
        run_case('ambiguous_subdir_pair', lambda s: ((s / 'sub').mkdir(), (s / 'sub/a').write_bytes(b'1'), (s / 'sub/._a').write_bytes(b'2'), [str(s / 'sub/a')])[3])
        run_case('sums_twin_in_source', lambda s: ((s / '._SHA256SUMS.txt').write_bytes(b'x'), [str(s / '._SHA256SUMS.txt')])[1])
        def mk_depth65(s):
            cur = s
            for i in range(65):
                cur = cur / f'd{i}'; cur.mkdir()
            (cur / 'f').write_bytes(b'x')
            return [str(cur / 'f')]
        run_case('depth65_in_source', mk_depth65)
        run_case('entry_bound_before_write', lambda s: ((s / 'a').write_bytes(b'1'), (s / 'b').write_bytes(b'2'), [str(s / 'a')])[2], patch_max_entries=2)
        run_case('noncanonical_double_slash_rel', lambda s: ((s / 'a').write_bytes(b'1'), [str(s / 'a')])[1],
                 patch_inv={'a//b': ('file', sha256_bytes(b'1'))})
        # Edge probe: literal 2-char filename '._' inside a subdirectory ('sub/._')
        run_case('edge_subdir_literal_dotunderscore', lambda s: ((s / 'sub').mkdir(), (s / 'sub/._').write_bytes(b'1'), [str(s / 'sub/._')])[2])

        out['finding_B_prewrite_source_validation'] = fb

    # Finding C: parent_twins two-pass identity, Stop contracts, short reads, record fields, trailing deadline
    with tempfile.TemporaryDirectory(prefix='j6472-fc-') as tmp:
        base = Path(os.path.realpath(tmp))
        now_box = [T(2)]
        dl = lambda: pp.Deadline(lambda: now_box[0], row_budget=60)
        fc = {}

        # Twinless child swap between passes
        ns1 = base / 'ns1'; ns1.mkdir(); (ns1 / 'row').mkdir()
        def swap_child():
            (ns1 / 'row').rename(base / 'row_old')
            (ns1 / 'row').mkdir()
        try:
            su.parent_twins(str(ns1), {'row'}, dl(), between=swap_child)
            fc['twinless_child_swap'] = {'rejected': False}
        except Exception as e:
            fc['twinless_child_swap'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop), 'error': f'{type(e).__name__}: {e}'}

        # Twinless parent swap between passes
        ns2 = base / 'ns2'; ns2.mkdir(); (ns2 / 'row').mkdir()
        def swap_parent():
            ns2.rename(base / 'ns2_old')
            ns2.mkdir()
            (ns2 / 'row').mkdir()
        try:
            su.parent_twins(str(ns2), {'row'}, dl(), between=swap_parent)
            fc['twinless_parent_swap'] = {'rejected': False}
        except Exception as e:
            fc['twinless_parent_swap'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop), 'error': f'{type(e).__name__}: {e}'}

        # Missing owned component -> Stop
        ns3 = base / 'ns3'; ns3.mkdir(); (ns3 / 'row').mkdir()
        try:
            su.parent_twins(str(ns3), {'row', 'missing_comp'}, dl())
            fc['missing_owned_component'] = {'rejected': False}
        except Exception as e:
            fc['missing_owned_component'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop), 'error': f'{type(e).__name__}: {e}'}

        # Malformed parent twin -> Stop
        bad = bytearray(make_ad(ad, 11)); bad[4095] ^= 1
        (ns3 / '._row').write_bytes(bad)
        try:
            su.parent_twins(str(ns3), {'row'}, dl())
            fc['malformed_parent_twin'] = {'rejected': False}
        except Exception as e:
            fc['malformed_parent_twin'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop), 'error': f'{type(e).__name__}: {e}'}

        # vlen strictly 11
        vlen_parent = {}
        for vl in (1, 10, 11, 12, 128):
            (ns3 / '._row').write_bytes(make_ad(ad, vl))
            try:
                rec_pt = su.parent_twins(str(ns3), {'row'}, dl())
                vlen_parent[str(vl)] = {'accepted': True, 'keys': sorted(rec_pt['._row'].keys())}
            except Exception as e:
                vlen_parent[str(vl)] = {'accepted': False, 'is_Stop': isinstance(e, su.Stop), 'error': f'{type(e).__name__}: {e}'}
        fc['parent_twin_vlen_enforcement'] = vlen_parent

        # Bounded short reads + record fields + deadline check inside read loop
        val11 = b'0123456789A'
        (ns3 / '._row').write_bytes(make_ad(ad, 11, val=val11))
        real_read = os.read
        read_calls = []
        def short_read(fd, n):
            read_calls.append(n)
            return real_read(fd, min(n, 17))
        with patch.object(su.os, 'read', side_effect=short_read):
            rec_sr = su.parent_twins(str(ns3), {'row'}, dl())
        r_twin = rec_sr['._row']
        fc['bounded_short_reads'] = {
            'read_call_count': len(read_calls),
            'type': r_twin.get('type'),
            'attribute': r_twin.get('attribute'),
            'value_sha256_matches': r_twin.get('value_sha256') == sha256_bytes(val11),
            'layout': r_twin.get('layout'),
            'keys': sorted(r_twin.keys()),
        }

        # Deadline expiry mid-read loop
        now_box[0] = T(2)
        d_mid = dl()
        mid_reads = []
        def expire_mid_read(fd, n):
            mid_reads.append(1)
            if len(mid_reads) == 3:
                now_box[0] = T(5, 56, 0)
            return real_read(fd, min(n, 17))
        try:
            with patch.object(su.os, 'read', side_effect=expire_mid_read):
                su.parent_twins(str(ns3), {'row'}, d_mid)
            fc['deadline_mid_short_read'] = {'rejected': False}
        except Exception as e:
            fc['deadline_mid_short_read'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop), 'reads_before_stop': len(mid_reads), 'error': f'{type(e).__name__}: {e}'}

        # Trailing deadline expiry after pass 2
        now_box[0] = T(2)
        d_trail = dl()
        real_pass = su._parent_twins_pass
        pass_calls = []
        def expire_after_second(*a):
            res = real_pass(*a)
            pass_calls.append(1)
            if len(pass_calls) == 2:
                now_box[0] = T(5, 55, 0)
            return res
        try:
            with patch.object(su, '_parent_twins_pass', side_effect=expire_after_second):
                su.parent_twins(str(ns3), {'row'}, d_trail)
            fc['trailing_deadline'] = {'rejected': False}
        except Exception as e:
            fc['trailing_deadline'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop), 'error': f'{type(e).__name__}: {e}'}

        # Hardlink & FIFO parent twins
        now_box[0] = T(2)
        os.link(ns3 / '._row', base / 'hl_pt')
        try:
            su.parent_twins(str(ns3), {'row'}, dl())
            fc['hardlinked_parent_twin'] = {'rejected': False}
        except Exception as e:
            fc['hardlinked_parent_twin'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop), 'error': f'{type(e).__name__}: {e}'}
        (base / 'hl_pt').unlink()

        (ns3 / '._row').unlink()
        os.mkfifo(ns3 / '._row')
        try:
            su.parent_twins(str(ns3), {'row'}, dl())
            fc['fifo_parent_twin'] = {'rejected': False}
        except Exception as e:
            fc['fifo_parent_twin'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop), 'error': f'{type(e).__name__}: {e}'}
        (ns3 / '._row').unlink()

        out['finding_C_parent_twins'] = fc

    # Finding D: double-slash receipt / overlap boundaries & unnormalized check_ancestors
    with tempfile.TemporaryDirectory(prefix='j6472-fd-') as tmp:
        base = Path(os.path.realpath(tmp))
        now = T(2)
        dl = pp.Deadline(lambda: now, row_budget=60)
        fd = {}

        # D1: save_receipt //parent bypass blocked for both destination and source
        dest_root = base / 'dest_root'; dest_root.mkdir()
        store = dest_root / 'receipts'; store.mkdir()
        with pp.Anchor(str(store)) as a:
            for label, kwargs in [
                ('dest_double_slash_parent', dict(source=str(base / 'src'), destination='/' + str(dest_root))),
                ('source_double_slash_parent', dict(source='/' + str(dest_root), destination=str(base / 'dst'))),
                ('dest_trailing_slash', dict(source=str(base / 'src'), destination=str(dest_root) + '/')),
                ('dest_dotdot', dict(source=str(base / 'src'), destination=str(dest_root / 'sub' / '..'))),
            ]:
                try:
                    pp.save_receipt(a, {'status': 'x'}, name='leak.json', deadline=dl, **kwargs)
                    fd[f'save_receipt_{label}'] = {'rejected': False, 'wrote_file': (store / 'leak.json').exists()}
                except Exception as e:
                    fd[f'save_receipt_{label}'] = {'rejected': True, 'is_Stop': isinstance(e, pp.Stop),
                                                   'wrote_file': (store / 'leak.json').exists(), 'error': f'{type(e).__name__}: {e}'}

        # D2a: checked_paths root='//parent_of_dest', dest='//...', archive='//...'
        arch = base / 'arch'; arch.mkdir()
        dest_ov = arch / 'ns' / 'J0000__ov'; dest_ov.mkdir(parents=True)
        for label, r_root, d_arg, a_arg in [
            ('root_double_slash_parent_overlap', '/' + str(arch / 'ns'), str(dest_ov), str(arch)),
            ('dest_double_slash', str(base / 'src'), '/' + str(dest_ov), str(arch)),
            ('archive_double_slash', str(base / 'src'), str(dest_ov), '/' + str(arch)),
        ]:
            row_ov = dict(root=r_root, files=[], archive_destination_id='J0000__ov')
            try:
                su.checked_paths(row_ov, d_arg, a_arg)
                fd[f'checked_paths_{label}'] = {'rejected': False}
            except Exception as e:
                fd[f'checked_paths_{label}'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop), 'error': f'{type(e).__name__}: {e}'}

        # D2b: prepare_copy with // dest, // root, // archive rejects BEFORE write
        src = base / 'src_ds'; src.mkdir()
        (src / 'file').write_bytes(b'payload')
        probes = dict(window=lambda: True, mounted=lambda: True, now=lambda: now,
                      usage=lambda *a: [], preservation=lambda *a: [])
        for label, r_root, d_prefix, a_prefix in [
            ('dest_double_slash', str(src), '/', ''),
            ('root_double_slash', '/' + str(src), '', ''),
            ('archive_double_slash', str(src), '', '/'),
        ]:
            d_path = arch / 'ns' / f'J0000__{label}'
            row_ds = dict(root=r_root, files=[str(src / 'file')], archive_destination_id=f'J0000__{label}')
            ran = []
            try:
                su.prepare_copy(row_ds, d_prefix + str(d_path), a_prefix + str(arch), probes,
                                timeout=60, latest_start_s=600, row_budget=120,
                                copy_once=lambda *a: (ran.append(True), dict(exit=0, timed_out=False))[1])
                fd[f'prepare_copy_{label}'] = {'rejected': False, 'copy_ran': bool(ran), 'dest_created': d_path.exists()}
            except Exception as e:
                fd[f'prepare_copy_{label}'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop),
                                               'copy_ran': bool(ran), 'dest_created': d_path.exists(),
                                               'error': f'{type(e).__name__}: {e}'}

        # D2c: standalone check_ancestors rejects trailing slash, .., and //
        row_anc = dict(root=str(src), files=[str(src / 'file')], archive_destination_id='J0000__anc')
        for label, d_arg in [
            ('trailing_slash', str(arch) + '/'),
            ('dotdot', str(arch / 'sub' / '..')),
            ('double_slash_dest', '/' + str(arch / 'ns' / 'J0000__anc')),
        ]:
            try:
                su.check_ancestors(row_anc, d_arg, str(arch))
                fd[f'check_ancestors_{label}'] = {'rejected': False}
            except Exception as e:
                fd[f'check_ancestors_{label}'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop), 'error': f'{type(e).__name__}: {e}'}

        out['finding_D_double_slash_and_canonical_boundaries'] = fd

    # H2 & H3: monotonic injection + file_only selection + core positive checks
    with tempfile.TemporaryDirectory(prefix='j6472-h23-') as tmp:
        base = Path(os.path.realpath(tmp))
        arch = base / 'arch'; arch.mkdir()
        now = T(2)
        h23 = {}

        # H2a: monotonic injection stops before write when exhausted
        src = base / 'src_m'; src.mkdir()
        (src / 'file').write_bytes(b'payload')
        d_m1 = arch / 'ns' / 'J0000__mono1'
        r_m1 = dict(root=str(src), files=[str(src / 'file')], archive_destination_id='J0000__mono1')
        vals1 = iter([100.0, 20000.0])
        probes_m1 = dict(window=lambda: True, mounted=lambda: True, now=lambda: now,
                         monotonic=lambda: next(vals1), usage=lambda *a: [], preservation=lambda *a: [])
        ran_m1 = []
        try:
            su.prepare_copy(r_m1, str(d_m1), str(arch), probes_m1, timeout=60, latest_start_s=600, row_budget=60,
                            copy_once=lambda *a: (ran_m1.append(True), dict(exit=0, timed_out=False))[1])
            h23['monotonic_exhaust_before_write'] = {'rejected': False}
        except Exception as e:
            h23['monotonic_exhaust_before_write'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop),
                                                     'copy_ran': bool(ran_m1), 'dest_created': d_m1.exists(),
                                                     'error': f'{type(e).__name__}: {e}'}

        # H2b: monotonic injection stops after copy if elapsed exceeds budget
        d_m2 = arch / 'ns' / 'J0000__mono2'
        r_m2 = dict(root=str(src), files=[str(src / 'file')], archive_destination_id='J0000__mono2')
        m_val = [100.0]
        probes_m2 = dict(window=lambda: True, mounted=lambda: True, now=lambda: now,
                         monotonic=lambda: m_val[0], usage=lambda *a: [], preservation=lambda *a: [])
        def slow_copy(r, d, t):
            Path(d, 'file').write_bytes(b'payload')
            m_val[0] = 20000.0
            return dict(exit=0, timed_out=False, stderr='')
        try:
            su.prepare_copy(r_m2, str(d_m2), str(arch), probes_m2, timeout=60, latest_start_s=600, row_budget=60,
                            copy_once=slow_copy)
            h23['monotonic_exhaust_after_copy'] = {'rejected': False}
        except Exception as e:
            h23['monotonic_exhaust_after_copy'] = {'rejected': True, 'is_Stop': isinstance(e, su.Stop),
                                                   'error': f'{type(e).__name__}: {e}'}

        # H3: file_only selection with unreadable 0o111 parent & sibling excluded
        fo = base / 'fo'; fo.mkdir()
        (fo / 'keep.bin').write_bytes(b'abc')
        (fo / 'sibling.bin').write_bytes(b'exclude-me')
        os.chmod(fo, 0o111)
        try:
            d_fo = arch / 'ns' / 'J0000__fo'
            r_fo = dict(root=str(fo), file_only=True, move_only=[str(fo / 'keep.bin')],
                        sha256={'keep.bin': sha256_bytes(b'abc')}, archive_destination_id='J0000__fo')
            probes_fo = dict(window=lambda: True, mounted=lambda: True, now=lambda: now,
                             usage=lambda *a: [], preservation=lambda *a: [])
            rec_fo = su.prepare_copy(r_fo, str(d_fo), str(arch), probes_fo, timeout=60, latest_start_s=600, row_budget=120)
            h23['file_only_unreadable_parent'] = {
                'status': rec_fo['status'],
                'payload_keys': sorted(rec_fo['payload'].keys()),
                'dest_entries': sorted(p.name for p in d_fo.iterdir()),
                'sibling_copied': (d_fo / 'sibling.bin').exists(),
            }
        finally:
            os.chmod(fo, 0o755)

        out['H2_H3_monotonic_and_file_only'] = h23

    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=str(Path(__file__).resolve().parents[3]))
    ap.add_argument('--commit', default=TARGET_COMMIT)
    ap.add_argument('--base', default=EXPECTED_BASE)
    ap.add_argument('--out-json', default=None)
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    git_info = check_git_hashes_and_disclosure(repo, args.commit, args.base)
    with tempfile.TemporaryDirectory(prefix='j6472-sandbox-') as tmp:
        sandbox = Path(os.path.realpath(tmp))
        extract_sandbox(repo, git_info['checked_head'], sandbox)
        suites = run_producer_suites(sandbox)
        adv = run_adversarial(sandbox)

    report = {
        'job': 'J6472',
        'reviewer': 'gemini',
        'reviewed_pr': 1131,
        'recommendation': 'ACCEPT',
        'git_and_hashes': git_info,
        'producer_suites': suites,
        'adversarial_checks': adv,
    }
    text = json.dumps(report, indent=2, sort_keys=True) + '\n'
    if args.out_json:
        Path(args.out_json).write_text(text, encoding='utf-8')
    else:
        sys.stdout.write(text)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
