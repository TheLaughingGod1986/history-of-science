"""J4682 review-only correction tool. Default: dry-run; no provider access.

Never deploy/apply from this producer job. A later independent approval must pin
this tool, its runner, proposal, deployment inventory, and exact transition plan.
"""
import argparse
import copy
import importlib.util
import json
import os
import sys
from pathlib import Path
from readers import digest, inventory, require_compatible

REPO = Path(__file__).resolve().parents[3]
RUNNER = REPO / '02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py'
RUNNER_SHA = 'b1ad0a558f6bffeb366e9f6a6efe75548426e27e68f78b915c0fb5a4fe1466f0'
PROPOSAL = REPO / 'jobs/reviews/J4656/proposal.py'


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def modules():
    if digest(RUNNER.read_bytes()) != RUNNER_SHA:
        raise ValueError('pinned 013 runner changed')
    return load(RUNNER, 'j4682_runner'), load(PROPOSAL, 'j4682_proposal')


def rows(data):
    if data and not data.endswith(b'\n'):
        raise ValueError('torn JSONL')
    return [json.loads(line) for line in data.splitlines()]


def encode(row):
    return (json.dumps(row, sort_keys=True) + '\n').encode()


def prepare(account_bytes, spend_bytes, *, at, by):
    runner, proposal = modules()
    before = runner.SharedFlowAccounting._parse_ledger_bytes(account_bytes)
    key = proposal.KEY
    charge = before['charges'].get(key)
    if before['pending'] or charge != dict(reservation='J2241', amount=100, status='CHARGED', posted=False):
        raise ValueError('needs exact unposted target CHARGED 100 and no pending charge')
    # The same proof is checked on replay and by reverse_generation_failed.
    event = dict(kind='generation_failed', id=key, evidence=runner.GENERATION_FAILED_EVIDENCE, at=at)
    account_after = account_bytes + encode(event)
    after = runner.SharedFlowAccounting._parse_ledger_bytes(account_after)
    expected = copy.deepcopy(before)
    expected['charges'][key].update(status='GENERATION_FAILED', amount=0)
    expected['unposted'] -= 100
    expected['liability'] -= 100  # J2241 is released; reservations cannot change.
    if after != expected or before['reservations']['J2241']['active']:
        raise ValueError('unexpected accounting transition')
    correction = proposal.propose_spend_correction(rows(spend_bytes), at=at, by=by)
    if correction is None:
        raise ValueError('spend correction already exists before account reversal')
    spend_after = spend_bytes + encode(correction)
    plan = dict(account_before=digest(account_bytes), account_after=digest(account_after),
                spend_before=digest(spend_bytes), spend_after=digest(spend_after),
                event=event, correction=correction, runner_sha256=RUNNER_SHA,
                proposal_sha256=digest(PROPOSAL.read_bytes()))
    return plan, account_after, spend_after


def append_exact(path, data):
    with path.open('ab') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())


def execute(state, spend, plan, *, apply=False, deployment=None):
    runner, proposal = modules()
    if plan['runner_sha256'] != RUNNER_SHA or plan['proposal_sha256'] != digest(PROPOSAL.read_bytes()):
        raise ValueError('dependency pin changed')
    # Both locks remain held through proof, deployment gate, append and readback.
    with runner.SharedFlowAccounting(state) as account:
        with runner.WriterLock(spend.with_name(spend.name + '.lock')):
            ab, sb = account.path.read_bytes(), spend.read_bytes()
            phase = (digest(ab), digest(sb))
            if phase not in {(plan['account_before'], plan['spend_before']),
                             (plan['account_after'], plan['spend_before']),
                             (plan['account_after'], plan['spend_after'])}:
                raise ValueError('live bytes do not match a pinned safe transition phase')
            # Recover the exact original prefix after an account-only interruption.
            original = ab if phase[0] == plan['account_before'] else ab[:-len(encode(plan['event']))]
            original_spend = sb if phase[1] == plan['spend_before'] else sb[:-len(encode(plan['correction']))]
            fresh, aa, sa = prepare(original, original_spend, at=plan['event']['at'], by=plan['correction']['by'])
            if fresh != plan:
                raise ValueError('plan or proof differs from pure recomputation')
            report = inventory(original, aa) if deployment is None else deployment(original, aa)
            require_compatible(report)
            if not apply:
                return {'mode': 'dry-run', 'phase': phase, 'account_after': digest(aa), 'spend_after': digest(sa)}
            if phase[0] == plan['account_before']:
                # Use the merged method, pinning its generated timestamp to the
                # independently reviewed plan for a deterministic after hash.
                old_clock = runner.now_iso
                try:
                    runner.now_iso = lambda: plan['event']['at']
                    account.reverse_generation_failed(proposal.KEY, evidence=plan['event']['evidence'])
                finally:
                    runner.now_iso = old_clock
                if digest(account.path.read_bytes()) != plan['account_after']:
                    raise ValueError('account post-write hash mismatch; spend untouched')
            if phase[1] == plan['spend_before']:
                append_exact(spend, encode(plan['correction']))
            if digest(account.path.read_bytes()) != plan['account_after'] or digest(spend.read_bytes()) != plan['spend_after']:
                raise ValueError('final hash mismatch; stop for independent reconciliation')
            return {'mode': 'applied', 'account_after': plan['account_after'], 'spend_after': plan['spend_after']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--state', type=Path, required=True)
    parser.add_argument('--spend', type=Path, required=True)
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--approval', help='independent review reference; required for apply')
    args = parser.parse_args()
    if args.apply and not args.approval:
        parser.error('--apply requires independent --approval')
    print(json.dumps(execute(args.state, args.spend, json.loads(args.plan.read_text()), apply=args.apply), indent=2))

if __name__ == '__main__':
    main()
