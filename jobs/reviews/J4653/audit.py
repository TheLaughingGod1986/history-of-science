"""J4653 evidence audit of CHARGED, unposted shared Flow entries. Read-only by default.

--apply KEY [KEY...] --chief-ruling REF posts the named keys through the existing
SharedFlowAccounting.reconcile_posted under its WriterLock. Only keys classed
PROVEN_BAR_TEST2 are accepted, the Chief's ruling reference is stored in the evidence,
and any refusal happens before the first write. Never opens Flow.
"""
import argparse, hashlib, importlib.util, json, sys
from datetime import datetime
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
RUNNER = REPO / "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py"
SPEND = Path.home() / "YouTube/orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl"
spec = importlib.util.spec_from_file_location("runner", RUNNER)
runner = importlib.util.module_from_spec(spec)
sys.modules["runner"] = runner
spec.loader.exec_module(runner)
ap = argparse.ArgumentParser()
ap.add_argument("--apply", nargs="+", default=[])
ap.add_argument("--chief-ruling")
ap.add_argument("--out", type=Path, default=Path(__file__).with_name("RESULT.json"))
args = ap.parse_args()
if args.apply and not args.chief_ruling:
    ap.error("--apply needs --chief-ruling")


def dt(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def audit(account):
    state = account.snapshot()
    events = [json.loads(l) for l in account.path.read_text().splitlines()]
    spend = [dict(json.loads(l), line=n) for n, l in enumerate(SPEND.read_text().splitlines(), 1)]
    reads = sorted((e for e in spend if e.get("pool") == "flow" and e.get("kind") == "record"
                    and ("Configured UI before Create" in e.get("note", "") or e.get("by") == "mini-daily")),
                   key=lambda e: dt(e["at"]))
    rows = []
    for key, c in state["charges"].items():
        if c["posted"] or c["status"] != "CHARGED":
            continue
        ch = next(e for e in events if e["kind"] == "charged" and e["id"] == key)
        before = next(e for e in reads if e.get("charge") == key)
        after = next(e for e in reads if dt(e["at"]) > dt(before["at"]) and e.get("charge") != key)
        inside = lambda e: dt(before["at"]) < dt(e["at"]) <= dt(after["at"])
        between = [{k: e[k] for k in ("at", "kind", "id", "cap") if k in e} for e in events if inside(e)
                   and not (e["kind"] in ("intent", "charged") and e["id"] == after.get("charge"))]
        other = [e["line"] for e in spend if e.get("pool") == "flow" and e.get("kind") == "spend"
                 and inside(e) and e.get("charge") not in (key, after.get("charge"))]
        fall = before["left"] - after["left"]
        bookkeeping = all(e["kind"] in ("reserve", "release") for e in between)
        ok = (fall == c["amount"] == 100 and ch["evidence"]["ui"]["balances"] == [before["left"]]
              and bookkeeping and not other)
        rows.append(dict(charge=key, amount=c["amount"], before=before["left"], after=after["left"], fall=fall,
                         before_at=before["at"], after_at=after["at"], before_line=before["line"],
                         after_line=after["line"], after_is=after.get("charge") or after.get("by"),
                         events_between=between, other_flow_spend_lines=other,
                         verdict="PROVEN_BAR_TEST2" if ok else "UNPROVEN"))
    return state, rows


with runner.SharedFlowAccounting() as account:
    before_state, rows = audit(account)
    proven = {r["charge"]: r for r in rows if r["verdict"] == "PROVEN_BAR_TEST2"}
    if len(set(args.apply)) != len(args.apply) or any(k not in proven for k in args.apply):
        sys.exit("refused: every --apply key must be a distinct PROVEN_BAR_TEST2 entry; nothing written")
    for key in args.apply:
        account.reconcile_posted(key, evidence=dict(proven[key], source=str(SPEND), authority=args.chief_ruling))
    after_state = account.snapshot()
    result = dict(applied=args.apply, unposted_before=before_state["unposted"], unposted_after=after_state["unposted"],
                  liability_after=after_state["liability"], pending=after_state["pending"],
                  account_sha256=hashlib.sha256(account.path.read_bytes()).hexdigest(),
                  spend_sha256=hashlib.sha256(SPEND.read_bytes()).hexdigest(),
                  runner_sha256=hashlib.sha256(RUNNER.read_bytes()).hexdigest(), charges=rows)
args.out.write_text(json.dumps(result, indent=1) + "\n")
for r in rows:
    print(r["verdict"], r["charge"], r["before"], "->", r["after"], [e["kind"] + " " + e["id"] for e in r["events_between"]], r["other_flow_spend_lines"])
print({k: v for k, v in result.items() if k != "charges"})
