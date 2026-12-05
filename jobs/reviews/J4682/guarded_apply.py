"""J4682 review-only correction tool. Default: dry-run; no provider access.

Never deploy/apply from this producer job. A later independent approval must pin
this tool, its runner, proposal, deployment inventory, and exact transition plan.
"""
import argparse
import ast
import copy
import importlib.util
import json
import os
import sys
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from readers import REGISTRY, digest, inventory, require_compatible

REPO = Path(__file__).resolve().parents[3]
# J4845: the reviewed 013 runner is frozen byte-for-byte beside this tool, so later
# still-control fixes to the live runner (HOS PR 928) cannot silently change it.
RUNNER = Path(__file__).resolve().parent / 'pinned/runner_013_b1ad0a55.py'
RUNNER_SHA = 'b1ad0a558f6bffeb366e9f6a6efe75548426e27e68f78b915c0fb5a4fe1466f0'
# The live runner still writes the shared ledger, so its accounting code must equal the
# frozen copy's exactly; any difference refuses. Its whole-file hash is also pinned per plan.
LIVE_RUNNER = REPO / '02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py'
ACCOUNTING_NAMES = ('SharedFlowAccounting', 'WriterLock', 'now_iso', 'require_active_spend_destination',
                    'GENERATION_FAILED_EVIDENCE')
PROPOSAL = REPO / 'jobs/reviews/J4656/proposal.py'
PROPOSAL_SHA = 'f8b8d51599c6c883bab9af50b39052ee402ddd2b367515c8047488d24534e185'
PRODUCERS = {'codex', 'claudecode'}
REVIEWERS = {'claude', 'gemini', 'chief', 'grok', 'cursor'}
APPROVAL_FIELDS = {'decision', 'reviewer', 'reference', 'approved_at', 'pins'}
APPROVAL_MAX_AGE = timedelta(hours=24)
REFERENCE = re.compile(r'https://github\.com/TheLaughingGod1986/history-of-science/(pull|issues)/[1-9][0-9]*#[A-Za-z]+-?[0-9]+')


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def accounting_surface(source):
    """AST of the named accounting code and every module-level name it reaches, nothing executed."""
    tree = ast.parse(source)
    defs = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names = [node.name]
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            names = [n.id for t in targets for n in ast.walk(t) if isinstance(n, ast.Name)]
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [(a.asname or a.name).split('.')[0] for a in node.names]
        else:
            continue
        for name in names:
            if name in defs:
                raise ValueError(f'013 runner redefines {name} at module level')
            defs[name] = node
    todo, seen = list(ACCOUNTING_NAMES), {}
    while todo:
        name = todo.pop()
        if name in seen or name not in defs:
            if name in ACCOUNTING_NAMES and name not in defs:
                raise ValueError(f'013 runner lacks {name}')
            continue
        seen[name] = ast.dump(defs[name])
        todo.extend(n.id for n in ast.walk(defs[name]) if isinstance(n, ast.Name))
    return seen


def live_runner_sha():
    return digest(LIVE_RUNNER.read_bytes())


def modules():
    frozen = RUNNER.read_bytes()
    if digest(frozen) != RUNNER_SHA:
        raise ValueError('pinned 013 runner changed')
    if accounting_surface(LIVE_RUNNER.read_bytes()) != accounting_surface(frozen):
        raise ValueError('live 013 runner accounting differs from the pinned runner')
    if digest(PROPOSAL.read_bytes()) != PROPOSAL_SHA:
        raise ValueError('pinned spend proposal changed')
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
                live_runner_sha256=live_runner_sha(), proposal_sha256=PROPOSAL_SHA)
    return plan, account_after, spend_after


def pins(plan):
    """Every input an approval must name exactly: tool, dependencies and transition plan."""
    here = Path(__file__).resolve().parent
    return dict(tool_sha256=digest(Path(__file__).resolve().read_bytes()),
                readers_sha256=digest((here / 'readers.py').read_bytes()),
                registry_sha256=digest(REGISTRY.read_bytes()), runner_sha256=RUNNER_SHA,
                live_runner_sha256=live_runner_sha(),
                proposal_sha256=PROPOSAL_SHA,
                plan_sha256=digest(json.dumps(plan, sort_keys=True).encode()))


