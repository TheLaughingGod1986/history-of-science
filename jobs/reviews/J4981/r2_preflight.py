"""J5771/J5782: read-only Round-2 preservation evidence and destination preflight for roots_r2.json (J5296).

Reads only. Writes nothing in any root, nothing on the NAS, no git metadata. Never runs git in an orphaned root and
never follows a root's stale .git pointer: git runs only as read-only plumbing against the quarantined pre-rewrite git
dir and against the live HOS git dir. Output holds paths, hashes, counts and verdicts only (no git identities, no
ledger contents).

Usage:
  python3 r2_preflight.py preserve roots_r2.json OUT.json        # preservation evidence for orphaned worktree roots
  python3 r2_preflight.py dest roots_r2.json ROOT DEST_DIR        # destination preflight for one manifest row
  python3 r2_preflight.py selftest                                # synthetic checks of both, in a temp dir

Fail closed everywhere (J5782): every directory listing, lstat, readlink, file read, manifest read and git plumbing
call that fails is recorded as a reason, and any reason gives STOP / `EXCLUDED pending evidence`. A partial inventory
is never treated as a complete one. Walks list each directory explicitly (no os.walk, whose scandir errors are silently
dropped), never descend into or through a symlink, and require every ancestor of a scanned root to be a real directory.

Preservation verdict per orphaned root: `eligible` only when every check below is positively established; any
missing, failed or unknown evidence gives `EXCLUDED pending evidence` with the reasons.
  - pre-rewrite worktree metadata found by its own `gitdir` file naming `<root>/.git` (an unreadable metadata entry
    excludes every root, since it could hide a second match); `<root>/.git` is a regular file whose `gitdir:` line
    names that metadata (read as bytes, never resolved);
  - old HEAD resolved inside the quarantined git dir, commit exists there; old -> new through the J3532 commit-map;
    new commit exists in live HOS and is contained in at least one `refs/remotes/origin/*` ref;
  - one complete inventory of the root (no directory pruned, no symlink followed, no scan error). Every tracked path is
    looked up in that inventory, so a path under a symlinked directory counts as missing: mode 120000 must be a symlink
    whose target bytes hash to the blob; 100644/100755 must be a regular file whose bytes hash to the blob (or match its
    LFS pointer by sha256); any other mode (gitlink 160000) is unverifiable;
  - every non-tracked inventory entry is listed with its type and sha256 (file bytes, or symlink target bytes). Only
    paths matching CACHE_RULES are accounted as cache; any other untracked path is possible local work and excludes
    the root (it is preserved only by a verified archive copy, which this tool does not make).

Destination preflight (fail closed), tied to the exact manifest payload of one roots_r2.json row:
  - source first. Directory roots: the root and all its ancestors are real directories, its inventory is complete with
    no unsupported entry (only file, dir, symlink), every manifest `files` path is a regular file in it and every
    `non_main_sha256` pin matches. File-only roots (`file_only`): the payload is exactly the named `move_only` files,
    each a regular file directly in the row's root whose sha256 equals its `sha256` pin; the parent folder is never
    inventoried and its siblings never count as payload. Any failure is STOP.
  - every existing ancestor of DEST up to the archive root must be a real directory (archive root missing = not
    mounted = STOP).
  - `fresh` only if DEST does not exist. `resume_same_source` only if DEST is a real directory whose complete inventory
    is a subset of the payload (directory root: same relative paths and types; file-only: the named basenames, flat),
    every regular file's sha256 equals the payload's, every symlink's target bytes equal the source symlink's, and an
    existing SHA256SUMS.txt is byte-identical to the one computed fresh from the payload. Anything else is STOP (park
    for the Chief): never overwrite a mismatching payload, merge unrelated data or delete on the NAS.
"""
import hashlib
import json
import os
import stat
import subprocess
import sys
import tempfile

OLD = os.path.expanduser('~/_desk/J3532/J5311/mini-old-git')
MAP = os.path.expanduser('~/_desk/J3532/commit-map')
HOS = '/Users/benjaminoats/YouTube/History Of Science'
ARCHIVE_ROOT = '/Volumes/data/mac-mini-archive'
# Explicit cache rules: (description, predicate on the relative path parts and entry type). Anything else untracked
# is possible local work. A node_modules SYMLINK is a dependency link with no content of its own (its target bytes are
# hashed, never followed); a real node_modules directory is not accounted and excludes the root.
CACHE_RULES = (
    ('python bytecode cache', lambda parts, t: '__pycache__' in parts[:-1] or parts[-1].endswith('.pyc')),
    ('pytest cache', lambda parts, t: parts[0] == '.pytest_cache' or '.pytest_cache' in parts[:-1]),
    ('macOS metadata', lambda parts, t: parts[-1] == '.DS_Store' or parts[-1].startswith('._')),
    ('node_modules dependency symlink (not followed)', lambda parts, t: parts[-1] == 'node_modules' and t == 'symlink'),
)
SUMS = 'SHA256SUMS.txt'
SUPPORTED = ('file', 'dir', 'symlink')


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def blob(data):
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()


