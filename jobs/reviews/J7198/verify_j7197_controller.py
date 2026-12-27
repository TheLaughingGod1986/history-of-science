"""Independent non-producer verification of HOS PR #1357 (J7197 controller).

Pinned to exact reviewed commit 168fa5307f91722d1ac110df5efb148b4622b4d4.
Synthetic local fixtures only; zero NAS access, zero production copy/removal,
zero live probes, zero spend.
"""
import datetime as dt
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
from unittest.mock import patch

REVIEWED_SHA = "168fa5307f91722d1ac110df5efb148b4622b4d4"
EXPECTED_BASE = "96f52c50e8addd90f1fdb8938b5f56b0dc3ad357"
REQUIRED_ANCESTORS = ("38b00200", "941c3978", "ff0e08fe", "6492b505")
REPO_ROOT = Path(__file__).resolve().parents[3]
OUT_JSON = Path(__file__).resolve().parent / "VERIFICATION_RESULTS.json"


def git(*args):
    return subprocess.check_output(["git", "-C", str(REPO_ROOT), *args], text=True)


def git_bytes(*args):
    return subprocess.check_output(["git", "-C", str(REPO_ROOT), *args])


def check_git_hashes_and_privacy():
    resolved = git("rev-parse", REVIEWED_SHA).strip()
    parents = git("rev-list", "--parents", "-n", "1", REVIEWED_SHA).strip().split()[1:]
    base = git("merge-base", EXPECTED_BASE, REVIEWED_SHA).strip()
    ancestors = {
        anc: subprocess.run(
            ["git", "-C", str(REPO_ROOT), "merge-base", "--is-ancestor", anc, REVIEWED_SHA]
        ).returncode == 0
        for anc in REQUIRED_ANCESTORS
    }
    name_status = [
        line.split("\t", 1)
        for line in git("diff", "--name-status", f"{base}..{REVIEWED_SHA}").strip().splitlines()
        if line
    ]
    files = [path for _, path in name_status]
    outside_scope = [p for p in files if not p.startswith("jobs/reviews/J7197/")]

    hashes = json.loads(git("show", f"{REVIEWED_SHA}:jobs/reviews/J7197/HASHES.json"))
    hash_results = {}
    mismatches = []
    for rel, expected in sorted(hashes.items()):
        actual = hashlib.sha256(git_bytes("show", f"{REVIEWED_SHA}:jobs/reviews/{rel}")).hexdigest()
        ok = actual == expected
        hash_results[rel] = {"expected": expected, "actual": actual, "match": ok}
        if not ok:
            mismatches.append(rel)

    missing_siblings = {}
    for path in files:
        rel = path.removeprefix("jobs/reviews/")
        if rel != "J7197/HASHES.json" and rel not in hashes:
            missing_siblings[rel] = hashlib.sha256(
                git_bytes("show", f"{REVIEWED_SHA}:{path}")
            ).hexdigest()

    originals_unchanged = {}
    for orig in (
        "jobs/reviews/J4981/r2_preflight.py",
        "jobs/reviews/J5989/appledouble.py",
        "jobs/reviews/J5989/paired_proposal.py",
        "jobs/reviews/J5989/sweep_unified.py",
    ):
        h_base = hashlib.sha256(git_bytes("show", f"{base}:{orig}")).hexdigest()
        h_pr = hashlib.sha256(git_bytes("show", f"{REVIEWED_SHA}:{orig}")).hexdigest()
        originals_unchanged[orig] = (h_base == h_pr)

    overlay_diffs = {}
    for mod in ("paired_proposal.py", "sweep_unified.py"):
        orig_lines = git("show", f"{base}:jobs/reviews/J5989/{mod}").splitlines()
        new_lines = git("show", f"{REVIEWED_SHA}:jobs/reviews/J7197/{mod}").splitlines()
        diff_lines = [
            l for l in difflib.unified_diff(orig_lines, new_lines, lineterm="", n=0)
            if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))
        ]
        overlay_diffs[mod] = diff_lines

    diff_text = git("diff", f"{base}..{REVIEWED_SHA}")
    patterns = {
        "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        "private_ipv4": r"\b(?:10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+)\b",
        "dot_local": r"\b[A-Za-z0-9-]+\.local\b",
        "home_path": r"/Users/[A-Za-z0-9._-]+",
        "local_or_nas_volume": r"/Volumes/(?:data|nas-staging|MiniWork)",
        "smb_url": r"smb://",
        "secret_token": r"(?:ghp_|github_pat_|sk-|AIza|AKIA)[A-Za-z0-9_-]{8,}",
        "currency_amount": r"(?:£|\$)\s*\d+",
    }
    privacy_hits = {k: len(re.findall(pat, diff_text)) for k, pat in patterns.items()}
    diff_check_rc = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "diff", "--check", f"{base}..{REVIEWED_SHA}"],
        capture_output=True,
        text=True,
    ).returncode

    return {
        "reviewed_sha": resolved,
        "expected_base": EXPECTED_BASE,
        "parents": parents,
        "merge_base": base,
        "required_ancestors": ancestors,
        "file_count": len(files),
        "files": files,
        "outside_j7197_scope": outside_scope,
        "hashes_checked": len(hash_results),
        "hash_mismatches": mismatches,
        "hash_results": hash_results,
        "missing_siblings_in_hashes_json": missing_siblings,
        "originals_unchanged_vs_base": originals_unchanged,
        "overlay_diffs_vs_j5989": overlay_diffs,
        "privacy_hits": privacy_hits,
        "git_diff_check_rc": diff_check_rc,
    }


