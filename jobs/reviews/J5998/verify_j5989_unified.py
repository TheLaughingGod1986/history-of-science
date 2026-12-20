#!/usr/bin/env python3
"""J5998 independent non-producer verification of HOS PR #1131 (J5989 unified revision, commit 1e0585b7).

Synthetic local tests only. Performs zero NAS reads/writes, zero production copies,
zero namespace creation, zero cleanup/deletions, zero standing-rule edits, and zero spend.
"""
from __future__ import annotations

import argparse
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

TARGET_COMMIT = '1e0585b7577e2b3d6076f7ef40cac86151a52d77'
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


def check_git_and_hashes(repo: Path, commit: str, base: str) -> dict:
    head = git_out(repo, 'rev-parse', f'{commit}^{{commit}}').decode().strip()
    merge_base = git_out(repo, 'merge-base', base, head).decode().strip()
    diff_lines = git_out(repo, 'diff', '--name-status', f'{merge_base}...{head}').decode().splitlines()
    files = [line.split('\t', 1)[1] for line in diff_lines if '\t' in line]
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

    obs = json.loads(git_out(repo, 'show', f'{head}:jobs/reviews/J5989/OBSERVED_FORMAT.json'))
    j4981_sha = sha256_bytes(git_out(repo, 'show', f'{head}:jobs/reviews/J4981/r2_preflight.py'))
    sweep_path = Path(os.path.expanduser('~/_desk/J5926/sweep.py'))
    j5926_sha = sha256_bytes(sweep_path.read_bytes()) if sweep_path.exists() else None

    diff_text = git_out(repo, 'diff', f'{merge_base}...{head}').decode('utf-8', errors='replace')
    privacy = {
        'ipv4_private_count': len(re.findall(r'\b(?:10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+)\b', diff_text)),
        'local_domain_count': len(re.findall(r'\b[a-zA-Z0-9_-]+\.local\b', diff_text)),
        'email_count': len(re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', diff_text)),
        'home_path_count': len(re.findall(r'/Users/[A-Za-z0-9_.-]+', diff_text)),
        'share_url_count': len(re.findall(r'(?:smb|nfs|afp)://[^\s"\']+', diff_text)),
        'volumes_data_count': len(re.findall(r'/Volumes/' + r'data\b', diff_text)),
        'local_scratch_path_hits_in_repo_checks': len(re.findall(r'/Volumes/' + r'MiniWork/scratch/tmp[A-Za-z0-9_]+', diff_text)),
        'observed_raw_metadata_published': obs.get('raw_metadata_published'),
        'observed_sha256_matches_j5984': obs.get('sha256') == J5984_OBSERVED_SIDECAR_SHA256,
    }
    return {
        'checked_head': head,
        'merge_base': merge_base,
        'diff_file_count': len(files),
        'diff_files': sorted(files),
        'j5983_touched': j5983_touched,
        'outside_j5989': outside_j5989,
        'hashes_json_entries': len(hashes),
        'hashes_json_mismatches': mismatches,
        'blob_sha256': blob_hashes,
        'j4981_preflight_unchanged': j4981_sha == J4981_PREFLIGHT_SHA256,
        'j5926_sweep_unchanged': j5926_sha == J5926_SWEEP_SHA256 if j5926_sha is not None else 'not_present_on_host',
        'privacy': privacy,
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


def run_producer_suites(sandbox: Path) -> dict:
    j5989 = sandbox / 'jobs/reviews/J5989'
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
    return {
        'unittest_returncode': r_unit.returncode,
        'unittest_ran': int(m_ran.group(1)) if m_ran else None,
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

    # 1. Parser boundary values (vlen 0, 1, 11, 128, 129)
    vlen_ad = {}
    for vl in (0, 1, 11, 128, 129):
        try:
            res = ad.parse(make_ad(ad, vl))
            vlen_ad[str(vl)] = f'ACCEPTED (len={len(res["value"])})'
        except Exception as e:
            vlen_ad[str(vl)] = f'{type(e).__name__}: {e}'
    out['parser_vlen_boundaries'] = vlen_ad

    # 2. F1–F3 & F5a/F5c regression confirmations
    with tempfile.TemporaryDirectory(prefix='j5998-f13-') as tmp:
        base = Path(os.path.realpath(tmp))
        now = T(2)
        lease_checks = {}
        with pp.Anchor(str(base)) as a:
            (base / 'hl.lock').write_bytes(b'')
            os.link(base / 'hl.lock', base / 'hl2.lock')
            try:
                with pp.lease(a, 'hl.lock'):
                    pass
                lease_checks['preexisting_hardlink'] = 'ACCEPTED'
            except Exception as e:
                lease_checks['preexisting_hardlink'] = f'{type(e).__name__}: {e}'

            os.mkfifo(base / 'fifo.lock')
            try:
                with pp.lease(a, 'fifo.lock'):
                    pass
                lease_checks['preexisting_fifo'] = 'ACCEPTED'
            except Exception as e:
                lease_checks['preexisting_fifo'] = f'{type(e).__name__}: {e}'

            (base / 'sym.lock').symlink_to('hl.lock')
            try:
                with pp.lease(a, 'sym.lock'):
                    pass
                lease_checks['preexisting_symlink'] = 'ACCEPTED'
            except Exception as e:
                lease_checks['preexisting_symlink'] = f'{type(e).__name__}: {e}'

            real_flock = pp.fcntl.flock
            def link_after(fd, flags):
                r = real_flock(fd, flags)
                os.link(base / 'posthl.lock', base / 'posthl2.lock')
                return r
            with patch.object(pp.fcntl, 'flock', side_effect=link_after):
                try:
                    with pp.lease(a, 'posthl.lock'):
                        pass
                    lease_checks['hardlink_after_flock'] = 'ACCEPTED'
                except Exception as e:
                    lease_checks['hardlink_after_flock'] = f'{type(e).__name__}: {e}'
        out['lease_adversarial'] = lease_checks

        dl_checks = {}
        for label, fn in [
            ('reserve_True', lambda: pp.Deadline(lambda: T(2), reserve=True, row_budget=60)),
            ('budget_True', lambda: pp.Deadline(lambda: T(2), reserve=300, row_budget=True)),
            ('reserve_299_9', lambda: pp.Deadline(lambda: T(2), reserve=299.9, row_budget=60)),
            ('reserve_1e100', lambda: pp.Deadline(lambda: T(2), reserve=1e100, row_budget=60)),
            ('exact_055400_b60_r300', lambda: pp.Deadline(lambda: T(5, 54, 0), reserve=300, row_budget=60)),
            ('exact_055401_b60_r300', lambda: pp.Deadline(lambda: T(5, 54, 1), reserve=300, row_budget=60)),
        ]:
            try:
                fn()
                dl_checks[label] = 'ADMITTED'
            except Exception as e:
                dl_checks[label] = f'{type(e).__name__}: {e}'
        t_box = [T(2)]
        d_wall = pp.Deadline(lambda: t_box[0], reserve=300, row_budget=60)
        t_box[0] = T(5, 55, 0)
        try:
            d_wall.check()
            dl_checks['check_at_exact_wall_stop'] = 'PASSED'
        except Exception as e:
            dl_checks['check_at_exact_wall_stop'] = f'{type(e).__name__}: {e}'
        out['deadline_adversarial'] = dl_checks

    # 3. Finding A (unfixed J5992 F3b): bool exit=False accepted in prepare_copy()
    with tempfile.TemporaryDirectory(prefix='j5998-fa-') as tmp:
        base = Path(os.path.realpath(tmp))
        src = base / 'source'; src.mkdir()
        (src / 'file').write_bytes(b'payload')
        arch = base / 'archive'; arch.mkdir()
        dest = arch / 'ns' / 'J0000__row'
        row = dict(root=str(src), files=[str(src / 'file')], archive_destination_id='J0000__row')
        now = T(2)
        probes = dict(window=lambda: True, mounted=lambda: True, now=lambda: now,
                      usage=lambda *a: [], preservation=lambda *a: [])
        def copy_exit_false(r, d, t):
            Path(d, 'file').write_bytes(b'payload')
            return dict(exit=False, timed_out=False, stderr='')
        try:
            rec = su.prepare_copy(row, str(dest), str(arch), probes, timeout=60, latest_start_s=600,
                                  row_budget=120, copy_once=copy_exit_false)
            out['finding_A_exit_false'] = {'reproduced_accepted': True, 'receipt_copy': rec['copy']}
        except Exception as e:
            out['finding_A_exit_false'] = {'reproduced_accepted': False, 'error': f'{type(e).__name__}: {e}'}

    # 4. Finding B: pre-write source validation gaps (ambiguous ._* , ._SHA256SUMS.txt, depth 65)
    with tempfile.TemporaryDirectory(prefix='j5998-fb-') as tmp:
        base = Path(os.path.realpath(tmp))
        arch = base / 'arch'; arch.mkdir()
        now = T(2)
        probes = dict(window=lambda: True, mounted=lambda: True, now=lambda: now,
                      usage=lambda *a: [], preservation=lambda *a: [])

        fb = {}
        # B1: a + ._a in source
        s1 = base / 's1'; s1.mkdir()
        (s1 / 'a').write_bytes(b'hello')
        (s1 / '._a').write_bytes(b'source-payload')
        d1 = arch / 'ns' / 'J0000__b1'
        r1 = dict(root=str(s1), files=[str(s1 / 'a')], archive_destination_id='J0000__b1')
        c1 = []
        try:
            su.prepare_copy(r1, str(d1), str(arch), probes, timeout=60, latest_start_s=600, row_budget=120,
                            copy_once=lambda r, d, t: (c1.append(True), su.rsync_once(r, d, t))[1])
            e1 = None
        except Exception as e:
            e1 = f'{type(e).__name__}: {e}'
        fb['ambiguous_pair_in_source'] = {'copy_ran': bool(c1), 'dest_created': d1.exists(),
                                          'dest_entries': sorted(p.name for p in d1.iterdir()) if d1.exists() else [],
                                          'error': e1}

        # B2: ._SHA256SUMS.txt in source
        s2 = base / 's2'; s2.mkdir()
        (s2 / '._SHA256SUMS.txt').write_bytes(b'source-payload')
        d2 = arch / 'ns' / 'J0000__b2'
        r2 = dict(root=str(s2), files=[str(s2 / '._SHA256SUMS.txt')], archive_destination_id='J0000__b2')
        c2 = []
        try:
            su.prepare_copy(r2, str(d2), str(arch), probes, timeout=60, latest_start_s=600, row_budget=120,
                            copy_once=lambda r, d, t: (c2.append(True), su.rsync_once(r, d, t))[1])
            e2 = None
        except Exception as e:
            e2 = f'{type(e).__name__}: {e}'
        fb['sums_twin_in_source'] = {'copy_ran': bool(c2), 'dest_created': d2.exists(), 'error': e2}

        # B3: depth 65 in source
        s3 = base / 's3'; s3.mkdir()
        cur = s3
        for i in range(65):
            cur = cur / f'd{i}'; cur.mkdir()
        (cur / 'f').write_bytes(b'x')
        d3 = arch / 'ns' / 'J0000__b3'
        r3 = dict(root=str(s3), files=[str(cur / 'f')], archive_destination_id='J0000__b3')
        c3 = []
        try:
            su.prepare_copy(r3, str(d3), str(arch), probes, timeout=60, latest_start_s=600, row_budget=120,
                            copy_once=lambda r, d, t: (c3.append(True), su.rsync_once(r, d, t))[1])
            e3 = None
        except Exception as e:
            e3 = f'{type(e).__name__}: {e}'
        fb['depth65_in_source'] = {'copy_ran': bool(c3), 'dest_created': d3.exists(), 'error': e3}
        out['finding_B_prewrite_source_validation'] = fb

    # 5. Finding C: parent_twins() twinless dir/parent replacement blind spot & exception contract
    with tempfile.TemporaryDirectory(prefix='j5998-fc-') as tmp:
        base = Path(os.path.realpath(tmp))
        now = T(2)
        dl = pp.Deadline(lambda: now, row_budget=60)
        fc = {}

        ns1 = base / 'ns1'; ns1.mkdir()
        (ns1 / 'row').mkdir()
        def swap_row():
            (ns1 / 'row').rename(base / 'row_old')
            (ns1 / 'row').mkdir()
        try:
            r = su.parent_twins(str(ns1), {'row'}, dl, between=swap_row)
            fc['twinless_child_replaced_between_passes_accepted'] = True
            fc['twinless_child_result'] = r
        except Exception as e:
            fc['twinless_child_replaced_between_passes_accepted'] = False
            fc['twinless_child_error'] = f'{type(e).__name__}: {e}'

        ns2 = base / 'ns2'; ns2.mkdir()
        (ns2 / 'row').mkdir()
        def swap_parent():
            ns2.rename(base / 'ns2_old')
            ns2.mkdir()
            (ns2 / 'row').mkdir()
        try:
            su.parent_twins(str(ns2), {'row'}, dl, between=swap_parent)
            fc['twinless_parent_replaced_between_passes_accepted'] = True
        except Exception as e:
            fc['twinless_parent_replaced_between_passes_accepted'] = False
            fc['twinless_parent_error'] = f'{type(e).__name__}: {e}'

        ns3 = base / 'ns3'; ns3.mkdir()
        (ns3 / 'row').mkdir()
        bad = bytearray(make_ad(ad, 11)); bad[4095] ^= 1
        (ns3 / '._row').write_bytes(bad)
        try:
            su.parent_twins(str(ns3), {'row'}, dl)
            fc['malformed_parent_twin_exc'] = 'ACCEPTED'
        except Exception as e:
            fc['malformed_parent_twin_exc'] = f'{type(e).__name__} (is_Stop={isinstance(e, su.Stop)}): {e}'

        vlen_parent = {}
        for vl in (1, 10, 11, 12, 128):
            (ns3 / '._row').write_bytes(make_ad(ad, vl))
            try:
                rec_pt = su.parent_twins(str(ns3), {'row'}, dl)
                vlen_parent[str(vl)] = f'ACCEPTED (keys={sorted(rec_pt["._row"].keys())})'
            except Exception as e:
                vlen_parent[str(vl)] = f'{type(e).__name__} (is_Stop={isinstance(e, su.Stop)}): {e}'
        fc['parent_twin_vlen_enforcement'] = vlen_parent

        (ns3 / '._row').write_bytes(make_ad(ad, 11))
        os.link(ns3 / '._row', base / 'hl_pt')
        try:
            su.parent_twins(str(ns3), {'row'}, dl)
            fc['hardlinked_parent_twin'] = 'ACCEPTED'
        except Exception as e:
            fc['hardlinked_parent_twin'] = f'{type(e).__name__} (is_Stop={isinstance(e, su.Stop)}): {e}'
        (base / 'hl_pt').unlink()

        (ns3 / '._row').unlink()
        os.mkfifo(ns3 / '._row')
        try:
            su.parent_twins(str(ns3), {'row'}, dl)
            fc['fifo_parent_twin'] = 'ACCEPTED'
        except Exception as e:
            fc['fifo_parent_twin'] = f'{type(e).__name__} (is_Stop={isinstance(e, su.Stop)}): {e}'
        (ns3 / '._row').unlink()

        try:
            su.parent_twins(str(ns3), {'row', 'missing_comp'}, dl)
            fc['missing_owned_component_exc'] = 'ACCEPTED'
        except Exception as e:
            fc['missing_owned_component_exc'] = f'{type(e).__name__} (is_Stop={isinstance(e, su.Stop)}): {e}'

        out['finding_C_parent_twins'] = fc

    # 6. Finding D: leading // boundary bypasses & unnormalized check_ancestors
    with tempfile.TemporaryDirectory(prefix='j5998-fd-') as tmp:
        base = Path(os.path.realpath(tmp))
        now = T(2)
        dl = pp.Deadline(lambda: now, row_budget=60)
        fd = {}

        # D1: save_receipt //parent bypass writes inside destination!
        dest_root = base / 'dest_root'; dest_root.mkdir()
        store = dest_root / 'receipts'; store.mkdir()
        with pp.Anchor(str(store)) as a:
            try:
                pp.save_receipt(a, {'status': 'x'}, name='leak.json', deadline=dl,
                                source=str(base / 'src'), destination='/' + str(dest_root))
                fd['save_receipt_double_slash_parent_bypass'] = {
                    'bypassed': True, 'wrote_inside_destination': (store / 'leak.json').exists()
                }
            except Exception as e:
                fd['save_receipt_double_slash_parent_bypass'] = {'bypassed': False, 'error': f'{type(e).__name__}: {e}'}

        # D2a: checked_paths root='//parent_of_dest' bypasses source/destination overlap
        arch = base / 'arch'; arch.mkdir()
        dest_ov = arch / 'ns' / 'J0000__ov'; dest_ov.mkdir(parents=True)
        row_ov = dict(root='/' + str(arch / 'ns'), files=[], archive_destination_id='J0000__ov')
        try:
            su.checked_paths(row_ov, str(dest_ov), str(arch))
            fd['checked_paths_root_double_slash_parent_overlap_bypass'] = True
        except Exception as e:
            fd['checked_paths_root_double_slash_parent_overlap_bypass'] = f'{type(e).__name__}: {e}'

        # D2b: prepare_copy dest='//...' with archive='/...' writes before rejecting
        src = base / 'src_ds'; src.mkdir()
        (src / 'file').write_bytes(b'payload')
        dest_ds = arch / 'ns' / 'J0000__ds'
        row_ds = dict(root=str(src), files=[str(src / 'file')], archive_destination_id='J0000__ds')
        probes = dict(window=lambda: True, mounted=lambda: True, now=lambda: now,
                      usage=lambda *a: [], preservation=lambda *a: [])
        c_ds = []
        try:
            su.prepare_copy(row_ds, '/' + str(dest_ds), str(arch), probes, timeout=60, latest_start_s=600,
                            row_budget=120, copy_once=lambda r, d, t: (c_ds.append(True), su.rsync_once(r, d, t))[1])
            e_ds = None
        except Exception as e:
            e_ds = f'{type(e).__name__}: {e}'
        fd['prepare_copy_dest_double_slash_wrote_before_reject'] = {
            'copy_ran': bool(c_ds), 'dest_created': dest_ds.exists(), 'error': e_ds
        }

        # D2c: standalone check_ancestors with unnormalized dest == archive
        anc = {}
        for label, d_arg in [('trailing_slash', str(arch) + '/'), ('dotdot', str(arch / 'sub' / '..'))]:
            try:
                su.check_ancestors(row_ds, d_arg, str(arch))
                anc[label] = 'PASSED'
            except Exception as e:
                anc[label] = f'{type(e).__name__}: {e}'
        fd['standalone_check_ancestors_unnormalized'] = anc
        out['finding_D_canonical_boundary_bypasses'] = fd

    # 7. Positive consolidation & subset / file_only / diagnostics confirmations
    with tempfile.TemporaryDirectory(prefix='j5998-pos-') as tmp:
        base = Path(os.path.realpath(tmp))
        arch = base / 'arch'; arch.mkdir()
        now = T(2)
        dl = pp.Deadline(lambda: now, row_budget=60)
        probes = dict(window=lambda: True, mounted=lambda: True, now=lambda: now,
                      usage=lambda *a: [], preservation=lambda *a: [])
        pos = {}

        # Subset resume with valid twin vs orphan twin vs orphan sums twin vs mismatched partner+twin
        src = base / 'src'; src.mkdir()
        (src / 'a').write_bytes(b'aaa')
        (src / 'b').write_bytes(b'bbb')

        d1 = arch / 'ns' / 'J0000__r1'; d1.mkdir(parents=True)
        (d1 / 'a').write_bytes(b'aaa'); (d1 / '._a').write_bytes(make_ad(ad, 11))
        r1 = dict(root=str(src), files=[str(src / 'a')], archive_destination_id='J0000__r1')
        rec1 = su.prepare_copy(r1, str(d1), str(arch), probes, timeout=60, latest_start_s=600, row_budget=120)
        pos['resume_valid_subset_with_twin'] = {'status': rec1['status'], 'metadata_keys': sorted(rec1['metadata'])}

        for label, setup_fn in [
            ('orphan_twin_of_unwritten_b', lambda d: ((d / 'a').write_bytes(b'aaa'), (d / '._b').write_bytes(make_ad(ad, 11)))),
            ('orphan_sums_twin', lambda d: ((d / 'a').write_bytes(b'aaa'), (d / '._SHA256SUMS.txt').write_bytes(make_ad(ad, 11)))),
            ('mismatched_a_with_valid_twin', lambda d: ((d / 'a').write_bytes(b'BAD'), (d / '._a').write_bytes(make_ad(ad, 11)))),
        ]:
            dx = arch / 'ns' / f'J0000__{label}'; dx.mkdir(parents=True)
            setup_fn(dx)
            rx = dict(root=str(src), files=[str(src / 'a')], archive_destination_id=f'J0000__{label}')
            try:
                su.prepare_copy(rx, str(dx), str(arch), probes, timeout=60, latest_start_s=600, row_budget=120,
                                copy_once=lambda *a: (_ for _ in ()).throw(AssertionError('copy must not run')))
                pos[label] = 'ACCEPTED'
            except Exception as e:
                pos[label] = f'{type(e).__name__}: {e}'

        # Standalone verify() enforces archive_destination_id (J5992 F2a fix)
        try:
            su.verify(dict(r1, archive_destination_id='WRONG'), str(d1), str(arch), rec1['payload'], dl)
            pos['verify_mismatched_dest_id'] = 'ACCEPTED'
        except Exception as e:
            pos['verify_mismatched_dest_id'] = f'{type(e).__name__}: {e}'

        # Payload-owned ._owned (5000 B) end-to-end through prepare_copy()
        s_own = base / 's_own'; s_own.mkdir()
        (s_own / 'normal').write_bytes(b'hi'); (s_own / '._owned').write_bytes(b'Z' * 5000)
        d_own = arch / 'ns' / 'J0000__own'
        r_own = dict(root=str(s_own), files=[str(s_own / 'normal')], archive_destination_id='J0000__own')
        rec_own = su.prepare_copy(r_own, str(d_own), str(arch), probes, timeout=60, latest_start_s=600, row_budget=120)
        pos['prepare_copy_payload_owned_dotunder'] = {'status': rec_own['status'], 'metadata': rec_own['metadata']}

        # file_only end-to-end with unreadable (0o111) parent & sibling ignored
        fo = base / 'fo'; fo.mkdir()
        (fo / 'keep.bin').write_bytes(b'abc'); (fo / 'sib.bin').write_bytes(b'no')
        os.chmod(fo, 0o111)
        try:
            d_fo = arch / 'ns' / 'J0000__fo'
            r_fo = dict(root=str(fo), file_only=True, move_only=[str(fo / 'keep.bin')],
                        sha256={'keep.bin': sha256_bytes(b'abc')}, archive_destination_id='J0000__fo')
            rec_fo = su.prepare_copy(r_fo, str(d_fo), str(arch), probes, timeout=60, latest_start_s=600, row_budget=120)
            pos['file_only_unreadable_parent'] = {
                'status': rec_fo['status'], 'dest_entries': sorted(p.name for p in d_fo.iterdir()),
                'sibling_copied': (d_fo / 'sib.bin').exists(),
            }
        finally:
            os.chmod(fo, 0o755)

        # Real rsync failure stderr redaction
        d_err = arch / 'ns' / 'J0000__err'
        r_err = dict(root=str(src), files=[str(src / 'a')], archive_destination_id='J0000__err')
        def trigger_rsync_err(r, d, t):
            return su.rsync_once(dict(root=str(src), file_only=True, move_only=[str(base / 'secret_missing_token')]), d, t)
        try:
            su.prepare_copy(r_err, str(d_err), str(arch), probes, timeout=60, latest_start_s=600, row_budget=120,
                            copy_once=trigger_rsync_err)
            pos['real_rsync_fail_redacted'] = 'UNEXPECTED_PASS'
        except Exception as e:
            msg = str(e)
            pos['real_rsync_fail_redacted'] = {
                'is_Stop': isinstance(e, su.Stop),
                'leaked_secret_token': 'secret_missing_token' in msg,
                'has_redacted_marker': 'stderr present (redacted)' in msg,
            }

        out['positive_consolidation_checks'] = pos

    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=str(Path(__file__).resolve().parents[3]))
    ap.add_argument('--commit', default=TARGET_COMMIT)
    ap.add_argument('--base', default=EXPECTED_BASE)
    ap.add_argument('--out-json', default=None)
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    git_info = check_git_and_hashes(repo, args.commit, args.base)
    with tempfile.TemporaryDirectory(prefix='j5998-sandbox-') as tmp:
        sandbox = Path(os.path.realpath(tmp))
        extract_sandbox(repo, git_info['checked_head'], sandbox)
        suites = run_producer_suites(sandbox)
        adv = run_adversarial(sandbox)

    report = {
        'job': 'J5998',
        'reviewer': 'gemini',
        'reviewed_pr': 1131,
        'recommendation': 'FIX',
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
