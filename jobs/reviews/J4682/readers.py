"""Read-only reader discovery and replay. Never imports a discovered runner."""
import ast
import hashlib
import json
import os
import subprocess
from pathlib import Path

ROOTS = [Path.home() / 'YouTube', Path.home() / '_desk', Path('/private/tmp'), Path('/Volumes/MiniWork')]
SKIP = {'.git', 'node_modules', '.venv', 'venv', '__pycache__', '.Trash', '.cache'}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def reader(path):
    """Compile only the accounting class; no runner top-level code executes."""
    tree = ast.parse(Path(path).read_bytes())
    nodes = [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == 'SharedFlowAccounting']
    if len(nodes) != 1:
        raise ValueError('no unique local SharedFlowAccounting implementation')
    scope = {'json': json, 'Path': Path, 'GuardError': type('GuardError', (RuntimeError,), {})}
    for n in tree.body:
        if isinstance(n, ast.Assign):
            for target in n.targets:
                if isinstance(target, ast.Name):
                    try:
                        scope[target.id] = ast.literal_eval(n.value)
                    except (ValueError, TypeError):
                        pass
    exec(compile(ast.fix_missing_locations(ast.Module(body=nodes, type_ignores=[])), str(path), 'exec'), scope)
    return scope['SharedFlowAccounting']


def replay(path, data):
    import tempfile
    try:
        cls = reader(path)
        with tempfile.TemporaryDirectory(prefix='j4682-replay-') as tmp:
            p = Path(tmp) / 'account.jsonl'
            p.write_bytes(data)
            obj = object.__new__(cls)
            obj.held, obj.path = True, p
            state = obj.snapshot()
            if p.read_bytes() != data:
                raise ValueError('reader changed replay copy')
            return {'result': 'OK', 'liability': state['liability'], 'pending': state['pending']}
    except Exception as exc:
        return {'result': 'REFUSE', 'reason': str(exc)}


def inventory(actual, candidate, roots=None):
    """Bounded by explicit local roots; traversal errors make coverage incomplete."""
    roots = list(ROOTS) if roots is None else list(roots)
    if roots == ROOTS:
        # Include every registered worktree, including detached NAS scratch trees.
        for repo in (Path.home() / 'YouTube').iterdir():
            if not (repo / '.git').exists():
                continue
            result = subprocess.run(['git', '-C', str(repo), 'worktree', 'list', '--porcelain'], capture_output=True, text=True)
            if result.returncode:
                raise ValueError('cannot enumerate registered worktrees')
            for line in result.stdout.splitlines():
                if line.startswith('worktree '):
                    worktree = Path(line[9:])
                    if not any(worktree == root or root in worktree.parents for root in roots):
                        roots.append(worktree)
    errors, rows, cache = [], [], {}
    for root in roots:
        if not root.exists():
            errors.append(f'missing root: {root}')
            continue
        def error(exc):
            errors.append(str(exc))
        for directory, dirs, files in os.walk(root, followlinks=False, onerror=error):
            dirs[:] = sorted(d for d in dirs if d not in SKIP)
            for name in sorted(files):
                if not name.endswith(('.py', '.sh', '.ts', '.js', '.mjs', '.cjs', '.rb', '.pl')):
                    continue
                p = Path(directory) / name
                try:
                    data = p.read_bytes()
                    # Definitions and dynamic consumers both count. Consumers without a
                    # local class remain unresolved, hence fail the deployment gate.
                    if b'SharedFlowAccounting' not in data and b'account.jsonl' not in data and b'shared_flow_state_dir' not in data:
                        continue
                    sha = digest(data)
                    if sha not in cache:
                        cache[sha] = (replay(p, actual), replay(p, candidate))
                    rows.append({'path': str(p), 'sha256': sha,
                                 'actual': cache[sha][0], 'candidate': cache[sha][1]})
                except Exception as exc:
                    errors.append(f'{p}: {exc}')
    # Keep only candidate writer command lines; never persist unrelated process args.
    try:
        proc = subprocess.run(['ps', '-axo', 'pid=,comm=,args='], capture_output=True, text=True)
    except OSError:
        proc = subprocess.CompletedProcess([], 1, '', '')
    processes = []
    if proc.returncode:
        errors.append('process inspection failed')
    else:
        for line in proc.stdout.splitlines():
            if any(s in line for s in ('_mint_flow_', 'hybrid_runner', 'old011runner', 'flow/shared')):
                parts = line.strip().split(None, 2)
                processes.append({'pid': parts[0], 'executable': parts[1], 'classification': 'possible Flow writer; must be independently resolved'})
    return {'roots': list(map(str, roots)), 'excluded_directory_names': sorted(SKIP),
            'errors': errors, 'coverage_complete': not errors, 'readers': rows, 'processes': processes}


def require_compatible(report):
    if not report['coverage_complete'] or report['errors'] or report['processes']:
        raise ValueError('deployment coverage incomplete or possible active writer')
    if not report['readers'] or any(r['actual']['result'] != 'OK' or r['candidate']['result'] != 'OK' for r in report['readers']):
        raise ValueError('incompatible or unresolved deployed account consumer')
