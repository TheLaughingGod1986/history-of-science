"""J5782: read-only rechecks of the Round-2 manifest guards against a named HOS commit.

Usage: python3 r2_recheck.py HOS_GIT_DIR MAIN_REV BASE_REV OUT.json
  - every REGISTRY.json key added on this branch (vs BASE_REV) equals the sha256 of its source file at MAIN_REV; a bare
    basename source must resolve to exactly one path in MAIN_REV's tree;
  - every non_main_sha256 row in roots_r2.json and every file-only sha256 pin matches the file on disk (regular file by
    lstat, never followed);
  - every metadata_collision guard: the root's .git pointer (bytes, never resolved) names the stale gitdir, and that
    gitdir's own gitdir file names the recorded live owner;
  - archive_destination_id values are unique (exactly, case-insensitively and with no prefix overlap);
  - no orphaned root appears in the live `git worktree list --porcelain`.
Any read or git failure counts as a failed check. Exit 0 only if every check passes. Output holds paths, hashes and
booleans only.
"""
import hashlib
import json
import os
import stat
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def git(gitdir, *a):
    r = subprocess.run(['git', f'--git-dir={gitdir}', *a], capture_output=True,
                       env=dict(os.environ, GIT_OPTIONAL_LOCKS='0'))
    if r.returncode:
        raise RuntimeError(f'git {a[0]} failed')
    return r.stdout


def file_sha(path):
    try:
        st = os.lstat(path)
        if not stat.S_ISREG(st.st_mode):
            return None
        with open(path, 'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()
    except OSError:
        return None


def main(gitdir, main_rev, base_rev, out_file):
    reg_path = 'jobs/reviews/J4682/REGISTRY.json'
    new = json.load(open(os.path.join(HERE, '..', 'J4682', 'REGISTRY.json')))
    base = json.loads(git(gitdir, 'show', f'{base_rev}:{reg_path}'))
    added = sorted(set(new) - set(base))
    tree = [p for p in git(gitdir, 'ls-tree', '-r', '-z', '--name-only', main_rev).decode().split('\0') if p]
    reg = []
    for k in added:
        src = new[k]['source']
        paths = [src] if '/' in src else [p for p in tree if os.path.basename(p) == src]
        row = dict(key=k, source=src, resolved=paths[0] if len(paths) == 1 else None, matches=len(paths))
        if len(paths) == 1:
            row['ok'] = hashlib.sha256(git(gitdir, 'show', f'{main_rev}:{paths[0]}')).hexdigest() == k
        else:
            row['ok'] = False
        reg.append(row)
    rows = json.load(open(os.path.join(HERE, 'roots_r2.json')))
    non_main, file_only, collisions = [], [], []
    for r in rows:
        root = os.path.expanduser(r['root'])
        for rel, h in (r.get('non_main_sha256') or {}).items():
            non_main.append(dict(path=os.path.join(r['root'], rel), ok=file_sha(os.path.join(root, rel)) == h))
        if r.get('file_only'):
            for base_name, h in (r.get('sha256') or {}).items():
                file_only.append(dict(path=os.path.join(r['root'], base_name), ok=file_sha(os.path.join(root, base_name)) == h))
        mc = r.get('metadata_collision')
        if mc:
            try:
                with open(os.path.join(root, '.git'), 'rb') as f:
                    ptr = f.read().strip()
                pointer = os.path.isfile(os.path.join(root, '.git')) and not os.path.islink(os.path.join(root, '.git')) \
                    and ptr == b'gitdir: ' + os.fsencode(mc['stale_gitdir'])
            except OSError:
                pointer = False
            try:
                with open(os.path.join(mc['stale_gitdir'], 'gitdir')) as f:
                    owner = f.read().strip() == os.path.expanduser(mc['live_owner']) + '/.git'
            except OSError:
                owner = False
            collisions.append(dict(root=r['root'], pointer_matches=pointer, live_owner_matches=owner))
    ids = [r['archive_destination_id'] for r in rows]
    prefix = [a for a in ids for b in ids if a != b and b.startswith(a)]
    live = git(gitdir, 'worktree', 'list', '--porcelain').decode().split('\n')
    live_roots = {l[9:] for l in live if l.startswith('worktree ')}
    orphan_listed = [r['root'] for r in rows if r.get('orphaned_pre_j3532_worktree')
                     and os.path.expanduser(r['root']) in live_roots]
    res = dict(main_rev=main_rev, base_rev=base_rev,
               registry_added=len(added), registry_ok=sum(r['ok'] for r in reg), registry=reg,
               non_main_checked=len(non_main), non_main_ok=sum(r['ok'] for r in non_main), non_main=non_main,
               file_only_checked=len(file_only), file_only_ok=sum(r['ok'] for r in file_only), file_only=file_only,
               file_only_guards=sum(1 for r in rows if r.get('file_only')),
               collision_guards=len(collisions), collision_ok=sum(c['pointer_matches'] and c['live_owner_matches'] for c in collisions),
               collisions=collisions, destinations=len(ids), destinations_unique=len(set(ids)),
               destinations_unique_ci=len({i.lower() for i in ids}), destination_prefix_overlaps=prefix,
               orphaned_roots_in_live_worktree_list=orphan_listed)
    with open(out_file, 'w') as f:
        json.dump(res, f, indent=1)
    ok = (res['registry_ok'] == res['registry_added'] and res['non_main_ok'] == res['non_main_checked']
          and res['file_only_ok'] == res['file_only_checked'] and res['collision_ok'] == res['collision_guards']
          and res['destinations_unique'] == res['destinations_unique_ci'] == res['destinations'] and not prefix
          and not orphan_listed)
    print(json.dumps({k: v for k, v in res.items() if not isinstance(v, list)}))
    return 0 if ok else 1


if __name__ == '__main__':
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    sys.exit(main(*sys.argv[1:]))
