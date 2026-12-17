#!/usr/bin/env python3
"""J5994 independent non-producer verification of HOS PR #1128 (J5989, commit 744f99f2).

Synthetic local tests only. Performs zero NAS reads/writes, zero production copies,
zero cleanup/deletions, zero standing-rule edits, and zero spend.
"""
from __future__ import annotations

import argparse
import datetime as dt
import errno
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import stat
import struct
import subprocess
import sys
import tempfile
from unittest.mock import patch
import zipfile

TARGET_COMMIT = '744f99f29264d9e582914a8f0ab4c3b058e9c7ca'
PARENT_COMMIT = 'aeb224fbf34923381cce0ed69a065d6a3ad819a5'
MERGE_BASE = '12210587903b58886eb7277e9eb8fd62cc5ef89c'
J5991_COMMIT = 'e6affff01701254037b3edfb20633c846f8c4e63'
J5984_OBSERVED_SIDECAR_SHA256 = 'ed495ce473697c3f7e9dc4559ac0e31d857730418767a52acb1c721b8bd15733'
J5984_TRUNCATED_LENGTHS = (
    214, 308, 468, 506, 509, 707, 711, 1181,
    1185, 2559, 2645, 2885, 3064, 3624, 3969, 4085,
)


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


def make_valid_4096(ad, value: bytes = bytes(11)) -> bytes:
    start = 152
    end = 3810
    hdr = struct.pack('>II16sH', ad.MAGIC, ad.VERSION, ad.FILLER, 2)
    hdr += struct.pack('>III', 9, 50, end - 50) + struct.pack('>III', 2, end, 286)
    body = bytes(34) + ad.ATTR_HDR.pack(b'ATTR', 0, end, start, len(value), bytes(12), 0, 1)
    body += ad.ATTR_ENT.pack(start, len(value), 0, len(ad.PROVENANCE)) + ad.PROVENANCE
    body += bytes(start - 50 - len(body)) + value
    return hdr + body + bytes(end - 50 - len(body)) + ad.BLANK_RSRC


def make_163_rsrc0(ad, value: bytes = bytes(11)) -> bytes:
    start = 152
    end = start + len(value)
    hdr = struct.pack('>II16sH', ad.MAGIC, ad.VERSION, ad.FILLER, 2)
    hdr += struct.pack('>III', 9, 50, end - 50) + struct.pack('>III', 2, end, 0)
    body = bytes(34) + ad.ATTR_HDR.pack(b'ATTR', 0, end, start, len(value), bytes(12), 0, 1)
    body += ad.ATTR_ENT.pack(start, len(value), 0, len(ad.PROVENANCE)) + ad.PROVENANCE
    body += value
    return hdr + body


