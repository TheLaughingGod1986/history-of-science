"""Proposal only. Parser adapted from J5991 e6affff0; no live integration.
Only the observed 4096-byte layout is proposed here.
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
    need(n == MAX_SIDECAR, f'size {n} out of bounds')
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
    need(len2 == len(BLANK_RSRC), f'resource fork length {len2}')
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

