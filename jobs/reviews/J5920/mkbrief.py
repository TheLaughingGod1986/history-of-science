"""J5920: P3:07a v02 + P3:08a v02 descendant start briefs (J5912 Chief ruling, HOS PR #1093; v01 b0b89ce5 + 727acc35 REJECTED) from accepted P3:06b v02 (8133e3fb; J5905 Chief ruling, HOS PR #1091).
Full literal J5712/J5717 v03 prompts (f6866ed4) UNCHANGED, with ONLY the per-row wrapper line 1 (brief text) prepended and the
clean-background guard appended; house lines 2-3 and 5 from J5747 BRIEFS_v02 unchanged."""
import json, hashlib
H = lambda b: hashlib.sha256(b).hexdigest()
J = '/Users/benjaminoats/_desk/J5920'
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
            "floppy bow tie, brown leather satchel with visible brass compass on strap); do not copy its background or pose. Image 4 is the "
            "accepted P3:06b v02 CONTINUITY reference: it locks adult Abbott's face, messy brown hair, open off-white linen shirt exposing his "
            "LEFT neck, the upright 1840s red-upholstered wooden operating chair, and the warm wooden Ether Dome architecture; do NOT copy "
            "Morton, the ether inhaler globe, or the floor-level camera angle of Image 4. NEW ELEVATED HIGH-ANGLE CAMERA FROM THE FRONT-ROW "
            "GALLERY BALCONY LOOKING DOWN into the operating pit below: in the upper-left foreground behind a solid warm wooden gallery "
            "railing, the single Explorer boy leans forward over the rail looking down in quiet wonder as a side character (natural smaller "
            "child proportion behind the rail; satchel and visible brass compass resting cleanly behind the rail with zero baluster "
            "clipping). He HOLDS his open brass pocket watch CASE cupped in his right hand as he gently lowers it near the rail (completely "
            "blank white unlettered dial, zero numerals or hands; NEVER dangle or swing the watch vertically by its chain and NEVER create a "
            "hypnosis or pendulum pose). DOWN BELOW on the operating floor in the lower-right midground, adult 21-year-old Abbott sits "
            "peacefully ASLEEP upright in the red-upholstered chair with his EYES GENTLY CLOSED and his hand relaxing onto the red chair armrest."),
 'P3:08a': ("THREE ATTACHED IMAGES. " + STYLE + " Image 3 is the accepted P3:06b v02 CONTINUITY reference: it locks adult Abbott's face, "
            "messy brown hair, open off-white linen shirt unbuttoned to expose the LEFT side of his neck beneath the left jaw, the upright "
            "1840s red-upholstered wooden operating chair (Abbott seated on the RIGHT half of the frame facing screen-left so his LEFT neck "
            "faces the camera cleanly), and the warm wooden Ether Dome amphitheatre; do NOT copy Morton or the ether inhaler globe. CRITICAL "
            "SLEEP LOCK: adult Abbott is DEEPLY ASLEEP and completely unconscious under ether: his EYES ARE COMPLETELY CLOSED with gently shut "
            "eyelids, relaxed brows, calm peaceful sleeping face, head upright and gently relaxed against the chair back (NEVER open eyes, "
            "NEVER awake, NEVER looking at Warren; do NOT copy Abbott's awake open-eyed gaze from Image 3). Draw age-68 gaunt clean-shaven "
            "senior surgeon John Collins Warren NEW on the LEFT leaning over sleeping Abbott: thin straight grey-white hair brushed back "
            "across a high forehead, high white collar, dark cravat, dark 1840s frock coat (NO white coat, NO modern surgical apron, gloves, "
            "masks or tubing), working calmly and tastefully at the LEFT side of Abbott's neck beneath the left jaw with clean five-finger "
            "hands and no graphic gore."),
}
GUARD = {r: ("CLEAN BACKGROUND: plain warm Ether Dome wooden amphitheatre benches and dark-coated onlookers only; NO glass plant or "
             "botanical jars and NO side tables with jars. Zero readable text, letters or numbers anywhere" +
             (" (blank watch dial: the pocket watch dial is completely blank)" if r == 'P3:07a' else "") +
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
    if rid == 'P3:08a': assert 'Explorer' not in prompt and 'EYES ARE COMPLETELY CLOSED' in prompt
    else: assert 'NEVER dangle' in prompt and 'EYES GENTLY CLOSED' in prompt
    rows.append(dict(row_id=rid, version='v02', anchor_row='P3:06b', anchor_file=ANCHOR, anchor_sha256=ANCHOR_SHA, extra_refs=REFS[rid],
                     n_images=2 + len(REFS[rid]), detail_prefix=WRAP[rid].split('.')[0],
                     v02_source_sha256=r['v02_source_sha256'], v02_used_window_s=r['v02_used_window_s'], v02_timeline_s_historical=r['v02_timeline_s'],
                     prompt_v03_sha256=H(v03.encode()), replaced=[], appended=[GUARD[rid]], wrapper_line1=WRAP[rid],
                     house_lines_from='J5747 BRIEFS_v02 P3:06a full_prompt lines 2-3 and 5 (unchanged)',
                     brief=brief, brief_sha256=H(brief.encode()), full_prompt=prompt, full_prompt_sha256=H(prompt.encode())))
out = dict(job='J5920', author='claudecode (producer)', ruling='HOS jobs/reviews/J5912/CHIEF_REVIEW.md + STILL_DECISION.json (PR #1093)',
           bindings=BP, bindings_sha256=H(open(BP, 'rb').read()),
           not_authorised='P3:08b (until P3:08a independently accepted); video; retries',
           rejected_not_input='P3:07a v01 b0b89ce5, P3:08a v01 727acc35, P3:06b v01 ee1bcbd8, P3:06a v01 cc2161ec and archive pixels (warren_1855.jpg / L0018234) are not inputs', rows=rows)
open(J + '/BRIEFS_v02.json', 'w').write(json.dumps(out, indent=1) + '\n')
for x in rows: print(x['row_id'], x['full_prompt_sha256'], x['detail_prefix'], len(x['full_prompt']))