def git(gitdir, *args):
    """Read-only plumbing against an explicit git dir; never a worktree. Returns (ok, stdout bytes)."""
    try:
        r = subprocess.run(['git', f'--git-dir={gitdir}', *args], capture_output=True, timeout=300,
                           env=dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_TERMINAL_PROMPT='0'))
    except (OSError, subprocess.TimeoutExpired):
        return False, b''
    return r.returncode == 0, r.stdout


def read_entry(path):
    """(type, sha256, git blob sha1) of one path by lstat; symlinks hash their target bytes and are never followed.
    type is 'missing' (FileNotFoundError only), 'error' (any other OSError; sha256 slot holds the error name),
    'file', 'symlink', 'dir' or 'other'."""
    try:
        st = os.lstat(path)
        if stat.S_ISLNK(st.st_mode):
            data = os.fsencode(os.readlink(path))
            return 'symlink', sha256(data), blob(data)
        if stat.S_ISREG(st.st_mode):
            with open(path, 'rb') as f:
                data = f.read()
            return 'file', sha256(data), blob(data)
        if stat.S_ISDIR(st.st_mode):
            return 'dir', None, None
        return 'other', None, None
    except FileNotFoundError:
        return 'missing', None, None
    except OSError as e:
        return 'error', type(e).__name__, None


def lentry(path):
    """(type, sha256) of one path; see read_entry."""
    return read_entry(path)[:2]


def ancestors_ok(path):
    """Reasons (empty if fine): every ancestor of path up to / must be a real directory (never a symlink)."""
    why, probe = [], os.path.dirname(os.path.abspath(path))
    while True:
        t, h = lentry(probe)
        if t != 'dir':
            why.append(f'unsafe source ancestor ({t}{" " + h if t == "error" else ""}): {probe}')
        parent = os.path.dirname(probe)
        if parent == probe:
            return why
        probe = parent


def inventory(root, with_blob=False):
    """Exhaustive relative-path -> (type, sha256[, blob]) of everything under root, no pruning, no symlink followed.
    Returns (inventory, errors). Any error (root not a real directory, unlistable directory, unreadable entry, entry
    vanishing mid-scan) is reported, never skipped: a non-empty error list means the inventory is incomplete."""
    out, errors = {}, []
    t, h = lentry(root)
    if t != 'dir':
        return out, [f'scan root is {t}{" " + h if t == "error" else ""}, not a real directory: {root}']
    stack = ['']
    while stack:
        rel = stack.pop()
        try:
            names = sorted(os.listdir(os.path.join(root, rel) if rel else root))
        except OSError as e:
            errors.append(f'cannot list directory ({type(e).__name__}): {rel or "."}')
            continue
        for name in names:
            r = os.path.join(rel, name) if rel else name
            e = read_entry(os.path.join(root, r))
            out[r] = e if with_blob else e[:2]
            if e[0] == 'error':
                errors.append(f'cannot read entry ({e[1]}): {r}')
            elif e[0] == 'missing':
                errors.append(f'entry vanished during scan: {r}')
            elif e[0] == 'dir':
                stack.append(r)
    return out, errors


def sums_text(inv):
    return ''.join(f'{h}  ./{p}\n' for p, (t, h, *_) in sorted(inv.items()) if t == 'file' and p != SUMS)


def cache_rule(rel, t=None):
    parts = rel.split(os.sep)
    return next((name for name, rule in CACHE_RULES if rule(parts, t)), None)


def load_map(path=MAP):
    with open(path) as f:
        rows = [line.split() for line in f.read().split('\n')[1:]]
    return {r[0]: r[1] for r in rows if len(r) == 2}


def old_metadata(old=OLD):
    """({gitdir-file text: [metadata names]}, errors). Any unreadable metadata entry is an error, since it could hide
    a second match for some root."""
    meta, errors = {}, []
    try:
        names = sorted(os.listdir(f'{old}/worktrees'))
    except OSError as e:
        return meta, [f'cannot list pre-rewrite worktree metadata ({type(e).__name__})']
    for n in names:
        try:
            with open(f'{old}/worktrees/{n}/gitdir') as f:
                meta.setdefault(f.read().strip(), []).append(n)
        except OSError as e:
            errors.append(f'cannot read pre-rewrite metadata {n}/gitdir ({type(e).__name__})')
    return meta, errors


