#!/usr/bin/env python3
"""J5992 independent non-producer verification of HOS PR #1127 (J5991) at e6affff01701254037b3edfb20633c846f8c4e63.

Reads git objects and runs synthetic local fixtures in an isolated TemporaryDirectory only.
Performs zero NAS access, zero production copy/removal, zero spend, and zero rule edits.
"""
import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import stat
import struct
import subprocess
import sys
import tempfile

EXPECTED_PR_HEAD = "e6affff01701254037b3edfb20633c846f8c4e63"
EXPECTED_V02_HEAD = "aeb224fbf34923381cce0ed69a065d6a3ad819a5"
EXPECTED_HASHES = {
    "jobs/reviews/J4981/r2_preflight.py": "05b09e11a87c4feb67dd5c0db9bd20f13db214f1c7b8d7fb44140f8155b6923f",
    "jobs/reviews/J5983/sweep_v02.py": "8e6d765c7af9ce4b18f7f8fafb98f8a3ff21b81e1047fe37b1a27db7fd3ff200",
    "jobs/reviews/J5991/appledouble_v01.py": "11585a71d77309a40e7c86a61159e00ee799fedf17b112b5f2ff661753172329",
    "jobs/reviews/J5991/sweep_v03.py": "7ad30d4e0d656dad460f1e1e36a277955f044704aa899ac72d4eb42513dba878",
    "jobs/reviews/J5991/test_appledouble_v01.py": "4042ab313c0a6d73f064aeaaf3edf9ec8f4536d4536474a4491c4c6f4001c203",
    "jobs/reviews/J5991/test_sweep_v03.py": "2c77af79bd372bf1790a122dbfba5963724bb65c286bf9e59e5fb0f5ef41ed93",
    "~/_desk/J5926/sweep.py": "c1ae1296b2588249cd1ef51da0af79f05b0b43075f7d36ade378b3ce18b67926",
}
EXPECTED_NAS_4096_SHA = "ed495ce473697c3f7e9dc4559ac0e31d857730418767a52acb1c721b8bd15733"
PROVENANCE_VALUE = bytes.fromhex("010200eced6af9b67c70f0")
UTC = dt.timezone.utc


