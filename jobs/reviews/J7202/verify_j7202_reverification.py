"""Independent non-producer re-verification of HOS PR #1357 after J7201 fixes.

Pinned to exact revised head b649b8c01266d9f78e100e2b5a3f6cbe96394e88
(parent 168fa5307f91722d1ac110df5efb148b4622b4d4, base 96f52c50e8addd90f1fdb8938b5f56b0dc3ad357).

Synthetic local fixtures only; zero NAS access, zero production copy/removal,
zero live probes, zero spend, zero merge or protected acceptance.
"""
import datetime as dt
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from unittest.mock import patch

REVIEWED_SHA = "b649b8c01266d9f78e100e2b5a3f6cbe96394e88"
EXPECTED_PARENT = "168fa5307f91722d1ac110df5efb148b4622b4d4"
EXPECTED_BASE = "96f52c50e8addd90f1fdb8938b5f56b0dc3ad357"
REQUIRED_ANCESTORS = ("38b00200", "941c3978", "ff0e08fe", "6492b505")
REPO_ROOT = Path(__file__).resolve().parents[3]
OUT_JSON = Path(__file__).resolve().parent / "REVERIFICATION_RESULTS.json"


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
    vol_pat = "/" + "Volumes/" + "(?:data|nas-staging|MiniWork)"
    user_pat = "/" + "Users/" + "[A-Za-z0-9._-]+"
    smb_pat = "smb" + "://"
    patterns = {
        "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        "private_ipv4": r"\b(?:10\.\d+\.\d+\.\d+|192\.168\.\d+\.\d+|172\.(?:1[6-9]|2\d|3[01])\.\d+\.\d+)\b",
        "dot_local": r"\b[A-Za-z0-9-]+\.local\b",
        "home_path": user_pat,
        "local_or_nas_volume": vol_pat,
        "smb_url": smb_pat,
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
        "expected_parent": EXPECTED_PARENT,
        "parents": parents,
        "parent_matches": parents == [EXPECTED_PARENT],
        "expected_base": EXPECTED_BASE,
        "merge_base": base,
        "base_matches": base == EXPECTED_BASE,
        "required_ancestors": ancestors,
        "file_count": len(files),
        "files": files,
        "outside_j7197_scope": outside_scope,
        "hashes_checked": len(hash_results),
        "hash_mismatches": mismatches,
        "hash_results": hash_results,
        "test_results_in_hashes": "J7197/TEST_RESULTS.txt" in hashes,
        "missing_siblings_in_hashes_json": missing_siblings,
        "originals_unchanged_vs_base": originals_unchanged,
        "overlay_diffs_vs_j5989": overlay_diffs,
        "privacy_hits": privacy_hits,
        "privacy_total_hits": sum(privacy_hits.values()),
        "git_diff_check_rc": diff_check_rc,
    }


