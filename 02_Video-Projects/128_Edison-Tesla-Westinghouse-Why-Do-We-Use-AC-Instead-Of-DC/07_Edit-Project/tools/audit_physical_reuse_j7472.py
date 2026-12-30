"""Supplement composite-ID QA with known physical backdrop identity. No waivers.

Usage: python3 audit_physical_reuse_j7472.py <edit-dir> <live-project> <cuts> <out>
Existing pre-rendered diagram internals are not unpacked by this audit.
"""
import importlib.util
import json
from pathlib import Path
import sys


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


edit, live, cuts_path, output = map(Path, sys.argv[1:5])
assembler = module('assembler', edit / 'tools/assemble_v01_j6862.py')
qa = module('qa', Path.home() / 'YouTube/orbit-with-ben/scripts/picture_qa.py')
segments, _, _ = assembler.load_segments(edit, live)
by_row = {row['row']: row for row in segments}
physical = []
for cut in json.loads(cuts_path.read_text()):
    segment = by_row.get(cut['row'])
    source = Path(segment['asset_path']).name if segment else cut['source']
    offset = segment.get('offset_s', 0) if segment else 0
    if cut['source'] == 'code_graphic_p2_02d_v06':
        source, offset = 'P2_04a_lite8s_t01_silent.mp4', 0
    if cut['source'] == 'archive_n2_safetya':
        source, offset = 'P2_09a_lite8s_t01_silent.mp4', 2.15
    if cut['source'] == 'flow_n2_safetya':
        source = 'N2_SAFETYa_lite8s_t01_silent.mp4'
        offset = cut.get('framing', {}).get('offset', 0)
    physical.append(dict(cut, source=source, framing={'offset': offset}))
findings = []
for index, (fails, warns) in qa.reuse_checks(physical).items():
    if fails or warns:
        row = physical[index]
        findings.append({key: row[key] for key in
                         ['row', 'source', 'timeline_in', 'timeline_out']} |
                        {'fails': fails, 'warns': warns})
output.write_text(json.dumps({
    'method': 'Existing picture_qa.reuse_checks, physical footage identity including known moving archive backgrounds; no reviewed-ok waivers. Composite-ID QA remains separate.',
    'limitation': 'Does not unpack pre-rendered diagram internals. Static archive image identities remain covered by the normal cut/pool gate.',
    'failed_rows': sum(bool(row['fails']) for row in findings),
    'findings': findings, 'rows': physical,
}, indent=2) + '\n')
print(f"Physical backdrop reuse: {sum(bool(row['fails']) for row in findings)} failing rows")