def check_git_and_hashes(repo: Path) -> dict:
    head_sha = git_out(repo, 'rev-parse', TARGET_COMMIT).decode().strip()
    parent_sha = git_out(repo, 'rev-parse', f'{TARGET_COMMIT}^').decode().strip()
    merge_base = git_out(repo, 'merge-base', 'origin/main', TARGET_COMMIT).decode().strip()
    origin_main = git_out(repo, 'rev-parse', 'origin/main').decode().strip()

    changed_vs_main = git_out(repo, 'diff', '--name-only', f'origin/main...{TARGET_COMMIT}').decode().splitlines()
    changed_vs_parent = git_out(repo, 'diff', '--name-only', f'{PARENT_COMMIT}..{TARGET_COMMIT}').decode().splitlines()

    j5989_hashes = json.loads(git_out(repo, 'show', f'{TARGET_COMMIT}:jobs/reviews/J5989/HASHES.json'))
    j5989_hash_checks = {}
    for rel, expected in j5989_hashes.items():
        actual = sha256_bytes(git_out(repo, 'show', f'{TARGET_COMMIT}:{rel}'))
        j5989_hash_checks[rel] = {'expected': expected, 'actual': actual, 'match': actual == expected}

    j5983_hashes = json.loads(git_out(repo, 'show', f'{TARGET_COMMIT}:jobs/reviews/J5983/INPUT_HASHES.json'))
    j5983_input_checks = {}
    for rel, expected in j5983_hashes.items():
        actual = sha256_bytes(git_out(repo, 'show', f'origin/main:{rel}'))
        j5983_input_checks[rel] = {'expected': expected, 'actual': actual, 'match': actual == expected}

    pinned_extras = {}
    for rel in ('jobs/reviews/J5989/HASHES.json', 'jobs/reviews/J5983/sweep_v02.py',
                'jobs/reviews/J5983/REVIEW.md', 'jobs/reviews/J5983/TEST_RESULTS.txt'):
        pinned_extras[rel] = sha256_bytes(git_out(repo, 'show', f'{TARGET_COMMIT}:{rel}'))

    diff_text = git_out(repo, 'diff', f'origin/main...{TARGET_COMMIT}').decode('utf-8', 'replace')
    privacy_patterns = {
        'private_ipv4': r'\b(?:10|172\.(?:1[6-9]|2\d|3[01])|192\.168)\.\d{1,3}\.\d{1,3}\b',
        'local_hostname': r'\b[\w-]+\.local\b',
        'email': r'[\w.+-]+@[\w-]+\.[\w.-]+',
        'users_path': r'/Users/[^\s"\'`]+',
        'network_url': r'(?:smb|nfs|afp)://[^\s]+',
        'nfs_mount_colon': r'\b\d+\.\d+\.\d+\.\d+:/',
    }
    privacy = {name: len(re.findall(pat, diff_text)) for name, pat in privacy_patterns.items()}

    obs_fmt = json.loads(git_out(repo, 'show', f'{TARGET_COMMIT}:jobs/reviews/J5989/OBSERVED_FORMAT.json'))
    j5983_results_txt = git_out(repo, 'show', f'{TARGET_COMMIT}:jobs/reviews/J5983/TEST_RESULTS.txt').decode()
    j5983_review_md = git_out(repo, 'show', f'{TARGET_COMMIT}:jobs/reviews/J5983/REVIEW.md').decode()

    return {
        'target_commit': head_sha,
        'parent_commit': parent_sha,
        'merge_base_with_origin_main': merge_base,
        'origin_main': origin_main,
        'changed_files_vs_origin_main': changed_vs_main,
        'changed_files_vs_j5983_parent': changed_vs_parent,
        'j5989_hashes_all_match': all(v['match'] for v in j5989_hash_checks.values()),
        'j5989_hash_count': len(j5989_hash_checks),
        'j5989_hash_checks': j5989_hash_checks,
        'j5983_input_hashes_all_match': all(v['match'] for v in j5983_input_checks.values()),
        'j5983_input_hash_count': len(j5983_input_checks),
        'pinned_extra_hashes': pinned_extras,
        'privacy_scan_counts': privacy,
        'privacy_clean': all(c == 0 for c in privacy.values()),
        'observed_format_matches_j5984_sha256': obs_fmt.get('sha256') == J5984_OBSERVED_SIDECAR_SHA256,
        'observed_format': obs_fmt,
        'j5983_stale_test_results_has_old_name': 'test_real_rsync_metadata_free_fixture' in j5983_results_txt,
        'j5983_stale_review_claims_neither_xattr_nor_sidecars': 'neither the test xattr nor extra sidecars' in j5983_review_md,
    }


def extract_sandbox(repo: Path, sandbox: Path) -> None:
    files = git_out(repo, 'diff', '--name-only', f'origin/main...{TARGET_COMMIT}').decode().splitlines()
    for rel in files + ['jobs/reviews/J4981/r2_preflight.py']:
        ref = TARGET_COMMIT if rel in files else 'origin/main'
        dest = sandbox / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(git_out(repo, 'show', f'{ref}:{rel}'))


def run_producer_suites(sandbox: Path) -> dict:
    def run(cmd: list[str], cwd: Path) -> dict:
        proc = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True)
        return {
            'returncode': proc.returncode,
            'passed': proc.returncode == 0,
            'stdout_tail': proc.stdout.splitlines()[-5:],
            'stderr_tail': proc.stderr.splitlines()[-5:],
        }

    return {
        'j5989_unittest': run(
            [sys.executable, '-m', 'unittest', 'discover', '-s', str(sandbox / 'jobs/reviews/J5989'), '-p', 'test_*.py', '-v'],
            sandbox,
        ),
        'j5983_legacy_unittest': run(
            [sys.executable, '-m', 'unittest', 'discover', '-s', str(sandbox / 'jobs/reviews/J5983'), '-p', 'test_*.py', '-v'],
            sandbox,
        ),
        'j4981_preflight_selftest': run(
            [sys.executable, str(sandbox / 'jobs/reviews/J4981/r2_preflight.py'), 'selftest'],
            sandbox,
        ),
    }


