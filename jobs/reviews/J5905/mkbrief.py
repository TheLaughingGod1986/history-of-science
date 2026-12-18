"""J5905: P3:06b v02 corrective start brief. Full literal J5712/J5717 v03 P3:06b text with ONLY (a) the opening staging
clause and (b) the v03 inhaler clause REPLACED per the J5898 Chief split ruling (HOS PR #1087), plus the Image-3
continuity clause and clean-background guard appended; three-image wrapper line 1 per the ruling."""
import json, hashlib
H = lambda b: hashlib.sha256(b).hexdigest()
BP = '/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json'
B = json.load(open(BP))
r = [x for x in B['rows'] if x['row_id'] == 'P3:06b'][0]
assert r['v02_source_sha256'].startswith('4d26e560') and r['v02_used_window_s'] == [0.0, 7.08]
ANCHOR = '/Users/benjaminoats/_desk/J5905/anchors/J5747_anchor_P3_06a_50162dd6.png'
ANCHOR_SHA = '50162dd6b97d67a3d0187291a2d09b061d82304fd1986b94eb738e282812048a'
assert H(open(ANCHOR, 'rb').read()) == ANCHOR_SHA
OLD_STAGE = ("Abbott seated upright in the operating chair, collar open at the left neck; Morton holds the same two-necked globe "
             "and places its lateral valved glass mouthpiece to Abbott's lips.")
NEW_STAGE = ("STAGING LOCK, LEFT TO RIGHT: Morton stands on the LEFT half of the frame, leaning gently to the right, holding the "
             "two-necked clear glass globe in both hands with its lateral mouthpiece neck pointing SCREEN-RIGHT (the same left-to-right "
             "orientation as in the third attached image). Adult Edward Gilbert Abbott sits UPRIGHT on the RIGHT half of the frame in the "
             "1840s red-upholstered wooden operating chair, turned in three-quarter view facing SCREEN-LEFT toward Morton, so that Abbott's "
             "LEFT cheek, LEFT ear and the LEFT side of his neck beneath his left jaw are clearly exposed to the camera through his open "
             "off-white linen shirt collar, as Morton places the transparent flanged glass mouthpiece to Abbott's lips.")
J5747 = json.load(open('/Users/benjaminoats/_desk/J5747/BRIEFS_v02.json'))['rows'][0]
OLD_GLOBE = J5747['replaced'][1]['old']
NEW_GLOBE = ("Morton's ether inhaler per Wellcome L0018234 geometry (c.1945 replica of the 1846 device; J5667 v02 SRC-26): a small "
             "hand-held CLEAR GLASS globe with EXACTLY TWO NECKS ONLY. Neck 1: one short vertical open air-inlet glass neck on TOP of the "
             "globe. Neck 2: one lateral glass neck pointing SCREEN-RIGHT toward Abbott's lips, ending in a SHORT DARK VALVE COLLAR (a narrow "
             "dark band), and then, as a SEPARATE piece extending beyond that collar, a visibly TRANSPARENT FLANGED GLASS MOUTHPIECE: clear "
             "see-through glass with a flared lip, catching highlights like the globe; NOT dark, NOT opaque, NOT a trumpet or horn. The "
             "back-left curved glass wall of the globe is completely smooth, round, unbroken clear glass: STRICTLY NO third neck, NO extra "
             "spout or opening on the left, back or side. Inside the globe: natural porous sea sponges resting in a shallow pool of clear "
             "colourless liquid at the base; nothing white or cloudy inside, no hose, no tube, no ring stand.")
CONT = ("CONTINUITY REFERENCE: the third attached image is the accepted P3:06a start frame; it is the ONLY reference for Morton "
        "himself and for the globe. Keep Morton's exact face, hair, bare upper lip, chin-strap beard and same-day dark frock coat and "
        "bow cravat, and the exact same two-necked clear glass globe with its transparent flanged glass mouthpiece, held with the "
        "mouthpiece pointing screen-right as in that image. Abbott is NOT in that image: draw him new, exactly as described above. Do "
        "not copy its doorway, corridor, pose or layout; the operating chair scene above is new. BACKGROUND: plain warm Ether Dome "
        "wooden amphitheatre benches and dark-coated onlookers only; NO glass plant or botanical jars, and no side tables with jars.")
