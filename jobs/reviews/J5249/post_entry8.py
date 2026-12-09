"""J5249: post shared Flow ledger entry 8 (HOS:008 rods_spread J2241 t1) at its quoted 100 credits.

Chief ruling (claude, 9 Dec 2026 15:35Z, OWB job J5249), same as J4653 ruling C for entry 9.
Uses only the existing SharedFlowAccounting.reconcile_posted under its WriterLock. Every check
runs before the single write; any mismatch refuses with nothing written. Never opens Flow,
never adds a spend line (the 100-credit spend export already exists).
"""
import argparse, hashlib, importlib.util, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
RUNNER = REPO / "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py"
SPEND = Path.home() / "YouTube/orbit-with-ben/05_Analytics/ai_spend/ledger.jsonl"
KEY = "HOS:008:P05:13_rods_spread:J2241:t1"
SPEND_ID = "flow:spend:" + KEY
ap = argparse.ArgumentParser()
ap.add_argument("--expect-account-sha256", required=True)
ap.add_argument("--apply", action="store_true")
ap.add_argument("--out", type=Path, default=Path(__file__).with_name("APPLIED.json"))
args = ap.parse_args()

spec = importlib.util.spec_from_file_location("runner", RUNNER)
runner = importlib.util.module_from_spec(spec)
sys.modules["runner"] = runner
spec.loader.exec_module(runner)
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()


def refuse(msg):
    sys.exit(f"refused: {msg}; nothing written")


with runner.SharedFlowAccounting() as account:
    before = account.snapshot()
    acct_before = sha(account.path)
    if acct_before != args.expect_account_sha256:
        refuse(f"account sha {acct_before} != expected")
    c = before["charges"].get(KEY)
    if not c or c != dict(reservation="J2241", amount=100, status="CHARGED", posted=False):
        refuse(f"target not an unposted CHARGED 100: {c}")
    others = [k for k, v in before["charges"].items() if not v["posted"] and v["amount"] and k != KEY]
    if others or before["pending"] or before["unposted"] != 100:
        refuse(f"other unposted/pending charges: {others} pending={before['pending']} unposted={before['unposted']}")
    spend = [json.loads(l) for l in SPEND.read_text().splitlines()]
    exports = [e for e in spend if e.get("id") == SPEND_ID]
    if len(exports) != 1 or exports[0].get("amount") != 100 or exports[0].get("kind") != "spend":
        refuse(f"expected exactly one 100-credit spend export, found {exports}")
    evidence = dict(
        authority="Chief ruling (claude) 2026-12-09T15:35Z on OWB job J5249; same as J4653 ruling C",
        quoted_charge=100,
        quoted_ui="Generating will use 100 credits",
        spend_already_exported=True,
        spend_export_id=SPEND_ID,
        variance=("Posted as an ordinary charge at the quoted 100 credits. Flow showed 'Sorry, this video failed "
                  "to generate' (J2241) and the balance stayed 12690 -> 12690, so this may have been a failed "
                  "generation with no charge. Counting it as spent only understates credit left. J4659 stays open: "
                  "if it proves no charge, it reverses this entry then."),
        follow_up="J4659",
        job="J5249",
    )
    plan = dict(target=KEY, account_before_sha256=acct_before, unposted_before=before["unposted"], evidence=evidence)
    if not args.apply:
        print(json.dumps(plan, indent=1))
        sys.exit(0)
    account.reconcile_posted(KEY, evidence=evidence)
    after = account.snapshot()
    acct_after = sha(account.path)
    unchanged = all(after["charges"][k] == v for k, v in before["charges"].items() if k != KEY) \
        and after["reservations"] == before["reservations"]
    result = dict(
        job="J5249", applied=KEY, event_kind="posted", evidence=evidence,
        unposted_before=before["unposted"], unposted_after=after["unposted"],
        liability_before=before["liability"], liability_after=after["liability"], pending=after["pending"],
        target_after=after["charges"][KEY],
        all_other_charges_and_reservations_unchanged=unchanged,
        account_before_sha256=acct_before, account_after_sha256=acct_after,
        spend_sha256=sha(SPEND), runner_sha256=sha(RUNNER), spend_exports_added=0,
        remaining_unposted=[k for k, v in after["charges"].items() if not v["posted"] and v["amount"]],
    )
args.out.write_text(json.dumps(result, indent=1) + "\n")
print(json.dumps({k: v for k, v in result.items() if k != "evidence"}, indent=1))
