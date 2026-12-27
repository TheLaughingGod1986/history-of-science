#!/usr/bin/env python3
"""J7177 v07: one binding manifest + cue schedule v07 per the Chief ruling on J7179
(claude, 27 Dec 2026 00:44Z). Four findings only:

F04  P4:08a -> Moulton stereoview archive composite (NYPL, PD), baked credit 328.52-335.58.
F05  P4:07a -> fixed crop 1080:608:4:112 of the UNPATCHED original (delogo binding rejected).
F06  'No claimant named' card dropped (external overlay removed; held with reason).
F07  no change: P4:08b stays affe8881 (candidate for J5669). The v06 `credits` entry still
     carried the pre-F07 media sha 5961c817; it is corrected to affe8881 to match the binding.

Base: J7177_repairs_v01/OVERLAY_CUE_SCHEDULE_v06_j7177.json. Everything else copied verbatim.
"""
import hashlib, json, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDIT = HERE.parent
FILM = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
CLIPS = FILM / '04_Generated-Clips'
PLAN = EDIT / 'J5678_retime_v02' / 'PICTURE_PLAN_v06b_j5678.json'
PLAN_SHA = 'a0055f4be71aed8fffafc9694d997fee83bfc8ac0ecc1ab4405c2e077c0d147b'
V06 = EDIT / 'J7177_repairs_v01' / 'OVERLAY_CUE_SCHEDULE_v06_j7177.json'

F05_ORIG = CLIPS / 'J5668_clips_v01/P4_07a_lite8s_t01_silent.mp4'
F05_ORIG_SHA = 'd9642bf1944d86fc637d75d62148fcb442a0479b40dd102f57113b2897246e74'
F05_NEW = CLIPS / 'J7177_repairs_v07/P4_07a_lite8s_t01_crop1080x608_v07_silent.mp4'
F04_OLD = CLIPS / 'J5668_clips_v01/P4_08a_lite8s_t01_silent.mp4'
F04_OLD_SHA = '79dd1614ed926e70e105f51be79a8c23f1d4807c9e4db40b96594aec2f7e9de4'
F04_NEW = CLIPS / 'J7177_repairs_v07/P4_08a_arch_ether_monument_moulton_v07.mp4'
F04_SRC = EDIT.relative_to(EDIT.parents[2]) / 'J7179_repair_proposal_v01/sources/Ether_Monument_Moulton_NYPL_G90F337_135F.jpg'
F04_SRC_NAS = FILM / '07_Edit-Project/J7179_repair_proposal_v01/sources/Ether_Monument_Moulton_NYPL_G90F337_135F.jpg'
F04_SRC_SHA = 'e23821ab076c2e136ee8a4f8b22d0e7b63f3c55edd510bf252609a9e98acb926'
F04_CREDIT = 'Ether Monument, Boston Public Garden. John S. Moulton, c.1865-90. NYPL / Public domain'
F07_SHA = 'affe88815ce12c6ad24c9a6f405fa909717ac8b3e39abf7ab802c7345112834a'
F07_OLD_SHA = '5961c8170228c21a1149ce16714209f44718cd05a9bbfa5ed5feb617c6c5c5ad'
NAS_PREFIX = '/Volumes/data/studio-live/History Of Science/'


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def probe(p):
    s = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-count_frames', '-show_streams',
                                            '-show_format', '-of', 'json', str(p)]))
    v = [x for x in s['streams'] if x['codec_type'] == 'video']
    return {'width': v[0]['width'], 'height': v[0]['height'], 'fps_raw': v[0]['r_frame_rate'],
            'frames': int(v[0]['nb_read_frames']), 'duration_s': round(float(s['format']['duration']), 3),
            'audio_streams': sum(x['codec_type'] == 'audio' for x in s['streams']),
            'bytes': int(s['format']['size'])}


