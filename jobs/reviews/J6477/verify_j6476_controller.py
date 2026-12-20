#!/usr/bin/env python3
"""Independent synthetic verification of HOS PR #1222 (J6476 controller proposal).

Read-only git object inspection + isolated local /private/tmp synthetic fixtures only.
Zero NAS access, zero production copy/cleanup, zero mount changes, zero spend.
"""
from __future__ import annotations

import copy
import datetime as dt
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
from unittest.mock import patch

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
EXPECTED_HEAD = "eeb89106ba9917d8916adc96ebc799349ea54988"
EXPECTED_BASE = "941c3978147bfbc19dd4926961a39f1ad824ed9d"
EXPECTED_ACCEPTED_HEAD = "7c7677d4ca9370982d6d8affa1d60493528c6e36"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def extract_commit_tree(commit: str, target: pathlib.Path) -> None:
    proc = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "archive", "--format=tar", commit,
         "jobs/reviews/J6476", "jobs/reviews/J5989", "jobs/reviews/J4981",
         "jobs/reviews/J5926", "jobs/reviews/J6472"],
        capture_output=True,
        check=True,
    )
    subprocess.run(
        ["tar", "-xf", "-", "-C", str(target)],
        input=proc.stdout,
        check=True,
    )


def make_fixture(c, now="2026-12-20T02:00:00+00:00", budget=10, reserve=300):
    root = pathlib.Path(tempfile.mkdtemp(prefix="J6476-fixture-", dir="/private/tmp"))
    (root / "SYNTHETIC_ONLY").write_text("J6476 local fixture\n")
    for d in ("source", "archive", "evidence"):
        (root / d).mkdir()
    (root / "source" / "payload.txt").write_text("synthetic payload\n")
    (root / "mount-token").write_text("fixture-mount-v1")
    cfg = dict(fixture=str(root), now=now, budget=budget, reserve=reserve)
    cfg["probes"] = {
        n: dict(
            exit=0,
            complete=True,
            clear=True,
            scope="whole-studio",
            at=now,
            pagination_exhausted=True,
            all_references=True,
            quarantine_commit_map_origin=True,
            exact_file_only=True,
        )
        for n in c.PROBES
    }
    return root, cfg