def preserve_root(root, meta, cmap, old=OLD, live_git=os.path.join(HOS, '.git'), global_errors=()):
    rec, why = {}, list(global_errors)
    names = meta.get(root + '/.git', [])
    if len(names) != 1:
        return dict(rec, verdict='EXCLUDED pending evidence', reasons=why + [f'pre-rewrite metadata matches: {len(names)}'])
    n = names[0]
    rec['old_metadata'] = n
    why += ancestors_ok(root)
    ptype, _ = lentry(root + '/.git')
    pointer_ok = False
    if ptype == 'file':
        try:
            with open(root + '/.git', 'rb') as f:
                line = f.read().strip()
            pointer_ok = line.startswith(b'gitdir: ') and line.endswith(os.fsencode('/worktrees/' + n))
        except OSError as e:
            why.append(f'cannot read root .git pointer ({type(e).__name__})')
    rec['git_pointer'] = ptype
    if not pointer_ok:
        why.append('root .git is not a readable regular pointer file naming its pre-rewrite metadata')
    head = ''
    try:
        with open(f'{old}/worktrees/{n}/HEAD') as f:
            head = f.read().strip()
    except OSError as e:
        why.append(f'cannot read pre-rewrite HEAD ({type(e).__name__})')
    old_c = ''
    if head:
        ok, out = git(old, 'rev-parse', '--verify', '--quiet',
                      (head[5:] if head.startswith('ref: ') else head) + '^{commit}')
        old_c = out.decode().strip() if ok else ''
    rec['old_commit'] = old_c or None
    if not old_c:
        why.append('old HEAD does not resolve to a commit in the quarantined git dir')
    new = cmap.get(old_c)
    rec['new_commit'] = new
    if not new:
        why.append('old HEAD not in the J3532 commit-map')
    else:
        ok_e, _ = git(live_git, 'cat-file', '-e', new + '^{commit}')
        ok_r, refs = git(live_git, 'for-each-ref', '--contains', new, '--format=%(refname)', 'refs/remotes/origin')
        refs = [r for r in refs.decode().split('\n') if r and not r.endswith('/HEAD')]
        rec['new_commit_on_origin_refs'] = len(refs)
        if not (ok_e and ok_r and refs):
            why.append('new commit missing in live HOS or not contained in any pushed origin ref')
    tree, counts = {}, dict(tracked=0, missing_tracked=0, wrong_type_tracked=0, modified=0, lfs_smudged=0,
                            unverifiable_tracked=0)
    ok_t, raw = git(old, 'ls-tree', '-r', '-z', '--full-tree', old_c) if old_c else (False, b'')
    if not ok_t:
        why.append('cannot read the old HEAD tree')
    for item in raw.split(b'\0'):
        if not item:
            continue
        try:
            meta_part, path = item.split(b'\t', 1)
            mode, kind, sha = meta_part.decode().split(' ')
        except ValueError:
            why.append('unparseable ls-tree row')
            continue
        tree[os.fsdecode(path)] = (mode, kind, sha)
    # One complete inventory; tracked paths are looked up in it, so nothing is read through a symlinked directory.
    inv, scan_errors = inventory(root, with_blob=True)
    rec['scan_errors'] = scan_errors
    if scan_errors:
        why.append(f'inventory incomplete, scan errors: {len(scan_errors)}')
    lfs_cache = {}
    for p, (mode, kind, sha) in tree.items():
        counts['tracked'] += 1
        t, h, b = inv.get(p, ('missing', None, None))
        if t == 'missing':
            counts['missing_tracked'] += 1
            continue
        if mode == '120000':
            if t != 'symlink':
                counts['wrong_type_tracked'] += 1
            elif b != sha:
                counts['modified'] += 1
            continue
        if mode not in ('100644', '100755') or kind != 'blob':
            counts['unverifiable_tracked'] += 1
            continue
        if t != 'file':
            counts['wrong_type_tracked'] += 1
            continue
        if b == sha:
            continue
        if sha not in lfs_cache:
            ok_p, ptr = git(old, 'cat-file', 'blob', sha)
            lfs_cache[sha] = ptr if ok_p else b''
        ptr = lfs_cache[sha]
        if ptr.startswith(b'version https://git-lfs') and b'oid sha256:' + h.encode() in ptr:
            counts['lfs_smudged'] += 1
        else:
            counts['modified'] += 1
    for k in ('missing_tracked', 'wrong_type_tracked', 'modified', 'unverifiable_tracked'):
        if counts[k]:
            why.append(f'{k}: {counts[k]}')
    # Directories that hold tracked files are expected; every other entry is listed and must be accounted for.
    tracked_dirs = {os.path.dirname(p) for p in tree}
    tracked_dirs |= {d for p in list(tracked_dirs) for d in _ancestors(p)}
    accounted, local = [], []
    for rel, (t, h, _b) in sorted(inv.items()):
        if rel in tree or rel == '.git' or (t == 'dir' and rel in tracked_dirs):
            continue
        rule = cache_rule(rel, t) if t in SUPPORTED else None
        row = dict(path=rel, type=t, sha256=h if t != 'error' else None)
        if t == 'dir' and rule is None:  # a cache directory itself (e.g. __pycache__/)
            rule = cache_rule(os.path.join(rel, 'x'))
        (accounted if rule else local).append(dict(row, rule=rule) if rule else row)
    rec.update(counts, untracked_cache_accounted=accounted, untracked_local=local)
    if local:
        why.append(f'untracked non-cache entries: {len(local)} (possible local work)')
    rec['reasons'] = why
    rec['verdict'] = 'eligible' if not why else 'EXCLUDED pending evidence'
    return rec


def _ancestors(p):
    while p:
        p = os.path.dirname(p)
        yield p