def T(h, m=0, s=0, us=0):
    return dt.datetime(2026, 12, 16, h, m, s, us, tzinfo=UTC)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_bytes(repo: Path, rev: str, rel: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{rev}:{rel}"])


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def build_ad(ad_mod, value=PROVENANCE_VALUE, big=True, names=None, finder=bytes(32), rsrc=None, fi_len_override=None):
    names = (ad_mod.PROVENANCE,) if names is None else names
    fi_len = (0xEB0 if big else None) if fi_len_override is None else fi_len_override
    ents = b""
    off = ad_mod.ATTR_OFF + ad_mod.ATTR_HDR.size
    for nm in names:
        off += ad_mod.ATTR_ENT.size + len(nm)
        off = (off + 3) & ~3
    dstart = off
    cur, vals = dstart, b""
    for nm in names:
        e = ad_mod.ATTR_ENT.pack(cur, len(value), 0, len(nm)) + nm
        ents += e + bytes(((len(e) + 3) & ~3) - len(e))
        vals += value
        cur += len(value)
    body_end = dstart + len(vals)
    if fi_len is None:
        fi_len = body_end - ad_mod.FI_OFF
    rsrc = (ad_mod.BLANK_RSRC if big else b"") if rsrc is None else rsrc
    off2 = ad_mod.FI_OFF + fi_len
    hdr = ad_mod.ATTR_HDR.pack(b"ATTR", 0, off2, dstart, len(vals), bytes(12), 0, len(names))
    fi = finder + bytes(2) + hdr + ents + vals
    fi += bytes(fi_len - len(fi))
    head = struct.pack(">II16sH", ad_mod.MAGIC, ad_mod.VERSION, ad_mod.FILLER, 2)
    head += struct.pack(">III", 9, ad_mod.FI_OFF, fi_len) + struct.pack(">III", 2, off2, len(rsrc))
    return head + fi + rsrc


def make_fixture(prefix="J5992-fx-"):
    td = tempfile.TemporaryDirectory(prefix=prefix)
    base = Path(os.path.realpath(td.name))
    root = base / "source"
    archive = base / "archive"
    dest = archive / "2026-12-16" / "J5296-stale-readers-r2-v03" / "J0000__fixture"
    root.mkdir()
    archive.mkdir()
    (root / "file").write_bytes(b"payload")
    (root / "nested").mkdir()
    (root / "nested" / "other").write_bytes(b"other")
    (root / "link").symlink_to("file")
    row = dict(root=str(root), files=[str(root / "file")], archive_destination_id="J0000__fixture")
    clock = [T(2, 0, 0)]
    win_flag = [True]
    probes = dict(
        window=lambda: win_flag[0],
        mounted=lambda: True,
        now=lambda: clock[0],
        usage=lambda *a: [],
        preservation=lambda *a: [],
    )
    return td, base, root, archive, dest, row, clock, win_flag, probes


def run_bounded_python(code: str, cwd: Path, timeout_s: float = 1.5):
    try:
        r = subprocess.run([sys.executable, "-c", code], cwd=str(cwd), capture_output=True, text=True, timeout=timeout_s)
        return dict(timed_out=False, returncode=r.returncode, stdout=r.stdout[-500:], stderr=r.stderr[-500:])
    except subprocess.TimeoutExpired:
        return dict(timed_out=True, returncode=None, stdout="", stderr="TimeoutExpired (non-terminating loop)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(Path(__file__).resolve().parents[3]))
    ap.add_argument("--commit", default=EXPECTED_PR_HEAD)
    ap.add_argument("--skip-local-helper", action="store_true")
    ap.add_argument("--out-json", default="")
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    report = {
        "reviewed_pr_head": args.commit,
        "expected_pr_head": EXPECTED_PR_HEAD,
        "repo_origin_main": subprocess.check_output(["git", "-C", str(repo), "rev-parse", "origin/main"], text=True).strip(),
        "hashes": {},
        "diff_scope": {},
        "producer_reruns": {},
        "sweep_v03_checks": {},
        "appledouble_v01_checks": {},
        "xattr_and_ditto_checks": {},
        "reproduced_defects": [],
    }

    # 1. Verify exact commit diff scope and all file hashes
    changed = subprocess.check_output(
        ["git", "-C", str(repo), "diff", "--name-only", f"origin/main..{args.commit}"], text=True
    ).splitlines()
    report["diff_scope"] = {
        "files_changed": changed,
        "only_j5991_dir": all(p.startswith("jobs/reviews/J5991/") for p in changed) and len(changed) == 7,
        "standing_rules_untouched": not any(
            p.startswith(("jobs/reviews/J4981/", "jobs/reviews/J5926/", "jobs/reviews/J5983/", "studio/"))
            or p == "AGENTS.md"
            for p in changed
        ),
    }

    j5991_files = {}
    for rel, exp in EXPECTED_HASHES.items():
        if rel.startswith("~"):
            p = Path(os.path.expanduser(rel))
            if args.skip_local_helper and not p.exists():
                report["hashes"][rel] = {"expected": exp, "actual": None, "match": None, "note": "skipped"}
                continue
            actual = sha256_bytes(p.read_bytes())
        elif rel.startswith("jobs/reviews/J5983/"):
            actual = sha256_bytes(git_bytes(repo, EXPECTED_V02_HEAD, rel))
        elif rel.startswith("jobs/reviews/J5991/"):
            raw = git_bytes(repo, args.commit, rel)
            j5991_files[Path(rel).name] = raw
            actual = sha256_bytes(raw)
        else:
            actual = sha256_bytes(git_bytes(repo, "origin/main", rel))
        report["hashes"][rel] = {"expected": exp, "actual": actual, "match": actual == exp}

    # Also hash HASHES.txt, REVIEW.md, TEST_RESULTS.txt for complete binding
    for extra in ("HASHES.txt", "REVIEW.md", "TEST_RESULTS.txt"):
        rel = f"jobs/reviews/J5991/{extra}"
        raw = git_bytes(repo, args.commit, rel)
        j5991_files[extra] = raw
        report["hashes"][rel] = {"actual": sha256_bytes(raw), "bytes": len(raw)}

    # Verify J5991/HASHES.txt matches our checked hashes
    hashes_lines = [ln.split(None, 1) for ln in j5991_files["HASHES.txt"].decode().strip().splitlines()]
    report["hashes_txt_consistent"] = all(
        report["hashes"].get(rel, {}).get("actual") == h for h, rel in hashes_lines
    )

    # Extract into isolated temp checkout (no repo mutation, no NAS access)
    with tempfile.TemporaryDirectory(prefix="J5992-sandbox-") as sb:
        sb_path = Path(os.path.realpath(sb))
        j4981_dir = sb_path / "jobs" / "reviews" / "J4981"
        j5991_dir = sb_path / "jobs" / "reviews" / "J5991"
        j4981_dir.mkdir(parents=True)
        j5991_dir.mkdir(parents=True)
        (j4981_dir / "r2_preflight.py").write_bytes(git_bytes(repo, "origin/main", "jobs/reviews/J4981/r2_preflight.py"))
        for fn in ("sweep_v03.py", "test_sweep_v03.py", "appledouble_v01.py", "test_appledouble_v01.py"):
            (j5991_dir / fn).write_bytes(j5991_files[fn])

        # 2. Rerun producer synthetic test suite & J4981 selftest
        r_ut = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", str(j5991_dir), "-p", "test_*.py", "-v"],
            cwd=str(j5991_dir),
            capture_output=True,
            text=True,
        )
        r_pt = subprocess.run(
            [sys.executable, "-m", "pytest", "-v", "test_sweep_v03.py", "test_appledouble_v01.py"],
            cwd=str(j5991_dir),
            capture_output=True,
            text=True,
        )
        r_pf = subprocess.run(
            [sys.executable, str(j4981_dir / "r2_preflight.py"), "selftest"],
            capture_output=True,
            text=True,
        )
        pf_last = r_pf.stdout.strip().splitlines()[-1] if r_pf.stdout.strip() else ""
        report["producer_reruns"] = {
            "unittest_exit": r_ut.returncode,
            "unittest_summary": r_ut.stderr.strip().splitlines()[-3:] if r_ut.stderr.strip() else [],
            "pytest_exit": r_pt.returncode,
            "pytest_summary": r_pt.stdout.strip().splitlines()[-1] if r_pt.stdout.strip() else "",
            "j4981_selftest_exit": r_pf.returncode,
            "j4981_selftest_json": json.loads(pf_last) if pf_last.startswith("{") else pf_last,
            "sweep_v03_imports_appledouble": "appledouble" in j5991_files["sweep_v03.py"].decode(),
        }

        # Load modules for adversarial validation
        s = load_module("sweep_v03_j5992", j5991_dir / "sweep_v03.py")
        ad = load_module("appledouble_v01_j5992", j5991_dir / "appledouble_v01.py")

        sc = report["sweep_v03_checks"]

        # 3A. Sums disappearance / corruption / pre-existing / file_only
        def check_stop(fn, substr=None):
            try:
                fn()
                return {"stopped": False, "error": None}
            except s.Stop as e:
                ok = True if substr is None else (substr in str(e))
                return {"stopped": True, "matched_substr": ok, "error": str(e)}

        # Sums deleted right before verify
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            orig_v = s.verify
            def del_then_verify(r, d, a, b):
                os.unlink(os.path.join(d, s.pf.SUMS))
                return orig_v(r, d, a, b)
            s.verify = del_then_verify
            try:
                sc["sums_deleted_before_verify"] = check_stop(
                    lambda: s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800),
                    "SHA256SUMS.txt missing",
                )
            finally:
                s.verify = orig_v
        finally:
            td.cleanup()

        # Sums overwritten with wrong bytes before verify
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            orig_v = s.verify
            def corrupt_then_verify(r, d, a, b):
                Path(d, s.pf.SUMS).write_bytes(b"corrupt\n")
                return orig_v(r, d, a, b)
            s.verify = corrupt_then_verify
            try:
                sc["sums_corrupted_before_verify"] = check_stop(
                    lambda: s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800),
                    "sums mismatch",
                )
            finally:
                s.verify = orig_v
        finally:
            td.cleanup()

        # Sums swapped to symlink pointing to valid sums between pf.inventory and open() in verify()
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            rec = s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800)
            valid_sums = (dest / s.pf.SUMS).read_bytes()
            ext = base / "external_sums.txt"
            ext.write_bytes(valid_sums)
            orig_inv = s.pf.inventory
            def swap_after_inv(p, *a, **kw):
                res = orig_inv(p, *a, **kw)
                if os.path.abspath(p) == str(dest):
                    os.unlink(dest / s.pf.SUMS)
                    os.symlink(ext, dest / s.pf.SUMS)
                return res
            s.pf.inventory = swap_after_inv
            try:
                s.verify(row, str(dest), str(archive), rec["inventory"])
                sc["verify_sums_reread_follows_symlink_toctou"] = {"followed_symlink": True}
            except Exception as e:
                sc["verify_sums_reread_follows_symlink_toctou"] = {"followed_symlink": False, "error": repr(e)}
            finally:
                s.pf.inventory = orig_inv
        finally:
            td.cleanup()

        # Pre-existing valid SHA256SUMS.txt on partial destination resumes and passes without rewriting sums
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            base_inv = s.payload(row)
            dest.mkdir(parents=True)
            (dest / "file").write_bytes(b"payload")
            (dest / s.pf.SUMS).write_bytes(s.pf.sums_text(base_inv).encode())
            ino_before = os.lstat(dest / s.pf.SUMS).st_ino
            rec = s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800)
            sc["preexisting_valid_sums_partial_resume"] = {
                "status": rec["status"],
                "same_sums_inode": os.lstat(dest / s.pf.SUMS).st_ino == ino_before,
            }
        finally:
            td.cleanup()

        # file_only row happy path + sibling isolation + sibling in dest STOP
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            fdir = base / "fonly"
            fdir.mkdir()
            (fdir / "keep_a.py").write_bytes(b"print(1)\n")
            (fdir / "sibling_untouched.py").write_bytes(b"print(2)\n")
            frow = dict(
                root=str(fdir),
                file_only=True,
                move_only=[str(fdir / "keep_a.py")],
                sha256={"keep_a.py": sha256_bytes(b"print(1)\n")},
                archive_destination_id="J0000__file_only",
            )
            fdest = archive / "2026-12-16" / "ns" / "J0000__file_only"
            rec = s.prepare_copy(frow, str(fdest), str(archive), probes, timeout=600, latest_start_s=1800)
            copied = sorted(p.name for p in fdest.iterdir())
            # Also check unexpected sibling already in dest STOPs
            fdest2 = archive / "2026-12-16" / "ns" / "J0000__file_only_2"
            frow2 = dict(frow, archive_destination_id="J0000__file_only_2")
            fdest2.mkdir(parents=True)
            (fdest2 / "sibling_untouched.py").write_bytes(b"print(2)\n")
            sib_stop = check_stop(
                lambda: s.prepare_copy(frow2, str(fdest2), str(archive), probes, timeout=600, latest_start_s=1800),
                "destination STOP",
            )
            sc["file_only_row"] = {
                "status": rec["status"],
                "copied_names": copied,
                "sibling_excluded": "sibling_untouched.py" not in copied,
                "sibling_in_dest_stops": sib_stop["stopped"],
            }
        finally:
            td.cleanup()

        # 3B. Destination ID binding + DEFECT F2a/F2b
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            # Trailing slash normalization works
            rec = s.prepare_copy(row, str(dest) + "/", str(archive) + "/", probes, timeout=600, latest_start_s=1800)
            # Standalone verify() with WRONG archive_destination_id
            wrong_row = dict(row, archive_destination_id="J9999__WRONG_ID")
            try:
                s.verify(wrong_row, str(dest), str(archive), rec["inventory"])
                bypassed = True
            except s.Stop:
                bypassed = False
            sc["verify_standalone_bypasses_destination_id"] = {"bypassed": bypassed}
            if bypassed:
                report["reproduced_defects"].append(
                    "F2a: sweep_v03.verify() calls check_ancestors() instead of checked_paths(), bypassing archive_destination_id binding on standalone verify()."
                )

            # Bounded subprocess test for check_ancestors() / verify() infinite loop when dest outside archive or dest == archive
            outside = base / "outside" / "J0000__fixture"
            loop_code = (
                f"import sys; sys.path.insert(0, {str(j5991_dir)!r}); import sweep_v03 as s; "
                f"row = {row!r}; s.check_ancestors(row, {str(outside)!r}, {str(archive)!r})"
            )
            loop_outside = run_bounded_python(loop_code, j5991_dir, timeout_s=1.5)
            loop_eq_code = (
                f"import sys; sys.path.insert(0, {str(j5991_dir)!r}); import sweep_v03 as s; "
                f"row = {row!r}; s.check_ancestors(row, {str(archive)!r}, {str(archive)!r})"
            )
            loop_equal = run_bounded_python(loop_eq_code, j5991_dir, timeout_s=1.5)
            sc["check_ancestors_infinite_loop"] = {"dest_outside_archive": loop_outside, "dest_equals_archive": loop_equal}
            if loop_outside["timed_out"] or loop_equal["timed_out"]:
                report["reproduced_defects"].append(
                    "F2b: sweep_v03.check_ancestors() (reachable via verify()) enters an unbounded infinite loop when dest is outside archive or dest == archive."
                )
        finally:
            td.cleanup()

        # 3C. Ancestor substitution (after makedirs before copy, after sums before verify, source root symlink)
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            elsewhere = base / "elsewhere"
            elsewhere.mkdir()
            orig_md = s.os.makedirs
            def swap_on_makedirs(p, exist_ok=False):
                orig_md(p, exist_ok=exist_ok)
                if os.path.abspath(p) == str(dest):
                    ns = archive / "2026-12-16"
                    os.rename(ns, base / "ns_orig")
                    os.symlink(elsewhere, ns)
            s.os.makedirs = swap_on_makedirs
            try:
                res = check_stop(
                    lambda: s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800,
                                           copy_once=lambda *a: (_ for _ in ()).throw(AssertionError("copy ran"))),
                    "unsafe destination ancestor",
                )
            finally:
                s.os.makedirs = orig_md
            sc["ancestor_swapped_right_after_makedirs"] = {**res, "elsewhere_empty": list(elsewhere.iterdir()) == []}
        finally:
            td.cleanup()

        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            real_src = base / "real_src"
            os.rename(root, real_src)
            os.symlink(real_src, root)
            sc["source_root_is_symlink"] = check_stop(
                lambda: s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800,
                                       copy_once=lambda *a: (_ for _ in ()).throw(AssertionError("copy ran")))
            )
        finally:
            td.cleanup()

        # 3D. Time boundaries & DEFECT F3a / F3b
        time_res = {}
        time_res["00_59_59_999999_stops"] = check_stop(lambda: s.window_end(T(0, 59, 59, 999999)))["stopped"]
        time_res["01_00_00_000000_passes"] = s.window_end(T(1, 0, 0, 0)) == T(6, 0, 0, 0)
        time_res["05_59_59_999999_window_passes"] = s.window_end(T(5, 59, 59, 999999)) == T(6, 0, 0, 0)
        time_res["06_00_00_000000_stops"] = check_stop(lambda: s.window_end(T(6, 0, 0, 0)))["stopped"]
        time_res["tz_zero_offset_passes"] = s.window_end(dt.datetime(2026, 12, 16, 2, tzinfo=dt.timezone(dt.timedelta(0)))) == T(6, 0, 0, 0)
        time_res["tz_neg5_stops"] = check_stop(lambda: s.window_end(dt.datetime(2026, 12, 16, 2, tzinfo=dt.timezone(dt.timedelta(hours=-5)))))["stopped"]
        time_res["latest_start_299_stops"] = check_stop(lambda: s.copy_budget(T(2, 0), 600, 299))["stopped"]
        time_res["latest_start_bool_stops"] = check_stop(lambda: s.copy_budget(T(2, 0), 600, True))["stopped"]
        time_res["latest_start_300_at_0555_stops"] = check_stop(lambda: s.copy_budget(T(5, 55, 0), 600, 300), "no safe copy time")["stopped"]
        time_res["latest_start_300_at_0554_budget60"] = s.copy_budget(T(5, 54, 0), 600, 300) == 60
        time_res["latest_start_1800_at_0530_budget1500"] = s.copy_budget(T(5, 30, 0), 3600, 1800) == 1500
        time_res["latest_start_1800_at_0530_00_000001_stops"] = check_stop(lambda: s.copy_budget(T(5, 30, 0, 1), 3600, 1800), "latest-start")["stopped"]

        # DEFECT F3a: Window expires DURING final verify() -> prepare_copy() still returns copy_verified_only
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            orig_v = s.verify
            def slow_verify(r, d, a, b):
                res = orig_v(r, d, a, b)
                clock[0] = T(6, 0, 15)
                win_flag[0] = False
                return res
            s.verify = slow_verify
            try:
                rec = s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800)
                time_res["window_closes_during_final_verify_returned_ok"] = rec["status"] == "copy_verified_only"
                report["reproduced_defects"].append(
                    "F3a: sweep_v03.prepare_copy() does not recheck window_end(now)/window() after final verify(), so a verification finishing past 06:00 UTC still returns copy_verified_only."
                )
            except s.Stop:
                time_res["window_closes_during_final_verify_returned_ok"] = False
            finally:
                s.verify = orig_v
        finally:
            td.cleanup()

        # DEFECT F3b: exit=False (bool) passes diag.get('exit') == 0
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            def bool_exit_copy(r, d, t):
                s.rsync_once(r, d, t)
                return dict(exit=False, timed_out=False, stderr="")
            rec = s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800, copy_once=bool_exit_copy)
            time_res["bool_exit_false_accepted_as_zero"] = rec["status"] == "copy_verified_only"
            if rec["status"] == "copy_verified_only":
                report["reproduced_defects"].append(
                    "F3b: sweep_v03.prepare_copy() checks diag.get('exit') == 0 without type(exit) is int, accepting bool False as exit code 0."
                )
        finally:
            td.cleanup()

        sc["time_and_exit_checks"] = time_res

        # 3E. Interrupted transfers, real TimeoutExpired, and sanitize() privacy boundaries
        interrupted_res = {}

        # Nonzero exit is terminal STOP (single invocation, no in-process retry) with exit/stderr diagnostics
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            calls = [0]
            def fail_once(r, d, t):
                calls[0] += 1
                return dict(exit=23, timed_out=False, stderr="rsync: partial transfer error")
            res = check_stop(
                lambda: s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800, copy_once=fail_once),
                "copy failed",
            )
            interrupted_res["nonzero_exit_single_attempt_terminal"] = {
                "stopped": res["stopped"],
                "copy_calls": calls[0],
                "has_exit_23": "23" in (res["error"] or ""),
                "has_stderr": "partial transfer error" in (res["error"] or ""),
            }
        finally:
            td.cleanup()

        # Interrupted matching subset -> STOP on run 1, fresh run 2 succeeds (resume_same_source)
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            def partial_ok(r, d, t):
                Path(d, "file").write_bytes(b"payload")
                return dict(exit=20, timed_out=False, stderr="SIGINT")
            r1_stop = check_stop(
                lambda: s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800, copy_once=partial_ok),
                "copy failed",
            )
            r2_ok = s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800)
            interrupted_res["matching_subset_retry_succeeds"] = {
                "run1_stopped": r1_stop["stopped"],
                "run2_status": r2_ok["status"],
            }
        finally:
            td.cleanup()

        # Interrupted with rsync temp file -> STOP on run 1 and run 2, temp file untouched
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            def leave_tmp(r, d, t):
                Path(d, ".file.Ab12Cd").write_bytes(b"pay")
                return dict(exit=None, timed_out=True, stderr="timeout")
            r1_stop = check_stop(lambda: s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800, copy_once=leave_tmp))
            r2_stop = check_stop(
                lambda: s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800,
                                       copy_once=lambda *a: (_ for _ in ()).throw(AssertionError("copy ran"))),
                "destination STOP",
            )
            interrupted_res["rsync_temp_blocks_retry_and_preserved"] = {
                "run1_stopped": r1_stop["stopped"],
                "run2_stopped": r2_stop["stopped"],
                "temp_untouched": (dest / ".file.Ab12Cd").read_bytes() == b"pay",
            }
        finally:
            td.cleanup()

        # Interrupted with truncated partial file, wrong symlink target, and truncated sums -> all STOP & untouched
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            dest.mkdir(parents=True)
            (dest / "file").write_bytes(b"pay")
            trunc_stop = check_stop(lambda: s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800), "destination STOP")
            trunc_kept = (dest / "file").read_bytes() == b"pay"
            os.unlink(dest / "file")
            (dest / "link").symlink_to("wrong_target")
            link_stop = check_stop(lambda: s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800), "destination STOP")
            link_kept = os.readlink(dest / "link") == "wrong_target"
            os.unlink(dest / "link")
            (dest / s.pf.SUMS).write_bytes(b"partial-sums")
            sums_stop = check_stop(lambda: s.prepare_copy(row, str(dest), str(archive), probes, timeout=600, latest_start_s=1800), "destination STOP")
            sums_kept = (dest / s.pf.SUMS).read_bytes() == b"partial-sums"
            interrupted_res["corrupt_partials_stop_and_untouched"] = {
                "truncated_file": trunc_stop["stopped"] and trunc_kept,
                "wrong_symlink_target": link_stop["stopped"] and link_kept,
                "truncated_sums": sums_stop["stopped"] and sums_kept,
            }
        finally:
            td.cleanup()

        # Real subprocess TimeoutExpired in rsync_once (Python fake rsync with flushed stderr, no child sleep)
        td, base, root, archive, dest, row, clock, win_flag, probes = make_fixture()
        try:
            fake_bin = base / "bin"
            fake_bin.mkdir()
            fake_rsync = fake_bin / "rsync"
            fake_rsync.write_text(f"#!{sys.executable}\nimport sys, time\nsys.stderr.write('slow transfer stderr\\n')\nsys.stderr.flush()\ntime.sleep(5)\n")
            fake_rsync.chmod(0o755)
            old_path = os.environ["PATH"]
            os.environ["PATH"] = str(fake_bin) + os.pathsep + old_path
            try:
                dest.mkdir(parents=True)
                diag = s.rsync_once(row, str(dest), timeout=0.3)
            finally:
                os.environ["PATH"] = old_path
            interrupted_res["real_timeout_expired_in_rsync_once"] = diag

            # Sanitize privacy boundary check (synthetic RFC 5737 doc IP & .local literal)
            san = s.sanitize(b"rsync: mount 198.51.100.42:/share host.local failed\x07\n")
            interrupted_res["sanitize_checks"] = {
                "escapes_bell": "\\x07" in san,
                "retains_ip_or_local_hostname": ("198.51.100.42" in san and "host.local" in san),
            }
        finally:
            td.cleanup()

        sc["interrupted_and_diagnostics"] = interrupted_res

        # 4. Adversarial validation of appledouble_v01.py
        ac = report["appledouble_v01_checks"]
        good4096 = build_ad(ad, big=True)
        good163 = build_ad(ad, big=False)
        ac["builder_4096_sha256"] = sha256_bytes(good4096)
        ac["builder_4096_matches_observed_nas"] = sha256_bytes(good4096) == EXPECTED_NAS_4096_SHA

        # Verify ALL 16 historical J5984 truncated sidecars against FOUR_MOVES_VERIFICATION.json
        j5984_path = repo / "jobs" / "reviews" / "J5984" / "FOUR_MOVES_VERIFICATION.json"
        j5984 = json.loads(j5984_path.read_text())
        hist_entries = []
        for rk, rdata in j5984["roots"].items():
            for e in rdata["unexpected_entries"]["non_canonical_appledouble_entries"]:
                hist_entries.append((e["size"], e["sha256"], rk, e["rel"]))
        hist_results = []
        for sz, rec_sha, rk, rel in sorted(hist_entries):
            prefix = good4096[:sz]
            prefix_sha_ok = sha256_bytes(prefix) == rec_sha
            try:
                ad.parse(prefix)
                rejected, why = False, None
            except ad.Reject as ex:
                rejected, why = True, str(ex)
            hist_results.append({"size": sz, "prefix_sha_matches_j5984": prefix_sha_ok, "rejected": rejected, "why": why})
        ac["all_16_historical_truncated"] = {
            "count": len(hist_results),
            "all_16_sha_match_j5984": all(x["prefix_sha_matches_j5984"] for x in hist_results),
            "all_16_rejected": all(x["rejected"] for x in hist_results),
            "sizes": [x["size"] for x in hist_results],
        }

        # Exhaustive additional adversarial parse rejections (beyond producer's 26)
        def mut(buf, off, rep):
            return buf[:off] + rep + buf[off + len(rep):]

        adv_cases = {
            "applesingle_magic": mut(good4096, 0, b"\x00\x05\x16\x00"),
            "zero_magic": mut(good4096, 0, b"\x00\x00\x00\x00"),
            "truncated_25B": good4096[:25],
            "truncated_26B": good4096[:26],
            "truncated_38B": good4096[:38],
            "truncated_49B": good4096[:49],
            "bad_version_00020001": mut(good4096, 4, b"\x00\x02\x00\x01"),
            "lowercase_filler": mut(good4096, 8, b"mac os x        "),
            "entry_count_0": mut(good4096, 24, b"\x00\x00"),
            "entry_count_1": mut(good4096, 24, b"\x00\x01"),
            "entry_ids_swapped_2_9": mut(mut(good4096, 26, struct.pack(">I", 2)), 38, struct.pack(">I", 9)),
            "bad_off1_0x34": mut(good4096, 30, struct.pack(">I", 0x34)),
            "gap_between_entries": mut(good4096, 34, struct.pack(">I", 0xEAF)),
            "attr_bad_magic": mut(good4096, 0x54, b"ATTX"),
            "attr_dstart_mismatch": mut(good4096, 0x60, struct.pack(">I", 0x9C)),
            "attr_dlen_mismatch": mut(good4096, 0x64, struct.pack(">I", 12)),
            "attr_reserved_byte0": mut(good4096, 0x68, b"\x01"),
            "attr_reserved_byte11": mut(good4096, 0x73, b"\x01"),
            "attr_flags_nonzero": mut(good4096, 0x74, b"\x00\x01"),
            "attr_count_0": mut(good4096, 0x76, b"\x00\x00"),
            "attr_ent_eflags_nonzero": mut(good4096, 0x80, b"\x00\x01"),
            "attr_nlen_20_no_nul": mut(good4096, 0x82, b"\x14"),
            "attr_nlen_22": mut(good4096, 0x82, b"\x16"),
            "attr_voff_gap_156": mut(mut(good4096, 0x60, struct.pack(">I", 0x9C)), 0x78, struct.pack(">I", 0x9C)),
            "attr_vlen_129": build_ad(ad, value=b"A" * 129, big=True),
            "attr_trailing_nonzero_last_fi_byte": mut(good4096, 0xEE1, b"\x01"),
            "rsrc_first_byte_flip": mut(good4096, 0xEE2, b"\x01"),
            "rsrc_text_byte_flip": mut(good4096, 0xEE2 + 20, b"X"),
            "rsrc_len_285": build_ad(ad, big=True, rsrc=ad.BLANK_RSRC[:285]),
            "rsrc_len_287": build_ad(ad, big=True, rsrc=ad.BLANK_RSRC + b"\x00"),
            "finder_last_byte_nonzero": mut(good4096, 0x51, b"\x01"),
            "pad_second_byte_nonzero": mut(good4096, 0x53, b"\x01"),
            "size_4097": good4096 + b"\x00",
            "value_max_128_valid_check": None,  # handled separately
        }
        adv_rej = {}
        for name, buf in adv_cases.items():
            if buf is None:
                continue
            try:
                ad.parse(buf)
                adv_rej[name] = {"rejected": False, "why": None}
            except ad.Reject as ex:
                adv_rej[name] = {"rejected": True, "why": str(ex)}
        ac["adversarial_parse_rejections"] = {
            "total": len(adv_rej),
            "all_rejected": all(v["rejected"] for v in adv_rej.values()),
            "failures": [k for k, v in adv_rej.items() if not v["rejected"]],
        }
        # Confirm boundary valid value lengths 1 and 128
        ac["valid_value_boundaries"] = {
            "len_1_accepted": ad.parse(build_ad(ad, value=b"A", big=False))["value"] == b"A",
            "len_128_accepted": ad.parse(build_ad(ad, value=b"A" * 128, big=True))["value"] == b"A" * 128,
        }

        # Check producer test_appledouble_v01.py:86 'entry pad' offset 0x95
        try:
            ad.parse(mut(good4096, 0x95, b"\x01"))
            ep_why = None
        except ad.Reject as ex:
            ep_why = str(ex)
        ac["producer_entry_pad_test_0x95"] = {
            "byte_at_0x95_in_good4096": chr(good4096[0x95]),
            "actual_rejection_reason": ep_why,
            "end_ent_mod_4": (ad.ATTR_OFF + ad.ATTR_HDR.size + ad.ATTR_ENT.size + len(ad.PROVENANCE)) % 4,
        }
        if ep_why == "xattr other than com.apple.provenance":
            report["reproduced_defects"].append(
                "F3e: test_appledouble_v01.py:86 ('entry pad': at(0x95, b'\\x01')) mutates byte 'c' of com.apple.provenance\\x00 rather than entry padding; end_ent=152 is already 4-byte aligned so appledouble_v01.py:75 is unreachable."
            )

        # Check spec-vs-parser size looseness (4096B/rsrc0 and 449B/rsrc286)
        rsrc0_4096 = build_ad(ad, big=False, fi_len_override=4096 - ad.FI_OFF, rsrc=b"")
        rsrc286_449 = build_ad(ad, big=False, rsrc=ad.BLANK_RSRC)
        info_r0 = ad.parse(rsrc0_4096)
        info_r286 = ad.parse(rsrc286_449)
        ac["parser_accepts_noncanonical_zero_padded_sizes"] = {
            "4096B_rsrc0_accepted": info_r0["layout"],
            "449B_rsrc286_accepted": info_r286["layout"],
        }
        report["reproduced_defects"].append(
            f"F3c: appledouble_v01.parse() accepts arbitrary zero-padded sizes ({info_r0['layout']}, {info_r286['layout']}), looser than docstring/item 6 naming the 163-byte and 4096-byte forms."
        )

        # DEFECT F1: classify() accepts orphan twins whose partner is absent or mismatched in `have`
        with tempfile.TemporaryDirectory(prefix="J5992-ad-pair-") as pd:
            dpath = Path(os.path.realpath(pd)) / "archive" / "ns" / "dest"
            (dpath / "sub").mkdir(parents=True)
            (dpath / "f").write_bytes(b"x")
            (dpath / "._SHA256SUMS.txt").write_bytes(good4096)
            (dpath / "._sub").write_bytes(good4096)
            (dpath / "sub" / "._g").write_bytes(good4096)
            h_ad = sha256_bytes(good4096)
            expected = {"f": ("file", sha256_bytes(b"x")), "sub": ("dir", None), "sub/g": ("file", "expected_g_sha")}

            # Case 1: ._SHA256SUMS.txt present, SHA256SUMS.txt ABSENT from `have`
            have_no_sums = {"f": expected["f"], "._SHA256SUMS.txt": ("file", h_ad)}
            m1, r1 = ad.classify(str(dpath), have_no_sums, expected)

            # Case 2: sub/._g present, sub/g ABSENT from `have` (partial destination)
            have_missing_partner = {"f": expected["f"], "sub": ("dir", None), "sub/._g": ("file", h_ad)}
            m2, r2 = ad.classify(str(dpath), have_missing_partner, expected)

            # Case 3: sub/._g present, sub/g present with WRONG hash in `have`
            have_bad_partner = {"f": expected["f"], "sub": ("dir", None), "sub/g": ("file", "WRONG"), "sub/._g": ("file", h_ad)}
            m3, r3 = ad.classify(str(dpath), have_bad_partner, expected)

            ac["classify_orphan_partner_defect_F1"] = {
                "sums_twin_without_sums_accepted": ("._SHA256SUMS.txt" in m1 and r1 == []),
                "payload_twin_without_payload_accepted": ("sub/._g" in m2 and r2 == []),
                "payload_twin_with_mismatched_payload_accepted": ("sub/._g" in m3 and r3 == []),
            }
            if ("._SHA256SUMS.txt" in m1 and r1 == []) or ("sub/._g" in m2 and r2 == []):
                report["reproduced_defects"].append(
                    "F1: appledouble_v01.classify() checks partner against expected|{SHA256SUMS.txt} instead of verifying partner is present (and matching) in `have`, accepting orphan ._SHA256SUMS.txt when SHA256SUMS.txt is absent and orphan ._f on partial/mismatched destinations."
                )

            # Edge pairing cases: ._., ._.., sub/._., symlink twin, payload-owned ._f, FIFO twin, symlink parent twin
            (dpath / "link").symlink_to("f")
            (dpath / "._link").write_bytes(good4096)
            (dpath / "._.").write_bytes(good4096)
            (dpath / "._..").write_bytes(good4096)
            (dpath / "sub" / "._.").write_bytes(good4096)
            (dpath / "._owned").write_bytes(b"not-appledouble-payload")
            os.mkfifo(dpath / "._f")
            exp_ext = dict(expected, **{"link": ("symlink", sha256_bytes(b"f")), "._owned": ("file", sha256_bytes(b"not-appledouble-payload"))})
            have_ext = dict(
                exp_ext,
                **{
                    "._link": ("file", h_ad),
                    "._.": ("file", h_ad),
                    "._..": ("file", h_ad),
                    "sub/._.": ("file", h_ad),
                    "._f": ("other", None),
                },
            )
            m4, r4 = ad.classify(str(dpath), have_ext, exp_ext)
            ac["classify_edge_cases"] = {
                "symlink_partner_twin_accepted": "._link" in m4,
                "payload_owned_dot_underscore_kept_as_payload": "._owned" not in m4,
                "rejected_count": len(r4),
                "rejected": r4,
            }

            # Parent twins: check symlink parent twin rejected, dir parent twin rejected, and check missing 'partner' key (F3d)
            arch = dpath.parent.parent
            valid_pt = arch / "ns" / "._dest"
            valid_pt.write_bytes(good4096)
            pm, pr = ad.check_parent_twins(str(dpath), str(arch))
            has_partner_key = "partner" in pm.get(str(valid_pt), {})
            os.unlink(valid_pt)
            ext_valid = arch / "external_valid"
            ext_valid.write_bytes(good4096)
            os.symlink(ext_valid, valid_pt)
            (arch / "._ns").mkdir()
            pm_bad, pr_bad = ad.check_parent_twins(str(dpath), str(arch))
            ac["parent_twins_checks"] = {
                "valid_parent_twin_has_partner_key": has_partner_key,
                "symlink_and_dir_parent_twins_rejected": (pm_bad == {} and len(pr_bad) == 2),
                "rejects": pr_bad,
            }
            if not has_partner_key:
                report["reproduced_defects"].append(
                    "F3d: appledouble_v01.check_parent_twins() omits the 'partner' key required by proposed rule item 8."
                )

            # DEFECT F2c: parent_twins() infinite loop when dest is outside archive
            pt_loop = run_bounded_python(
                f"import sys; sys.path.insert(0, {str(j5991_dir)!r}); import appledouble_v01 as a; "
                f"a.parent_twins({str(Path(pd) / 'outside')!r}, {str(arch)!r})",
                j5991_dir,
                timeout_s=1.5,
            )
            ac["parent_twins_infinite_loop_outside_archive"] = pt_loop
            if pt_loop["timed_out"]:
                report["reproduced_defects"].append(
                    "F2c: appledouble_v01.parent_twins() / check_parent_twins() enters an unbounded infinite loop when dest is outside archive."
                )

        # 5. Xattr claims & live ditto --sequesterRsrc 163-byte layout verification (local /tmp only)
        xc = report["xattr_and_ditto_checks"]
        with tempfile.TemporaryDirectory(prefix="J5992-xattr-") as xd:
            xbase = Path(os.path.realpath(xd))
            xsrc = xbase / "src"
            xdst = xbase / "dst"
            xsrc.mkdir()
            xdst.mkdir()
            (xsrc / "a.txt").write_bytes(b"hello")
            if shutil.which("xattr"):
                subprocess.run(["xattr", "-w", "com.example.j5992", "v", str(xsrc / "a.txt")], check=True)
                env = dict(os.environ, COPYFILE_DISABLE="1", COPY_EXTENDED_ATTRIBUTES_DISABLE="1")
                subprocess.run(["rsync", "-rl", "--ignore-existing", "--", str(xsrc) + "/", str(xdst) + "/"], env=env, check=True)
                (xdst / "SHA256SUMS.txt").write_bytes(b"dummy\n")
                get_x = lambda p: sorted(subprocess.check_output(["xattr", "-s", str(p)], text=True).split())
                xc["src_xattrs"] = get_x(xsrc / "a.txt")
                xc["rsync_dst_xattrs"] = get_x(xdst / "a.txt")
                xc["python_open_sums_xattrs"] = get_x(xdst / "SHA256SUMS.txt")
                xc["apfs_dot_underscore_files_created"] = [p.name for p in xdst.iterdir() if p.name.startswith("._")]
            if shutil.which("ditto") and shutil.which("unzip"):
                zpath = xbase / "seq.zip"
                zout = xbase / "unzipped"
                zout.mkdir()
                subprocess.run(["ditto", "-c", "-k", "--sequesterRsrc", str(xsrc), str(zpath)], check=True)
                subprocess.run(["unzip", "-q", str(zpath), "-d", str(zout)], check=True)
                twin_path = zout / "__MACOSX" / "._a.txt"
                if twin_path.exists():
                    raw_twin = twin_path.read_bytes()
                    # Note: a.txt had com.example.j5992 injected! Test a clean file without injected xattr too.
                    xc["ditto_injected_xattr_twin_rejected"] = False
                    try:
                        ad.parse(raw_twin)
                    except ad.Reject as ex:
                        xc["ditto_injected_xattr_twin_rejected"] = True
                        xc["ditto_injected_why"] = str(ex)
                clean_src = xbase / "clean_src"
                clean_src.mkdir()
                (clean_src / "clean.txt").write_bytes(b"clean")
                z2 = xbase / "clean.zip"
                z2out = xbase / "clean_out"
                z2out.mkdir()
                subprocess.run(["ditto", "-c", "-k", "--sequesterRsrc", str(clean_src), str(z2)], check=True)
                subprocess.run(["unzip", "-q", str(z2), "-d", str(z2out)], check=True)
                ctwin = z2out / "__MACOSX" / "._clean.txt"
                if ctwin.exists():
                    craw = ctwin.read_bytes()
                    cinfo = ad.parse(craw)
                    xc["ditto_clean_provenance_twin"] = {
                        "bytes": len(craw),
                        "layout": cinfo["layout"],
                        "value_len": len(cinfo["value"]),
                        "parsed_ok": True,
                    }

    # Normalize ephemeral temp directory paths in recorded error messages so output is deterministic
    import re
    out_text = json.dumps(report, indent=2, sort_keys=False)
    tmp_roots = {os.path.normpath(tempfile.gettempdir()), os.path.realpath(tempfile.gettempdir()), "/tmp", "/private/tmp"}
    pat = "|".join(re.escape(r) for r in sorted(tmp_roots, key=len, reverse=True))
    out_text = re.sub(rf"(?:{pat})/J5992-[^/\"'\\]+", "<tmp>", out_text)
    if args.out_json:
        Path(args.out_json).write_text(out_text + "\n")
    print(out_text)


if __name__ == "__main__":
    main()