def run_parser_adversarial(ad) -> dict:
    results = {}
    good = make_valid_4096(ad, bytes(11))

    # Boundary valid values
    for vlen in (1, 11, 128):
        blob = make_valid_4096(ad, bytes([0x5A]) * vlen)
        parsed = ad.parse(blob)
        results[f'valid_vlen_{vlen}'] = (len(parsed['value']) == vlen and parsed['layout'] == '4096B/rsrc286')

    # All 16 J5984 truncated lengths
    trunc_rejected = {}
    for size in J5984_TRUNCATED_LENGTHS:
        try:
            ad.parse(good[:size])
            trunc_rejected[str(size)] = False
        except ad.Reject:
            trunc_rejected[str(size)] = True
    results['j5984_all_16_truncated_rejected'] = all(trunc_rejected.values())
    results['j5984_truncated_detail'] = trunc_rejected

    # 163-byte local rsrc0 layout (deliberately unsupported)
    rsrc0 = make_163_rsrc0(ad, bytes(11))
    try:
        ad.parse(rsrc0)
        results['rsrc0_163b_rejected'] = False
    except ad.Reject as exc:
        results['rsrc0_163b_rejected'] = True
        results['rsrc0_163b_reason'] = str(exc)

    # Live macOS ditto --sequesterRsrc test on synthetic temp file
    if os.uname().sysname == 'Darwin':
        with tempfile.TemporaryDirectory(prefix='J5994-ditto-') as td:
            tdp = Path(td)
            src = tdp / 'src'
            src.mkdir()
            (src / 'sample.txt').write_bytes(b'hello')
            zpath = tdp / 'sample.zip'
            subprocess.run(['ditto', '-c', '-k', '--sequesterRsrc', str(src), str(zpath)], check=True)
            with zipfile.ZipFile(zpath) as zf:
                twins = [n for n in zf.namelist() if n.endswith('/._sample.txt') or n == '._sample.txt']
                if twins:
                    raw = zf.read(twins[0])
                    results['live_ditto_size'] = len(raw)
                    try:
                        ad.parse(raw)
                        results['live_ditto_163b_rejected'] = False
                    except ad.Reject as exc:
                        results['live_ditto_163b_rejected'] = True
                        results['live_ditto_reason'] = str(exc)

    # Exhaustive binary mutations
    def mut(offset: int, patch_bytes: bytes) -> bytes:
        return good[:offset] + patch_bytes + good[offset + len(patch_bytes):]

    mutations = {
        'applesingle_magic': mut(0, struct.pack('>I', 0x00051600)),
        'zero_magic': mut(0, bytes(4)),
        'bad_version': mut(4, struct.pack('>I', 0x00020001)),
        'lowercase_filler': mut(8, b'mac os x        '),
        'count_0': mut(24, struct.pack('>H', 0)),
        'count_1': mut(24, struct.pack('>H', 1)),
        'count_3': mut(24, struct.pack('>H', 3)),
        'swapped_ids_2_9': mut(26, struct.pack('>I', 2))[:38] + struct.pack('>I', 9) + good[42:],
        'dup_ids_9_9': mut(38, struct.pack('>I', 9)),
        'dup_ids_2_2': mut(26, struct.pack('>I', 2)),
        'off1_52': mut(30, struct.pack('>I', 52)),
        'len1_gap': mut(34, struct.pack('>I', 3759)),
        'len1_overlap': mut(34, struct.pack('>I', 3761)),
        'off2_3811': mut(42, struct.pack('>I', 3811)),
        'len2_0': mut(46, struct.pack('>I', 0)),
        'len2_285': mut(46, struct.pack('>I', 285)),
        'len2_287': mut(46, struct.pack('>I', 287)),
        'finderinfo_byte_50': mut(50, b'\x01'),
        'finderinfo_byte_81': mut(81, b'\x01'),
        'finderinfo_pad_82': mut(82, b'\x01'),
        'finderinfo_pad_83': mut(83, b'\x01'),
        'bad_attr_magic': mut(84, b'XATT'),
        'attr_debug_nonzero': mut(88, struct.pack('>I', 1)),
        'attr_total_mismatch': mut(92, struct.pack('>I', 3809)),
        'attr_dstart_mismatch': mut(96, struct.pack('>I', 156)),
        'attr_dlen_mismatch': mut(100, struct.pack('>I', 12)),
        'attr_reserved_first': mut(104, b'\x01'),
        'attr_reserved_last': mut(115, b'\x01'),
        'attr_flags_nonzero': mut(116, struct.pack('>H', 1)),
        'attr_count_0': mut(118, struct.pack('>H', 0)),
        'attr_count_2': mut(118, struct.pack('>H', 2)),
        'ent_voff_gap_156': mut(96, struct.pack('>I', 156))[:120] + struct.pack('>I', 156) + good[124:],
        'ent_vlen_0': mut(100, struct.pack('>I', 0))[:124] + struct.pack('>I', 0) + good[128:],
        'ent_vlen_129': mut(100, struct.pack('>I', 129))[:124] + struct.pack('>I', 129) + good[128:],
        'ent_eflags_nonzero': mut(128, struct.pack('>H', 1)),
        'ent_nlen_20': mut(130, b'\x14'),
        'ent_nlen_22': mut(130, b'\x16'),
        'wrong_xattr_name': mut(131, b'com.apple.quarantine\x00'),
        'trailing_nonzero_163': mut(163, b'\x01'),
        'trailing_nonzero_3809': mut(3809, b'\x01'),
        'rsrc_flip_first': mut(3810, b'\xff'),
        'rsrc_flip_last': mut(4095, b'\x00'),
        'size_0': b'',
        'size_25': good[:25],
        'size_49': good[:49],
        'size_4095': good[:4095],
        'size_4097': good + b'\x00',
    }
    mut_results = {}
    for label, blob in mutations.items():
        try:
            ad.parse(blob)
            mut_results[label] = False
        except ad.Reject:
            mut_results[label] = True
    results['mutations_total'] = len(mut_results)
    results['mutations_all_rejected'] = all(mut_results.values())
    results['mutations_failed'] = [k for k, v in mut_results.items() if not v]

    # Dead code / unused imports verification
    src_text = Path(ad.__file__).read_text()
    results['dead_code_len2_eq_0_branch'] = 'len2 == 0 or data[off2:] == BLANK_RSRC' in src_text
    results['unused_imports_present'] = all(x in src_text for x in ('import hashlib', 'import os', 'import stat'))
    return results


