"""Synthetic local fixtures only. The 4096-byte builder output is pinned to the NAS sidecar hash
recorded read-only by J5984 (ed495ce4...); no NAS path is opened by these tests."""
import hashlib
import os
from pathlib import Path
import struct
import tempfile
import unittest
import appledouble_v01 as a

NAS_SHA = 'ed495ce473697c3f7e9dc4559ac0e31d857730418767a52acb1c721b8bd15733'
VALUE = bytes.fromhex('010200eced6af9b67c70f0')


def build(value=VALUE, big=True, names=(a.PROVENANCE,), finder=bytes(32), rsrc=None):
    fi_len = 0xeb0 if big else None
    ents = b''
    off = a.ATTR_OFF + a.ATTR_HDR.size
    for nm in names:
        off += a.ATTR_ENT.size + len(nm)
        off = (off + 3) & ~3
    dstart = off
    cur, vals = dstart, b''
    for nm in names:
        e = a.ATTR_ENT.pack(cur, len(value), 0, len(nm)) + nm
        ents += e + bytes(((len(e) + 3) & ~3) - len(e))
        vals += value; cur += len(value)
    body_end = dstart + len(vals)
    if fi_len is None:
        fi_len = body_end - a.FI_OFF
    rsrc = (a.BLANK_RSRC if big else b'') if rsrc is None else rsrc
    off2 = a.FI_OFF + fi_len
    hdr = a.ATTR_HDR.pack(b'ATTR', 0, off2, dstart, len(vals), bytes(12), 0, len(names))
    fi = finder + bytes(2) + hdr + ents + vals
    fi += bytes(fi_len - len(fi))
    head = struct.pack('>II16sH', a.MAGIC, a.VERSION, a.FILLER, 2)
    head += struct.pack('>III', 9, a.FI_OFF, fi_len) + struct.pack('>III', 2, off2, len(rsrc))
    return head + fi + rsrc