def extract_sandbox():
    tmp = Path(tempfile.mkdtemp(prefix="J7198-verify-"))
    archive = git_bytes(
        "archive",
        REVIEWED_SHA,
        "jobs/reviews/J4981",
        "jobs/reviews/J5989",
        "jobs/reviews/J7197",
    )
    subprocess.run(["tar", "-x", "-C", str(tmp)], input=archive, check=True)
    return tmp


def run_producer_suites(tmp):
    suites = {}
    for label, cmd, cwd in (
        ("j7197_controller_suite", ["python3", "-m", "unittest", "discover", "-s", ".", "-p", "test_controller.py", "-v"], tmp / "jobs/reviews/J7197"),
        ("j5989_original_suite", ["python3", "-m", "unittest", "discover", "-s", ".", "-p", "test_*.py", "-v"], tmp / "jobs/reviews/J5989"),
        ("j7197_overlay_regressions", ["python3", "run_kernel_regressions.py"], tmp / "jobs/reviews/J7197"),
        ("j4981_preflight_selftest", ["python3", "r2_preflight.py", "selftest"], tmp / "jobs/reviews/J4981"),
    ):
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
        combined = (r.stdout + "\n" + r.stderr).strip()
        m = re.search(r"Ran (\d+) tests? in", combined)
        summary = {"exit_code": r.returncode}
        if m:
            summary["tests_run"] = int(m.group(1))
            summary["ok"] = combined.splitlines()[-1].strip() == "OK"
        else:
            last = combined.splitlines()[-1].strip()
            summary["last_line"] = last
        suites[label] = summary
    return suites


