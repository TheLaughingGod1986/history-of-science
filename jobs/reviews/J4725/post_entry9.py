"""J4725: post entry 9 (Lyell t3) via SharedFlowAccounting.reconcile_posted, citing
Google's own credit activity row (J4653 ruling C). Dry run unless --apply.
Refuses before any write unless the key is CHARGED, unposted, amount 100."""
import argparse, hashlib, importlib.util, json, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
RUNNER = REPO / "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py"
KEY = "HOS:013:P04:12_lyell_hooker_bundle:t3"
spec = importlib.util.spec_from_file_location("runner", RUNNER)
runner = importlib.util.module_from_spec(spec); sys.modules["runner"] = runner; spec.loader.exec_module(runner)
ap = argparse.ArgumentParser(); ap.add_argument("--apply", action="store_true")
ap.add_argument("--out", type=Path, default=Path(__file__).with_name("RESULT.json"))
args = ap.parse_args()
EVIDENCE = dict(
    authority="J4653 ruling C (claude Chief stand-in, 4 Dec 2026), job J4725",
    method="provider activity record",
    source="Google One 'Credit history' (one.google.com/ai/activity), reached from the Flow account panel's credits link, studio Ultra account, CDP :9222, read 2026-12-04 by claudecode",
    activity_row={"date": "26 Nov 2026, 02:04:16", "timezone": "Europe/London (UTC+0)", "category": "Google Flow credits", "amount": -100},
    create_at="2026-11-26T02:03:05+00:00",
    note="Only row between 25 Nov 22:29:03 and 29 Nov 14:46:35; no refund rows. The page says the 50 daily Flow credits are used first, which is why the shown balance fell 50 (22,650 -> 22,600) while the charge was 100.",
)
with runner.SharedFlowAccounting() as account:
    before = account.snapshot(); sha_before = hashlib.sha256(account.path.read_bytes()).hexdigest()
    c = before["charges"].get(KEY)
    if not c or c["status"] != "CHARGED" or c["posted"] or c["amount"] != 100:
        sys.exit(f"refused: {KEY} is not an unposted CHARGED 100: {c}; nothing written")
    if args.apply:
        account.reconcile_posted(KEY, evidence=EVIDENCE)
    after = account.snapshot(); sha_after = hashlib.sha256(account.path.read_bytes()).hexdigest()
    still = sorted(k for k, v in after["charges"].items() if v["status"] == "CHARGED" and not v["posted"])
result = dict(applied=args.apply, key=KEY, charge_before=c, posted_after=after["charges"][KEY]["posted"],
              unposted_before=before["unposted"], unposted_after=after["unposted"], pending=after["pending"],
              liability_after=after["liability"], account_sha256_before=sha_before, account_sha256_after=sha_after,
              runner_sha256=hashlib.sha256(RUNNER.read_bytes()).hexdigest(), still_unposted=still, evidence=EVIDENCE)
if args.apply:
    args.out.write_text(json.dumps(result, indent=1) + "\n")
print(json.dumps({k: v for k, v in result.items() if k != "evidence"}, indent=1))
