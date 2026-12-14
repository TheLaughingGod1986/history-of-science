"""J5898: P3:06b and P4:05a v01 descendant briefs from accepted P3:06a v02 (50162dd6). Full literal J5712/J5717 v03
text per row, with ONLY the v03 inhaler clause REPLACED by the J5747 transparent-flanged-glass-mouthpiece clause, plus
a per-row Image-3 continuity clause; per-row three-image wrapper line 1 (J5746/J5747 form)."""
import json, hashlib
H = lambda b: hashlib.sha256(b).hexdigest()
BP = '/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json'
B = json.load(open(BP))
ROWS = {x['row_id']: x for x in B['rows'] if x['row_id'] in ('P3:06b', 'P4:05a')}
assert ROWS['P3:06b']['v02_source_sha256'].startswith('4d26e560') and ROWS['P3:06b']['v02_used_window_s'] == [0.0, 7.08]
assert ROWS['P4:05a']['v02_source_sha256'].startswith('30060446') and ROWS['P4:05a']['v02_used_window_s'] == [0.0, 5.0]
ANCHOR = '/Users/benjaminoats/_desk/J5898/anchors/J5747_anchor_P3_06a_50162dd6.png'
ANCHOR_SHA = '50162dd6b97d67a3d0187291a2d09b061d82304fd1986b94eb738e282812048a'
assert H(open(ANCHOR, 'rb').read()) == ANCHOR_SHA
J5747 = json.load(open('/Users/benjaminoats/_desk/J5747/BRIEFS_v02.json'))['rows'][0]
OLD_GLOBE, NEW_GLOBE = J5747['replaced'][1]['old'], J5747['replaced'][1]['new']
assert 'TRANSPARENT FLANGED GLASS MOUTHPIECE' in NEW_GLOBE and 'SHORT DARK VALVE COLLAR' in NEW_GLOBE
HOUSE = ("THREE ATTACHED IMAGES. Images 1 and 2 are HOUSE-STYLE references: use them for look only (the same premium "
         "Animistry-class 3D cartoon look, rounded stylised shapes, soft finished materials, warm sunlit cinematic light); "
         "do not copy their objects, people or layout. ")
WRAP = {
    'P3:06b': HOUSE + ("Image 3 is a CONTINUITY reference (P3_06a_start_v02.png): it locks Morton's face, hair, chin-strap "
                       "beard and same-day costume, AND the two-necked clear glass globe with its transparent flanged glass "
                       "mouthpiece; do not copy its doorway/corridor layout, its pose or its setting."),
    'P4:05a': HOUSE + ("Image 3 is an OBJECT-CONTINUITY reference (P3_06a_start_v02.png): it locks ONLY the two-necked clear "
                       "glass globe with its transparent flanged glass mouthpiece; do not copy Morton, any people, the doorway "
                       "or the room setting."),
}
CONT = {
    'P3:06b': ("CONTINUITY REFERENCE: the third attached image is the accepted P3:06a start frame; it is the ONLY reference "
               "for Morton himself and for the globe. Keep Morton's exact face, hair, chin-strap beard and same-day costume, "
               "and the exact same two-necked clear glass globe with its transparent flanged glass mouthpiece. Abbott is NOT "
               "in that image: draw him new, exactly as described above. Do not copy its doorway, corridor, pose or layout; "
               "the operating chair scene above is new."),
    'P4:05a': ("OBJECT-CONTINUITY REFERENCE: the third attached image is the accepted P3:06a start frame; use it ONLY for the "
               "two-necked clear glass globe and its transparent flanged glass mouthpiece. No people appear except the gloved "
               "hand; do not draw Morton or any face, and do not copy the doorway, corridor or room."),
}
rows = []
for rid in ('P3:06b', 'P4:05a'):
    r = ROWS[rid]; v03 = r['prompt_v03']
    assert v03.count(OLD_GLOBE) == 1, rid
    brief = ' '.join((v03.replace(OLD_GLOBE, NEW_GLOBE) + ' ' + CONT[rid]).split())
    assert OLD_GLOBE not in brief and NEW_GLOBE in brief
    keys = {'P3:06b': ['reconstruction, not verified likeness', '21-year-old working-class Boston printer', 'clearly adult proportions',
                       'messy brown hair, clean-shaven', 'LEFT side of the neck', 'seated UPRIGHT', 'red-upholstered wooden operating chair',
                       'Never a child, recliner or bed', 'Clear air: no smoke', 'blank and unlettered', 'J5684'],
            'P4:05a': ['Daylight marble table', 'blank pamphlets and sealed blank petitions', 'gloved hand slams down a blank sheet',
                       'one single continuous composition', 'blank and unlettered']}[rid]
    for k in keys: assert k in brief, (rid, k)
    J = J5747['full_prompt'].split('\n')
    assert len(J) == 5 and J[0].startswith('THREE ATTACHED IMAGES')
    prompt = '\n'.join([WRAP[rid]] + J[1:3] + [brief + ' Opening frame only. No readable words, numbers, letters or text anywhere.', J[4]])
    rows.append(dict(row_id=rid, anchor_row='P3:06a', anchor_file=ANCHOR, anchor_sha256=ANCHOR_SHA,
                     v02_source_sha256=r['v02_source_sha256'], v02_used_window_s=r['v02_used_window_s'], v02_timeline_s_historical=r['v02_timeline_s'],
                     prompt_v03_sha256=H(v03.encode()), replaced=[dict(old=OLD_GLOBE, new=NEW_GLOBE, source='J5747 BRIEFS_v02 replaced[1]')],
                     appended=[CONT[rid]], wrapper_line1=WRAP[rid], house_lines_from='J5747 BRIEFS_v02 P3:06a full_prompt lines 2-3 and 5 (unchanged)',
                     brief=brief, brief_sha256=H(brief.encode()), full_prompt=prompt, full_prompt_sha256=H(prompt.encode())))
out = dict(job='J5898', author='claudecode (producer)', ruling='HOS jobs/reviews/J5747/CHIEF_REVIEW.md + STILL_DECISION.json (PR #1083)',
           bindings=BP, bindings_sha256=H(open(BP, 'rb').read()),
           not_authorised='P3:07a, P3:08a, P3:08b (until P3:06b independently accepted)',
           rejected_not_input='P3:06a v01 cc2161ec and archive pixels (L0018234) are not inputs', rows=rows)
open('/Users/benjaminoats/_desk/J5898/BRIEFS_v01.json', 'w').write(json.dumps(out, indent=1) + '\n')
for x in rows: print(x['row_id'], x['full_prompt_sha256']); print(x['full_prompt']); print()