def run_proposal_adversarial(ad, p) -> dict:
    out = {}
    good_sidecar = make_valid_4096(ad, bytes(11))

    def make_tree(base: Path):
        dest = base / 'dest'
        dest.mkdir()
        (dest / 'f').write_bytes(b'payload')
        (dest / 'sub').mkdir()
        (dest / 'sub' / 'g').write_bytes(b'other')
        (dest / 'link').symlink_to('external-target')
        expected = {
            'f': ('file', p.digest(b'payload')),
            'sub': ('dir', ''),
            'sub/g': ('file', p.digest(b'other')),
            'link': ('symlink', p.digest(b'external-target')),
        }
        (dest / p.SUMS).write_bytes(p.sums_bytes(expected))
        return dest, expected

    # --- F1: Payload-owned ._* regular files > 4096 bytes and MAX_SIDECARS=0 ---
    with tempfile.TemporaryDirectory(prefix='J5994-f1-') as td:
        root = Path(os.path.realpath(td))
        dest, expected = make_tree(root)
        # Small payload-owned ._owned_small (100B, no owned_small partner) -> passes normally
        (dest / '._owned_small').write_bytes(b'A' * 100)
        expected['._owned_small'] = ('file', p.digest(b'A' * 100))
        (dest / p.SUMS).write_bytes(p.sums_bytes(expected))
        now = dt.datetime(2026, 12, 15, 2, tzinfo=dt.timezone.utc)
        with p.Anchor(str(dest)) as a:
            rec = p.verify_proposal(a, expected, p.Deadline(lambda: now))
            out['f1_payload_dot_underscore_100b_passes'] = (rec['metadata'] == {})
            try:
                with patch.object(p, 'MAX_SIDECARS', 0):
                    p.verify_proposal(a, expected, p.Deadline(lambda: now))
                out['f1_payload_dot_underscore_100b_rejected_when_max_sidecars_0'] = False
            except p.Stop as exc:
                out['f1_payload_dot_underscore_100b_rejected_when_max_sidecars_0'] = True
                out['f1_max_sidecars_0_error'] = str(exc)

        # Large payload-owned ._owned_large (5000B, no owned_large partner) -> falsely rejected by scan()!
        (dest / '._owned_large').write_bytes(b'B' * 5000)
        expected['._owned_large'] = ('file', p.digest(b'B' * 5000))
        (dest / p.SUMS).write_bytes(p.sums_bytes(expected))
        with p.Anchor(str(dest)) as a:
            try:
                p.verify_proposal(a, expected, p.Deadline(lambda: now))
                out['f1_payload_dot_underscore_5000b_falsely_rejected'] = False
            except p.Stop as exc:
                out['f1_payload_dot_underscore_5000b_falsely_rejected'] = True
                out['f1_5000b_error'] = str(exc)

    # --- F2: Deadline defects ---
    f2 = {}
    t_055959 = dt.datetime(2026, 12, 15, 5, 59, 59, tzinfo=dt.timezone.utc)
    t_055459 = dt.datetime(2026, 12, 15, 5, 54, 59, tzinfo=dt.timezone.utc)
    t_055500 = dt.datetime(2026, 12, 15, 5, 55, 0, tzinfo=dt.timezone.utc)
    t_005959 = dt.datetime(2026, 12, 15, 0, 59, 59, 999999, tzinfo=dt.timezone.utc)
    t_010000 = dt.datetime(2026, 12, 15, 1, 0, 0, tzinfo=dt.timezone.utc)

    # Unchecked reserve <= 0 / negative / bool / -inf
    for label, rval in [('reserve_0', 0), ('reserve_neg_3600', -3600), ('reserve_false', False), ('reserve_neg_inf', float('-inf'))]:
        try:
            d = p.Deadline(lambda: t_055959, monotonic=lambda: 100.0, reserve=rval)
            f2[f'admits_{label}_at_055959'] = True
            off = d.stop - 100.0
            f2[f'{label}_stop_offset_s'] = 'inf' if off == float('inf') else off
        except Exception as exc:
            f2[f'admits_{label}_at_055959'] = False
            f2[f'{label}_err'] = str(exc)

    # Default reserve=300 at 05:54:59 admits with 1s work budget
    d_1s = p.Deadline(lambda: t_055459, monotonic=lambda: 0.0)
    f2['default_admits_1s_work_budget_at_055459'] = (d_1s.stop == 1.0)

    # Wall-clock forward jump into 300s shutdown reserve passes check()
    cur = [dt.datetime(2026, 12, 15, 5, 0, 0, tzinfo=dt.timezone.utc)]
    mono = [0.0]
    d_fwd = p.Deadline(lambda: cur[0], monotonic=lambda: mono[0], reserve=300)
    cur[0] = dt.datetime(2026, 12, 15, 5, 56, 0, tzinfo=dt.timezone.utc)
    mono[0] = 1.0
    try:
        d_fwd.check()
        f2['wall_jump_into_reserve_0556_passes_check'] = True
    except p.Stop:
        f2['wall_jump_into_reserve_0556_passes_check'] = False

    # Wall-clock rollback to prior day afternoon (outside 01:00-06:00!) passes check()
    cur2 = [dt.datetime(2026, 12, 15, 2, 0, 0, tzinfo=dt.timezone.utc)]
    mono2 = [0.0]
    d_back = p.Deadline(lambda: cur2[0], monotonic=lambda: mono2[0], reserve=300)
    cur2[0] = dt.datetime(2026, 12, 14, 15, 0, 0, tzinfo=dt.timezone.utc)
    mono2[0] = 1.0
    try:
        d_back.check()
        f2['wall_rollback_prior_day_1500_passes_check'] = True
    except p.Stop:
        f2['wall_rollback_prior_day_1500_passes_check'] = False

    # Standard boundaries
    for label, ts in [('005959_stop', t_005959), ('055500_stop', t_055500),
                      ('naive_stop', dt.datetime(2026, 12, 15, 2, 0, 0)),
                      ('offset_plus1_stop', dt.datetime(2026, 12, 15, 2, 0, 0, tzinfo=dt.timezone(dt.timedelta(hours=1))))]:
        try:
            p.Deadline(lambda t=ts: t)
            f2[label] = False
        except p.Stop:
            f2[label] = True
    p.Deadline(lambda: t_010000)
    f2['010000_pass'] = True
    out['f2_deadline'] = f2

    # --- F3: Anchor double-close, //path bypass, and lease() detachment race ---
    f3 = {}
    with tempfile.TemporaryDirectory(prefix='J5994-f3-') as td:
        root = Path(os.path.realpath(td))
        d1 = root / 'd1'
        d1.mkdir()

        # 3a: Double close raises EBADF and can close unrelated newly-opened fd!
        a = p.Anchor(str(d1))
        stale_fd = a.fd
        a.close()
        try:
            a.close()
            f3['double_close_ebadf'] = False
        except OSError as exc:
            f3['double_close_ebadf'] = (exc.errno == errno.EBADF)

        a2 = p.Anchor(str(d1))
        reused_target = root / 'unrelated.txt'
        reused_target.write_bytes(b'keep-open')
        a2.close()
        # Open unrelated files until one gets a2.fd (usually immediate on POSIX)
        opened = []
        hit = None
        for _ in range(32):
            fd_new = os.open(str(reused_target), os.O_RDONLY)
            opened.append(fd_new)
            if fd_new == a2.fd:
                hit = fd_new
                break
        if hit is not None:
            a2.close()  # Bug: closes unrelated fd!
            try:
                os.fstat(hit)
                f3['double_close_closed_unrelated_fd'] = False
            except OSError as exc:
                f3['double_close_closed_unrelated_fd'] = (exc.errno == errno.EBADF)
                opened.remove(hit)
        for fd_rem in opened:
            os.close(fd_rem)

        # 3b: POSIX double-leading-slash bypasses Anchor normpath guard
        dbl = '//' + str(d1).lstrip('/')
        try:
            p.Anchor(dbl)
            f3['double_slash_rejected_with'] = 'ACCEPTED'
        except p.Stop:
            f3['double_slash_rejected_with'] = 'Stop'
        except OSError as exc:
            f3['double_slash_rejected_with'] = f'OSError:{type(exc).__name__}'

        # 3c: lease() lock-inode detachment race allows dual concurrent holders
        lock_dir = root / 'locks'
        lock_dir.mkdir()
        real_flock = p.fcntl.flock
        swapped = []

        def swap_before_flock(fd, op):
            if not swapped:
                swapped.append(True)
                os.unlink(lock_dir / 'proposal.lock')
                (lock_dir / 'proposal.lock').write_bytes(b'new-inode')
            return real_flock(fd, op)

        with p.Anchor(str(lock_dir)) as la:
            with patch.object(p.fcntl, 'flock', side_effect=swap_before_flock):
                with p.lease(la):
                    # While holder 1 holds lease on detached inode, holder 2 also acquires lease!
                    with patch.object(p.fcntl, 'flock', side_effect=real_flock):
                        with p.lease(la):
                            f3['lease_dual_holder_on_detached_inode'] = True

        # 3d: Symlink middle ancestor rejected
        real_sub = root / 'real_sub' / 'leaf'
        real_sub.mkdir(parents=True)
        sym_mid = root / 'sym_mid'
        sym_mid.symlink_to(root / 'real_sub', target_is_directory=True)
        try:
            p.Anchor(str(sym_mid / 'leaf'))
            f3['middle_symlink_rejected'] = False
        except (OSError, p.Stop) as exc:
            f3['middle_symlink_rejected'] = True
            f3['middle_symlink_exc'] = type(exc).__name__

        # 3e: save_receipt hardcoded filename collides on second receipt
        rstore = root / 'rstore'
        rstore.mkdir()
        with p.Anchor(str(rstore)) as ra:
            p.save_receipt(ra, {'id': 1})
            try:
                p.save_receipt(ra, {'id': 2})
                f3['save_receipt_second_call_collides'] = False
            except FileExistsError:
                f3['save_receipt_second_call_collides'] = True

    out['f3_anchor_lease'] = f3

    # --- F4: Hardlinked symlinks, canonical edge cases, J5992-F1 check, bounds, special files ---
    f4 = {}
    with tempfile.TemporaryDirectory(prefix='J5994-f4-') as td:
        root = Path(os.path.realpath(td))
        dest, expected = make_tree(root)
        now = dt.datetime(2026, 12, 15, 2, tzinfo=dt.timezone.utc)

        # 4a: Hardlinked symlink accepted by scan()/verify_proposal()!
        try:
            os.link(dest / 'link', dest / 'link_hard', follow_symlinks=False)
            nlink = os.lstat(dest / 'link').st_nlink
            f4['macos_hardlink_symlink_nlink'] = nlink
            expected_hl = dict(expected, link_hard=('symlink', p.digest(b'external-target')))
            (dest / p.SUMS).write_bytes(p.sums_bytes(expected_hl))
            with p.Anchor(str(dest)) as a:
                try:
                    p.verify_proposal(a, expected_hl, p.Deadline(lambda: now))
                    f4['hardlinked_symlink_accepted'] = True
                except p.Stop:
                    f4['hardlinked_symlink_accepted'] = False
            (dest / 'link_hard').unlink()
            (dest / p.SUMS).write_bytes(p.sums_bytes(expected))
        except OSError as exc:
            f4['hardlinked_symlink_test_error'] = str(exc)

        # 4b: Hardlinked sidecar rejected
        (dest / '._f').write_bytes(good_sidecar)
        os.link(dest / '._f', dest / '._sub')
        with p.Anchor(str(dest)) as a:
            try:
                p.verify_proposal(a, expected, p.Deadline(lambda: now))
                f4['hardlinked_sidecar_rejected'] = False
            except p.Stop as exc:
                f4['hardlinked_sidecar_rejected'] = True
                f4['hardlinked_sidecar_err'] = str(exc)
        (dest / '._f').unlink()
        (dest / '._sub').unlink()

        # 4c: FIFO rejected
        os.mkfifo(dest / 'pipe')
        with p.Anchor(str(dest)) as a:
            try:
                p.verify_proposal(a, expected, p.Deadline(lambda: now))
                f4['fifo_rejected'] = False
            except p.Stop:
                f4['fifo_rejected'] = True
        (dest / 'pipe').unlink()

        # 4d: Unreadable file fails closed
        (dest / 'f').chmod(0o000)
        with p.Anchor(str(dest)) as a:
            try:
                p.verify_proposal(a, expected, p.Deadline(lambda: now))
                f4['unreadable_file_fails_closed'] = False
            except (p.Stop, PermissionError) as exc:
                f4['unreadable_file_fails_closed'] = True
                f4['unreadable_file_exc'] = type(exc).__name__
        (dest / 'f').chmod(0o644)

        # 4e: Same-bytes sidecar unlink+recreate between pass 1 and pass 2 caught by identity equality
        (dest / '._f').write_bytes(good_sidecar)
        def replace_sidecar_same_bytes():
            (dest / '._f').unlink()
            # create a throwaway file first to avoid immediate inode reuse
            tmpf = dest / '_tmp_bump'
            tmpf.write_bytes(b'x')
            (dest / '._f').write_bytes(good_sidecar)
            tmpf.unlink()
        with p.Anchor(str(dest)) as a:
            try:
                p.verify_proposal(a, expected, p.Deadline(lambda: now), between=replace_sidecar_same_bytes)
                f4['same_bytes_sidecar_recreate_caught'] = False
            except p.Stop:
                f4['same_bytes_sidecar_recreate_caught'] = True
        (dest / '._f').unlink()

        # 4f: ._SHA256SUMS.txt in source payload rejected
        (dest / '._SHA256SUMS.txt').write_bytes(b'payload-bytes')
        exp_amb = dict(expected, **{'._SHA256SUMS.txt': ('file', p.digest(b'payload-bytes'))})
        (dest / p.SUMS).write_bytes(p.sums_bytes(exp_amb))
        with p.Anchor(str(dest)) as a:
            try:
                p.verify_proposal(a, exp_amb, p.Deadline(lambda: now))
                f4['dot_underscore_sums_in_payload_rejected'] = False
            except p.Stop:
                f4['dot_underscore_sums_in_payload_rejected'] = True
        (dest / '._SHA256SUMS.txt').unlink()
        (dest / p.SUMS).write_bytes(p.sums_bytes(expected))

        # 4g: Empty payload {} works cleanly
        empty_dest = root / 'empty_dest'
        empty_dest.mkdir()
        (empty_dest / p.SUMS).write_bytes(b'')
        with p.Anchor(str(empty_dest)) as a:
            rec_empty = p.verify_proposal(a, {}, p.Deadline(lambda: now))
            f4['empty_payload_passes'] = (rec_empty['metadata'] == {} and rec_empty['payload'] == {})

        # 4h: Depth 64 accepted, depth 65 rejected
        deep = root / 'deep'
        deep.mkdir()
        cur_dir = deep
        parts_list = []
        for i in range(63):
            name = f'd{i}'
            cur_dir = cur_dir / name
            cur_dir.mkdir()
            parts_list.append(name)
        (cur_dir / 'leaf').write_bytes(b'ok')
        exp_deep = {}
        pref = ''
        for nm in parts_list:
            pref = f'{pref}/{nm}' if pref else nm
            exp_deep[pref] = ('dir', '')
        exp_deep[f'{pref}/leaf'] = ('file', p.digest(b'ok'))
        (deep / p.SUMS).write_bytes(p.sums_bytes(exp_deep))
        with p.Anchor(str(deep)) as a:
            p.verify_proposal(a, exp_deep, p.Deadline(lambda: now))
            f4['depth_64_passes'] = True
        d64 = cur_dir / 'd63'
        d64.mkdir()
        (d64 / 'too_deep').write_bytes(b'no')
        with p.Anchor(str(deep)) as a:
            try:
                p.scan(a, p.Deadline(lambda: now))
                f4['depth_65_rejected'] = False
            except p.Stop:
                f4['depth_65_rejected'] = True

    # 4i: canonical() NUL byte and surrogateescape behavior
    try:
        p.canonical('a\x00b')
        f4['canonical_accepts_nul_byte'] = True
    except p.Stop:
        f4['canonical_accepts_nul_byte'] = False

    try:
        p.canonical('bad\udcff')
        f4['canonical_accepts_surrogate'] = True
    except p.Stop:
        f4['canonical_accepts_surrogate'] = False
    try:
        p.sums_bytes({'bad\udcff': ('file', '0' * 64)})
        f4['sums_bytes_surrogate_exc'] = 'NONE'
    except Exception as exc:
        f4['sums_bytes_surrogate_exc'] = type(exc).__name__

    # 4j: J5992-F1 comparison: orphan ._SHA256SUMS.txt, orphan sub/._g, mismatched sub/g
    side_h = p.digest(good_sidecar)
    j5992_f1 = {}
    # Case 1: ._SHA256SUMS.txt without SHA256SUMS.txt
    exp1 = {'f': ('file', 'h1'), p.SUMS: ('file', 'hs')}
    have1 = {'f': ('file', 'h1'), '._SHA256SUMS.txt': ('file', side_h)}
    try:
        p.split(have1, {'._SHA256SUMS.txt': good_sidecar}, exp1)
        j5992_f1['orphan_dot_sums_without_sums_rejected'] = False
    except p.Stop:
        j5992_f1['orphan_dot_sums_without_sums_rejected'] = True
    # Case 2: sub/._g without sub/g
    exp2 = {'sub': ('dir', ''), 'sub/g': ('file', 'hg'), p.SUMS: ('file', 'hs')}
    have2 = {'sub': ('dir', ''), 'sub/._g': ('file', side_h), p.SUMS: ('file', 'hs')}
    try:
        p.split(have2, {'sub/._g': good_sidecar}, exp2)
        j5992_f1['orphan_sub_g_without_sub_g_rejected'] = False
    except p.Stop:
        j5992_f1['orphan_sub_g_without_sub_g_rejected'] = True
    # Case 3: sub/._g with mismatched sub/g
    have3 = {'sub': ('dir', ''), 'sub/g': ('file', 'WRONG'), 'sub/._g': ('file', side_h), p.SUMS: ('file', 'hs')}
    try:
        p.split(have3, {'sub/._g': good_sidecar}, exp2)
        j5992_f1['twin_for_mismatched_sub_g_rejected'] = False
    except p.Stop:
        j5992_f1['twin_for_mismatched_sub_g_rejected'] = True
    # Case 4: ._., ._.., sub/._., ._
    for bad_name in ('._.', '._..', 'sub/._.', '._'):
        have_b = {'sub': ('dir', ''), 'f': ('file', 'h1'), p.SUMS: ('file', 'hs'), bad_name: ('file', side_h)}
        exp_b = {'sub': ('dir', ''), 'f': ('file', 'h1'), p.SUMS: ('file', 'hs')}
        try:
            p.split(have_b, {bad_name: good_sidecar}, exp_b)
            j5992_f1[f'reject_{bad_name}'] = False
        except p.Stop:
            j5992_f1[f'reject_{bad_name}'] = True
    f4['j5992_f1_and_special_names'] = j5992_f1
    out['f4_scan_split_verify'] = f4
    return out