def preserve(roots_file, out_file):
    with open(roots_file) as f:
        roots = [r for r in json.load(f) if r.get('orphaned_pre_j3532_worktree')]
    meta, errors = old_metadata()
    try:
        cmap = load_map()
    except OSError as e:
        cmap, errors = {}, errors + [f'cannot read the J3532 commit-map ({type(e).__name__})']
    out = []
    for r in roots:
        rec = preserve_root(os.path.expanduser(r['root']), meta, cmap, global_errors=errors)
        out.append(dict(root=r['root'], job=r['job'], archive_destination_id=r.get('archive_destination_id'), **rec))
    with open(out_file, 'w') as f:
        json.dump(out, f, indent=1)
    for r in out:
        print(r['root'], '|', r['verdict'], '| tracked', r.get('tracked'), 'miss', r.get('missing_tracked'),
              'type', r.get('wrong_type_tracked'), 'mod', r.get('modified'), 'unver', r.get('unverifiable_tracked'),
              '| cache', len(r.get('untracked_cache_accounted', [])), 'local', len(r.get('untracked_local', [])),
              '| scan errors', len(r.get('scan_errors', [])), '|', '; '.join(r['reasons']))
    return 0 if out and all(r['verdict'] == 'eligible' for r in out) else 1


def source_payload(row):
    """Validate the manifest row's source. Returns (payload inventory or None, reasons). Payload keys are the
    destination-relative paths: the full root inventory for a directory root, the bare basenames for a file-only root."""
    root = os.path.abspath(os.path.expanduser(row.get('root', '')))
    why = ancestors_ok(root)
    if row.get('file_only'):
        names = [os.path.expanduser(p) for p in row.get('move_only') or []]
        pins = row.get('sha256') or {}
        if not names:
            why.append('file-only row names no move_only files')
        if sorted(os.path.basename(p) for p in names) != sorted(pins):
            why.append('file-only move_only names and sha256 pins differ')
        t, h = lentry(root)
        if t != 'dir':
            why.append(f'file-only parent is {t}{" " + h if t == "error" else ""}, not a real directory')
        payload = {}
        for p in names:
            base = os.path.basename(p)
            if os.path.dirname(os.path.abspath(p)) != root:
                why.append(f'move_only file is not directly in the row root: {base}')
                continue
            t, h = lentry(p)
            if t != 'file':
                why.append(f'move_only {base} is {t}{" " + h if t == "error" else ""}, not a regular file')
            elif h != pins.get(base):
                why.append(f'move_only {base} sha256 differs from its pin')
            else:
                payload[base] = (t, h)
        return (payload if not why else None), why
    inv, errors = inventory(root)
    why += [f'source {e}' for e in errors]
    for rel, (t, _) in sorted(inv.items()):
        if t not in SUPPORTED:
            why.append(f'unsupported source entry ({t}): {rel}')
    prefix = os.path.expanduser(row.get('root', '')).rstrip('/') + '/'
    for p in row.get('files') or []:
        p = os.path.expanduser(p)
        rel = p[len(prefix):] if p.startswith(prefix) else None
        if rel is None:
            why.append(f'manifest file not under the row root: {p}')
        elif inv.get(rel, ('missing',))[0] != 'file':
            why.append(f'manifest file not a regular file in the source: {rel}')
    for rel, pin in sorted((row.get('non_main_sha256') or {}).items()):
        t, h = inv.get(rel, ('missing', None))
        if t != 'file' or h != pin:
            why.append(f'pinned non-main file missing or changed: {rel}')
    return (inv if not why else None), why


def dest_preflight(row, dest, archive_root=ARCHIVE_ROOT):
    """Read-only. row is one roots_r2.json manifest row. Returns (verdict, reasons)."""
    dest = os.path.abspath(dest)
    archive_root = os.path.abspath(archive_root)
    if os.path.commonpath([dest, archive_root]) != archive_root or dest == archive_root:
        return 'STOP', ['destination is not under the archive root']
    payload, why = source_payload(row)
    if payload is None:
        return 'STOP', (why or ['source payload not established'])[:50]
    probe = os.path.dirname(dest)
    while True:  # every existing ancestor up to and including the archive root must be a real directory
        t, _ = lentry(probe)
        if t not in ('dir', 'missing'):
            return 'STOP', [f'unsafe ancestor ({t}): {probe}']
        if probe == archive_root:
            if t != 'dir':
                return 'STOP', ['archive root missing (not mounted?)']
            break
        probe = os.path.dirname(probe)
    t, h = lentry(dest)
    if t == 'missing':
        return 'fresh', []
    if t != 'dir':
        return 'STOP', [f'destination exists as {t}{" " + h if t == "error" else ""}']
    have, errors = inventory(dest)
    if errors:
        return 'STOP', [f'destination {e}' for e in errors][:50]
    fresh_sums = sums_text(payload).encode()
    for rel, (dt, dh) in sorted(have.items()):
        if rel == SUMS:
            if dt != 'file' or dh != sha256(fresh_sums):
                why.append('existing SHA256SUMS.txt differs from the fresh source sums')
            continue
        st, sh = payload.get(rel, ('missing', None))
        if st == 'missing':
            why.append(f'unexpected {dt} not in source payload: {rel}')
        elif st != dt:
            why.append(f'type mismatch {dt} vs source {st}: {rel}')
        elif dh != sh:
            why.append(f'payload differs from source: {rel}')
    return ('resume_same_source' if not why else 'STOP'), why[:50]


