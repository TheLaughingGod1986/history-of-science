"""J5912: P3:07a + P3:08a descendant start briefs from accepted P3:06b v02 (8133e3fb; J5905 Chief ruling, HOS PR #1091).
Full literal J5712/J5717 v03 prompts (f6866ed4) UNCHANGED, with ONLY the per-row wrapper line 1 (brief text) prepended and the
clean-background guard appended; house lines 2-3 and 5 from J5747 BRIEFS_v02 unchanged."""
import json, hashlib
H = lambda b: hashlib.sha256(b).hexdigest()
J = '/Users/benjaminoats/_desk/J5912'
BP = '/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json'
B = json.load(open(BP))
ANCHOR = J + '/anchors/J5905_anchor_P3_06b_8133e3fb.png'
ANCHOR_SHA = '8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97'
EXPL = J + '/anchors/hos-explorer-reference-v01.jpg'
EXPL_SHA = '24659dc1d761e9371de9411ca8b56cd5ad3e2587674a8cbdf66a3b84e451476d'
assert H(open(ANCHOR, 'rb').read()) == ANCHOR_SHA and H(open(EXPL, 'rb').read()) == EXPL_SHA
STYLE = ("Images 1 and 2 are HOUSE-STYLE references: use them for look only (the same premium Animistry-class 3D cartoon look, rounded "
         "stylised shapes, soft finished materials, warm sunlit cinematic light); do NOT copy their green plant jars, objects, people or layout.")
WRAP = {
 'P3:07a': ("FOUR ATTACHED IMAGES. " + STYLE + " Image 3 is the EXPLORER CHARACTER REFERENCE: it locks the exact Explorer boy (messy wavy "
            "brown hair, round thin gold wire-rim glasses, teal-blue long overcoat with gold atom pin, tan waistcoat, white shirt, dark brown "
            "floppy bow tie, brown satchel with brass compass); do not copy its background or pose. Image 4 is the accepted P3:06b v02 "
            "CONTINUITY reference: it locks adult Abbott's face, messy brown hair, open off-white linen shirt exposing his LEFT neck, the "
            "upright 1840s red-upholstered wooden operating chair, and the warm wooden Ether Dome tiers; do NOT copy Morton, the ether "
            "inhaler globe, or the inhalation pose. Abbott is peacefully asleep upright with his hand relaxing on the chair armrest below, "
            "while the single Explorer leans on the front-row gallery rail lowering an open brass pocket watch with a completely blank "
            "unlettered dial and zero numerals."),
 'P3:08a': ("THREE ATTACHED IMAGES. " + STYLE + " Image 3 is the accepted P3:06b v02 CONTINUITY reference: it locks adult Abbott's face, "
            "messy brown hair, open off-white linen shirt unbuttoned to expose the LEFT side of his neck beneath the left jaw, the upright "
            "1840s red-upholstered wooden operating chair (Abbott seated on the RIGHT half of the frame facing screen-left so his LEFT neck "
            "faces the camera cleanly), and the warm wooden Ether Dome amphitheatre; do NOT copy Morton or the ether inhaler globe. Draw "
            "age-68 gaunt clean-shaven senior surgeon John Collins Warren NEW on the LEFT, leaning over Abbott: thin straight grey-white hair "
            "across a high forehead, high white collar, dark cravat, dark 1840s frock coat; NO white coat, NO modern surgical apron, gloves, "
            "masks or tubing; working calmly and tastefully at the LEFT side of Abbott's neck beneath the left jaw with no graphic gore."),
}
GUARD = {r: ("CLEAN BACKGROUND: plain warm Ether Dome wooden amphitheatre benches and dark-coated onlookers only; NO glass plant or "
             "botanical jars and NO side tables with jars. Zero readable text, letters or numbers anywhere" +
             (" (the pocket watch dial is completely blank)" if r == 'P3:07a' else "") +
             ". Clear air everywhere: no smoke, steam, mist or vapour.") for r in WRAP}
REFS = {'P3:07a': [dict(slot='Image 3', role='Explorer identity lock', file=EXPL, sha256=EXPL_SHA),
                   dict(slot='Image 4', role='accepted P3:06b v02 Abbott/chair/Ether Dome continuity', file=ANCHOR, sha256=ANCHOR_SHA)],
        'P3:08a': [dict(slot='Image 3', role='accepted P3:06b v02 Abbott/chair/Ether Dome continuity', file=ANCHOR, sha256=ANCHOR_SHA)]}
J5747 = json.load(open('/Users/benjaminoats/_desk/J5747/BRIEFS_v02.json'))['rows'][0]['full_prompt'].split('\n')
assert len(J5747) == 5 and J5747[0].startswith('THREE ATTACHED IMAGES')
rows = []
for rid, srcsha in (('P3:07a', '444af052'), ('P3:08a', '91d9e006')):
    r = [x for x in B['rows'] if x['row_id'] == rid][0]
    assert r['v02_source_sha256'].startswith(srcsha)
    v03 = r['prompt_v03']
    brief = ' '.join((v03 + ' ' + GUARD[rid]).split())
    assert ' '.join(v03.split()) in brief  # literal v03 unchanged
    for k in ['reconstruction', '21-year-old working-class Boston printer', 'clearly adult proportions', 'LEFT side of the neck',
              'seated UPRIGHT', 'red-upholstered wooden operating chair', 'Never a child, recliner or bed', 'NO glass plant']:
        assert k in brief, (rid, k)
    if rid == 'P3:07a': assert 'Explorer' in brief and 'blank dial' in brief and 'Warren' not in brief
    else: assert 'Explorer' not in brief and 'EXPLORER' not in brief and 'age 68' in brief and 'Morton' not in v03
    prompt = '\n'.join([WRAP[rid]] + J5747[1:3] + [brief + ' Opening frame only. No readable words, numbers, letters or text anywhere.', J5747[4]])
    if rid == 'P3:08a': assert 'Explorer' not in prompt
    rows.append(dict(row_id=rid, version='v01', anchor_row='P3:06b', anchor_file=ANCHOR, anchor_sha256=ANCHOR_SHA, extra_refs=REFS[rid],
                     n_images=2 + len(REFS[rid]), detail_prefix=WRAP[rid].split('.')[0],
                     v02_source_sha256=r['v02_source_sha256'], v02_used_window_s=r['v02_used_window_s'], v02_timeline_s_historical=r['v02_timeline_s'],
                     prompt_v03_sha256=H(v03.encode()), replaced=[], appended=[GUARD[rid]], wrapper_line1=WRAP[rid],
                     house_lines_from='J5747 BRIEFS_v02 P3:06a full_prompt lines 2-3 and 5 (unchanged)',
                     brief=brief, brief_sha256=H(brief.encode()), full_prompt=prompt, full_prompt_sha256=H(prompt.encode())))
out = dict(job='J5912', author='claudecode (producer)', ruling='HOS jobs/reviews/J5905/CHIEF_REVIEW.md + STILL_DECISION.json (PR #1091)',
           bindings=BP, bindings_sha256=H(open(BP, 'rb').read()),
           not_authorised='P3:08b (until P3:08a independently accepted); video; retries',
           rejected_not_input='P3:06b v01 ee1bcbd8, P3:06a v01 cc2161ec and archive pixels (warren_1855.jpg / L0018234) are not inputs', rows=rows)
open(J + '/BRIEFS_v01.json', 'w').write(json.dumps(out, indent=1) + '\n')
for x in rows: print(x['row_id'], x['full_prompt_sha256'], x['detail_prefix'], len(x['full_prompt']))