def run_legacy_j5983_check(sandbox: Path) -> dict:
    sys.path.insert(0, str(sandbox / 'jobs/reviews/J5983'))
    sys.path.insert(0, str(sandbox / 'jobs/reviews/J4981'))
    s = load_module('j5983_sweep_v02', sandbox / 'jobs/reviews/J5983/sweep_v02.py')
    out = {}
    with tempfile.TemporaryDirectory(prefix='J5994-legacy-') as td:
        root = Path(os.path.realpath(td))
        src = root / 'src'
        src.mkdir()
        (src / 'file').write_bytes(b'hello')
        arch = root / 'archive'
        arch.mkdir()
        dest = arch / 'WRONG_DEST_BASENAME'
        dest.mkdir()
        (dest / 'file').write_bytes(b'hello')
        row = {'root': str(src), 'archive_destination_id': 'EXPECTED_ID_123', 'file_only': False}
        baseline = s.payload(row)
        # Defect 1: verify() STILL accepts missing SHA256SUMS.txt
        try:
            s.verify(row, str(dest), baseline)
            out['legacy_v02_still_accepts_missing_sums'] = True
        except s.Stop:
            out['legacy_v02_still_accepts_missing_sums'] = False
        # Defect 2: checked_paths() STILL ignores archive_destination_id mismatch
        try:
            s.checked_paths(row, str(dest), str(arch))
            out['legacy_v02_still_ignores_dest_id_mismatch'] = True
        except s.Stop:
            out['legacy_v02_still_ignores_dest_id_mismatch'] = False
        # Check macOS xattr on dest root directory itself
        if os.uname().sysname == 'Darwin':
            res = subprocess.run(['xattr', '-s', str(dest)], capture_output=True, text=True, check=True)
            out['local_apfs_dest_dir_xattrs'] = sorted(res.stdout.splitlines())
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default=str(Path(__file__).resolve().parents[3]))
    ap.add_argument('--out-json', default='')
    args = ap.parse_args()
    repo = Path(args.repo).resolve()

    report = {
        'generated_utc': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'git_and_hashes': check_git_and_hashes(repo),
    }

    with tempfile.TemporaryDirectory(prefix='J5994-sandbox-') as td:
        sandbox = Path(os.path.realpath(td))
        extract_sandbox(repo, sandbox)
        report['producer_suites'] = run_producer_suites(sandbox)

        j5989_dir = sandbox / 'jobs/reviews/J5989'
        sys.path.insert(0, str(j5989_dir))
        ad = load_module('appledouble', j5989_dir / 'appledouble.py')
        p = load_module('paired_proposal', j5989_dir / 'paired_proposal.py')

        report['parser_adversarial'] = run_parser_adversarial(ad)
        report['proposal_adversarial'] = run_proposal_adversarial(ad, p)
        report['legacy_j5983_check'] = run_legacy_j5983_check(sandbox)

    text = json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + '\n'
    if args.out_json:
        Path(args.out_json).write_text(text)
    print(text)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
