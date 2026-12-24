"""J5991 PROPOSAL ONLY (not in force): strict parser for NFS AppleDouble ._ twins.

Accepts exactly the two layouts this Mini's NFS client / copyfile produce for a file whose only xattr is
com.apple.provenance (observed read-only on the NAS, J5154 destination ._.cursorignore, sha256 ed495ce4...,
and locally via ditto --sequesterRsrc): header 'Mac OS X' v2, two entries (FinderInfo 9 then resource fork 2),
all-zero FinderInfo, one ATTR record named com.apple.provenance, zero padding, and either an empty
resource fork (len 0, 163-byte form) or the canonical blank 286-byte resource map (4096-byte form).
Everything else is rejected: other/extra xattrs, Finder metadata, non-empty resource data, fake magic,
wrong version/filler, unexpected entry ids/count/order, overlap, gaps, trailing data, truncation,
non-zero padding, symlinks/dirs/devices, oversize, unpaired (orphan) twins.
"""
import hashlib
import os
import stat
import struct

MAX_SIDECAR = 4096
MAX_VALUE = 128
MAGIC, VERSION = 0x00051607, 0x00020000
FILLER = b'Mac OS X        '
PROVENANCE = b'com.apple.provenance\x00'
FI_OFF = 0x32                       # 26-byte header + 2 descriptors
ATTR_OFF = FI_OFF + 32 + 2          # FinderInfo + 2 pad bytes
ATTR_HDR = struct.Struct('>4sIIII12sHH')   # magic debug total data_start data_len reserved flags count
ATTR_ENT = struct.Struct('>IIHB')
BLANK_RSRC = bytes.fromhex(
    '0000010000000100000000000000001e'
    + '54686973207265736f7572636520666f726b20696e74656e74696f6e616c6c79206c65667420626c616e6b202020'
    + '00' * (0x100 - 16 - 46)
    + '0000010000000100000000000000001e0000000000000000001c001effff')
assert len(BLANK_RSRC) == 286


class Reject(ValueError):
    pass


def need(ok, why):
    if not ok:
        raise Reject(why)


def parse(data):
    """Return dict(value=bytes, layout=str) or raise Reject."""
    n = len(data)
    need(26 <= n <= MAX_SIDECAR, f'size {n} out of bounds')
    magic, version, filler, count = struct.unpack_from('>II16sH', data, 0)
    need(magic == MAGIC, 'bad magic')
    need(version == VERSION, 'bad version')
    need(filler == FILLER, 'bad filler')
    need(count == 2, f'entry count {count}')
    need(n >= FI_OFF, 'truncated descriptors')
    (id1, off1, len1), (id2, off2, len2) = struct.unpack_from('>III', data, 26), struct.unpack_from('>III', data, 38)
    need((id1, id2) == (9, 2), f'entry ids {(id1, id2)}')
    need(off1 == FI_OFF, 'FinderInfo offset')
    need(off2 == off1 + len1, 'gap/overlap between entries')
    need(off2 + len2 == n, 'trailing data or truncation')
    need(len2 in (0, len(BLANK_RSRC)), f'resource fork length {len2}')
    need(len2 == 0 or data[off2:] == BLANK_RSRC, 'resource fork not the canonical blank map')
    need(len1 >= ATTR_OFF - FI_OFF + ATTR_HDR.size + ATTR_ENT.size + len(PROVENANCE), 'FinderInfo too short')
    need(data[FI_OFF:ATTR_OFF] == bytes(34), 'Finder metadata present')
    amagic, debug, total, dstart, dlen, reserved, flags, nattr = ATTR_HDR.unpack_from(data, ATTR_OFF)
    need(amagic == b'ATTR', 'bad ATTR magic')
    need(debug == 0 and reserved == bytes(12) and flags == 0, 'ATTR header non-zero fields')
    need(total == off2, 'ATTR total_size mismatch')
    need(nattr == 1, f'{nattr} xattrs')
    eoff = ATTR_OFF + ATTR_HDR.size
    voff, vlen, eflags, nlen = ATTR_ENT.unpack_from(data, eoff)
    need((voff, vlen) == (dstart, dlen), 'ATTR entry/header disagree')
    need(eflags == 0, 'ATTR entry flags')
    name = data[eoff + ATTR_ENT.size: eoff + ATTR_ENT.size + nlen]
    need(nlen == len(PROVENANCE) and name == PROVENANCE, 'xattr other than com.apple.provenance')
    end_ent = eoff + ATTR_ENT.size + nlen
    aligned = (end_ent + 3) & ~3
    need(data[end_ent:aligned] == bytes(aligned - end_ent), 'non-zero entry padding')
    need(voff == aligned, 'value not immediately after entry')
    need(1 <= vlen <= MAX_VALUE, f'value length {vlen}')
    need(voff + vlen <= off2, 'value overruns FinderInfo entry')
    need(data[voff + vlen:off2] == bytes(off2 - voff - vlen), 'extra data after value')
    return dict(value=data[voff:voff + vlen], layout=f'{n}B/rsrc{len2}')


