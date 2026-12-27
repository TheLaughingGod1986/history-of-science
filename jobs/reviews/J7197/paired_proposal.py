"""Synthetic proposal only: anchored reads and exact two-pass verification; no copy CLI.

No standing comparison rule is changed. No receipt grants production or cleanup authority.
"""
from contextlib import contextmanager
import datetime as dt
import fcntl
import hashlib
import json
import math
import os
from pathlib import PurePosixPath
import stat
import time
import appledouble as ad

SUMS = 'SHA256SUMS.txt'
MAX_ENTRIES = 250000
MAX_DEPTH = 64
MAX_SIDECARS = 125000
MAX_METADATA_BYTES = 512000000

class Stop(RuntimeError):
    pass

def need(ok, message):
    if not ok:
        raise Stop(message)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def canonical(path):
    need(isinstance(path, str) and path and not path.startswith('/'), 'invalid relative path')
    need('\x00' not in path, 'NUL path')
    try: path.encode('utf-8')
    except UnicodeEncodeError: raise Stop('non-UTF8 path')
    parts = path.split('/')
    need(len(parts) <= MAX_DEPTH and all(p not in ('', '.', '..') for p in parts), 'path alias')
    need(str(PurePosixPath(path)) == path and '\\' not in path and '\n' not in path and '\r' not in path,
         'unrepresentable path')
    return parts

def identity(st):
    return (st.st_dev, st.st_ino, st.st_mode, st.st_size, st.st_mtime_ns, st.st_ctime_ns, st.st_nlink)

class Deadline:
    """Cooperative budget, not proof against blocking NAS syscalls. Production needs a supervisor."""
    def __init__(self, now, monotonic=time.monotonic, reserve=300, *, row_budget):
        need(type(reserve) in (int, float) and math.isfinite(reserve) and reserve >= 300, 'invalid reserve')
        need(type(row_budget) in (int, float) and math.isfinite(row_budget) and row_budget > 0, 'invalid row budget')
        current = now()
        need(current.tzinfo is not None and current.utcoffset() == dt.timedelta(0), 'UTC required')
        self.start = current.replace(hour=1, minute=0, second=0, microsecond=0)
        self.end = current.replace(hour=6, minute=0, second=0, microsecond=0)
        need(self.start <= current < self.end, 'outside window')
        remaining = (self.end-current).total_seconds()
        need(remaining >= row_budget + reserve, 'admission cutoff')
        self.now, self.mono = now, monotonic
        self.wall_stop = self.end - dt.timedelta(seconds=reserve)
        self.stop = monotonic() + remaining - reserve
    def check(self):
        current = self.now()
        need(current.tzinfo is not None and current.utcoffset() == dt.timedelta(0), 'UTC required')
        need(self.start <= current < self.wall_stop and self.mono() < self.stop, 'deadline STOP')

class Anchor:
    """Open every existing directory from / with O_NOFOLLOW; hold descriptors until close.

    Operations stay pinned even if a path component is swapped. Revalidate detects detachment.
    This class creates no directories and follows no symlink ancestor.
    """
    def __init__(self, path):
        path = os.fspath(path)
        need(os.path.isabs(path) and os.path.normpath(path) == path and path != '/' and not path.startswith('//'), 'canonical absolute anchor required')
        self.path = path
        self.chain = []
        self.fd = os.open('/', os.O_RDONLY | os.O_DIRECTORY)
        try:
            for part in path[1:].split('/'):
                parent = self.fd
                child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent)
                self.chain.append((parent, part, child))
                self.fd = child
            self.revalidate()
        except BaseException:
            self.close()
            raise
    def revalidate(self):
        for parent, name, child in self.chain:
            current = os.stat(name, dir_fd=parent, follow_symlinks=False)
            held = os.fstat(child)
            need(stat.S_ISDIR(current.st_mode) and (current.st_dev, current.st_ino) == (held.st_dev, held.st_ino),
                 'ancestor swapped')
    def close(self):
        if self.fd is None: return
        fds = [p for p, _, _ in self.chain] + [self.fd]
        self.fd = None
        for fd in set(fds):
            os.close(fd)
        self.chain = []
    def __enter__(self): return self
    def __exit__(self, *args): self.close()
    def create_exclusive(self, name, data):
        """Local safety fixture only; never invoked by the verifier."""
        need(len(canonical(name)) == 1, 'one child only')
        self.revalidate()
        fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=self.fd)
        with os.fdopen(fd, 'wb') as stream:
            stream.write(data); stream.flush(); os.fsync(stream.fileno())
        os.fsync(self.fd)
        self.revalidate()