def check_approval(approval, plan, *, now=None):
    """Return the receipt block, or refuse. Binds content; cannot authenticate the author."""
    if not isinstance(approval, dict) or set(approval) != APPROVAL_FIELDS:
        raise ValueError('apply needs an independent approval record with exactly the required fields')
    if approval['decision'] != 'APPROVE':
        raise ValueError('approval decision is not APPROVE')
    if approval['reviewer'] not in REVIEWERS or approval['reviewer'] in PRODUCERS | {plan['correction']['by']}:
        raise ValueError('approval must come from an independent non-producer reviewer')
    if not isinstance(approval['reference'], str) or not REFERENCE.fullmatch(approval['reference']):
        raise ValueError('approval reference must be a comment link in this repository')
    try:
        at = datetime.fromisoformat(approval['approved_at'])
        age = (now or datetime.now(timezone.utc)) - at
    except (TypeError, ValueError) as exc:
        raise ValueError('approval time must be ISO with a timezone') from exc
    if not timedelta(0) <= age <= APPROVAL_MAX_AGE:
        raise ValueError('approval is stale or dated in the future')
    if approval['pins'] != pins(plan):
        raise ValueError('approval does not pin this exact tool, dependencies and plan')
    return dict(approval, approval_sha256=digest(json.dumps(approval, sort_keys=True).encode()))


def resolve_targets(runner, state, spend):
    """Canonical destinations first: the lock must belong to the real file, not an alias."""
    state = Path(state).resolve(strict=True)
    account = state / 'account.jsonl'
    if account.is_symlink() or not account.is_file() or (state / 'writer.lock').is_symlink():
        raise ValueError('account ledger or lock is missing or is a symlink')
    spend = Path(spend).resolve(strict=True)
    if not spend.is_file() or spend.parts[-3:] != ('05_Analytics', 'ai_spend', 'ledger.jsonl'):
        raise ValueError('spend destination is not an ai_spend ledger')
    if spend == account or os.path.samefile(spend, account):
        raise ValueError('spend destination aliases the account ledger')
    if spend.stat().st_nlink != 1 or account.stat().st_nlink != 1:
        raise ValueError('hard-linked ledger; a second name could hold a second lock')
    lock = spend.with_name(spend.name + '.lock')
    if lock.is_symlink() or lock.resolve() in (account, state / 'writer.lock'):
        raise ValueError('spend lock is an alias')
    runner.require_active_spend_destination(spend)
    return state, spend, lock


def append_exact(path, data):
    with path.open('ab') as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    directory = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


def execute(state, spend, plan, *, apply=False, approval=None):
    runner, proposal = modules()
    if (plan['runner_sha256'] != RUNNER_SHA or plan['proposal_sha256'] != PROPOSAL_SHA
            or plan.get('live_runner_sha256') != live_runner_sha()):
        raise ValueError('dependency pin changed')
    approved = check_approval(approval, plan) if apply else None
    state, spend, spend_lock = resolve_targets(runner, state, spend)
    # Both locks remain held through proof, deployment gate, append and readback.
    with runner.SharedFlowAccounting(state) as account:
        with runner.WriterLock(spend_lock):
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
            require_compatible(inventory(original, aa, state=state))
            if not apply:
                return {'mode': 'dry-run', 'phase': phase, 'account_after': digest(aa), 'spend_after': digest(sa), 'pins': pins(plan)}
            # The scan is slow: the approval must still be fresh and exact at the write.
            approved = check_approval(approval, plan)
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
            return {'mode': 'applied', 'account_after': plan['account_after'], 'spend_after': plan['spend_after'],
                    'plan': plan, 'approval': approved}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--state', type=Path, required=True)
    parser.add_argument('--spend', type=Path, required=True)
    parser.add_argument('--plan', type=Path, required=True)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--approval', type=Path, help='independent approval record (JSON); required for apply')
    args = parser.parse_args()
    if args.apply and not args.approval:
        parser.error('--apply requires independent --approval')
    print(json.dumps(execute(args.state, args.spend, json.loads(args.plan.read_text()), apply=args.apply,
                             approval=json.loads(args.approval.read_text()) if args.approval else None), indent=2))

if __name__ == '__main__':
    main()
