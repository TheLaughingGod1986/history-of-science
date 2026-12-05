"""Read-only reader discovery, classification and replay (J4682, reworked J4688).

Nothing discovered is imported, and no discovered class body, decorator, default
or annotation is executed. Replay runs only the few ledger-parsing methods, after
an allowlist check of every node, name and attribute in them. Anything not proven
is UNRESOLVED and refuses: there is no filename exclusion and no bypass option.
Limits: see REPORT.md, "Coverage boundary".
"""
import ast
import copy
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REGISTRY = HERE / 'REGISTRY.json'
ROOTS = [Path.home() / 'YouTube', Path.home() / '_desk', Path('/private/tmp'), Path('/Volumes/MiniWork')]
SKIP = {'.git', 'node_modules', '.venv', 'venv', '__pycache__', '.Trash', '.cache'}
SUFFIXES = ('.py', '.sh', '.ts', '.js', '.mjs', '.cjs', '.rb', '.pl')
MARKERS = ('SharedFlowAccounting', 'account.jsonl', 'shared_flow_state_dir')
REPLAY_METHODS = ('snapshot', '_parse_ledger_bytes', '_amount', '_assert_held', '_generation_failed_proof')
NO_CHARGE = {'POLICY_REFUSED', 'SESSION_BLOCKED', 'GENERATION_FAILED'}
WRITER_SCRIPTS = ('_mint_', 'hybrid_runner', 'old011runner')
COMPATIBLE = {'implementation', 'dynamic_consumer', 'read_only_test', 'reference_only', 'self'}

SAFE_NAMES = {name: getattr(__import__('builtins'), name) for name in (
    'isinstance', 'sum', 'any', 'all', 'dict', 'list', 'set', 'tuple', 'str', 'int', 'bool', 'float', 'bytes', 'type', 'len',
    'ValueError', 'KeyError', 'TypeError', 'UnicodeDecodeError', 'RuntimeError', 'max', 'min', 'sorted', 'enumerate', 'range')}
SAFE_ATTRS = {'loads', 'dumps', 'JSONDecodeError', 'get', 'append', 'values', 'items', 'keys', 'update', 'add', 'setdefault',
              'splitlines', 'endswith', 'startswith', 'strip', 'read_bytes', 'read_text', 'exists',
              'decode', 'encode', 'join', 'path', 'held', 'state', *REPLAY_METHODS}
BANNED_NODES = (ast.Import, ast.ImportFrom, ast.Global, ast.Nonlocal, ast.While, ast.Lambda, ast.ClassDef,
                ast.AsyncFunctionDef, ast.Await, ast.Yield, ast.YieldFrom, ast.Delete, ast.With, ast.AsyncWith, ast.NamedExpr)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def _accounting_nodes(tree):
    return [n for n in ast.walk(tree) if isinstance(n, ast.ClassDef) and n.name == 'SharedFlowAccounting']


def _clean(fn):
    """Copy one method with defaults dropped, annotations removed, and its body allowlisted."""
    fn = copy.deepcopy(fn)
    for arg in fn.args.defaults + [d for d in fn.args.kw_defaults if d is not None]:
        if not isinstance(arg, ast.Constant):
            raise ValueError(f'unchecked default expression in {fn.name}')
    for arg in [*fn.args.posonlyargs, *fn.args.args, *fn.args.kwonlyargs, fn.args.vararg, fn.args.kwarg]:
        if arg is not None:
            arg.annotation = None
    fn.returns = None
    if any(not isinstance(d, ast.Name) or d.id not in ('staticmethod', 'classmethod') for d in fn.decorator_list):
        raise ValueError(f'unchecked decorator on {fn.name}')
    for node in ast.walk(fn):
        if node is not fn and isinstance(node, (*BANNED_NODES, ast.FunctionDef)):
            raise ValueError(f'unchecked {type(node).__name__} in {fn.name}')
        if isinstance(node, ast.Attribute) and (node.attr not in SAFE_ATTRS or not isinstance(node.ctx, ast.Load)):
            raise ValueError(f'unchecked attribute {node.attr} in {fn.name}')
        if isinstance(node, ast.Name) and node.id.startswith('__'):
            raise ValueError(f'unchecked name {node.id} in {fn.name}')
    return fn