class Parse(unittest.TestCase):
    def test_builder_matches_observed_nas_twin(self):
        self.assertEqual(hashlib.sha256(build()).hexdigest(), NAS_SHA)
        self.assertEqual(len(build()), 4096)

    def test_accepts_both_layouts(self):
        for big, size in ((True, 4096), (False, 163)):
            info = a.parse(build(big=big))
            self.assertEqual(info['value'], VALUE)
            self.assertEqual(info['layout'], f'{size}B/rsrc{286 if big else 0}')

    def reject(self, data, why=None):
        with self.assertRaises(a.Reject) as cm:
            a.parse(data)
        if why:
            self.assertIn(why, str(cm.exception))

    def test_rejects(self):
        good = build()
        def at(off, b): return good[:off] + b + good[off + len(b):]
        cases = {
            'fake magic': at(0, b'\x00\x05\x16\x08'),
            'version': at(4, b'\x00\x01\x00\x00'),
            'filler': at(8, b'\x00' * 16),
            'extra xattr': build(names=(a.PROVENANCE, b'com.apple.quarantine\x00')),
            'other xattr': build(names=(b'com.apple.provenancX\x00',)),
            'finder info': build(finder=b'TEXTttxt' + bytes(24)),
            'resource data': build(rsrc=a.BLANK_RSRC[:-1] + b'\x00'),
            'resource len': build(rsrc=b'\x00' * 10),
            'truncated': good[:-1],
            'truncated hard': good[:707],
            'trailing': good + b'\x00',
            'prefix only': good[:a.FI_OFF],
            'magic only': good[:4],
            'empty': b'',
            'oversize': build() + bytes(4096),
            'overlap': at(0x2a, struct.pack('>I', 0xee0)),
            'swapped ids': at(26, struct.pack('>I', 2)),
            'data after value': at(0xa3, b'\x01'),
            'empty value': build(value=b''),
            'huge value': build(value=b'x' * 200),
            'count': at(24, b'\x00\x03'),
            'attr count': at(0x54 + 34, b'\x00\x02'),
            'debug tag': at(0x58, b'\x00\x00\x00\x01'),
            'attr total': at(0x5c, struct.pack('>I', 0xee0)),
            'entry pad': at(0x95, b'\x01'),
            'pad bytes': at(0x52, b'\x01'),
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                self.reject(data)

    def test_sixteen_style_truncated_historical_rejected(self):
        for n in (214, 509, 707, 2559, 2885, 4085):
            with self.subTest(n=n):
                self.reject(build()[:n])


class Pairing(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(prefix='J5991-ad-'); self.addCleanup(t.cleanup)
        self.d = Path(os.path.realpath(t.name)) / 'archive' / 'ns' / 'dest'
        (self.d / 'sub').mkdir(parents=True)
        (self.d / 'f').write_bytes(b'x')
        (self.d / 'sub' / 'g').write_bytes(b'y')
        self.expected = {'f': ('file', 'h1'), 'sub': ('dir', ''), 'sub/g': ('file', 'h2')}

    def have(self):
        out = dict(self.expected)
        for p in self.d.rglob('*'):
            rel = str(p.relative_to(self.d))
            if rel in self.expected:
                continue
            t = 'symlink' if p.is_symlink() else 'dir' if p.is_dir() else 'file'
            out[rel] = (t, hashlib.sha256(p.read_bytes()).hexdigest() if t == 'file' else '')
        return out

    def test_valid_twins_for_files_dirs_and_sums(self):
        for rel in ('._f', 'sub/._g', '._sub', '._SHA256SUMS.txt'):
            (self.d / rel).write_bytes(build())
        (self.d / 'SHA256SUMS.txt').write_bytes(b's')
        meta, rej = a.classify(str(self.d), self.have(), self.expected)
        self.assertEqual(rej, [])
        self.assertEqual(sorted(meta), ['._SHA256SUMS.txt', '._f', '._sub', 'sub/._g'])
        self.assertEqual({m['sha256'] for m in meta.values()}, {NAS_SHA})

    def test_orphan_nontwin_link_dir_invalid(self):
        (self.d / '._missing').write_bytes(build())
        (self.d / 'stray').write_bytes(build())
        (self.d / '._').write_bytes(build())
        os.symlink('f', self.d / 'sub' / '._g')
        (self.d / '._sub').mkdir()
        (self.d / '._f').write_bytes(build(names=(a.PROVENANCE, b'com.apple.FinderInfo\x00')))
        meta, rej = a.classify(str(self.d), self.have(), self.expected)
        self.assertEqual(meta, {})
        self.assertEqual(len(rej), 6, rej)

    def test_twin_of_twin_is_orphan(self):
        (self.d / '._f').write_bytes(build())
        (self.d / '._._f').write_bytes(build())
        meta, rej = a.classify(str(self.d), self.have(), self.expected)
        self.assertEqual(sorted(meta), ['._f'])
        self.assertEqual(len(rej), 1)

    def test_changed_after_inventory_rejected(self):
        (self.d / '._f').write_bytes(build())
        have = self.have()
        (self.d / '._f').write_bytes(build(big=False))
        meta, rej = a.classify(str(self.d), have, self.expected)
        self.assertEqual(meta, {}); self.assertEqual(len(rej), 1)

    def test_parent_directory_twins(self):
        archive = self.d.parent.parent
        self.assertEqual(a.parent_twins(str(self.d), str(archive)),
                         [str(archive / 'ns' / '._dest'), str(archive / '._ns')])
        meta, rej = a.check_parent_twins(str(self.d), str(archive))
        self.assertEqual((meta, rej), ({}, []))
        (archive / 'ns' / '._dest').write_bytes(build())
        (archive / '._ns').write_bytes(b'\x00\x05\x16\x07junk')
        meta, rej = a.check_parent_twins(str(self.d), str(archive))
        self.assertEqual(list(meta), [str(archive / 'ns' / '._dest')])
        self.assertEqual(len(rej), 1)


if __name__ == '__main__':
    unittest.main()