def run_adversarial_probes(tmp):
    j7197 = tmp / "jobs/reviews/J7197"
    j5989 = tmp / "jobs/reviews/J5989"
    sys.path[:0] = [str(j7197), str(j5989)]
    import controller as c
    import sweep_unified as sweep
    import paired_proposal as pp

    NOW = dt.datetime(2026, 12, 27, 2, 0, 0, tzinfo=c.UTC)

    def empty_fetch(repo, kind, token):
        return dict(items=[], next=None, total=0, snapshot="s1", complete=True)

    def empty_view(name):
        return dict(complete=True, fields=sorted(c.Coverage.FIELDS[name]), references=[])

    def make_env(now_fn=None):
        lab = c.Lab()
        (lab.source / "file").write_bytes(b"fixture payload")
        (lab.source / "sub").mkdir()
        (lab.source / "sub" / "data").write_bytes(b"fixture nested payload")
        row = dict(
            root=str(lab.source),
            files=[str(lab.source / "file")],
            date="2026-12-27",
            namespace="fixture-sweep",
            archive_destination_id="fixture-row",
        )
        clk = now_fn or (lambda: NOW)
        mnt = lambda: dict(mounted=True, identity=c.directory_identity(lab.archive))
        cov = c.Coverage(empty_fetch, empty_view, clk)
        ctl = c.Controller(lab, cov, mnt, lambda r: True, clk)
        return lab, row, ctl

    probes = {}

    # P01 (F2a): Pre-existing unowned sibling mutates archive BEFORE stopping
    lab, row, ctl = make_env()
    try:
        (lab.archive / "existing-other").mkdir()
        stopped = False
        try:
            c.supervise(ctl, row)
        except c.Stop:
            stopped = True
        evs = c.Journal(lab).read()
        probes["P01_F2a_unowned_sibling_mutates_archive_before_stop"] = {
            "stopped": stopped,
            "date_dir_created_on_archive_before_stop": (lab.archive / row["date"]).exists(),
            "creation_events_committed": sum(e["kind"] == "creation" for e in evs),
            "unowned_events": sum(e["kind"] == "unowned" for e in evs),
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P02 (F2b): Second row in same date/namespace fails claiming Row 1 is unowned and mutates namespace
    lab, row1, ctl = make_env()
    try:
        ev1 = c.supervise(ctl, row1)
        row2 = dict(row1, archive_destination_id="fixture-row-2")
        stopped = False
        try:
            c.supervise(ctl, row2)
        except c.Stop:
            stopped = True
        dest2 = lab.archive / row2["date"] / row2["namespace"] / row2["archive_destination_id"]
        evs = c.Journal(lab).read()
        probes["P02_F2b_second_row_in_same_sweep_stops_and_mutates"] = {
            "row1_verified": ev1[-1]["kind"] == "row_verified",
            "row2_stopped": stopped,
            "row2_dest_dir_created_before_stop": dest2.exists(),
            "unowned_events_for_own_row1": sum(e["kind"] == "unowned" for e in evs),
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P03 (F2c): Missing owned directory mid-run raises raw FileNotFoundError in namespace_check
    lab, row, ctl = make_env()
    try:
        dest = lab.archive / row["date"] / row["namespace"] / row["archive_destination_id"]
        def remove_dest_during_copy(r, d, t):
            shutil.rmtree(dest)
            return dict(exit=0, timed_out=False, stderr="")
        stopped = False
        try:
            c.supervise(ctl, row, copy_once=remove_dest_during_copy)
        except c.Stop:
            stopped = True
        evs = c.Journal(lab).read()
        worker_stops = [e["data"].get("error_type") for e in evs if e["kind"] == "STOP" and "error_type" in e["data"]]
        probes["P03_F2c_missing_owned_dir_raises_raw_filenotfound"] = {
            "stopped": stopped,
            "worker_stop_error_types": worker_stops,
            "raw_non_stop_exception": any(t != "Stop" for t in worker_stops),
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P04 (F3a): 05:54:15 UTC with row_seconds=30 admits row, creates 3 archive dirs, then crashes in prepare_copy
    t_5415 = dt.datetime(2026, 12, 27, 5, 54, 15, tzinfo=c.UTC)
    lab, row, ctl = make_env(now_fn=lambda: t_5415)
    try:
        stopped = False
        try:
            c.supervise(ctl, row, row_seconds=30)
        except c.Stop:
            stopped = True
        dest = lab.archive / row["date"] / row["namespace"] / row["archive_destination_id"]
        evs = c.Journal(lab).read()
        probes["P04_F3a_055415_row30_creates_3_dirs_then_crashes_prepare_copy"] = {
            "stopped": stopped,
            "all_3_archive_dirs_created": dest.is_dir(),
            "creation_events": sum(e["kind"] == "creation" for e in evs),
            "copy_started_events": sum(e["kind"] == "copy_started" for e in evs),
            "last_event": evs[-1]["kind"],
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P05 (F3b): row_seconds=180 silently capped to timeout=60 by hardcoded prepare_copy(timeout=60)
    lab, row, ctl = make_env()
    try:
        seen_t = c.mp.get_context("fork").Value("i", -1)
        def record_timeout(r, d, t):
            seen_t.value = int(t)
            return sweep.rsync_once(r, d, t)
        ev = c.supervise(ctl, row, row_seconds=180, copy_once=record_timeout)
        rec = ev[-1]["data"]["receipt"]
        probes["P05_F3b_row_seconds_180_silently_capped_to_60"] = {
            "requested_row_seconds": 180,
            "prepare_copy_receipt_budget_s": rec["budget_s"],
            "copy_once_observed_timeout_s": seen_t.value,
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P06 (F1a): Unreapable worker (simulated D-state) raises inside finally before writing any STOP receipt
    lab, row, ctl = make_env()
    try:
        real_proc_cls = c.mp.get_context("fork").Process
        class FakeUnreapable:
            def __init__(self, target):
                self._p = real_proc_cls(target=target)
                self._force_alive = False
            @property
            def pid(self): return self._p.pid
            @property
            def exitcode(self): return None if self._force_alive else self._p.exitcode
            def start(self): self._p.start()
            def is_alive(self): return True if self._force_alive else self._p.is_alive()
            def kill(self):
                self._p.kill(); self._p.join(1); self._force_alive = True
            def join(self, timeout=None):
                if timeout == 2:
                    self._p.kill(); self._p.join(1); self._force_alive = True
                    return
                self._p.join(timeout)
        class FakeCtx:
            def __init__(self): self._real = c.mp.get_context("fork")
            def Pipe(self, **kw): return self._real.Pipe(**kw)
            def Process(self, target): return FakeUnreapable(target)

        exc_msg = None
        with patch.object(c.mp, "get_context", return_value=FakeCtx()):
            try:
                c.supervise(ctl, row, row_seconds=0.2, copy_once=lambda *a: time.sleep(60))
            except c.Stop as e:
                exc_msg = str(e)
        evs = c.Journal(lab).read()
        probes["P06_F1a_unreapable_worker_writes_zero_stop_receipts"] = {
            "exception": exc_msg,
            "journal_has_stop": any(e["kind"] == "STOP" for e in evs),
            "journal_last_event": evs[-1]["kind"],
            "emergency_stop_files": len(list(lab.state.glob("STOP-*.json"))),
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P07 (F1b): Non-dict JSON receipt ('null') raises raw TypeError and bypasses emergency STOP
    lab, row, ctl = make_env()
    try:
        orig_append = c.Journal.append
        def corrupt_null(j, kind, data):
            if kind == "creation":
                n = len(j.read())
                (j.lab.receipts / f"{n:08d}.json").write_bytes(b"null\n")
                raise c.Stop("torn null receipt")
            return orig_append(j, kind, data)
        exc_type = None
        with patch.object(c.Journal, "append", corrupt_null):
            try:
                c.supervise(ctl, row)
            except BaseException as e:
                exc_type = type(e).__name__
        probes["P07_F1b_nondict_corrupt_receipt_bypasses_emergency_stop"] = {
            "raised_exception_type": exc_type,
            "emergency_stop_files": len(list(lab.state.glob("STOP-*.json"))),
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P08 (F1b): Journal OSError during STOP bypasses emergency STOP fallback
    lab, row, ctl = make_env()
    try:
        orig_append = c.Journal.append
        def oserr_on_stop(j, kind, data):
            if kind == "STOP":
                raise OSError(28, "No space left on device")
            return orig_append(j, kind, data)
        exc_type = None
        with patch.object(c.Journal, "append", oserr_on_stop):
            try:
                c.supervise(ctl, row, copy_once=lambda *a: dict(exit=23, timed_out=False, stderr="redacted"))
            except BaseException as e:
                exc_type = type(e).__name__
        probes["P08_F1b_journal_oserror_on_stop_bypasses_emergency_stop"] = {
            "raised_exception_type": exc_type,
            "emergency_stop_files": len(list(lab.state.glob("STOP-*.json"))),
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P09 (F1b): Emergency STOP-*.json omits attempt/row/exitcode and is not checked as sticky halt on next run
    lab, row, ctl = make_env()
    try:
        orig_append = c.Journal.append
        def tear_journal(j, kind, data):
            if kind == "creation":
                n = len(j.read())
                (j.lab.receipts / f"{n:08d}.json").write_bytes(b"{")
                raise c.Stop("torn")
            return orig_append(j, kind, data)
        with patch.object(c.Journal, "append", tear_journal):
            try:
                c.supervise(ctl, row)
            except c.Stop:
                pass
        stop_files = list(lab.state.glob("STOP-*.json"))
        stop_payload = json.loads(stop_files[0].read_text()) if stop_files else {}
        # Now test sticky check on a clean journal with pre-existing emergency STOP-*.json in lab.state
        lab2, row2, ctl2 = make_env()
        try:
            (lab2.state / "STOP-prior-emergency.json").write_text(json.dumps({"reason": "prior", "cleanup": False}) + "\n")
            evs2 = c.supervise(ctl2, row2)
            ignored_prior_emergency = evs2[-1]["kind"] == "row_verified"
        finally:
            shutil.rmtree(lab2.root, ignore_errors=True)
        probes["P09_F1b_emergency_stop_schema_and_sticky_halt"] = {
            "emergency_stop_keys": sorted(stop_payload.keys()),
            "missing_attempt_row_exitcode": not ({"attempt", "row", "exitcode"} <= set(stop_payload.keys())),
            "subsequent_run_ignored_prior_emergency_stop_file": ignored_prior_emergency,
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P10 (F1c): os.killpg called after worker p is already reaped on normal exit (PID/PGID-reuse hazard)
    lab, row, ctl = make_env()
    try:
        calls = []
        real_killpg = os.killpg
        def track_killpg(pgid, sig):
            try:
                real_killpg(pgid, 0)
                existed = True
            except ProcessLookupError:
                existed = False
            calls.append({"sig": int(sig), "pgid_existed_at_call": existed})
            return real_killpg(pgid, sig)
        with patch.object(c.os, "killpg", side_effect=track_killpg):
            c.supervise(ctl, row)
        probes["P10_F1c_killpg_after_reap_on_normal_exit"] = {
            "killpg_call_count": len(calls),
            "calls": calls,
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P11 (F1d): Post-exit 05:55 race appends STOP after row_verified for same attempt
    shared = c.mp.get_context("fork").Value("i", 0)
    lab, row, ctl = make_env(now_fn=lambda: NOW.replace(hour=5, minute=55) if shared.value else NOW)
    try:
        orig_join = c.mp.get_context("fork").Process.join
        def flip_after_exit(self_p, timeout=None):
            res = orig_join(self_p, timeout)
            if not self_p.is_alive():
                shared.value = 1
            return res
        stopped = False
        with patch.object(c.mp.get_context("fork").Process, "join", flip_after_exit):
            try:
                c.supervise(ctl, row)
            except c.Stop:
                stopped = True
        evs = c.Journal(lab).read()
        att = evs[0]["data"]["attempt"]
        att_kinds = [e["kind"] for e in evs if e["data"].get("attempt") == att]
        probes["P11_F1d_post_exit_0555_writes_both_row_verified_and_stop"] = {
            "stopped": stopped,
            "same_attempt_has_row_verified_and_STOP": ("row_verified" in att_kinds and "STOP" in att_kinds),
            "tail_kinds": att_kinds[-3:],
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P12 (F4a/F4b): Coverage lacks observation timestamp and misses ancestor-directory LaunchAgent target
    lab, row, ctl = make_env()
    try:
        def ancestor_launchd_view(name):
            v = empty_view(name)
            if name == "launchd":
                v["references"] = [str(lab.root)]  # parent of lab.source
            return v
        cov = c.Coverage(empty_fetch, ancestor_launchd_view, lambda: NOW)
        summary = cov.clear(str(lab.source), c.Budget(lambda: NOW, 60))
        probes["P12_F4_coverage_ancestor_launchd_and_no_observed_at"] = {
            "passed_with_launchd_targeting_parent_dir": True,
            "view_contract_requires_observed_at": "observed_at" in c.Coverage.FIELDS.get("launchd", set()),
            "launchd_ref_count_seen": summary["launchd"]["count"],
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P13 (H1): Journal.append writes >4MB event that Journal.read rejects, bricking journal
    lab, row, ctl = make_env()
    try:
        j = c.Journal(lab)
        j.append("oversize", {"blob": "a" * 4_000_050})
        read_err = None
        try:
            j.read()
        except c.Stop as e:
            read_err = str(e)
        probes["P13_H1_journal_append_over_4mb_bricks_journal"] = {
            "append_wrote_file_then_read_failed": read_err,
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P14 (H3): 5000-byte literal sub/._ accepted by sweep.payload but rejected by independent_inventory
    lab, row, ctl = make_env()
    try:
        (lab.source / "sub" / "._").write_bytes(b"X" * 5000)
        payload_ok = "sub/._" in sweep.payload(row)
        inv_err = None
        try:
            c.independent_inventory(row, c.Budget(lambda: NOW, 60))
        except c.Stop as e:
            inv_err = str(e)
        probes["P14_H3_large_literal_sub_dotunderscore_rejected_by_independent_inventory"] = {
            "sweep_payload_accepts_5000B_literal": payload_ok,
            "independent_inventory_error": inv_err,
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P15 (Positive): Real external subprocess (/bin/sleep) hung-copy killed as process group, STOP durable
    lab, row, ctl = make_env()
    try:
        pid_file = lab.root / "copy_child_pid.txt"
        def subproc_hang_copy(r, d, t):
            Path(d, "partial.bin").write_bytes(b"partial")
            p = subprocess.Popen(["/bin/sleep", "60"])
            pid_file.write_text(str(p.pid))
            p.wait()
            return dict(exit=0, timed_out=False, stderr="")
        t0 = time.monotonic()
        stopped = False
        try:
            c.supervise(ctl, row, row_seconds=0.3, copy_once=subproc_hang_copy)
        except c.Stop:
            stopped = True
        elapsed = round(time.monotonic() - t0, 3)
        child_pid = int(pid_file.read_text().strip())
        time.sleep(0.1)
        try:
            os.kill(child_pid, 0)
            child_alive = True
        except ProcessLookupError:
            child_alive = False
        dest = lab.archive / row["date"] / row["namespace"] / row["archive_destination_id"]
        evs = c.Journal(lab).read()
        probes["P15_positive_real_subprocess_hung_copy_group_killed"] = {
            "stopped": stopped,
            "bounded_elapsed_s": elapsed,
            "subprocess_dead_after_stop": not child_alive,
            "partial_retained": (dest / "partial.bin").exists(),
            "sums_absent": not (dest / pp.SUMS).exists(),
            "last_event": evs[-1]["kind"],
            "row_verified_absent": not any(e["kind"] == "row_verified" for e in evs),
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # P16 (Positive): Hung verification with real external subprocess descendant killed, payload+sums retained, STOP durable
    lab, row, ctl = make_env()
    try:
        pid_file = lab.root / "verify_child_pid.txt"
        def subproc_hang_verify(*args):
            p = subprocess.Popen(["/bin/sleep", "60"])
            pid_file.write_text(str(p.pid))
            p.wait()
        t0 = time.monotonic()
        stopped = False
        with patch.object(sweep, "verify", side_effect=subproc_hang_verify):
            try:
                c.supervise(ctl, row, row_seconds=0.35)
            except c.Stop:
                stopped = True
        elapsed = round(time.monotonic() - t0, 3)
        child_pid = int(pid_file.read_text().strip())
        time.sleep(0.1)
        try:
            os.kill(child_pid, 0)
            child_alive = True
        except ProcessLookupError:
            child_alive = False
        dest = lab.archive / row["date"] / row["namespace"] / row["archive_destination_id"]
        evs = c.Journal(lab).read()
        probes["P16_positive_real_subprocess_hung_verify_group_killed"] = {
            "stopped": stopped,
            "bounded_elapsed_s": elapsed,
            "subprocess_dead_after_stop": not child_alive,
            "payload_retained": (dest / "file").exists(),
            "sums_retained": (dest / pp.SUMS).exists(),
            "last_event": evs[-1]["kind"],
            "row_verified_absent": not any(e["kind"] == "row_verified" for e in evs),
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    return probes


def main():
    git_meta = check_git_hashes_and_privacy()
    tmp = extract_sandbox()
    try:
        producer_suites = run_producer_suites(tmp)
        adversarial_probes = run_adversarial_probes(tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    report = {
        "job": "J7198",
        "reviewer": "gemini",
        "recommendation": "FIX",
        "reviewed_pr": 1357,
        "reviewed_sha": REVIEWED_SHA,
        "git_hashes_and_privacy": git_meta,
        "producer_suites": producer_suites,
        "adversarial_probes": adversarial_probes,
    }
    OUT_JSON.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"Wrote {OUT_JSON.name}: {len(adversarial_probes)} adversarial probes completed.")


if __name__ == "__main__":
    main()