def read_sidecar(path):
    """Regular, non-link, bounded file only; opened without following links."""
    st = os.lstat(path)
    need(stat.S_ISREG(st.st_mode), 'not a regular file')
    need(st.st_size <= MAX_SIDECAR, 'oversize')
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    try:
        f = os.fdopen(fd, 'rb'); fd = None
        with f:
            data = f.read(MAX_SIDECAR + 1)
            need(os.fstat(f.fileno()).st_ino == st.st_ino, 'replaced during read')
    finally:
        if fd is not None:
            os.close(fd)
    need(len(data) == st.st_size, 'size changed during read')
    return data


def classify(dest, have, expected, sums_name='SHA256SUMS.txt'):
    """Split the destination inventory into exact payload and accepted twins.

    have/expected: typed inventories {rel: (type, sha)}. Every entry not in expected must be a regular
    '._<name>' whose partner '<dir>/<name>' is in expected or is the sums file, and must parse. Returns
    (metadata_inventory, rejects). The caller still requires have minus metadata == expected exactly.
    """
    allowed = set(expected) | {sums_name}
    meta, rejects = {}, []
    for rel in sorted(set(have) - set(expected)):
        if rel == sums_name:
            continue
        head, base = os.path.split(rel)
        partner = os.path.join(head, base[2:]) if base.startswith('._') else None
        if partner is None or not base[2:]:
            rejects.append(f'unexpected non-twin entry: {rel}'); continue
        if partner not in allowed:
            rejects.append(f'orphan twin (no verified partner): {rel}'); continue
        if have[rel][0] != 'file':
            rejects.append(f'twin is {have[rel][0]}: {rel}'); continue
        try:
            data = read_sidecar(os.path.join(dest, rel))
            info = parse(data)
            need(hashlib.sha256(data).hexdigest() == have[rel][1], 'changed since inventory')
        except (Reject, OSError) as e:
            rejects.append(f'invalid twin ({e}): {rel}'); continue
        meta[rel] = dict(partner=partner, sha256=have[rel][1], layout=info['layout'],
                         value_sha256=hashlib.sha256(info['value']).hexdigest())
    return meta, rejects


def parent_twins(dest, archive):
    """Twin paths for dest and each namespace directory between archive and dest (parent-directory scope)."""
    out, p = [], os.path.abspath(dest)
    archive = os.path.abspath(archive)
    while p != archive:
        head, base = os.path.split(p)
        out.append(os.path.join(head, '._' + base))
        p = head
    return out


def check_parent_twins(dest, archive):
    """Each parent twin may be absent; if present it must be a regular file that parses. Returns (meta, rejects)."""
    meta, rejects = {}, []
    for path in parent_twins(dest, archive):
        try:
            os.lstat(path)
        except FileNotFoundError:
            continue
        try:
            data = read_sidecar(path)
            info = parse(data)
        except (Reject, OSError) as e:
            rejects.append(f'invalid parent twin ({e}): {path}'); continue
        meta[path] = dict(sha256=hashlib.sha256(data).hexdigest(), layout=info['layout'],
                          value_sha256=hashlib.sha256(info['value']).hexdigest())
    return meta, rejects
