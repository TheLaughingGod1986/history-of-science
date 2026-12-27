#!/usr/bin/env python3
"""J7177: derive OVERLAY_CUE_SCHEDULE_v06_j7177.json from J5678 v05.

F06: 'No claimant named' keeps in_s 345.10 (reveal rule: not before its last anchor
word) and now ends at 346.26, before the 346.28 cut to P4:09b (was 347.10).
F07: P4:08b MONUMENT baked media replaced by the J7177 label-clear render; label and
credit times are unchanged. Everything else is copied verbatim.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / 'J5678_retime_v02' / 'OVERLAY_CUE_SCHEDULE_v05_j5678.json'
NAS = '/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips/J7177_repairs_v01/'
OLD_MON_SHA = '5961c8170228c21a1149ce16714209f44718cd05a9bbfa5ed5feb617c6c5c5ad'
NEW_MON = {'media_path': NAS + 'P4_08b_arch_ether_monument_labelfix_v01.mp4',
           'media_sha256': 'affe88815ce12c6ad24c9a6f405fa909717ac8b3e39abf7ab802c7345112834a',
           'source_manifest': 'J7177_repairs_v01/REPAIR_MANIFEST_v01.json'}
CUT = 346.28
NEW_OUT = 346.26


def main():
    d = json.loads(SRC.read_text())
    d.update(job='J7177', version='v06_j7177', supersedes='OVERLAY_CUE_SCHEDULE_v05_j5678.json')
    hits = {'f06': 0, 'f07': 0}
    for key in ('external_overlays', 'baked_intervals', 'unified_timeline'):
        for e in d[key]:
            if e.get('text') == 'No claimant named':
                assert e['in_s'] == 345.1 and e['out_s'] == 347.1
                e['previous_out_s'] = e['out_s']
                e['out_s'] = NEW_OUT
                e['note'] = e['note'] + ' J7177 F06: ends before the 346.28 cut to P4:09b.'
                hits['f06'] += 1
            if e.get('media_sha256') == OLD_MON_SHA:
                e['previous_media_sha256'] = OLD_MON_SHA
                e.update(NEW_MON)
                hits['f07'] += 1
    assert hits['f06'] == 2, hits   # external_overlays + unified_timeline
    assert hits['f07'] >= 2, hits
    tl = sorted(d['unified_timeline'], key=lambda e: e['in_s'])
    overlaps = [(a['text'], b['text']) for a, b in zip(tl, tl[1:]) if b['in_s'] < a['out_s'] - 1e-9]
    assert not overlaps, overlaps
    card = next(e for e in tl if e.get('text') == 'No claimant named')
    assert card['out_s'] <= CUT and card['in_s'] >= 345.1
    d['checks'].update(unified_overlaps=0, j7177_f06_card_s=round(card['out_s'] - card['in_s'], 2),
                       j7177_f06_ends_before_cut=True, j7177_f07_label_clear_of_mat=True)
    out = HERE / 'OVERLAY_CUE_SCHEDULE_v06_j7177.json'
    out.write_text(json.dumps(d, indent=2) + '\n')
    print(out.name, hits, 'card', card['in_s'], card['out_s'], 'overlaps 0')


if __name__ == '__main__':
    main()