WRAP = ("THREE ATTACHED IMAGES. Images 1 and 2 are HOUSE-STYLE references: use them for look only (the same premium "
        "Animistry-class 3D cartoon look, rounded stylised shapes, soft finished materials, warm sunlit cinematic light); "
        "do not copy their green plant jars, objects, people or layout. Image 3 is a CONTINUITY reference (P3_06a_start_v02.png): "
        "it locks Morton's face, hair, bare upper lip and chin-strap beard, his same-day dark frock coat and bow cravat, AND the "
        "two-necked clear glass globe with its transparent flanged glass mouthpiece; do not copy its doorway/corridor, its pose or its setting.")
v03 = r['prompt_v03']
assert v03.count(OLD_STAGE) == 1 and v03.count(OLD_GLOBE) == 1
brief = ' '.join((v03.replace(OLD_STAGE, NEW_STAGE).replace(OLD_GLOBE, NEW_GLOBE) + ' ' + CONT).split())
assert OLD_STAGE not in brief and OLD_GLOBE not in brief and NEW_STAGE in brief and NEW_GLOBE in brief
for k in ['reconstruction, not verified likeness', 'age 27', 'BARE upper lip', '21-year-old working-class Boston printer', 'clearly adult proportions',
          'messy brown hair, clean-shaven', 'LEFT side of the neck', 'seated UPRIGHT', 'red-upholstered wooden operating chair',
          'Never a child, recliner or bed', 'Clear air: no smoke', 'blank and unlettered', 'J5684', 'EXACTLY TWO NECKS ONLY', 'NO glass plant']:
    assert k in brief, k
J = J5747['full_prompt'].split('\n')
assert len(J) == 5 and J[0].startswith('THREE ATTACHED IMAGES')
prompt = '\n'.join([WRAP] + J[1:3] + [brief + ' Opening frame only. No readable words, numbers, letters or text anywhere.', J[4]])
row = dict(row_id='P3:06b', version='v02', anchor_row='P3:06a', anchor_file=ANCHOR, anchor_sha256=ANCHOR_SHA,
           v02_source_sha256=r['v02_source_sha256'], v02_used_window_s=r['v02_used_window_s'], v02_timeline_s_historical=r['v02_timeline_s'],
           prompt_v03_sha256=H(v03.encode()),
           replaced=[dict(old=OLD_STAGE, new=NEW_STAGE, source='J5898 Chief split ruling: unified left-to-right staging lock'),
                     dict(old=OLD_GLOBE, new=NEW_GLOBE, source='J5898 Chief split ruling: strict two-neck globe lock (J5747 wording + smooth-back-wall guard)')],
           appended=[CONT], wrapper_line1=WRAP, house_lines_from='J5747 BRIEFS_v02 P3:06a full_prompt lines 2-3 and 5 (unchanged)',
           brief=brief, brief_sha256=H(brief.encode()), full_prompt=prompt, full_prompt_sha256=H(prompt.encode()))
out = dict(job='J5905', author='claudecode (producer)', ruling='HOS jobs/reviews/J5898/CHIEF_REVIEW.md + STILL_DECISION.json (PR #1087)',
           bindings=BP, bindings_sha256=H(open(BP, 'rb').read()),
           not_authorised='P3:07a, P3:08a, P3:08b (until P3:06b v02 independently accepted)',
           rejected_not_input='P3:06b v01 ee1bcbd8, P3:06a v01 cc2161ec and archive pixels (L0018234) are not inputs', rows=[row])
open('/Users/benjaminoats/_desk/J5905/BRIEFS_v01.json', 'w').write(json.dumps(out, indent=1) + '\n')
print(row['full_prompt_sha256']); print(prompt)