def reader(path):
    """Build the ledger parser from allowlisted methods and literal constants only."""
    tree = ast.parse(Path(path).read_bytes())
    nodes = _accounting_nodes(tree)
    if len(nodes) != 1 or nodes[0] not in tree.body:
        raise ValueError('no unique local SharedFlowAccounting implementation')
    if nodes[0].bases or nodes[0].keywords or nodes[0].decorator_list:
        raise ValueError('unchecked class base, keyword or decorator')
    methods, seen = [], set()
    for node in nodes[0].body:
        if isinstance(node, ast.FunctionDef) and node.name in REPLAY_METHODS:
            if node.name in seen:
                raise ValueError(f'redefined method {node.name}')
            seen.add(node.name)
            methods.append(_clean(node))
        elif isinstance(node, ast.FunctionDef) or (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)):
            continue
        else:
            # A class-level statement could replace a checked method; never ignore it.
            raise ValueError(f'unchecked class-body {type(node).__name__}')
    if 'snapshot' not in seen:
        raise ValueError('no snapshot method')
    scope = {'__builtins__': dict(SAFE_NAMES, __build_class__=__build_class__, staticmethod=staticmethod, classmethod=classmethod),
             '__name__': 'replay', 'json': json, 'GuardError': type('GuardError', (RuntimeError,), {})}
    for n in tree.body:
        if isinstance(n, ast.Assign):
            for target in n.targets:
                if isinstance(target, ast.Name) and target.id not in ('json', 'GuardError', '__builtins__', '__name__'):
                    try:
                        scope[target.id] = ast.literal_eval(n.value)
                    except (ValueError, TypeError):
                        pass
    bare = ast.ClassDef(name='SharedFlowAccounting', bases=[], keywords=[], body=methods, decorator_list=[], type_params=[])
    code = compile(ast.fix_missing_locations(ast.Module(body=[bare], type_ignores=[])), str(path), 'exec')
    exec(code, scope)
    return scope['SharedFlowAccounting']


def exporter_problem(path):
    """A reader that replays session_blocked but exports it as spend is not compatible."""
    tree = ast.parse(Path(path).read_bytes())
    for cls in _accounting_nodes(tree):
        for fn in cls.body:
            if isinstance(fn, ast.FunctionDef) and fn.name == 'export_ai_spend':
                skips = [n for n in ast.walk(fn) if isinstance(n, ast.Compare) and any(isinstance(o, ast.In) for o in n.ops)
                         and NO_CHARGE <= {c.value for c in ast.walk(n) if isinstance(c, ast.Constant)}]
                if not skips or 'session_blocked' not in {c.value for c in ast.walk(fn) if isinstance(c, ast.Constant)}:
                    return 'export_ai_spend lacks the 013 session_blocked skip and reversal'
    return None


def replay(path, data):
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
            problem = exporter_problem(path)
            if problem:
                raise ValueError(problem)
            return {'result': 'OK', 'liability': state['liability'], 'pending': state['pending']}
    except Exception as exc:
        return {'result': 'REFUSE', 'reason': str(exc)}


def static_facts(source):
    """Facts read from the syntax tree; they support a classification, never a name."""
    tree = ast.parse(source)
    docs = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and n.body \
                and isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant):
            docs.add(id(n.body[0].value))
    facts = dict(code_marker=False, dynamic_import=False, flow_import=False, bare_account=False, home=False, test=False)
    for n in ast.walk(tree):
        words = []
        if isinstance(n, ast.Constant) and isinstance(n.value, (str, bytes)) and id(n) not in docs:
            words.append(n.value if isinstance(n.value, str) else n.value.decode('utf-8', 'replace'))
        if isinstance(n, ast.Name):
            words.append(n.id)
        if isinstance(n, ast.Attribute):
            words.append(n.attr)
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            names = [a.name for a in n.names] + [getattr(n, 'module', '') or '']
            words += names
            if any(x.startswith(('importlib', 'runpy', 'imp')) and x != 'importlib.metadata' for x in names):
                facts['dynamic_import'] = True
            if any(x.startswith(('_mint', 'hybrid_')) for x in names):
                facts['flow_import'] = True
        for w in words:
            facts['code_marker'] |= any(m in w for m in MARKERS)
            facts['flow_import'] |= any(m in w for m in WRITER_SCRIPTS)
        if isinstance(n, ast.Name) and n.id in ('exec', 'eval', '__import__', 'compile'):
            facts['dynamic_import'] = True
        if isinstance(n, ast.Call):
            name = getattr(n.func, 'attr', getattr(n.func, 'id', ''))
            if name in ('SharedFlowAccounting', 'peek_readonly') and not n.args and not n.keywords:
                facts['bare_account'] = True
            if name in ('home', 'expanduser'):
                facts['home'] = True
        if isinstance(n, ast.FunctionDef) and n.name.startswith('test_'):
            facts['test'] = True
    return facts


def load_registry(path=None):
    return json.loads((path or REGISTRY).read_text())


def self_hashes():
    return {digest((HERE / name).read_bytes()) for name in ('readers.py', 'guarded_apply.py', 'review_check.py')}