@contextmanager
def lease(anchor, name='proposal.lock'):
    need(len(canonical(name)) == 1, 'invalid lease name')
    anchor.revalidate()
    fd = os.open(name, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600, dir_fd=anchor.fd)
    try:
        need(stat.S_ISREG(os.fstat(fd).st_mode) and os.fstat(fd).st_nlink == 1, 'invalid lease file')
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        anchor.revalidate()
        held = os.fstat(fd)
        named = os.stat(name, dir_fd=anchor.fd, follow_symlinks=False)
        need(stat.S_ISREG(named.st_mode) and named.st_nlink == held.st_nlink == 1
             and (named.st_dev, named.st_ino) == (held.st_dev, held.st_ino), 'lease replaced')
        yield
    finally:
        os.close(fd)  # lock inode retained; never unlink a lease another waiter may hold

def scan(anchor, deadline, payload_paths=frozenset(), *, literal_payload=False):
    """Full typed inventory plus identity evidence; all file opens relative to held directory fds."""
    out, identities, sidecar_bytes = {}, {}, {}
    anchor.revalidate()
    def walk(fd, prefix='', depth=0):
        need(depth <= MAX_DEPTH, 'depth bound')
        before = identity(os.fstat(fd))
        for name in sorted(os.listdir(fd)):
            deadline.check()
            rel = prefix + name
            canonical(rel)
            need(len(out) < MAX_ENTRIES, 'entry bound')
            st = os.stat(name, dir_fd=fd, follow_symlinks=False)
            ident = identity(st)
            if stat.S_ISDIR(st.st_mode):
                out[rel] = ('dir', '')
                child = os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                try:
                    need(identity(os.fstat(child)) == ident, 'directory replaced')
                    walk(child, rel+'/', depth+1)
                finally: os.close(child)
            elif stat.S_ISLNK(st.st_mode):
                need(st.st_nlink == 1, 'hardlinked symlink is ambiguous')
                out[rel] = ('symlink', digest(os.fsencode(os.readlink(name, dir_fd=fd))))
            elif stat.S_ISREG(st.st_mode):
                need(st.st_nlink == 1, 'hardlinked file is ambiguous')
                is_meta = name.startswith('._') and rel not in payload_paths and not literal_payload
                if is_meta:
                    need(st.st_size <= ad.MAX_SIDECAR, 'sidecar size bound')
                    need(len(sidecar_bytes) < MAX_SIDECARS, 'sidecar count bound')
                    need((len(sidecar_bytes)+1)*ad.MAX_SIDECAR <= MAX_METADATA_BYTES, 'metadata byte bound')
                f = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
                h, chunks = hashlib.sha256(), []
                try:
                    need(identity(os.fstat(f)) == ident, 'file replaced')
                    while True:
                        deadline.check()
                        b = os.read(f, 1024*1024)
                        if not b: break
                        h.update(b)
                        if is_meta:
                            chunks.append(b)
                            need(sum(map(len, chunks)) <= ad.MAX_SIDECAR, 'sidecar grew')
                    need(identity(os.fstat(f)) == ident, 'file changed while reading')
                finally: os.close(f)
                out[rel] = ('file', h.hexdigest())
                if is_meta: sidecar_bytes[rel] = b''.join(chunks)
            else:
                raise Stop('unsupported entry type')
            need(identity(os.stat(name, dir_fd=fd, follow_symlinks=False)) == ident, 'entry changed')
            identities[rel] = ident
        need(identity(os.fstat(fd)) == before, 'directory changed during scan')
    walk(anchor.fd)
    anchor.revalidate()
    return out, identities, sidecar_bytes