# ---------------------------------------------------------------------------------------------------------------- tests

def _w(path, data=b'x'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        f.write(data)


class _DenyListdir:
    """Inject PermissionError for os.listdir of one exact path (deterministic, works as any user)."""

    def __init__(self, path):
        self.path, self.real = os.path.abspath(path), os.listdir

    def __enter__(self):
        def fake(p='.'):
            if os.path.abspath(p) == self.path:
                raise PermissionError(13, 'injected', p)
            return self.real(p)
        os.listdir = fake

    def __exit__(self, *a):
        os.listdir = self.real


def _selftest_dest(tmp, checks):
    src, arch = os.path.join(tmp, 'src'), os.path.join(tmp, 'archive')
    os.makedirs(os.path.join(arch, 'day'))
    _w(os.path.join(src, 'a', 'f.txt'), b'one')
    _w(os.path.join(src, 'a', 'nested', 'g.txt'), b'nested')
    os.symlink('../elsewhere', os.path.join(src, 'link'))
    row = dict(root=src, files=[os.path.join(src, 'a', 'f.txt')], non_main_sha256={'a/f.txt': sha256(b'one')})
    d = os.path.join(arch, 'day', 'X')
    chk = lambda name, want, r=row, dd=d: checks.append((name, want, dest_preflight(r, dd, arch)[0]))
    chk('dir: fresh', 'fresh')
    _w(os.path.join(d, 'a', 'f.txt'), b'one')
    chk('dir: partial resume, one file', 'resume_same_source')
    os.symlink('../elsewhere', os.path.join(d, 'link'))
    chk('dir: partial resume, with symlink', 'resume_same_source')
    _w(os.path.join(d, SUMS), sums_text(inventory(src)[0]).encode())
    chk('dir: partial resume, with matching sums', 'resume_same_source')
    _w(os.path.join(d, 'a', 'nested', 'g.txt'), b'nested')
    chk('dir: complete copy', 'resume_same_source')
    # destination-side unreadable directories, each hiding an unrelated hidden payload
    _w(os.path.join(d, '.hidden_top', '.payload'), b'unrelated')
    with _DenyListdir(d):
        chk('dest: unreadable top-level dir', 'STOP')
    os.remove(os.path.join(d, '.hidden_top', '.payload'))
    os.rmdir(os.path.join(d, '.hidden_top'))
    _w(os.path.join(d, 'a', 'nested', '.payload'), b'unrelated')
    with _DenyListdir(os.path.join(d, 'a', 'nested')):
        chk('dest: unreadable nested dir with hidden payload', 'STOP')
    chk('dest: hidden unrelated payload visible', 'STOP')
    os.remove(os.path.join(d, 'a', 'nested', '.payload'))
    if os.geteuid() != 0:
        os.chmod(os.path.join(d, 'a', 'nested'), 0)
        try:
            chk('dest: chmod 000 nested dir (real PermissionError)', 'STOP')
        finally:
            os.chmod(os.path.join(d, 'a', 'nested'), 0o755)
        os.chmod(os.path.join(d, 'a', 'f.txt'), 0)
        try:
            chk('dest: unreadable file', 'STOP')
        finally:
            os.chmod(os.path.join(d, 'a', 'f.txt'), 0o644)
    chk('dir: complete copy again', 'resume_same_source')
    # source-side unreadable directories (top-level and nested), each hiding an unrelated hidden payload
    _w(os.path.join(src, '.hidden_top', '.payload'), b'unrelated')
    with _DenyListdir(src):
        chk('source: unreadable top-level dir', 'STOP')
    with _DenyListdir(os.path.join(src, '.hidden_top')):
        chk('source: unreadable nested dir with hidden payload', 'STOP')
    os.remove(os.path.join(src, '.hidden_top', '.payload'))
    os.rmdir(os.path.join(src, '.hidden_top'))
    if os.geteuid() != 0:
        os.chmod(os.path.join(src, 'a', 'f.txt'), 0)
        try:
            chk('source: unreadable file', 'STOP')
        finally:
            os.chmod(os.path.join(src, 'a', 'f.txt'), 0o644)
    # source validation
    gone = os.path.join(tmp, 'gone')
    chk('source: missing, dest missing', 'STOP', dict(row, root=gone, files=[], non_main_sha256={}),
        os.path.join(arch, 'day', 'G'))
    os.makedirs(os.path.join(arch, 'day', 'E'))
    chk('source: missing, dest empty dir', 'STOP', dict(row, root=gone, files=[], non_main_sha256={}),
        os.path.join(arch, 'day', 'E'))
    _w(os.path.join(tmp, 'afile'), b'x')
    chk('source: wrong type (file)', 'STOP', dict(row, root=os.path.join(tmp, 'afile'), files=[], non_main_sha256={}))
    os.symlink(src, os.path.join(tmp, 'srclink'))
    chk('source: root is a symlink', 'STOP', dict(row, root=os.path.join(tmp, 'srclink')))
    os.makedirs(os.path.join(tmp, 'real_parent', 'inner'))
    _w(os.path.join(tmp, 'real_parent', 'inner', 'f'), b'1')
    os.symlink(os.path.join(tmp, 'real_parent'), os.path.join(tmp, 'parentlink'))
    chk('source: symlink ancestor', 'STOP', dict(root=os.path.join(tmp, 'parentlink', 'inner')),
        os.path.join(arch, 'day', 'H'))
    chk('source: pinned file changed', 'STOP', dict(row, non_main_sha256={'a/f.txt': sha256(b'two')}))
    chk('source: manifest file missing', 'STOP', dict(row, files=[os.path.join(src, 'a', 'nope.txt')]))
    fifo = os.path.join(src, 'pipe')
    os.mkfifo(fifo)
    chk('source: unsupported entry (fifo)', 'STOP')
    os.remove(fifo)
    # destination mismatches (directory root)
    _w(os.path.join(d, 'extra'), b'unrelated')
    chk('dest: unrelated extra file', 'STOP')
    os.remove(os.path.join(d, 'extra'))
    os.symlink('/etc', os.path.join(d, 'a', 'sneaky'))
    chk('dest: unexpected symlink', 'STOP')
    os.remove(os.path.join(d, 'a', 'sneaky'))
    _w(os.path.join(d, 'a', 'f.txt'), b'two')
    chk('dest: mismatching payload', 'STOP')
    _w(os.path.join(d, 'a', 'f.txt'), b'one')
    os.remove(os.path.join(d, 'link'))
    os.symlink('../other', os.path.join(d, 'link'))
    chk('dest: symlink target differs', 'STOP')
    os.remove(os.path.join(d, 'link'))
    os.rename(os.path.join(d, 'a', 'nested', 'g.txt'), os.path.join(d, 'a', 'nested', 'g2'))
    os.makedirs(os.path.join(d, 'a', 'nested', 'g.txt'))
    chk('dest: type mismatch (dir for file)', 'STOP')
    os.rmdir(os.path.join(d, 'a', 'nested', 'g.txt'))
    os.rename(os.path.join(d, 'a', 'nested', 'g2'), os.path.join(d, 'a', 'nested', 'g.txt'))
    _w(os.path.join(d, SUMS), b'stale\n')
    chk('dest: different sums', 'STOP')
    real = os.path.join(tmp, 'real')
    os.makedirs(real)
    os.symlink(real, os.path.join(arch, 'linkday'))
    chk('dest: symlink ancestor', 'STOP', row, os.path.join(arch, 'linkday', 'Y'))
    _w(os.path.join(arch, 'day', 'F'), b'x')
    chk('dest: is a file', 'STOP', row, os.path.join(arch, 'day', 'F'))
    os.symlink(real, os.path.join(arch, 'day', 'L'))
    chk('dest: is a symlink', 'STOP', row, os.path.join(arch, 'day', 'L'))
    chk('dest: outside archive root', 'STOP', row, os.path.join(tmp, 'outside'))
    chk('dest: archive root not mounted', 'STOP', row, os.path.join(tmp, 'nomount', 'day', 'X'))
    # file-only payloads: only the named files; siblings never count
    par = os.path.join(tmp, 'scratch')
    _w(os.path.join(par, 'keep_a.py'), b'A')
    _w(os.path.join(par, 'keep_b.py'), b'B')
    _w(os.path.join(par, 'sibling.py'), b'S')
    _w(os.path.join(par, 'sub', 'deep.py'), b'D')
    frow = dict(root=par, file_only=True, move_only=[os.path.join(par, 'keep_a.py'), os.path.join(par, 'keep_b.py')],
                sha256={'keep_a.py': sha256(b'A'), 'keep_b.py': sha256(b'B')})
    fd = os.path.join(arch, 'day', 'FO')
    chk('file-only: fresh', 'fresh', frow, fd)
    _w(os.path.join(fd, 'keep_a.py'), b'A')
    chk('file-only: partial resume', 'resume_same_source', frow, fd)
    _w(os.path.join(fd, 'keep_b.py'), b'B')
    _w(os.path.join(fd, SUMS), sums_text({'keep_a.py': ('file', sha256(b'A')), 'keep_b.py': ('file', sha256(b'B'))}).encode())
    chk('file-only: complete with sums', 'resume_same_source', frow, fd)
    _w(os.path.join(fd, 'sibling.py'), b'S')
    chk('file-only: sibling present in dest (same bytes as source sibling)', 'STOP', frow, fd)
    os.remove(os.path.join(fd, 'sibling.py'))
    _w(os.path.join(fd, 'sub', 'deep.py'), b'D')
    chk('file-only: nested sibling in dest', 'STOP', frow, fd)
    os.remove(os.path.join(fd, 'sub', 'deep.py'))
    os.rmdir(os.path.join(fd, 'sub'))
    _w(os.path.join(fd, 'keep_a.py'), b'Z')
    chk('file-only: dest payload mismatch', 'STOP', frow, fd)
    _w(os.path.join(fd, 'keep_a.py'), b'A')
    chk('file-only: complete again', 'resume_same_source', frow, fd)
    with _DenyListdir(fd):
        chk('file-only: unreadable dest', 'STOP', frow, fd)
    with _DenyListdir(par):
        chk('file-only: unreadable parent does not matter (named files only)', 'resume_same_source', frow, fd)
    chk('file-only: pin mismatch', 'STOP', dict(frow, sha256={'keep_a.py': sha256(b'X'), 'keep_b.py': sha256(b'B')}),
        os.path.join(arch, 'day', 'FO2'))
    chk('file-only: named file missing', 'STOP',
        dict(frow, move_only=[os.path.join(par, 'nope.py')], sha256={'nope.py': sha256(b'A')}), os.path.join(arch, 'day', 'FO3'))
    os.symlink(os.path.join(par, 'keep_a.py'), os.path.join(par, 'ln.py'))
    chk('file-only: named file is a symlink', 'STOP',
        dict(frow, move_only=[os.path.join(par, 'ln.py')], sha256={'ln.py': sha256(b'A')}), os.path.join(arch, 'day', 'FO4'))
    chk('file-only: named file outside the root', 'STOP',
        dict(frow, move_only=[os.path.join(par, 'sub', 'deep.py')], sha256={'deep.py': sha256(b'D')}), os.path.join(arch, 'day', 'FO5'))
    chk('file-only: names and pins differ', 'STOP', dict(frow, sha256={'keep_a.py': sha256(b'A')}), os.path.join(arch, 'day', 'FO6'))
    chk('file-only: missing parent', 'STOP', dict(frow, root=os.path.join(tmp, 'gone2'),
                                                  move_only=[os.path.join(tmp, 'gone2', 'keep_a.py')], sha256={'keep_a.py': sha256(b'A')}),
        os.path.join(arch, 'day', 'FO7'))


def _selftest_preserve(tmp, checks):
    g = lambda *a: subprocess.run(['git', '-c', 'user.name=selftest', '-c', 'user.email=selftest@invalid', *a],
                                  check=True, capture_output=True)
    repo = os.path.join(tmp, 'repo')
    _w(os.path.join(repo, 'src', 'a.py'), b'print(1)\n')
    _w(os.path.join(repo, 'src', 'deep', 'b.txt'), b'b\n')
    os.makedirs(os.path.join(repo, 'pkg'))
    os.symlink('../src/a.py', os.path.join(repo, 'pkg', 'alias.py'))
    g('init', '-q', repo)
    g('-C', repo, 'add', '-A')
    g('-C', repo, 'commit', '-q', '-m', 'selftest')
    g('-C', repo, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
    gitdir = os.path.join(repo, '.git')
    head = subprocess.run(['git', f'--git-dir={gitdir}', 'rev-parse', 'HEAD'], capture_output=True, check=True).stdout.decode().strip()
    root = os.path.join(tmp, 'orphan')
    os.makedirs(os.path.join(gitdir, 'worktrees', 'wt1'))
    _w(os.path.join(gitdir, 'worktrees', 'wt1', 'gitdir'), (root + '/.git\n').encode())
    _w(os.path.join(gitdir, 'worktrees', 'wt1', 'HEAD'), (head + '\n').encode())
    _w(os.path.join(root, '.git'), f'gitdir: {gitdir}/worktrees/wt1\n'.encode())
    _w(os.path.join(root, 'src', 'a.py'), b'print(1)\n')
    _w(os.path.join(root, 'src', 'deep', 'b.txt'), b'b\n')
    os.makedirs(os.path.join(root, 'pkg'))
    os.symlink('../src/a.py', os.path.join(root, 'pkg', 'alias.py'))
    _w(os.path.join(root, '.pytest_cache', 'v', 'x'), b'cache')
    cmap = {head: head}

    def run(name, want):
        meta, errs = old_metadata(gitdir)
        rec = preserve_root(root, meta, cmap, old=gitdir, live_git=gitdir, global_errors=errs)
        checks.append((name, want, rec['verdict'] == 'eligible'))

    run('preserve: clean orphan with cache only', True)
    _w(os.path.join(root, '.hidden_top', '.payload'), b'local work')
    run('preserve: hidden untracked payload', False)
    with _DenyListdir(os.path.join(root, '.hidden_top')):
        run('preserve: unreadable top-level dir hiding payload', False)
    os.remove(os.path.join(root, '.hidden_top', '.payload'))
    os.rmdir(os.path.join(root, '.hidden_top'))
    with _DenyListdir(root):
        run('preserve: unreadable root', False)
    _w(os.path.join(root, 'src', 'deep', 'sub', '.payload'), b'local work')
    with _DenyListdir(os.path.join(root, 'src', 'deep', 'sub')):
        run('preserve: unreadable nested dir hiding payload', False)
    os.remove(os.path.join(root, 'src', 'deep', 'sub', '.payload'))
    os.rmdir(os.path.join(root, 'src', 'deep', 'sub'))
    with _DenyListdir(os.path.join(root, 'src', 'deep')):
        run('preserve: unreadable nested dir holding tracked file', False)
    run('preserve: clean again', True)
    if os.geteuid() != 0:
        os.chmod(os.path.join(root, 'src', 'a.py'), 0)
        try:
            run('preserve: unreadable tracked file', False)
        finally:
            os.chmod(os.path.join(root, 'src', 'a.py'), 0o644)
    # a tracked path under a symlinked directory is never read through the link
    os.rename(os.path.join(root, 'src', 'deep'), os.path.join(tmp, 'deep_elsewhere'))
    os.symlink(os.path.join(tmp, 'deep_elsewhere'), os.path.join(root, 'src', 'deep'))
    run('preserve: tracked file behind symlink ancestor', False)
    os.remove(os.path.join(root, 'src', 'deep'))
    os.rename(os.path.join(tmp, 'deep_elsewhere'), os.path.join(root, 'src', 'deep'))
    run('preserve: clean after restore', True)
    os.makedirs(os.path.join(gitdir, 'worktrees', 'wt2'))
    with _DenyListdir(os.path.join(gitdir, 'worktrees')):
        run('preserve: unreadable metadata listing', False)
    if os.geteuid() != 0:
        _w(os.path.join(gitdir, 'worktrees', 'wt2', 'gitdir'), (root + '/.git\n').encode())
        os.chmod(os.path.join(gitdir, 'worktrees', 'wt2', 'gitdir'), 0)
        try:
            run('preserve: unreadable second metadata entry', False)
        finally:
            os.chmod(os.path.join(gitdir, 'worktrees', 'wt2', 'gitdir'), 0o644)
        run('preserve: duplicate metadata match', False)
        os.remove(os.path.join(gitdir, 'worktrees', 'wt2', 'gitdir'))
    os.rmdir(os.path.join(gitdir, 'worktrees', 'wt2'))
    run('preserve: clean final', True)
    os.remove(os.path.join(root, '.git'))
    os.symlink(os.path.join(gitdir, 'worktrees', 'wt1'), os.path.join(root, '.git'))
    run('preserve: .git pointer is a symlink', False)
    os.remove(os.path.join(root, '.git'))
    _w(os.path.join(root, '.git'), f'gitdir: {gitdir}/worktrees/wt1\n'.encode())
    run('preserve: regular pointer restored', True)
    cmap.clear()
    run('preserve: old HEAD not in commit-map', False)
    cmap[head] = head
    real = os.path.join(tmp, 'realparent')
    os.makedirs(real)
    os.rename(root, os.path.join(real, 'orphan'))
    os.symlink(real, os.path.join(tmp, 'parentlink'))
    meta, errs = old_metadata(gitdir)
    via = os.path.join(tmp, 'parentlink', 'orphan')
    rec = preserve_root(via, {via + '/.git': ['wt1']}, cmap, old=gitdir, live_git=gitdir, global_errors=errs)
    checks.append(('preserve: root reached through a symlink ancestor', False, rec['verdict'] == 'eligible'))


def selftest():
    checks = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp = os.path.realpath(tmp)  # macOS /var is a symlink; the real path keeps the ancestor check meaningful
        os.makedirs(os.path.join(tmp, 'd'))
        os.makedirs(os.path.join(tmp, 'p'))
        _selftest_dest(os.path.join(tmp, 'd'), checks)
        _selftest_preserve(os.path.join(tmp, 'p'), checks)
    rules = [cache_rule(p, t) for p, t in (('.pytest_cache/v/x', 'file'), ('a/__pycache__/m.cpython-39.pyc', 'file'),
                                            ('a/.DS_Store', 'file'), ('a/._f', 'file'), ('node_modules', 'symlink'),
                                            ('node_modules', 'dir'), ('node_modules/x.js', 'file'),
                                            ('notes.md', 'file'), ('a/b/c.json', 'file'))]
    checks.append(('cache rules account only the listed patterns', [True] * 5 + [False] * 4,
                   [r is not None for r in rules]))
    bad = [(name, want, got) for name, want, got in checks if want != got]
    for name, want, got in checks:
        print('ok  ' if want == got else 'FAIL', name)
    print(json.dumps(dict(checks=len(checks), failed=bad)))
    return 1 if bad else 0


def _row(roots_file, root):
    with open(roots_file) as f:
        rows = [r for r in json.load(f) if r.get('root') == root]
    if len(rows) != 1:
        sys.exit(f'STOP: {len(rows)} manifest rows for root {root!r} (exactly one required)')
    return rows[0]


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'preserve' and len(sys.argv) == 4:
        sys.exit(preserve(sys.argv[2], sys.argv[3]))
    if cmd == 'dest' and len(sys.argv) == 5:
        verdict, reasons = dest_preflight(_row(sys.argv[2], sys.argv[3]), sys.argv[4])
        print(json.dumps(dict(verdict=verdict, reasons=reasons), indent=1))
        sys.exit(0 if verdict != 'STOP' else 1)
    if cmd == 'selftest':
        sys.exit(selftest())
    sys.exit(__doc__)