def classify(path, data, replays, registry, own):
    """Return (class, details). Unproven => 'unresolved'. Content decides, not the filename."""
    sha = digest(data)
    if sha in own:
        return 'self', {}
    if path.suffix != '.py':
        return 'unresolved', {'reason': 'non-Python consumer has no reviewed replay'}
    try:
        tree = ast.parse(data)
        facts = static_facts(data)
    except (SyntaxError, ValueError) as exc:
        return 'unresolved', {'reason': f'cannot parse: {exc}'}
    if _accounting_nodes(tree):
        ok = all(replays(path, sha)[i]['result'] == 'OK' for i in (0, 1))
        return ('implementation' if ok else 'incompatible_implementation'), {}
    entry = registry.get(sha)
    if entry and entry['class'] == 'dynamic_consumer':
        deps = []
        for rel in entry['dependencies']:
            base = next((p for p in path.parents if (p / rel).is_file()), None)
            if base is None:
                return 'unresolved', {'reason': f'dependency missing: {rel}'}
            dep = base / rel
            dep_sha = digest(dep.read_bytes())
            results = replays(dep, dep_sha)
            deps.append({'path': str(dep), 'sha256': dep_sha, 'actual': results[0], 'candidate': results[1]})
        if any(d[k]['result'] != 'OK' for d in deps for k in ('actual', 'candidate')):
            return 'incompatible_consumer', {'dependencies': deps}
        return 'dynamic_consumer', {'dependencies': deps}
    if entry and entry['class'] == 'read_only_test':
        found = sorted(k for k in ('bare_account', 'home') if facts[k])
        if facts['test'] and found == sorted(entry['reviewed_findings']):
            return 'read_only_test', {}
        return 'unresolved', {'reason': f'test evidence does not match registry: {found}'}
    if not any(facts[k] for k in ('code_marker', 'dynamic_import', 'flow_import')):
        return 'reference_only', {}
    return 'unresolved', {'reason': 'consumer not in the hash-pinned registry', 'facts': facts}


def _ps(field):
    out = subprocess.run(['ps', '-axww', '-o', f'pid=,{field}='], capture_output=True, text=True, errors='replace')
    if out.returncode:
        raise ValueError('process inspection failed')
    rows = {}
    for line in out.stdout.splitlines():
        pid, _, rest = line.strip().partition(' ')
        rows[int(pid)] = rest.strip()
    return rows


def _script_files(args, cwd):
    """Existing script-like files named in a command line (paths may hold spaces)."""
    words, found, unknown = args.split(' '), [], False
    for i in range(len(words)):
        for j in range(i + 1, min(len(words), i + 8) + 1):
            token = ' '.join(words[i:j]).strip('\'"')
            if not token or token.startswith('-'):
                break
            p = Path(token)
            if not p.is_absolute():
                if cwd is None:
                    unknown |= token.endswith(SUFFIXES)
                    continue
                p = Path(cwd) / p
            try:
                if p.is_file() and p.stat().st_size < 4_000_000:
                    found.append(p)
            except OSError:
                continue
    return found, unknown