def split(have, blobs, expected, deadline=None):
    """No name is hidden: exact payload equality is a prerequisite to sidecar pairing."""
    for path, entry in expected.items():
        if deadline is not None: deadline.check()
        canonical(path)
        need(entry[0] in ('file', 'dir', 'symlink'), 'invalid expected type')
        need(have.get(path) == entry, 'payload or sums mismatch: '+path)
    need(SUMS in expected and expected[SUMS][0] == 'file', 'sums required')
    # Reject ambiguous ownership rather than exempt a twin that also names payload.
    for path in expected:
        if deadline is not None: deadline.check()
        head, base = os.path.split(path)
        if base.startswith('._') and len(base) > 2:
            partner = '/'.join(p for p in (head, base[2:]) if p)
            need(partner not in expected, 'ambiguous payload/twin namespace')
    metadata, partners = {}, set()
    for path in sorted(set(have)-set(expected)):
        if deadline is not None: deadline.check()
        canonical(path)
        head, base = os.path.split(path)
        need(base.startswith('._') and len(base)>2 and not base[2:].startswith('._'), 'unexpected extra')
        partner = '/'.join(p for p in (head, base[2:]) if p)
        need(partner in expected and partner not in partners, 'orphan or duplicate pairing')
        need(have[path][0] == 'file' and path in blobs, 'sidecar must be regular')
        try: parsed = ad.parse(blobs[path])
        except (ad.Reject, ValueError) as e: raise Stop('unsupported sidecar: '+str(e)) from e
        need(digest(blobs[path]) == have[path][1], 'sidecar digest mismatch')
        partners.add(partner)
        metadata[path] = dict(partner=partner, sha256=have[path][1], type='AppleDouble-v2',
                              layout=parsed['layout'], attribute='com.apple.provenance',
                              value_sha256=digest(parsed['value']))
    need(set(have)-set(metadata) == set(expected), 'unaccounted inventory')
    return metadata

def sums_bytes(payload):
    for p in payload: canonical(p)
    return ''.join(f'{v[1]}  ./{p}\n' for p,v in sorted(payload.items()) if v[0]=='file').encode()

def verify_proposal(anchor, payload, deadline, between=lambda: None):
    """Two complete rehashes; receipt contains every payload and every paired sidecar.

    Caller must independently regenerate payload from the source twice under its exclusive lease.
    Parent namespace sidecars are deliberately outside this proposal's allowance (STOP at controller).
    """
    need(SUMS not in payload, 'reserved sums in source')
    expected = dict(payload, **{SUMS: ('file', digest(sums_bytes(payload)))})
    first = scan(anchor, deadline, frozenset(expected))
    metadata = split(first[0], first[2], expected, deadline)
    between()
    final = scan(anchor, deadline, frozenset(expected))
    need(first == final, 'inventory, identities or sidecars changed at final verification')
    need(split(final[0], final[2], expected, deadline) == metadata, 'metadata changed')
    deadline.check()
    return dict(status='proposal_verified_only', cleanup_authorized=False, production_authorized=False,
                payload=payload, sums_sha256=expected[SUMS][1], metadata=metadata)

def save_receipt(external_anchor, receipt, *, name, deadline, source, destination):
    """Caller supplies canonical source/destination roots; store must be disjoint."""
    canonical(name)
    need('/' not in name, 'single receipt name required')
    for path in (source, destination):
        need(os.path.isabs(path) and not path.startswith('//') and os.path.normpath(path) == path,
             'canonical receipt boundary required')
        store = external_anchor.path
        need(os.path.commonpath([store, path]) not in (store, path), 'receipt store overlaps payload')
    deadline.check()
    external_anchor.create_exclusive(name, (json.dumps(receipt, sort_keys=True)+'\n').encode())
    deadline.check()

if __name__ == '__main__':
    raise SystemExit('PROPOSAL ONLY; no live copy, cleanup or controller entry point')
