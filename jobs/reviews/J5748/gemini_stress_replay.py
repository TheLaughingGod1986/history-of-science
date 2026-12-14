#!/usr/bin/env python3
"""Independent offline durability & stress replay for J5748 (J5754 repair in HOS PR #1060).

Tests macOS F_FULLFSYNC failure propagation (file & directory), broken-symlink no-clobber,
ancestor-directory sync failure inside ensure_durable_dir, strict file->directory sync
ordering before Create callback, and real ~/_desk ancestor-chain sync.
Offline only: local temporary files and callback doubles; zero Flow, CDP, Create, or spend.
"""
import argparse
import fcntl
import hashlib
import importlib.util
import json
import os
import stat
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="Path to HOS checkout")
    ap.add_argument("--commit", required=True, help="Exact PR #1060 commit SHA")
    ap.add_argument("--out", help="Optional JSON output path")
    args = ap.parse_args()

    repo = Path(args.repo)
    base_rel = "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py"
    base_path = repo / base_rel
    base_bytes = base_path.read_bytes()
    base_lines = base_bytes.decode("utf-8").splitlines(keepends=True)
    helper_slice = "".join(base_lines[1846:1856]).encode("utf-8")

    with tempfile.TemporaryDirectory() as tmp:
        tdir = Path(tmp)
        drv_bytes = subprocess.check_output(
            ["git", "-C", str(repo), "show", f"{args.commit}:jobs/reviews/J5743/still_driver.py"]
        )
        drv_path = tdir / "still_driver.py"
        drv_path.write_bytes(drv_bytes)

        sys.argv = ["still_driver.py", "offline-stress", str(repo)]
        spec = importlib.util.spec_from_file_location("gemini_reviewed_driver", drv_path)
        drv = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(drv)

        snap = {
            "pending": False,
            "liability": 0,
            "live_balance": 10030,
            "active_reservations": {"TEST": {"active": True}},
            "read_at": "2026-12-14T12:00:00Z",
        }

        evid = tdir / "evid"
        evid.mkdir()
        drv.EVID = evid
        results = {}
        real_fsync = os.fsync
        real_fcntl = fcntl.fcntl

        # 1. File F_FULLFSYNC failure stops before callback and blocks restart
        called = []
        def fail_file_fullfsync(fd, cmd, *a):
            if cmd == getattr(fcntl, "F_FULLFSYNC", -1) and not stat.S_ISDIR(os.fstat(fd).st_mode):
                raise OSError("injected file F_FULLFSYNC failure")
            return real_fcntl(fd, cmd, *a)

        with patch.object(fcntl, "fcntl", fail_file_fullfsync):
            try:
                drv.gated_create("ff_file", snap, lambda: called.append(1))
                caught = False
            except drv.base.GuardError:
                caught = True
        try:
            drv.recovery_check("ff_file")
            rec_stop = False
        except SystemExit:
            rec_stop = True
        results["file_fullfsync_fail_blocks_and_stops_restart"] = caught and not called and rec_stop

        # 2. Directory F_FULLFSYNC failure stops before callback and blocks restart
        called.clear()
        def fail_dir_fullfsync(fd, cmd, *a):
            if cmd == getattr(fcntl, "F_FULLFSYNC", -1) and stat.S_ISDIR(os.fstat(fd).st_mode):
                raise OSError("injected dir F_FULLFSYNC failure")
            return real_fcntl(fd, cmd, *a)

        with patch.object(fcntl, "fcntl", fail_dir_fullfsync):
            try:
                drv.gated_create("ff_dir", snap, lambda: called.append(1))
                caught = False
            except drv.base.GuardError:
                caught = True
        try:
            drv.recovery_check("ff_dir")
            rec_stop = False
        except SystemExit:
            rec_stop = True
        results["dir_fullfsync_fail_blocks_and_stops_restart"] = caught and not called and rec_stop

        # 3. Broken symlink at receipt path refused without clobbering target
        called.clear()
        sym = evid / "sym.pre_create_accounting.json"
        target = evid / "nonexistent_target.json"
        os.symlink(str(target), sym)
        try:
            drv.gated_create("sym", snap, lambda: called.append(1))
            caught = False
        except drv.base.GuardError:
            caught = True
        results["broken_symlink_no_clobber_blocks"] = (
            caught and not called and os.path.islink(sym) and not target.exists()
        )

        # 4. Ancestor directory sync failure inside ensure_durable_dir stops before callback & blocks restart
        called.clear()
        dir_syncs = [0]
        def fail_second_dir_sync(fd):
            if stat.S_ISDIR(os.fstat(fd).st_mode):
                dir_syncs[0] += 1
                if dir_syncs[0] == 2:
                    raise OSError("injected ancestor directory fsync failure")
            return real_fsync(fd)

        with patch.object(os, "fsync", fail_second_dir_sync):
            try:
                drv.gated_create("anc", snap, lambda: called.append(1))
                caught = False
            except drv.base.GuardError:
                caught = True
        try:
            drv.recovery_check("anc")
            rec_stop = False
        except SystemExit:
            rec_stop = True
        results["ancestor_dir_sync_fail_blocks_and_stops_restart"] = caught and not called and rec_stop

        # 5. Strict macOS fsync + F_FULLFSYNC ordering (file before parent dir before callback)
        called.clear()
        events = []
        def log_fsync(fd):
            kind = "dir" if stat.S_ISDIR(os.fstat(fd).st_mode) else "file"
            events.append(("fsync", kind, os.fstat(fd).st_ino))
            return real_fsync(fd)

        def log_fcntl(fd, cmd, *a):
            if cmd == getattr(fcntl, "F_FULLFSYNC", -1):
                kind = "dir" if stat.S_ISDIR(os.fstat(fd).st_mode) else "file"
                events.append(("F_FULLFSYNC", kind, os.fstat(fd).st_ino))
            return real_fcntl(fd, cmd, *a)

        with patch.object(os, "fsync", log_fsync), patch.object(fcntl, "fcntl", log_fcntl):
            drv.gated_create(
                "order",
                snap,
                lambda: (events.append(("callback", None, None)), called.append(1)),
            )
        f_ino = os.stat(evid / "order.pre_create_accounting.json").st_ino
        d_ino = os.stat(evid).st_ino
        cbi = events.index(("callback", None, None))
        pre = events[:cbi]
        f_ff = pre.index(("F_FULLFSYNC", "file", f_ino))
        d_fs = [i for i, x in enumerate(pre) if x == ("fsync", "dir", d_ino)]
        d_ff = [i for i, x in enumerate(pre) if x == ("F_FULLFSYNC", "dir", d_ino)]
        results["strict_mac_fullfsync_order_before_callback"] = (
            len(called) == 1 and any(i > f_ff for i in d_fs) and any(i > f_ff for i in d_ff)
        )

        # 6. Real ~/_desk ancestor chain read-only sync check
        desk_dir = Path.home() / "_desk"
        chain_ok = True
        chain_depth = 0
        if desk_dir.exists():
            dev = os.stat(desk_dir).st_dev
            cur = desk_dir
            while True:
                chain_depth += 1
                try:
                    drv._sync_dir(cur)
                except Exception:
                    chain_ok = False
                    break
                if cur.parent == cur or os.stat(cur.parent).st_dev != dev:
                    break
                cur = cur.parent
        else:
            chain_ok = False
        results["real_desk_ancestor_chain_sync_ok"] = chain_ok and chain_depth >= 2

    report = {
        "reviewer": "gemini",
        "role": "independent_non_producer_advisory_audit",
        "pr1060_commit": args.commit,
        "driver_sha256": hashlib.sha256(drv_bytes).hexdigest(),
        "imported_base": base_rel,
        "imported_base_sha256": hashlib.sha256(base_bytes).hexdigest(),
        "helper_immutable_bytes_lines": "1847-1856",
        "helper_immutable_bytes_sha256": hashlib.sha256(helper_slice).hexdigest(),
        "results": results,
        "passed": sum(1 for v in results.values() if v),
        "total": len(results),
        "all_pass": all(results.values()),
        "real_desk_chain_depth": chain_depth,
        "limitation": "Offline fault injection and read-only local directory sync only; no power-loss experiment, no Flow/CDP, no Create, no spend.",
    }
    encoded = json.dumps(report, indent=2) + "\n"
    if args.out:
        Path(args.out).write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    return 0 if report["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