def scan_processes(state=None, registry=None):
    """Find possible writers by open handles, by script content, then by name.

    This process is exempt. An ancestor shell is exempt only from the plain-text
    test (its command line repeats our --state argument); the scripts it runs and
    any handle it holds are still checked.
    """
    registry = load_registry() if registry is None else registry
    args, comm, parent = _ps('args'), _ps('comm'), _ps('ppid')
    me, ancestors, cur = os.getpid(), set(), os.getpid()
    while cur in parent and int(parent[cur]) > 0 and int(parent[cur]) not in ancestors:
        cur = int(parent[cur])
        ancestors.add(cur)
    hits = {}

    def hit(pid, why):
        hits.setdefault(pid, {'pid': pid, 'executable': os.path.basename(comm.get(pid, '?')), 'classification': why})
    if state is not None:
        for name in ('account.jsonl', 'writer.lock'):
            p = Path(state).resolve() / name
            if p.exists():
                out = subprocess.run(['lsof', '-t', '--', str(p)], capture_output=True, text=True)
                if out.returncode not in (0, 1) or (out.returncode == 1 and out.stderr.strip()):
                    raise ValueError('open-handle inspection failed')
                for pid in map(int, out.stdout.split()):
                    if pid != me:
                        hit(pid, f'holds {name} open')
    own = self_hashes()
    shells = {'sh', 'bash', 'zsh', 'dash'}
    runners = [p for p, a in args.items() if p != me and any(
        w in (os.path.basename(comm.get(p, '')) + ' ' + os.path.basename(a.split(' ')[0])).lower()
        for w in ('python', 'node', 'ruby', 'perl', *shells))]
    cwds = {}
    if runners:
        out = subprocess.run(['lsof', '-a', '-d', 'cwd', '-p', ','.join(map(str, runners)), '-Fpn'],
                             capture_output=True, text=True, errors='replace')
        pid = None
        for line in out.stdout.splitlines():
            if line[:1] == 'p':
                pid = int(line[1:])
            elif line[:1] == 'n':
                cwds[pid] = line[1:]
    for pid in runners:
        files, unknown = _script_files(args[pid], cwds.get(pid))
        is_shell = os.path.basename(args[pid].split(' ')[0]).lstrip('-') in shells
        inline = bool(re.search(r'\s-[A-Za-z]*c\s', args[pid]))
        # `sh -c '... python x.py'` runs x.py as its own process, checked as such;
        # `sh x.sh` runs the file itself.
        shell_text = is_shell and inline
        if unknown and not is_shell:
            hit(pid, 'script path cannot be resolved (no working directory)')
        if shell_text:
            files = []
        for f in files:
            try:
                data = f.read_bytes()
            except OSError:
                hit(pid, 'script cannot be read')
                continue
            if f.suffix not in SUFFIXES and not data.startswith(b'#!'):
                # Extensionless/renamed copies still count when they are Python source.
                if not any(m.encode() in data for m in MARKERS[:1]):
                    continue
            if f.suffix in ('.md', '.json', '.jsonl', '.txt', '.log') or digest(data) in own:
                continue
            if any(m.encode() in data for m in MARKERS) and registry.get(digest(data), {}).get('class') != 'read_only_test':
                kind = classify(f, data, lambda *_: ({'result': 'REFUSE'},) * 2, registry, own)[0] if f.suffix == '.py' else 'x'
                if kind != 'reference_only':
                    hit(pid, 'runs a script that opens the shared Flow account')
        text = args[pid]
        scripts = [f for f in files if f.suffix == '.py']
        if not (is_shell and pid in ancestors) and any(m in text for m in (*MARKERS, 'flow/shared')) \
                and not (scripts and not inline and digest(scripts[0].read_bytes()) in own):
            hit(pid, 'command line names the shared Flow account')
    for pid, text in args.items():
        if pid == me or (pid in ancestors and os.path.basename(text.split(' ')[0]).lstrip('-') in shells):
            continue
        if any(os.path.basename(w).startswith(WRITER_SCRIPTS) for w in text.split()):
            hit(pid, 'command line names a Flow writer')
    return [hits[p] for p in sorted(hits)]


def inventory(actual, candidate, roots=None, state=None):
    """Bounded by explicit local roots; traversal errors make coverage incomplete."""
    errors, rows, cache = [], [], {}
    if roots is None:
        roots = list(ROOTS)
        base = Path.home() / 'YouTube'
        for repo in sorted(base.iterdir()) if base.is_dir() else []:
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
    registry, own = load_registry(), self_hashes()

    def replays(path, sha):
        if sha not in cache:
            cache[sha] = (replay(path, actual), replay(path, candidate))
        return cache[sha]
    for root in roots:
        if not Path(root).exists():
            errors.append(f'missing root: {root}')
            continue
        for directory, dirs, files in os.walk(root, followlinks=False, onerror=lambda exc: errors.append(str(exc))):
            dirs[:] = sorted(d for d in dirs if d not in SKIP)
            for name in sorted(files):
                if not name.endswith(SUFFIXES):
                    continue
                p = Path(directory) / name
                try:
                    data = p.read_bytes()
                    sha = digest(data)
                    if not any(m.encode() in data for m in MARKERS) and sha not in registry:
                        continue
                    kind, details = classify(p, data, replays, registry, own)
                    row = {'path': str(p), 'sha256': sha, 'class': kind, **details}
                    if kind.endswith('implementation'):
                        row['actual'], row['candidate'] = replays(p, sha)
                    rows.append(row)
                except Exception as exc:
                    errors.append(f'{p}: {exc}')
    try:
        processes = scan_processes(state, registry)
    except (OSError, ValueError) as exc:
        processes = []
        errors.append(f'process inspection failed: {exc}')
    return {'roots': list(map(str, roots)), 'excluded_directory_names': sorted(SKIP), 'registry_sha256': digest(REGISTRY.read_bytes()),
            'errors': errors, 'coverage_complete': not errors, 'readers': rows, 'processes': processes}


def require_compatible(report):
    if not report['coverage_complete'] or report['errors'] or report['processes']:
        raise ValueError('deployment coverage incomplete or possible active writer: '
                         f"{report['errors'][:3]} {report['processes'][:5]}")
    if not report['readers'] or any(r.get('class') not in COMPATIBLE for r in report['readers']):
        raise ValueError('incompatible or unresolved deployed account consumer')