def main() -> int:
    head = subprocess.check_output(
        ["git", "-C", str(REPO_ROOT), "rev-parse", EXPECTED_HEAD], text=True
    ).strip()
    merge_base = subprocess.check_output(
        ["git", "-C", str(REPO_ROOT), "merge-base", EXPECTED_BASE, head], text=True
    ).strip()
    changed_files = [
        line.strip()
        for line in subprocess.check_output(
            ["git", "-C", str(REPO_ROOT), "diff", "--name-only", f"{merge_base}..{head}"],
            text=True,
        ).splitlines()
        if line.strip()
    ]
    hos011_diff = subprocess.check_output(
        [
            "git",
            "-C",
            str(REPO_ROOT),
            "diff",
            f"{merge_base}..{head}",
            "--",
            "02_Video-Projects/011_Surgery-Before-Anaesthesia/11_Upload-Package/PACKAGE_MANIFEST.json",
            "07_Content-Ops/",
        ],
        text=True,
    )
    diff_text = subprocess.check_output(
        ["git", "-C", str(REPO_ROOT), "diff", f"{merge_base}..{head}"], text=True
    )
    privacy_patterns = {
        "private_ipv4": r"\b(?:10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+)\b",
        "dot_local": r"\b[\w-]+\.local\b",
        "email": r"[\w.+-]+@[\w-]+\.[\w.-]+",
        "home_path": r"/Users/[^\s\"']+",
        "smb_url": r"smb://[^\s\"']+",
        "nas_path": r"/Volumes/data[^\s\"']*",
    }
    privacy_hits = {
        k: sorted(set(re.findall(p, diff_text))) for k, p in privacy_patterns.items()
    }

    with tempfile.TemporaryDirectory(prefix="J6477-sandbox-", dir="/private/tmp") as td:
        sandbox = pathlib.Path(td)
        extract_commit_tree(head, sandbox)
        j6476 = sandbox / "jobs/reviews/J6476"

        # 1. Verify BINDINGS.json and ARTIFACT_HASHES.json
        bindings = json.loads((j6476 / "BINDINGS.json").read_text())
        bindings_check = {}
        for rel, expected in bindings["files"].items():
            actual = sha256_bytes((sandbox / rel).read_bytes())
            bindings_check[rel] = {
                "expected": expected,
                "actual": actual,
                "match": actual == expected,
            }

        artifact_hashes = json.loads((j6476 / "ARTIFACT_HASHES.json").read_text())
        sibling_files = sorted(
            p.name for p in j6476.iterdir() if p.is_file() and p.name != "ARTIFACT_HASHES.json"
        )
        artifacts_check = {}
        for name in sibling_files:
            actual = sha256_bytes((j6476 / name).read_bytes())
            expected = artifact_hashes.get(name)
            artifacts_check[name] = {
                "expected": expected,
                "actual": actual,
                "match": actual == expected,
            }

        # 2. Verify 17-row roots_r2.json vs local_status.json partition
        roots_r2 = json.loads((sandbox / "jobs/reviews/J4981/roots_r2.json").read_text())
        local_status = json.loads((sandbox / "jobs/reviews/J5926/local_status.json").read_text())
        retained_indices = []
        removed_indices = []
        file_only_indices = []
        collision_indices = []
        for idx, (r, s) in enumerate(zip(roots_r2, local_status), 1):
            assert r["root"] == s["root"]
            if s["worker_status"] == "moved" and s["local_marker"] is True:
                removed_indices.append(idx)
            else:
                retained_indices.append(idx)
            if r.get("file_only"):
                file_only_indices.append(idx)
            if r.get("metadata_collision"):
                collision_indices.append(idx)

        # 3. Run producer + accepted + preflight tests inside sandbox
        t_ctrl = subprocess.run(
            [sys.executable, "-m", "unittest", "test_controller.py", "-v"],
            cwd=str(j6476),
            capture_output=True,
            text=True,
        )
        t_j5989 = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", ".", "-p", "test_*.py"],
            cwd=str(sandbox / "jobs/reviews/J5989"),
            capture_output=True,
            text=True,
        )
        t_pf = subprocess.run(
            [sys.executable, str(sandbox / "jobs/reviews/J4981/r2_preflight.py"), "selftest"],
            capture_output=True,
            text=True,
        )

        # 4. Run adversarial safeguard probes against sandbox controller.py
        sys.path.insert(0, str(j6476))
        import controller as c  # noqa: E402

        probes = {}

        # F1: hung-copy never enters prepare_copy / copy_fixture; descendant kill unasserted in producer test
        r1, cfg1 = make_fixture(c, budget=0.8)
        cfg1["fault"] = "hung-copy"
        res1 = c.supervise(cfg1)
        hc = json.loads((r1 / "evidence" / "hung-copy.json").read_text())
        dest1 = r1 / "archive" / "2026-12-20" / "J5296-stale-readers-r2" / "fixture-row"
        desc_alive = True
        try:
            os.kill(hc["descendant"], 0)
        except ProcessLookupError:
            desc_alive = False
        probes["F1a_hung_copy_phase_bypass"] = {
            "supervise": res1,
            "dest_dir_exists": dest1.exists(),
            "dest_entries": sorted(p.name for p in dest1.iterdir()) if dest1.exists() else [],
            "descendant_alive_after_stop": desc_alive,
        }

        r1b, cfg1b = make_fixture(c, budget=0.8)
        cfg1b["fault"] = "hung-verification"
        res1b = c.supervise(cfg1b)
        hv = json.loads((r1b / "evidence" / "hung-verification.json").read_text())
        dest1b = r1b / "archive" / "2026-12-20" / "J5296-stale-readers-r2" / "fixture-row"
        probes["F1b_hung_verification_no_descendant"] = {
            "supervise": res1b,
            "dest_entries": sorted(p.name for p in dest1b.iterdir()) if dest1b.exists() else [],
            "receipt_keys": sorted(hv.keys()),
        }

        # F2a: post-exit wall_now at 06:30 UTC (past 05:55 cutoff and 06:00 close) accepted
        r2a, cfg2a = make_fixture(c, budget=10)
        def wall_after_result(elapsed):
            if (r2a / "evidence" / "worker-result.json").exists():
                return dt.datetime(2026, 12, 20, 6, 30, 0, tzinfo=dt.timezone.utc)
            return c.utc(cfg2a, elapsed)
        res2a = c.supervise(cfg2a, wall_now=wall_after_result)
        probes["F2a_post_exit_wall_0630_accepted"] = {
            "supervise": res2a,
            "terminal_status": json.loads((r2a / "evidence" / "TERMINAL.json").read_text())["status"],
        }

        # F2b: wall_now rolled back before 01:00 UTC (previous day 23:00 UTC) accepted
        r2b, cfg2b = make_fixture(c, budget=10)
        res2b = c.supervise(
            cfg2b,
            wall_now=lambda elapsed: dt.datetime(2026, 12, 19, 23, 0, 0, tzinfo=dt.timezone.utc),
        )
        probes["F2b_wall_rollback_prev_day_accepted"] = {
            "supervise": res2b,
            "terminal_status": json.loads((r2b / "evidence" / "TERMINAL.json").read_text())["status"],
        }

        # F3a: transient mount swap between supervisor pin and worker execution unchecked
        r3a, cfg3a = make_fixture(c, budget=10)
        orig_popen = c.subprocess.Popen
        def swap_during_worker(*a, **kw):
            (r3a / "mount-token").write_text("fixture-mount-v2")
            p = orig_popen(*a, **kw)
            p.wait()
            (r3a / "mount-token").write_text("fixture-mount-v1")
            return p
        with patch.object(c.subprocess, "Popen", side_effect=swap_during_worker):
            res3a = c.supervise(cfg3a)
        wr3a = json.loads((r3a / "evidence" / "worker-result.json").read_text())
        probes["F3a_transient_mount_swap_accepted"] = {
            "supervise": res3a,
            "worker_mount_token": wr3a["mount"][2],
            "supervisor_mount_token": (r3a / "mount-token").read_text(),
        }

        # F3b: pre-existing TERMINAL.json without STOP.json copies full payload before crashing unhandled
        r3b, cfg3b = make_fixture(c, budget=10)
        (r3b / "evidence" / "TERMINAL.json").write_text('{"status":"STALE"}\n')
        try:
            res3b = c.supervise(cfg3b)
            err3b = None
        except Exception as e:
            res3b = None
            err3b = f"{type(e).__name__}: {e}"
        dest3b = r3b / "archive" / "2026-12-20" / "J5296-stale-readers-r2" / "fixture-row"
        probes["F3b_preexisting_terminal_copies_then_crashes"] = {
            "supervise": res3b,
            "exception": err3b,
            "dest_entries": sorted(p.name for p in dest3b.iterdir()) if dest3b.exists() else [],
        }

        # F3c: STOP receipt contains no reason/returncode diagnostics
        r3c, cfg3c = make_fixture(c, budget=10)
        cfg3c["probes"]["ps"]["clear"] = False
        res3c = c.supervise(cfg3c)
        probes["F3c_stop_receipt_no_diagnostics"] = {
            "supervise": res3c,
            "terminal_json": json.loads((r3c / "evidence" / "TERMINAL.json").read_text()),
        }

        # F4a: shared archive with existing unrelated sibling mutated BEFORE parent_twins rejects it
        r4a, cfg4a = make_fixture(c, budget=10)
        (r4a / "archive" / "2026-12-19").mkdir()
        res4a = c.supervise(cfg4a)
        probes["F4a_shared_archive_mutated_before_stop"] = {
            "supervise": res4a,
            "archive_entries_after_stop": sorted(p.name for p in (r4a / "archive").iterdir()),
            "created_2026_12_20_before_stop": (r4a / "archive" / "2026-12-20").exists(),
            "edge_0_owned_written": (r4a / "evidence" / "edge-0-owned.json").exists(),
        }

        # F4b: parent_twins return records discarded on success
        r4b, cfg4b = make_fixture(c, budget=10)
        res4b = c.supervise(cfg4b)
        probes["F4b_parent_twins_records_discarded"] = {
            "supervise": res4b,
            "evidence_files": sorted(p.name for p in (r4b / "evidence").iterdir()),
            "worker_result_keys": sorted(json.loads((r4b / "evidence" / "worker-result.json").read_text()).keys()),
        }

        # F5a: admission/prepare_copy budget mismatch creates 3 empty archive dirs before stopping
        r5a, cfg5a = make_fixture(c, now="2026-12-20T05:54:10+00:00", budget=40, reserve=300)
        res5a = c.supervise(cfg5a)
        dest5a = r5a / "archive" / "2026-12-20" / "J5296-stale-readers-r2" / "fixture-row"
        probes["F5a_admission_prepare_copy_mismatch"] = {
            "admission_allowed_s": c.admission(cfg5a),
            "supervise": res5a,
            "dest_dir_created_before_stop": dest5a.exists(),
            "dest_entries": sorted(p.name for p in dest5a.iterdir()) if dest5a.exists() else [],
        }

        # F5b: probe timestamp validation edge cases
        r5b, cfg5b = make_fixture(c)
        ts_cases = {}
        for label, at_val in [
            ("naive_string", "2026-12-20T02:00:00"),
            ("none_val", None),
            ("future_5s", "2026-12-20T02:00:05+00:00"),
            ("non_utc_offset_same_instant", "2026-12-20T03:00:00+01:00"),
        ]:
            tc = copy.deepcopy(cfg5b)
            tc["probes"]["ps"]["at"] = at_val
            try:
                c.probes(tc, c.utc(tc))
                ts_cases[label] = "ACCEPTED"
            except Exception as e:
                ts_cases[label] = f"{type(e).__name__}: {e}"
        probes["F5b_probe_timestamp_edges"] = ts_cases

        # Passing check: literal ._ cases fail closed before any archive dir creation
        dot_cases = {}
        for label, rel in [
            ("sub_dotunderscore", "sub/._"),
            ("top_dotunderscore", "._"),
            ("dir_dotunderscore", "sub/._/x.txt"),
        ]:
            rd, cfgd = make_fixture(c)
            p = rd / "source" / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text("x")
            resd = c.supervise(cfgd)
            dot_cases[label] = {
                "supervise": resd,
                "archive_empty": not list((rd / "archive").iterdir()),
            }
        probes["P_literal_dotunderscore_fail_closed"] = dot_cases

    output = {
        "reviewed_pr": 1222,
        "reviewed_head": head,
        "merge_base": merge_base,
        "expected_base": EXPECTED_BASE,
        "expected_accepted_head": EXPECTED_ACCEPTED_HEAD,
        "changed_files": changed_files,
        "all_under_j6476": all(f.startswith("jobs/reviews/J6476/") for f in changed_files),
        "hos011_and_content_ops_diff_bytes": len(hos011_diff),
        "privacy_hits": privacy_hits,
        "bindings_all_match": all(v["match"] for v in bindings_check.values()),
        "bindings": bindings_check,
        "artifacts_all_match": (
            set(sibling_files) == set(artifact_hashes.keys())
            and all(v["match"] for v in artifacts_check.values())
        ),
        "artifacts": artifacts_check,
        "manifest_partition": {
            "total_rows": len(roots_r2),
            "retained_count": len(retained_indices),
            "retained_rows": retained_indices,
            "removed_count": len(removed_indices),
            "removed_rows": removed_indices,
            "file_only_rows": file_only_indices,
            "metadata_collision_rows": collision_indices,
        },
        "suite_reruns": {
            "controller_tests_exit": t_ctrl.returncode,
            "controller_tests_summary": t_ctrl.stderr.strip().splitlines()[-3:],
            "accepted_j5989_tests_exit": t_j5989.returncode,
            "accepted_j5989_tests_summary": t_j5989.stderr.strip().splitlines()[-3:],
            "preflight_selftest_exit": t_pf.returncode,
            "preflight_selftest_last_line": t_pf.stdout.strip().splitlines()[-1],
        },
        "adversarial_probes": probes,
    }
    out_path = pathlib.Path(__file__).resolve().parent / "VERIFICATION_RESULTS.json"
    out_path.write_text(json.dumps(output, indent=2, sort_keys=False) + "\n")
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