def main():
    assert sha(PLAN) == PLAN_SHA
    assert sha(F05_ORIG) == F05_ORIG_SHA and sha(F04_OLD) == F04_OLD_SHA and sha(F04_SRC_NAS) == F04_SRC_SHA
    plan = {r['row_id']: r for r in json.loads(PLAN.read_text())['rows']}
    r07a, r08a = plan['P4:07a'], plan['P4:08a']
    assert (r07a['in_s'], r07a['out_s']) == (319.98, 325.33)
    assert (r08a['in_s'], r08a['out_s']) == (328.52, 335.58)
    f05, f04 = probe(F05_NEW), probe(F04_NEW)
    assert f05['frames'] == 192 and f05['fps_raw'] == '24/1' and f05['audio_streams'] == 0
    assert (f05['width'], f05['height']) == (1920, 1080)
    assert f04['frames'] == 212 and f04['fps_raw'] == '30/1' and f04['audio_streams'] == 0
    f05_sha, f04_sha = sha(F05_NEW), sha(F04_NEW)

    d = json.loads(V06.read_text())
    d.update(job='J7177', version='v07_j7177', supersedes='J7177_repairs_v01/OVERLAY_CUE_SCHEDULE_v06_j7177.json')
    dropped = 0
    for key in ('external_overlays', 'unified_timeline'):
        before = len(d[key])
        d[key] = [e for e in d[key] if e.get('text') != 'No claimant named']
        dropped += before - len(d[key])
    assert dropped == 2, dropped
    d['held'].append({'row_id': 'P4:09a', 'kind': 'fact', 'planned_text': 'No claimant named', 'status': 'held',
                      'reason': 'J7177 F06, Chief ruling on J7179 (27 Dec 00:44Z): dropped. The VO says it, and the '
                                'readable span before the 346.28 cut is 0.56 s, too short to read.'})
    credit_cue = {'layer': 'baked_credit', 'render_path': 'burned_in_media', 'row_id': 'P4:08a',
                  'actual_row_id': 'P4:08a', 'kind': 'archive_credit', 'text': F04_CREDIT,
                  'in_s': 328.52, 'out_s': 335.58, 'source_manifest': 'J7177_repairs_v07/BINDING_MANIFEST_v07.json',
                  'media_path': str(F04_NEW), 'media_sha256': f04_sha, 'old_in_s': 342.44, 'old_out_s': 349.5}
    d['baked_intervals'].append(dict(credit_cue))
    d['unified_timeline'].append(dict(credit_cue))
    d['credits'].append({'row_id': 'P4:08a', 'kind': 'archive_credit', 'text': F04_CREDIT,
                         'intervals_s': [[328.52, 335.58]], 'in_s': 328.52, 'out_s': 335.58,
                         'source_asset': 'archive_P4_08a_ether_monument_moulton',
                         'page_url': 'https://commons.wikimedia.org/wiki/File:Ether_Monument,_Boston_Public_Garden,_by_Moulton,_John_S.,_b._1820_or_1.jpg',
                         'licence': 'PD-Scan / PD-US (NYPL Robert N. Dennis collection, digital ID G90F337_135F)',
                         'status': 'baked_on_screen', 'render_path': 'burned_in_media',
                         'source_manifest': 'J7177_repairs_v07/BINDING_MANIFEST_v07.json', 'media_sha256': f04_sha,
                         'old_in_s': 342.44, 'old_out_s': 349.5})
    fixed = 0
    for e in d['credits']:
        if e.get('row_id') == 'P4:08b_arch_ether_monument' and e.get('media_sha256') == F07_OLD_SHA:
            e['previous_media_sha256'] = F07_OLD_SHA
            e['media_sha256'] = F07_SHA
            e['source_manifest'] = 'J7177_repairs_v01/REPAIR_MANIFEST_v01.json'
            fixed += 1
    assert fixed == 1
    for key in ('baked_intervals', 'unified_timeline', 'external_overlays'):
        d[key].sort(key=lambda e: e['in_s'])
        tl = d[key]
        ov = [(a['text'], b['text']) for a, b in zip(tl, tl[1:]) if b['in_s'] < a['out_s'] - 1e-9]
        assert not ov, (key, ov)
    tl = d['unified_timeline']
    assert not any(e['in_s'] < 5.0 and e['kind'] in ('label', 'spoken_label') for e in tl if 'kind' in e)
    d['checks'].pop('j7177_f06_card_s', None)
    d['checks'].pop('j7177_f06_ends_before_cut', None)
    d['checks'].update(unified_overlaps=0, external_overlaps=0, baked_overlaps=0,
                       j7177_v07_f06_card_dropped=True, j7177_v07_f04_moulton_credit_on_screen=True,
                       j7177_f07_label_clear_of_mat=True, unified_events=len(tl),
                       external_overlay_count=len(d['external_overlays']))
    (HERE / 'OVERLAY_CUE_SCHEDULE_v07_j7177.json').write_text(json.dumps(d, indent=2, ensure_ascii=False) + '\n')

    rel = lambda p: str(p).replace(NAS_PREFIX, '')
    man = {
        'job': 'J7177', 'version': 'v07', 'producer': 'claudecode', 'self_accepted': False,
        'ruling': 'Chief (claude) on J7179, HOS PR #1350, 27 Dec 2026 00:44Z: F04 Moulton, F05 fixed crop, F06 drop card, F07 no change. F01-F03 not authorised here.',
        'review_ref': 'J5669 / HOS PR #1348 (2625b9b8)', 'spend_gbp': 0, 'generation_credits': 0, 'generation': 'none',
        'perception': 'still frames and tool measurements only; no motion or audio review claimed',
        'base_plan': {'path': 'J5678_retime_v02/PICTURE_PLAN_v06b_j5678.json', 'sha256': PLAN_SHA, 'changed': False},
        'unchanged': 'row order, in/out, durations, delta -13.92, both WAVs (original + derivative), 5/8/15/25/45 milestones, every other row binding, originals on the NAS',
        'cue_schedule': {'path': 'J7177_repairs_v07/OVERLAY_CUE_SCHEDULE_v07_j7177.json',
                         'supersedes': 'J7177_repairs_v01/OVERLAY_CUE_SCHEDULE_v06_j7177.json'},
        'bindings': [
            {'finding': 'F04', 'row_id': 'P4:08a', 'timeline_s': [328.52, 335.58], 'source_window_s': [0.0, 7.06],
             'old_path': rel(F04_OLD), 'old_sha256': F04_OLD_SHA,
             'new_path': rel(F04_NEW), 'new_sha256': f04_sha, **{'probe': f04},
             'source': {'path': rel(F04_SRC_NAS), 'sha256': F04_SRC_SHA, 'commons_sha1': '3a8bf400342a7cdc1a8355312e24b4f8ddb0b3e3',
                        'title': 'File:Ether_Monument,_Boston_Public_Garden,_by_Moulton,_John_S.,_b._1820_or_1.jpg',
                        'creator': 'John S. Moulton (b. 1820 or 1821), c.1865-1890', 'holder': 'NYPL, Robert N. Dennis collection, G90F337_135F, b11707576',
                        'licence': 'PD-Scan / PD-US; attribution not required, credited anyway',
                        'api_record': 'J7179_repair_proposal_v01/F04_moulton_commons_api_2026-12-26.json'},
             'renderer': 'J7177_repairs_v07/render_f04_moulton_v07.py',
             'recipe': 'left stereo panel crop=1063:1143:262:92; float view window 1063x1052 (92% of panel height) tilting top 0 -> 90.66 px over 7.06 s, scaled 0.8555 (downscale) to 909x900 on the v08 mat at (505,48); whole monument (group top to granite basin) inside the window on every frame; credit baked bottom-left for the whole row; no label (MONUMENT stays in P4:08b)',
             'no_freeze_stretch': '212 distinct frames at 30 fps = 7.0667 s; window used [0, 7.06)'},
            {'finding': 'F05', 'row_id': 'P4:07a', 'timeline_s': [319.98, 325.33], 'source_window_s': [0.0, 5.35],
             'old_path': rel(F05_ORIG), 'old_sha256': F05_ORIG_SHA,
             'new_path': rel(F05_NEW), 'new_sha256': f05_sha, **{'probe': f05},
             'derived_from': 'the unpatched original above (same take, same provenance); delogo binding 1a4f0159...31fd is REJECTED and not used',
             'edit': 'ffmpeg crop=1080:608:4:112, scale=1920:1080 lanczos (x1.778 from source pixels; x1.185 more than the plain 1280->1920 upscale, under the 1.68 limit), libx264 crf 12, all 192 frames, no audio; no temporal edit, fill, freeze, stretch, blur or inpaint',
             'crop_right_edge_x': 1084, 'spot_native_xy': 'x 1090-1104, y 611-623 on f128 (outside the crop)'},
            {'finding': 'F07', 'row_id': 'P4:08b_arch_ether_monument', 'change': 'none', 'binding_sha256': F07_SHA,
             'status': 'candidate for J5669 (unchanged from PR #1349)'},
        ],
        'cue_changes': [
            {'finding': 'F06', 'text': 'No claimant named', 'row_id': 'P4:09a', 'action': 'dropped (external overlay removed, added to held with reason)'},
            {'finding': 'F04', 'text': F04_CREDIT, 'row_id': 'P4:08a', 'action': 'baked archive credit added 328.52-335.58'},
            {'finding': 'F07', 'action': 'credits[] entry for P4:08b media_sha256 corrected 5961c817 -> affe8881 to match the PR #1349 binding (times unchanged)'},
        ],
        'still_open': {'F01': 'parked: needs Flow remint, Chief rules separately', 'F02': 'parked: same',
                       'F03': 'parked: same'},
    }
    (HERE / 'BINDING_MANIFEST_v07.json').write_text(json.dumps(man, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({'f04': f04_sha, 'f05': f05_sha, 'events': len(tl), 'dropped': dropped}))


if __name__ == '__main__':
    main()
