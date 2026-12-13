"""J5771: read-only Round-2 preservation evidence and destination preflight for roots_r2.json (J5296).

Reads only. Writes nothing in any root, nothing on the NAS, no git metadata. Never runs git in an orphaned root and
never follows a root's stale .git pointer: git runs only as read-only plumbing against the quarantined pre-rewrite git
dir and against the live HOS git dir. Output holds paths, hashes, counts and verdicts only (no git identities, no
ledger contents).

Usage:
  python3 r2_preflight.py preserve roots_r2.json OUT.json   # preservation evidence for orphaned worktree roots
  python3 r2_preflight.py dest SOURCE_ROOT DEST_DIR          # destination preflight for one root (read-only)
  python3 r2_preflight.py selftest                           # synthetic checks of both, in a temp dir

Preservation verdict per orphaned root: `eligible` only when every check below is positively established; any
missing, failed or unknown evidence gives `EXCLUDED pending evidence` with the reasons.
  - pre-rewrite worktree metadata found by its own `gitdir` file naming `<root>/.git`; `<root>/.git` is a regular file
    whose `gitdir:` line names that metadata (read as bytes, never resolved);
  - old HEAD resolved inside the quarantined git dir, commit exists there; old -> new through the J3532 commit-map;
    new commit exists in live HOS and is contained in at least one `refs/remotes/origin/*` ref;
  - every tracked path checked by lstat (never followed): mode 120000 must be a symlink whose target bytes hash to the
    blob; 100644/100755 must be a regular file whose bytes hash to the blob (or match its LFS pointer by sha256);
    any other mode (gitlink 160000) is unverifiable; missing or wrong-typed tracked paths count;
  - every non-tracked path is walked with no directory pruned and no symlink followed. Each one is listed with its
    type and sha256 (file bytes, or symlink target bytes). Only paths matching CACHE_RULES are accounted as cache;
    any other untracked path is possible local work and excludes the root (it is preserved only by a verified
    archive copy, which this tool does not make).

Destination preflight (fail closed): `fresh` only if DEST does not exist and no ancestor up to the archive root is a
symlink or non-directory. `resume_same_source` only if DEST is a real directory (no symlink ancestor), every entry in it
has the same relative path and type as the source, every regular file's sha256 equals the source file's, every symlink's
target bytes equal the source symlink's, and an existing SHA256SUMS.txt is byte-identical to the fresh one. Anything
else is `STOP` (park for the Chief): never overwrite a mismatching payload, merge unrelated data or delete on the NAS.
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


def lentry(path):
    """(type, sha256) of one path by lstat; symlinks hash their target bytes and are never followed."""
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return 'missing', None
    if stat.S_ISLNK(st.st_mode):
        return 'symlink', sha256(os.fsencode(os.readlink(path)))
    if stat.S_ISREG(st.st_mode):
        with open(path, 'rb') as f:
            return 'file', sha256(f.read())
    if stat.S_ISDIR(st.st_mode):
        return 'dir', None
    return 'other', None


def inventory(root):
    """Exhaustive relative-path -> (type, sha256) of everything under root, no pruning, no symlink followed."""
    out = {}
    for dp, dn, fn in os.walk(root, followlinks=False):
        for name in dn + fn:
            full = os.path.join(dp, name)
            out[os.path.relpath(full, root)] = lentry(full)
    return out


def sums_text(inv):
    return ''.join(f'{h}  ./{p}\n' for p, (t, h) in sorted(inv.items()) if t == 'file' and p != SUMS)


def cache_rule(rel, t=None):
    parts = rel.split(os.sep)
    return next((name for name, rule in CACHE_RULES if rule(parts, t)), None)


def load_map():
    with open(MAP) as f:
        rows = [line.split() for line in f.read().split('\n')[1:]]
    return {r[0]: r[1] for r in rows if len(r) == 2}


def old_metadata():
    meta = {}
    for n in os.listdir(f'{OLD}/worktrees'):
        try:
            with open(f'{OLD}/worktrees/{n}/gitdir') as f:
                meta.setdefault(f.read().strip(), []).append(n)
        except OSError:
            pass
    return meta


def preserve_root(root, meta, cmap):
    rec, why = {}, []
    names = meta.get(root + '/.git', [])
    if len(names) != 1:
        return dict(rec, verdict='EXCLUDED pending evidence', reasons=[f'pre-rewrite metadata matches: {len(names)}'])
    n = names[0]
    rec['old_metadata'] = n
    ptype, _ = lentry(root + '/.git')
    pointer_ok = False
    if ptype == 'file':
        with open(root + '/.git', 'rb') as f:
            line = f.read().strip()
        pointer_ok = line.startswith(b'gitdir: ') and line.endswith(os.fsencode('/worktrees/' + n))
    rec['git_pointer'] = ptype
    if not pointer_ok:
        why.append('root .git is not a regular pointer file naming its pre-rewrite metadata')
    try:
        with open(f'{OLD}/worktrees/{n}/HEAD') as f:
            head = f.read().strip()
    except OSError:
        head = ''
    ok, out = git(OLD, 'rev-parse', '--verify', '--quiet', (head[5:] if head.startswith('ref: ') else head) + '^{commit}')
    old = out.decode().strip() if ok else ''
    rec['old_commit'] = old or None
    if not old:
        why.append('old HEAD does not resolve to a commit in the quarantined git dir')
    new = cmap.get(old)
    rec['new_commit'] = new
    live = os.path.join(HOS, '.git')
    if not new:
        why.append('old HEAD not in the J3532 commit-map')
    else:
        ok_e, _ = git(live, 'cat-file', '-e', new + '^{commit}')
        ok_r, refs = git(live, 'for-each-ref', '--contains', new, '--format=%(refname)', 'refs/remotes/origin')
        refs = [r for r in refs.decode().split('\n') if r and not r.endswith('/HEAD')]
        rec['new_commit_on_origin_refs'] = len(refs)
        if not (ok_e and ok_r and refs):
            why.append('new commit missing in live HOS or not contained in any pushed origin ref')
    tree, counts = {}, dict(tracked=0, missing_tracked=0, wrong_type_tracked=0, modified=0, lfs_smudged=0,
                            unverifiable_tracked=0)
    ok_t, raw = git(OLD, 'ls-tree', '-r', '-z', '--full-tree', old) if old else (False, b'')
    if not ok_t:
        why.append('cannot read the old HEAD tree')
    for item in raw.split(b'\0'):
        if not item:
            continue
        meta_part, path = item.split(b'\t', 1)
        mode, kind, sha = meta_part.decode().split(' ')
        tree[os.fsdecode(path)] = (mode, kind, sha)
    lfs_cache = {}
    for p, (mode, kind, sha) in tree.items():
        counts['tracked'] += 1
        full = os.path.join(root, p)
        t, _ = lentry(full)
        if t == 'missing':
            counts['missing_tracked'] += 1
            continue
        if mode == '120000':
            if t != 'symlink':
                counts['wrong_type_tracked'] += 1
            elif blob(os.fsencode(os.readlink(full))) != sha:
                counts['modified'] += 1
            continue
        if mode not in ('100644', '100755') or kind != 'blob':
            counts['unverifiable_tracked'] += 1
            continue
        if t != 'file':
            counts['wrong_type_tracked'] += 1
            continue
        with open(full, 'rb') as f:
            data = f.read()
        if blob(data) == sha:
            continue
        if sha not in lfs_cache:
            ok_p, ptr = git(OLD, 'cat-file', 'blob', sha)
            lfs_cache[sha] = ptr if ok_p else b''
        ptr = lfs_cache[sha]
        if ptr.startswith(b'version https://git-lfs') and b'oid sha256:' + sha256(data).encode() in ptr:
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
    for rel, (t, h) in sorted(inventory(root).items()):
        if rel in tree or rel == '.git' or (t == 'dir' and rel in tracked_dirs):
            continue
        rule = cache_rule(rel, t)
        row = dict(path=rel, type=t, sha256=h)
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
    meta, cmap = old_metadata(), load_map()
    out = []
    for r in roots:
        rec = preserve_root(os.path.expanduser(r['root']), meta, cmap)
        out.append(dict(root=r['root'], job=r['job'], archive_destination_id=r.get('archive_destination_id'), **rec))
    with open(out_file, 'w') as f:
        json.dump(out, f, indent=1)
    for r in out:
        print(r['root'], '|', r['verdict'], '| tracked', r.get('tracked'), 'miss', r.get('missing_tracked'),
              'type', r.get('wrong_type_tracked'), 'mod', r.get('modified'), 'unver', r.get('unverifiable_tracked'),
              '| cache', len(r.get('untracked_cache_accounted', [])), 'local', len(r.get('untracked_local', [])),
              '|', '; '.join(r['reasons']))
    return 0 if all(r['verdict'] == 'eligible' for r in out) else 1


def dest_preflight(source, dest, archive_root=ARCHIVE_ROOT):
    """Read-only. Returns (verdict, reasons)."""
    dest = os.path.abspath(dest)
    archive_root = os.path.abspath(archive_root)
    if os.path.commonpath([dest, archive_root]) != archive_root or dest == archive_root:
        return 'STOP', ['destination is not under the archive root']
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
    t, _ = lentry(dest)
    if t == 'missing':
        return 'fresh', []
    if t != 'dir':
        return 'STOP', [f'destination exists as {t}']
    src = inventory(source)
    have = inventory(dest)
    fresh_sums = sums_text(src).encode()
    why = []
    for rel, (dt, dh) in sorted(have.items()):
        if rel == SUMS:
            if dt != 'file' or dh != sha256(fresh_sums):
                why.append('existing SHA256SUMS.txt differs from the fresh source sums')
            continue
        st, sh = src.get(rel, ('missing', None))
        if st == 'missing':
            why.append(f'unexpected {dt} not in source: {rel}')
        elif st != dt:
            why.append(f'type mismatch {dt} vs source {st}: {rel}')
        elif dh != sh:
            why.append(f'payload differs from source: {rel}')
    return ('resume_same_source' if not why else 'STOP'), why[:50]


def selftest():
    with tempfile.TemporaryDirectory() as tmp:
        src, arch = os.path.join(tmp, 'src'), os.path.join(tmp, 'archive')
        os.makedirs(os.path.join(src, 'a'))
        os.makedirs(os.path.join(arch, 'day'))
        with open(os.path.join(src, 'a', 'f.txt'), 'wb') as f:
            f.write(b'one')
        os.symlink('../elsewhere', os.path.join(src, 'link'))
        d = os.path.join(arch, 'day', 'X')
        checks = [('fresh', dest_preflight(src, d, arch)[0])]
        os.makedirs(os.path.join(d, 'a'))
        with open(os.path.join(d, 'a', 'f.txt'), 'wb') as f:
            f.write(b'one')
        checks.append(('resume_same_source', dest_preflight(src, d, arch)[0]))
        os.symlink('../elsewhere', os.path.join(d, 'link'))
        checks.append(('resume_same_source', dest_preflight(src, d, arch)[0]))
        with open(os.path.join(d, SUMS), 'w') as f:
            f.write(sums_text(inventory(src)))
        checks.append(('resume_same_source', dest_preflight(src, d, arch)[0]))
        with open(os.path.join(d, 'extra'), 'wb') as f:
            f.write(b'unrelated')
        checks.append(('STOP', dest_preflight(src, d, arch)[0]))  # unrelated extra file
        os.remove(os.path.join(d, 'extra'))
        os.symlink('/etc', os.path.join(d, 'a', 'sneaky'))
        checks.append(('STOP', dest_preflight(src, d, arch)[0]))  # unexpected symlink
        os.remove(os.path.join(d, 'a', 'sneaky'))
        with open(os.path.join(d, 'a', 'f.txt'), 'wb') as f:
            f.write(b'two')
        checks.append(('STOP', dest_preflight(src, d, arch)[0]))  # mismatching payload
        with open(os.path.join(d, 'a', 'f.txt'), 'wb') as f:
            f.write(b'one')
        os.remove(os.path.join(d, 'link'))
        os.symlink('../other', os.path.join(d, 'link'))
        checks.append(('STOP', dest_preflight(src, d, arch)[0]))  # symlink target differs
        os.remove(os.path.join(d, 'link'))
        with open(os.path.join(d, SUMS), 'w') as f:
            f.write('stale\n')
        checks.append(('STOP', dest_preflight(src, d, arch)[0]))  # different sums
        real = os.path.join(tmp, 'real')
        os.makedirs(real)
        os.symlink(real, os.path.join(arch, 'linkday'))
        checks.append(('STOP', dest_preflight(src, os.path.join(arch, 'linkday', 'Y'), arch)[0]))  # symlink ancestor
        with open(os.path.join(arch, 'day', 'F'), 'w') as f:
            f.write('x')
        checks.append(('STOP', dest_preflight(src, os.path.join(arch, 'day', 'F'), arch)[0]))  # dest is a file
        os.symlink(real, os.path.join(arch, 'day', 'L'))
        checks.append(('STOP', dest_preflight(src, os.path.join(arch, 'day', 'L'), arch)[0]))  # dest is a symlink
        checks.append(('STOP', dest_preflight(src, os.path.join(tmp, 'outside'), arch)[0]))  # outside archive root
        # Cache rules account only the listed patterns.
        rules = [cache_rule(p, t) for p, t in (('.pytest_cache/v/x', 'file'), ('a/__pycache__/m.cpython-39.pyc', 'file'),
                                                ('a/.DS_Store', 'file'), ('a/._f', 'file'), ('node_modules', 'symlink'),
                                                ('node_modules', 'dir'), ('node_modules/x.js', 'file'),
                                                ('notes.md', 'file'), ('a/b/c.json', 'file'))]
        checks.append(([True] * 5 + [False] * 4, [r is not None for r in rules]))
    bad = [(i, want, got) for i, (want, got) in enumerate(checks) if want != got]
    print(json.dumps(dict(checks=len(checks), failed=bad)))
    return 1 if bad else 0


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'preserve':
        sys.exit(preserve(sys.argv[2], sys.argv[3]))
    if cmd == 'dest':
        verdict, reasons = dest_preflight(sys.argv[2], sys.argv[3])
        print(json.dumps(dict(verdict=verdict, reasons=reasons), indent=1))
        sys.exit(0 if verdict != 'STOP' else 1)
    if cmd == 'selftest':
        sys.exit(selftest())
    sys.exit(__doc__)