def extract_sandbox():
    tmp = Path(tempfile.mkdtemp(prefix="J7202-verify-"))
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
        ("j7197_controller_and_corrections_suite", ["python3", "-m", "unittest", "discover", "-s", ".", "-p", "test_*.py", "-v"], tmp / "jobs/reviews/J7197"),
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

    def make_fetch(now_fn):
        def fetch(repo, kind, token):
            return dict(
                items=[],
                next=None,
                total=0,
                snapshot="s1",
                complete=True,
                observed_at=now_fn().isoformat(),
            )
        return fetch

    def make_view(now_fn):
        def view(name):
            return dict(
                complete=True,
                fields=sorted(c.Coverage.FIELDS[name]),
                references=[],
                observed_at=now_fn().isoformat(),
            )
        return view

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
        cov = c.Coverage(make_fetch(clk), make_view(clk), clk)
        ctl = c.Controller(lab, cov, mnt, lambda r: True, clk)
        return lab, row, ctl

    def short_budget_cls(seconds):
        orig = c.Budget
        class ShortBudget(orig):
            def __init__(self, *a, **kw):
                super().__init__(*a, **kw)
                self.stop = self.mono() + seconds
        return ShortBudget

    def lease_is_locked(lab):
        try:
            with c.studio_lease(lab):
                return False
        except c.Stop:
            return True

    probes = {}

    # R01 (F1a): Unreapable worker AND non-draining descendant group persist durable + sticky STOP before raising
    lab, row, ctl = make_env()
    try:
        real_drain = c.drain_worker
        lease_during_fault = []
        def unreapable(p, pgid):
            lease_during_fault.append(lease_is_locked(lab))
            real_drain(p, pgid)
            raise c.Stop("worker cannot be reaped; lock fault")
        err_a = None
        with patch.object(c, "drain_worker", side_effect=unreapable):
            try:
                c.supervise(ctl, row)
            except c.Stop as e:
                err_a = str(e)
        evs_a = c.Journal(lab).read()
        markers_a = list(lab.state.glob("STOP-*.json"))
        marker_data_a = json.loads(markers_a[0].read_text()) if markers_a else {}
        # Subsequent admission must be blocked by sticky marker
        sticky_blocked = False
        before_cnt = len(evs_a)
        try:
            c.supervise(ctl, row)
        except c.Stop:
            sticky_blocked = True
        after_cnt = len(c.Journal(lab).read())
        # Non-draining group direct unit test + journal OSError combo
        class FakeReaped:
            pid = 99999
            exitcode = -9
            def join(self, t): pass
        ticks = iter([0.0, 2.5])
        nondrain_err = None
        with patch.object(c.os, "killpg"):
            try:
                c.drain_worker(FakeReaped(), 99999, mono=lambda: next(ticks))
            except c.Stop as e:
                nondrain_err = str(e)
        # Unreapable + journal OSError still writes sticky emergency STOP
        lab_b, row_b, ctl_b = make_env()
        try:
            orig_append = c.Journal.append
            def oserr_stop(j, kind, data):
                if kind == "STOP":
                    raise OSError(28, "No space left on device")
                return orig_append(j, kind, data)
            def unreap_b(p, pgid):
                real_drain(p, pgid)
                raise c.Stop("unreapable")
            err_b = None
            with patch.object(c, "drain_worker", side_effect=unreap_b), patch.object(c.Journal, "append", oserr_stop):
                try:
                    c.supervise(ctl_b, row_b)
                except c.Stop as e:
                    err_b = str(e)
            markers_b = list(lab_b.state.glob("STOP-*.json"))
            marker_b_reason = json.loads(markers_b[0].read_text()).get("reason") if markers_b else None
        finally:
            shutil.rmtree(lab_b.root, ignore_errors=True)
        probes["R01_F1a_unreapable_and_nondraining_durable_sticky_stop"] = {
            "pass": (
                err_a == "worker_drain_lock_fault"
                and evs_a[-1]["kind"] == "STOP"
                and not any(e["kind"] == "row_verified" for e in evs_a)
                and len(markers_a) == 1
                and marker_data_a.get("reason") == "worker_drain_lock_fault"
                and set(marker_data_a.keys()) == {"attempt", "row", "reason", "exitcode", "cleanup"}
                and marker_data_a.get("cleanup") is False
                and lease_during_fault == [True]
                and sticky_blocked
                and after_cnt == before_cnt
                and nondrain_err == "worker group did not drain; lock fault"
                and err_b == "worker_drain_lock_fault"
                and marker_b_reason == "worker_drain_lock_fault"
            ),
            "err": err_a,
            "journal_last_kind": evs_a[-1]["kind"],
            "sticky_marker_keys": sorted(marker_data_a.keys()),
            "sticky_blocked_reentry": sticky_blocked,
            "lease_locked_during_drain": lease_during_fault,
            "nondrain_err": nondrain_err,
            "combo_journal_oserror_emergency_reason": marker_b_reason,
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # R02 (F1b): Non-dict corrupt receipts raise Stop (not TypeError), journal OSError triggers emergency STOP, sticky STOP blocks
    lab, row, ctl = make_env()
    try:
        nondict_types = {}
        for idx, raw in enumerate((b"null\n", b"42\n", b'["x"]\n', b'"s"\n', b"true\n")):
            p = lab.receipts / "00000000.json"
            p.write_bytes(raw)
            try:
                c.Journal(lab)
                nondict_types[raw.decode().strip()] = "NO_ERROR"
            except BaseException as e:
                nondict_types[raw.decode().strip()] = type(e).__name__
        (lab.receipts / "00000000.json").unlink()
        # Mid-run torn null receipt -> Stop + complete emergency STOP
        orig_append = c.Journal.append
        def torn_null(j, kind, data):
            if kind == "creation":
                n = len(j.read())
                (j.lab.receipts / f"{n:08d}.json").write_bytes(b"null\n")
                raise c.Stop("torn null")
            return orig_append(j, kind, data)
        torn_exc = None
        with patch.object(c.Journal, "append", torn_null):
            try:
                c.supervise(ctl, row)
            except BaseException as e:
                torn_exc = type(e).__name__
        torn_markers = list(lab.state.glob("STOP-*.json"))
        torn_payload = json.loads(torn_markers[0].read_text()) if torn_markers else {}
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    lab2, row2, ctl2 = make_env()
    try:
        orig_append = c.Journal.append
        def oserr_on_stop(j, kind, data):
            if kind == "STOP":
                raise OSError(28, "No space left on device")
            return orig_append(j, kind, data)
        oserr_exc = None
        with patch.object(c.Journal, "append", oserr_on_stop):
            try:
                c.supervise(ctl2, row2, copy_once=lambda *a: dict(exit=23, timed_out=False, stderr="redacted"))
            except BaseException as e:
                oserr_exc = type(e).__name__
        oserr_markers = list(lab2.state.glob("STOP-*.json"))
        oserr_payload = json.loads(oserr_markers[0].read_text()) if oserr_markers else {}
    finally:
        shutil.rmtree(lab2.root, ignore_errors=True)

    lab3, row3, ctl3 = make_env()
    try:
        (lab3.state / "STOP-prior.json").write_text(json.dumps({"reason": "prior", "cleanup": False}) + "\n")
        blocked_clean = False
        try:
            c.supervise(ctl3, row3)
        except c.Stop:
            blocked_clean = True
        clean_evs = c.Journal(lab3).read()
        archive_empty = os.listdir(lab3.archive) == []
    finally:
        shutil.rmtree(lab3.root, ignore_errors=True)

    req_keys = {"attempt", "row", "reason", "exitcode", "cleanup"}
    probes["R02_F1b_nondict_corrupt_oserror_and_sticky_stop"] = {
        "pass": (
            all(t == "Stop" for t in nondict_types.values())
            and torn_exc == "Stop"
            and set(torn_payload.keys()) == req_keys
            and torn_payload.get("cleanup") is False
            and oserr_exc == "Stop"
            and set(oserr_payload.keys()) == req_keys
            and oserr_payload.get("cleanup") is False
            and blocked_clean
            and clean_evs == []
            and archive_empty
        ),
        "nondict_exception_types": nondict_types,
        "torn_null_exc": torn_exc,
        "torn_null_keys": sorted(torn_payload.keys()),
        "oserror_exc": oserr_exc,
        "oserror_keys": sorted(oserr_payload.keys()),
        "sticky_blocked_clean_journal": blocked_clean,
    }

    # R03 (F1c): No post-reap SIGKILL PID/PGID reuse hazard + explicit group drain before lease release
    lab, row, ctl = make_env()
    try:
        trace = []
        real_killpg = os.killpg
        real_drain = c.drain_worker
        orig_join = c.mp.get_context("fork").Process.join

        def wrapped_drain(p, pgid, mono=time.monotonic):
            trace.append(("drain_start_lease_locked", lease_is_locked(lab)))
            trace.append(("pre_kill_exitcode", p.exitcode))
            def tracked_killpg(g, sig):
                trace.append(("killpg", int(sig), p.exitcode))
                return real_killpg(g, sig)
            def tracked_join(self_p, timeout=None):
                res = orig_join(self_p, timeout)
                trace.append(("after_join", self_p.exitcode))
                return res
            with patch.object(c.os, "killpg", side_effect=tracked_killpg), \
                 patch.object(type(p), "join", tracked_join):
                res = real_drain(p, pgid, mono=mono)
            trace.append(("drain_end_lease_locked", lease_is_locked(lab)))
            return res

        with patch.object(c, "drain_worker", side_effect=wrapped_drain):
            evs = c.supervise(ctl, row)
        lease_released_after = not lease_is_locked(lab)
        # Analyze ordering: SIGKILL must occur before after_join with exitcode None; only sig 0 after after_join
        join_idx = next(i for i, x in enumerate(trace) if x[0] == "after_join")
        kills_before = [x for x in trace[:join_idx] if x[0] == "killpg"]
        kills_after = [x for x in trace[join_idx + 1:] if x[0] == "killpg"]
        sigkill_before_reap = any(x[1] == int(signal.SIGKILL) and x[2] is None for x in kills_before)
        no_lethal_after_reap = all(x[1] == 0 for x in kills_after) and len(kills_after) >= 1

        # Also test abrupt worker crash (os._exit(1)): zombie still pins PGID until join!
        lab_c, row_c, ctl_c = make_env()
        try:
            crash_stopped = False
            try:
                c.supervise(ctl_c, row_c, copy_once=lambda *a: os._exit(1))
            except c.Stop:
                crash_stopped = True
            crash_evs = c.Journal(lab_c).read()
            crash_ok = crash_stopped and crash_evs[-1]["kind"] == "STOP" and not any(e["kind"] == "row_verified" for e in crash_evs)
        finally:
            shutil.rmtree(lab_c.root, ignore_errors=True)

        probes["R03_F1c_no_post_reap_sigkill_and_drain_before_lease_release"] = {
            "pass": (
                evs[-1]["kind"] == "row_verified"
                and ("drain_start_lease_locked", True) in trace
                and ("drain_end_lease_locked", True) in trace
                and sigkill_before_reap
                and no_lethal_after_reap
                and lease_released_after
                and crash_ok
            ),
            "sigkill_before_reap": sigkill_before_reap,
            "post_reap_killpg_signals": [x[1] for x in kills_after],
            "lease_locked_throughout_drain": (("drain_start_lease_locked", True) in trace and ("drain_end_lease_locked", True) in trace),
            "lease_released_after_return": lease_released_after,
            "abrupt_worker_exit_handled": crash_ok,
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # R04 (F1d): Post-exit 05:55 race and lease-swap race never emit both row_verified and STOP
    state = {"now": NOW}
    lab, row, ctl = make_env(now_fn=lambda: state["now"])
    try:
        real_drain = c.drain_worker
        def flip_to_0555(p, pgid):
            real_drain(p, pgid)
            state["now"] = NOW.replace(hour=5, minute=55, second=0)
        stopped = False
        with patch.object(c, "drain_worker", side_effect=flip_to_0555):
            try:
                c.supervise(ctl, row)
            except c.Stop:
                stopped = True
        evs = c.Journal(lab).read()
        kinds = [e["kind"] for e in evs]
        has_candidate = "row_candidate" in kinds
        has_verified = "row_verified" in kinds
        last_stop = kinds[-1] == "STOP"
        last_reason = evs[-1]["data"].get("reason")
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    lab_l, row_l, ctl_l = make_env()
    try:
        real_drain = c.drain_worker
        def swap_lease(p, pgid):
            real_drain(p, pgid)
            lp = lab_l.state / c.LEASE_NAME
            lp.rename(lab_l.state / "old-lock")
            lp.write_bytes(b"")
        stopped_l = False
        with patch.object(c, "drain_worker", side_effect=swap_lease):
            try:
                c.supervise(ctl_l, row_l)
            except c.Stop:
                stopped_l = True
        evs_l = c.Journal(lab_l).read()
        lease_swap_ok = stopped_l and not any(e["kind"] == "row_verified" for e in evs_l) and evs_l[-1]["kind"] == "STOP"
    finally:
        shutil.rmtree(lab_l.root, ignore_errors=True)

    probes["R04_F1d_no_contradictory_row_verified_and_stop"] = {
        "pass": stopped and has_candidate and not has_verified and last_stop and last_reason == "post_exit_STOP" and lease_swap_ok,
        "stopped": stopped,
        "row_candidate_present": has_candidate,
        "row_verified_absent": not has_verified,
        "last_event": kinds[-1],
        "last_reason": last_reason,
        "lease_swap_no_promotion": lease_swap_ok,
    }

    # R05 (F2a): No archive mutation before sibling validation (archive root + dedicated sweep parent)
    f2a_cases = {}
    for case_name, setup in (
        ("root_symlink", lambda l: (l.archive / "bad-link").symlink_to(l.source)),
        ("root_regular_file", lambda l: (l.archive / "bad-file").write_bytes(b"x")),
        ("root_orphan_dotunderscore", lambda l: (l.archive / "._orphan").write_bytes(b"x")),
        ("root_literal_dotunderscore", lambda l: (l.archive / "._").write_bytes(b"x")),
    ):
        lab, row, ctl = make_env()
        try:
            setup(lab)
            before = set(os.listdir(lab.archive))
            stopped = False
            try:
                c.supervise(ctl, row)
            except c.Stop:
                stopped = True
            after = set(os.listdir(lab.archive))
            creations = sum(e["kind"] == "creation" for e in c.Journal(lab).read())
            f2a_cases[case_name] = (stopped and before == after and creations == 0)
        finally:
            shutil.rmtree(lab.root, ignore_errors=True)
    # Dedicated sweep parent unowned dir before Row 2 mkdir
    lab, row1, ctl = make_env()
    try:
        c.supervise(ctl, row1)
        sweep_dir = lab.archive / row1["date"] / row1["namespace"]
        (sweep_dir / "unowned-intruder").mkdir()
        row2 = dict(row1, archive_destination_id="fixture-row-2")
        before_s = set(os.listdir(sweep_dir))
        stopped2 = False
        try:
            c.supervise(ctl, row2)
        except c.Stop:
            stopped2 = True
        after_s = set(os.listdir(sweep_dir))
        f2a_cases["dedicated_parent_unowned_dir"] = (stopped2 and before_s == after_s and not (sweep_dir / "fixture-row-2").exists())
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)
    probes["R05_F2a_no_archive_mutation_before_sibling_validation"] = {
        "pass": all(f2a_cases.values()),
        "cases": f2a_cases,
    }

    # R06 (F2b): Multi-row sweep succeeds + pre-existing unowned archive-root siblings preserved + unowned target date blocked
    lab, row1, ctl = make_env()
    try:
        for name in ("repo-backups", "2026-12-26"):
            (lab.archive / name).mkdir()
            (lab.archive / name / "keep").write_bytes(b"untouched-" + name.encode())
            (lab.archive / ("._" + name)).write_bytes(b"unowned-meta-" + name.encode())
        ev1 = c.supervise(ctl, row1)
        row2 = dict(row1, archive_destination_id="fixture-row-2")
        ev2 = c.supervise(ctl, row2)
        unowned_intact = (
            (lab.archive / "repo-backups" / "keep").read_bytes() == b"untouched-repo-backups"
            and (lab.archive / "._repo-backups").read_bytes() == b"unowned-meta-repo-backups"
            and (lab.archive / "2026-12-26" / "keep").read_bytes() == b"untouched-2026-12-26"
            and (lab.archive / "._2026-12-26").read_bytes() == b"unowned-meta-2026-12-26"
        )
        ns_root_events = [e["data"] for e in ev2 if e["kind"] == "namespace" and e["data"]["unowned_count"] == 2]
        no_adopted_twins = all(len(d["twins"]) == 0 for d in ns_root_events)
        creation_cnt = sum(e["kind"] == "creation" for e in ev2)
        verified_cnt = sum(e["kind"] == "row_verified" for e in ev2)
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # Pre-existing unowned target date dir must STOP
    lab_u, row_u, ctl_u = make_env()
    try:
        (lab_u.archive / row_u["date"]).mkdir()
        (lab_u.archive / row_u["date"] / "keep").write_bytes(b"preexisting")
        unowned_target_stopped = False
        try:
            c.supervise(ctl_u, row_u)
        except c.Stop:
            unowned_target_stopped = True
        unowned_target_ok = (
            unowned_target_stopped
            and (lab_u.archive / row_u["date"] / "keep").read_bytes() == b"preexisting"
            and sum(e["kind"] == "creation" for e in c.Journal(lab_u).read()) == 0
        )
    finally:
        shutil.rmtree(lab_u.root, ignore_errors=True)

    probes["R06_F2b_multi_row_sweep_and_unowned_root_siblings"] = {
        "pass": (
            ev1[-1]["kind"] == "row_verified"
            and ev2[-1]["kind"] == "row_verified"
            and creation_cnt == 4
            and verified_cnt == 2
            and unowned_intact
            and len(ns_root_events) >= 2
            and no_adopted_twins
            and unowned_target_ok
        ),
        "creation_count": creation_cnt,
        "row_verified_count": verified_cnt,
        "unowned_siblings_intact": unowned_intact,
        "root_unowned_count_2_events": len(ns_root_events),
        "no_unowned_twins_adopted": no_adopted_twins,
        "unowned_target_date_blocked": unowned_target_ok,
    }

    # R07 (F2c): dir_fd-anchored checks, parent_identity verification, and Stop wrapping on disappearance
    f2c = {}
    for target in ("dest", "dest_parent"):
        lab, row, ctl = make_env()
        try:
            dest = lab.archive / row["date"] / row["namespace"] / row["archive_destination_id"]
            def rm_mid_copy(r, d, t, which=target):
                shutil.rmtree(dest if which == "dest" else dest.parent)
                return dict(exit=0, timed_out=False, stderr="")
            stopped = False
            try:
                c.supervise(ctl, row, copy_once=rm_mid_copy)
            except c.Stop:
                stopped = True
            evs = c.Journal(lab).read()
            w_err = [e["data"].get("error_type") for e in evs if e["kind"] == "STOP" and "error_type" in e["data"]]
            f2c[f"rm_{target}_wrapped_as_Stop"] = (stopped and w_err == ["Stop"] and not any(e["kind"] == "row_verified" for e in evs))
        finally:
            shutil.rmtree(lab.root, ignore_errors=True)
    # Parent identity swap before retry
    lab, row, ctl = make_env()
    try:
        c.supervise(ctl, row)
        parent = lab.archive / row["date"] / row["namespace"]
        parent.rename(parent.with_name("moved-aside"))
        parent.mkdir()
        stopped_p = False
        try:
            c.supervise(ctl, row)
        except c.Stop:
            stopped_p = True
        f2c["parent_identity_swap_blocked"] = (stopped_p and not (parent / row["archive_destination_id"]).exists())
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)
    probes["R07_F2c_dirfd_parent_identity_and_stop_wrapping"] = {
        "pass": all(f2c.values()),
        "cases": f2c,
    }

    # R08 (F3a): Admission cutoff aligned with prepare_copy (no 05:54:15 post-mkdir crash)
    f3a = {}
    for label, t_utc, r_sec in (
        ("055415_row30", dt.datetime(2026, 12, 27, 5, 54, 15, tzinfo=c.UTC), 30),
        ("055401_row60", dt.datetime(2026, 12, 27, 5, 54, 1, tzinfo=c.UTC), 60),
        ("055459_row60", dt.datetime(2026, 12, 27, 5, 54, 59, tzinfo=c.UTC), 60),
    ):
        lab, row, ctl = make_env(now_fn=lambda t=t_utc: t)
        try:
            stopped = False
            try:
                c.supervise(ctl, row, row_seconds=r_sec)
            except c.Stop:
                stopped = True
            f3a[label] = (stopped and os.listdir(lab.archive) == [])
        finally:
            shutil.rmtree(lab.root, ignore_errors=True)
    # Exact 05:54:00 with row_seconds=60 succeeds
    t_5400 = dt.datetime(2026, 12, 27, 5, 54, 0, tzinfo=c.UTC)
    lab, row, ctl = make_env(now_fn=lambda: t_5400)
    try:
        evs = c.supervise(ctl, row, row_seconds=60)
        f3a["055400_row60_admitted"] = (evs[-1]["kind"] == "row_verified")
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)
    # Ticking past 05:54:00 after admission stops before mkdir
    t_tick = {"n": 0}
    def tick_now():
        t_tick["n"] += 1
        # Advance by 1s once worker reaches edge loop
        return t_5400 if t_tick["n"] <= 30 else dt.datetime(2026, 12, 27, 5, 54, 1, tzinfo=c.UTC)
    lab, row, ctl = make_env(now_fn=tick_now)
    try:
        stopped_t = False
        try:
            c.supervise(ctl, row, row_seconds=60)
        except c.Stop:
            stopped_t = True
        f3a["tick_past_055400_stops_before_mkdir"] = (stopped_t and os.listdir(lab.archive) == [])
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)
    probes["R08_F3a_admission_cutoff_aligned"] = {
        "pass": all(f3a.values()),
        "cases": f3a,
    }

    # R09 (F3b): row_seconds > 60 not silently capped to 60; > MAX_TIMEOUT_S caps at 14400
    lab, row, ctl = make_env()
    try:
        seen_t = c.mp.get_context("fork").Value("d", -1.0)
        def rec_copy(r, d, t):
            seen_t.value = float(t)
            return sweep.rsync_once(r, d, t)
        ev = c.supervise(ctl, row, row_seconds=180, copy_once=rec_copy)
        budget_180 = ev[-1]["data"]["receipt"]["budget_s"]
        observed_180 = seen_t.value
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)
    t_0100 = dt.datetime(2026, 12, 27, 1, 0, 0, tzinfo=c.UTC)
    lab_m, row_m, ctl_m = make_env(now_fn=lambda: t_0100)
    try:
        ev_m = c.supervise(ctl_m, row_m, row_seconds=15000)
        budget_max = ev_m[-1]["data"]["receipt"]["budget_s"]
    finally:
        shutil.rmtree(lab_m.root, ignore_errors=True)
    probes["R09_F3b_row_seconds_above_60_not_capped"] = {
        "pass": (budget_180 == 180 and 170.0 < observed_180 <= 180.0 and budget_max == sweep.MAX_TIMEOUT_S),
        "budget_180": budget_180,
        "copy_once_observed_180": round(observed_180, 3),
        "budget_15000_capped_at_max": budget_max,
    }

    # R10 (F3c): Monotonic clock propagated cleanly to prepare_copy & guarded_copy; no sub-second roundup
    lab, row, ctl = make_env()
    try:
        clock = [0.0]
        orig_budget = c.Budget
        class MonoBudget(orig_budget):
            def __init__(self, *a, **kw):
                super().__init__(*a, **kw, mono=lambda: clock[0])
        seen_mono_in_probes = [False]
        orig_prepare = sweep.prepare_copy
        def check_and_expire(*a, **kw):
            seen_mono_in_probes[0] = (a[3].get("monotonic") is not None)
            clock[0] = 60.01
            return orig_prepare(*a, **kw)
        copy_ran = c.mp.get_context("fork").Value("i", 0)
        def mark_copy(r, d, t):
            copy_ran.value = 1
            return sweep.rsync_once(r, d, t)
        stopped_exp = False
        with patch.object(c, "Budget", MonoBudget), patch.object(sweep, "prepare_copy", side_effect=check_and_expire):
            try:
                c.supervise(ctl, row, copy_once=mark_copy)
            except c.Stop:
                stopped_exp = True
        exp_ok = stopped_exp and copy_ran.value == 0 and not any(e["kind"] == "copy_started" for e in c.Journal(lab).read())
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    lab_sub, row_sub, ctl_sub = make_env()
    try:
        seen_sub = c.mp.get_context("fork").Value("d", -1.0)
        orig_prepare = sweep.prepare_copy
        def limit_sub(*a, **kw):
            g = kw["copy_once"]
            kw["copy_once"] = lambda r, d, t: g(r, d, min(t, 0.25))
            return orig_prepare(*a, **kw)
        def rec_sub(r, d, t):
            seen_sub.value = float(t)
            return sweep.rsync_once(r, d, t)
        with patch.object(sweep, "prepare_copy", side_effect=limit_sub):
            c.supervise(ctl_sub, row_sub, copy_once=rec_sub)
        sub_ok = (0.0 < seen_sub.value <= 0.25)
    finally:
        shutil.rmtree(lab_sub.root, ignore_errors=True)

    probes["R10_F3c_monotonic_propagation_and_subsecond_precision"] = {
        "pass": exp_ok and sub_ok,
        "expired_stopped_before_copy": exp_ok,
        "subsecond_observed": round(seen_sub.value, 4),
        "subsecond_preserved_no_roundup": sub_ok,
    }

    # R11 (F4a): Explicit aware-UTC observation timestamp freshness check
    b = c.Budget(lambda: NOW, 60)
    bad_stamps = [
        ("missing", "MISSING"),
        ("none", None),
        ("non_iso", "not-a-timestamp"),
        ("date_only", "2026-12-27"),
        ("naive", NOW.replace(tzinfo=None).isoformat()),
        ("plus_0100", NOW.astimezone(dt.timezone(dt.timedelta(hours=1))).isoformat()),
        ("future_1s", (NOW + dt.timedelta(seconds=1)).isoformat()),
        ("stale_11s", (NOW - dt.timedelta(seconds=11)).isoformat()),
    ]
    f4a_bad = {}
    for label, val in bad_stamps:
        for mode in ("page", "view"):
            def f_fn(*a, m=mode, v=val):
                d = make_fetch(lambda: NOW)(*a)
                if m == "page":
                    if v == "MISSING": del d["observed_at"]
                    else: d["observed_at"] = v
                return d
            def v_fn(name, m=mode, v=val):
                d = make_view(lambda: NOW)(name)
                if m == "view":
                    if v == "MISSING": del d["observed_at"]
                    else: d["observed_at"] = v
                return d
            rejected = False
            try:
                c.Coverage(f_fn, v_fn, lambda: NOW).clear("/synthetic/root", b)
            except c.Stop:
                rejected = True
            f4a_bad[f"{mode}:{label}"] = rejected
    # Positive valid UTC stamps ('Z', '+00:00', 10s edge)
    f4a_good = {}
    for label, val in (
        ("z_suffix", "2026-12-27T02:00:00Z"),
        ("utc_10s_edge", (NOW - dt.timedelta(seconds=10)).isoformat()),
    ):
        def fg(*a, v=val):
            d = make_fetch(lambda: NOW)(*a); d["observed_at"] = v; return d
        def vg(name, v=val):
            d = make_view(lambda: NOW)(name); d["observed_at"] = v; return d
        c.Coverage(fg, vg, lambda: NOW).clear("/synthetic/root", b)
        f4a_good[label] = True
    probes["R11_F4a_explicit_aware_utc_observation_freshness"] = {
        "pass": all(f4a_bad.values()) and all(f4a_good.values()),
        "bad_rejected_count": sum(f4a_bad.values()),
        "bad_total": len(f4a_bad),
        "valid_utc_accepted": f4a_good,
    }

    # R12 (F4b): Ancestor-directory reference blocking across all adapters + unresolved path rejection
    b = c.Budget(lambda: NOW, 60)
    f4b = {}
    for target_ref in ("/synthetic", "/", "/synthetic/root", "/synthetic/root/child"):
        for adapter in ("launchd", "ps", "lsof", "tmux", "pr"):
            def f_a(repo, kind, tok, adp=adapter, ref=target_ref):
                d = make_fetch(lambda: NOW)(repo, kind, tok)
                if adp == "pr" and repo == "hos" and kind == "pull_requests":
                    d.update(items=[dict(id="p1", active=True, references=[ref])], total=1)
                return d
            def v_a(name, adp=adapter, ref=target_ref):
                d = make_view(lambda: NOW)(name)
                if name == adp:
                    d["references"] = [ref]
                return d
            blocked = False
            try:
                c.Coverage(f_a, v_a, lambda: NOW).clear("/synthetic/root", b)
            except c.Stop:
                blocked = True
            f4b[f"{adapter}:{target_ref}"] = blocked
    # Unresolved raw strings must raise Stop
    unresolved_ok = True
    for bad_ref in ("tar -cf x /synthetic", "../synthetic", "//synthetic", "/synthetic/root/", "/synthetic/../root", ""):
        try:
            c.references_path("/synthetic/root", bad_ref)
            unresolved_ok = False
        except c.Stop:
            pass
    # Prefix lookalike must NOT false-block
    lookalike_ok = (c.references_path("/synthetic/root", "/synthetic/root-other") is False)
    probes["R12_F4b_ancestor_directory_reference_blocking"] = {
        "pass": all(f4b.values()) and unresolved_ok and lookalike_ok,
        "blocked_cases": sum(f4b.values()),
        "total_cases": len(f4b),
        "unresolved_strings_rejected": unresolved_ok,
        "sibling_prefix_not_false_blocked": lookalike_ok,
    }

    # R13 (H1): Journal append 4,000,000-byte cap enforced BEFORE write
    lab, row, ctl = make_env()
    try:
        j = c.Journal(lab)
        # Compute exact payload length to hit 4,000,001 bytes
        base_len = len(c.encoded(dict(seq=0, previous="0"*64, kind="cap", data={"s": ""})))
        over_rejected = False
        try:
            j.append("cap", {"s": "a" * (4_000_001 - base_len)})
        except c.Stop:
            over_rejected = True
        empty_after_over = (os.listdir(lab.receipts) == [])
        # Exact 4,000,000 bytes must append AND read back cleanly
        j.append("cap", {"s": "a" * (4_000_000 - base_len)})
        exact_size = (lab.receipts / "00000000.json").stat().st_size
        read_back_ok = (len(j.read()) == 1 and exact_size == 4_000_000)
        probes["R13_H1_journal_append_4mb_boundary"] = {
            "pass": over_rejected and empty_after_over and read_back_ok,
            "4000001B_rejected_before_write": over_rejected and empty_after_over,
            "4000000B_written_and_read_back": read_back_ok,
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # R14 (H2): HASHES.json binds all non-hash J7197 siblings including TEST_RESULTS.txt
    hashes_doc = json.loads((j7197 / "HASHES.json").read_text())
    j7197_siblings = sorted(f"J7197/{p.name}" for p in j7197.iterdir() if p.is_file() and p.name != "HASHES.json")
    missing_h2 = [s for s in j7197_siblings if s not in hashes_doc]
    mismatched_h2 = [
        rel for rel, exp in hashes_doc.items()
        if hashlib.sha256((tmp / "jobs/reviews" / rel).read_bytes()).hexdigest() != exp
    ]
    probes["R14_H2_hashes_bind_all_siblings_including_test_results"] = {
        "pass": ("J7197/TEST_RESULTS.txt" in hashes_doc and not missing_h2 and not mismatched_h2),
        "total_bound": len(hashes_doc),
        "test_results_bound": "J7197/TEST_RESULTS.txt" in hashes_doc,
        "missing_siblings": missing_h2,
        "mismatched_digests": mismatched_h2,
    }

    # R15 (H3): >4096 B literal sub/._ payload succeeds end-to-end; unexpected >4096 B destination sidecar STILL fails
    lab, row, ctl = make_env()
    try:
        payload_big = b"Z" * 8193
        (lab.source / "sub" / "._").write_bytes(payload_big)
        evs = c.supervise(ctl, row)
        dest = lab.archive / row["date"] / row["namespace"] / row["archive_destination_id"]
        big_ok = (
            evs[-1]["kind"] == "row_verified"
            and "sub/._" in evs[-1]["data"]["receipt"]["payload"]
            and "sub/._" not in evs[-1]["data"]["receipt"]["metadata"]
            and (dest / "sub" / "._").read_bytes() == payload_big
        )
        # Destination unexpected >4096 B sidecar ._file must STILL fail closed!
        (dest / "._file").write_bytes(b"M" * 4097)
        dest_sidecar_rejected = False
        try:
            c.supervise(ctl, row)
        except c.Stop:
            dest_sidecar_rejected = True
        probes["R15_H3_large_literal_payload_and_strict_dest_sidecar"] = {
            "pass": big_ok and dest_sidecar_rejected,
            "8193B_literal_sub_dotunderscore_verified": big_ok,
            "dest_4097B_unexpected_sidecar_rejected": dest_sidecar_rejected,
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # R16 (H4): REVIEW.md cross-references J7195, J7196, J6476/J6497 and disclosed overlay diffs
    review_text = (j7197 / "REVIEW.md").read_text()
    required_refs = {
        "J7195_PR1355_sha": "0dee3fbbfeda3eda28b9bc45da822165a9d5243a" in review_text and "#1355" in review_text,
        "J7196_PR1356_sha": "f6cae9517ffb41ba6e35cab680738782c5def9f8" in review_text and "#1356" in review_text,
        "J7196_tar_dates": "J3532.tar" in review_text and "J5926.tar" in review_text,
        "J7196_launchagent_hazard": "archive-miniwork-scratch" in review_text,
        "J6476_J6497_baseline": "ff0e08fe" in review_text and "6492b505" in review_text,
        "disclosed_literal_payload_flag": "literal_payload=False" in review_text,
    }
    probes["R16_H4_review_md_cross_references"] = {
        "pass": all(required_refs.values()),
        "checks": required_refs,
    }

    # R17 (Positive): Real external subprocess (/bin/sleep + delayed-write grandchild) hung-copy killed
    lab, row, ctl = make_env()
    try:
        pid_file = lab.root / "copy_child_pid.txt"
        escaped_path = lab.root / "escaped.txt"
        def subproc_hang_copy(r, d, t):
            Path(d, "partial.bin").write_bytes(b"partial")
            p1 = subprocess.Popen(["/bin/sleep", "60"])
            pid_file.write_text(str(p1.pid))
            # Grandchild that would write after stop if group kill failed
            subprocess.Popen([sys.executable, "-c", f"import time, pathlib; time.sleep(0.8); pathlib.Path({str(escaped_path)!r}).write_text('escaped')"])
            p1.wait()
            return dict(exit=0, timed_out=False, stderr="")
        t0 = time.monotonic()
        stopped = False
        with patch.object(c, "Budget", short_budget_cls(0.3)):
            try:
                c.supervise(ctl, row, copy_once=subproc_hang_copy)
            except c.Stop:
                stopped = True
        elapsed = round(time.monotonic() - t0, 3)
        child_pid = int(pid_file.read_text().strip())
        time.sleep(0.9)
        try:
            os.kill(child_pid, 0)
            child_alive = True
        except ProcessLookupError:
            child_alive = False
        dest = lab.archive / row["date"] / row["namespace"] / row["archive_destination_id"]
        evs = c.Journal(lab).read()
        lease_free = not lease_is_locked(lab)
        probes["R17_positive_real_subprocess_hung_copy_group_killed"] = {
            "pass": (
                stopped
                and elapsed < 5.0
                and not child_alive
                and not escaped_path.exists()
                and (dest / "partial.bin").exists()
                and not (dest / pp.SUMS).exists()
                and evs[-1]["kind"] == "STOP"
                and not any(e["kind"] == "row_verified" for e in evs)
                and lease_free
            ),
            "stopped": stopped,
            "bounded_elapsed_s": elapsed,
            "subprocess_dead": not child_alive,
            "grandchild_write_prevented": not escaped_path.exists(),
            "partial_retained": (dest / "partial.bin").exists(),
            "sums_absent": not (dest / pp.SUMS).exists(),
            "last_event": evs[-1]["kind"],
            "lease_released": lease_free,
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # R18 (Positive): Real external subprocess hung-verification killed, payload+sums retained, STOP durable
    lab, row, ctl = make_env()
    try:
        pid_file = lab.root / "verify_child_pid.txt"
        def subproc_hang_verify(*args):
            p = subprocess.Popen(["/bin/sleep", "60"])
            pid_file.write_text(str(p.pid))
            p.wait()
        t0 = time.monotonic()
        stopped = False
        with patch.object(c, "Budget", short_budget_cls(0.35)), patch.object(sweep, "verify", side_effect=subproc_hang_verify):
            try:
                c.supervise(ctl, row)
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
        lease_free = not lease_is_locked(lab)
        probes["R18_positive_real_subprocess_hung_verify_group_killed"] = {
            "pass": (
                stopped
                and elapsed < 5.0
                and not child_alive
                and (dest / "file").exists()
                and (dest / pp.SUMS).exists()
                and evs[-1]["kind"] == "STOP"
                and not any(e["kind"] == "row_verified" for e in evs)
                and lease_free
            ),
            "stopped": stopped,
            "bounded_elapsed_s": elapsed,
            "subprocess_dead": not child_alive,
            "payload_retained": (dest / "file").exists(),
            "sums_retained": (dest / pp.SUMS).exists(),
            "last_event": evs[-1]["kind"],
            "lease_released": lease_free,
        }
    finally:
        shutil.rmtree(lab.root, ignore_errors=True)

    # R19 (Positive): Real subprocess hung-copy killed by unpatched 05:55 UTC parent wall-clock cutoff
    shared = c.mp.get_context("fork").Value("i", 0)
    lab, row, ctl = make_env(now_fn=lambda: NOW.replace(hour=5, minute=55) if shared.value else NOW)
    try:
        pid_file = lab.root / "wall_child_pid.txt"
        def subproc_wall_hang(r, d, t):
            p = subprocess.Popen(["/bin/sleep", "60"])
            pid_file.write_text(str(p.pid))
            shared.value = 1
            p.wait()
            return dict(exit=0, timed_out=False, stderr="")
        t0 = time.monotonic()
        stopped = False
        try:
            c.supervise(ctl, row, copy_once=subproc_wall_hang)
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
        evs = c.Journal(lab).read()
        probes["R19_positive_real_subprocess_hung_copy_0555_wall_kill"] = {
            "pass": (
                stopped
                and elapsed < 3.0
                and not child_alive
                and evs[-1]["kind"] == "STOP"
                and evs[-1]["data"].get("reason") == "supervisor_STOP"
                and not any(e["kind"] == "row_verified" for e in evs)
            ),
            "stopped": stopped,
            "bounded_elapsed_s": elapsed,
            "subprocess_dead": not child_alive,
            "last_event": evs[-1]["kind"],
            "last_reason": evs[-1]["data"].get("reason"),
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

    all_probes_pass = all(p["pass"] for p in adversarial_probes.values())
    all_suites_pass = all(s["exit_code"] == 0 for s in producer_suites.values())
    git_ok = (
        git_meta["parent_matches"]
        and git_meta["base_matches"]
        and all(git_meta["required_ancestors"].values())
        and git_meta["outside_j7197_scope"] == []
        and git_meta["hash_mismatches"] == []
        and git_meta["test_results_in_hashes"]
        and git_meta["missing_siblings_in_hashes_json"] == {}
        and all(git_meta["originals_unchanged_vs_base"].values())
        and git_meta["privacy_total_hits"] == 0
        and git_meta["git_diff_check_rc"] == 0
    )
    recommendation = "ACCEPT" if (git_ok and all_suites_pass and all_probes_pass) else "FIX"

    report = {
        "job": "J7202",
        "reviewer": "gemini",
        "recommendation": recommendation,
        "reviewed_pr": 1357,
        "reviewed_sha": REVIEWED_SHA,
        "expected_parent": EXPECTED_PARENT,
        "git_hashes_and_privacy": git_meta,
        "producer_suites": producer_suites,
        "adversarial_probes": adversarial_probes,
        "summary": {
            "git_ok": git_ok,
            "all_suites_pass": all_suites_pass,
            "probes_passed": sum(1 for p in adversarial_probes.values() if p["pass"]),
            "probes_total": len(adversarial_probes),
        },
    }
    OUT_JSON.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"Wrote {OUT_JSON.name}: recommendation={recommendation}, probes={report['summary']['probes_passed']}/{report['summary']['probes_total']}, git_ok={git_ok}, suites_ok={all_suites_pass}")
    if recommendation != "ACCEPT":
        for k, v in adversarial_probes.items():
            if not v["pass"]:
                print(f"FAILED PROBE: {k}: {json.dumps(v)}")


if __name__ == "__main__":
    main()
