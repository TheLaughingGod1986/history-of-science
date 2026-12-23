"""J5943: final Ether Dome descendant start P3:08b v03 (J5941 Chief FIX ruling, HOS PR #1106: wider pull-back camera breaking the Image 3/4 two-shot lock; Warren three-quarter front-left away from Abbott; Abbott looks forward; keep cleared linen compress, no "taped") from accepted P3:06b v02 (8133e3fb) + accepted P3:08a v02 (a2172c31).
Full literal J5712/J5717 v03 P3:08b prompt_v03 (a1757a7c; bindings f6866ed4) UNCHANGED, with ONLY the wrapper line 1 prepended and the
clean-background guard appended; house lines 2-3 and 5 from J5747 BRIEFS_v02 unchanged."""
import json, hashlib
H = lambda b: hashlib.sha256(b).hexdigest()
J = '/Users/benjaminoats/_desk/J5943'
BP = '/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json'
B = json.load(open(BP))
A06 = J + '/anchors/J5905_anchor_P3_06b_8133e3fb.png'; A06_SHA = '8133e3fb5440b6c8634a801ecca34603c1ea126f2940cf4ddb8edd8d2c71ed97'
A08 = J + '/anchors/J5920_anchor_P3_08a_a2172c31.png'; A08_SHA = 'a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f'
assert H(open(A06, 'rb').read()) == A06_SHA and H(open(A08, 'rb').read()) == A08_SHA
STYLE = ("Images 1 and 2 are HOUSE-STYLE references: use them for look only (the same premium Animistry-class 3D cartoon look, rounded "
         "stylised shapes, soft finished materials, warm sunlit cinematic light); do NOT copy their green plant jars, objects, people or layout.")
WRAP = ("FOUR ATTACHED IMAGES. " + STYLE + " Image 3 is the accepted P3:06b v02 CONTINUITY reference: it locks calm AWAKE adult Abbott's "
        "face with gently open eyes, messy brown hair, open off-white linen shirt, the upright 1840s red-upholstered wooden operating chair, "
        "and the warm sunlit wooden Ether Dome room; do NOT copy Morton or the ether inhaler globe. Image 4 is the accepted P3:08a v02 CONTINUITY "
        "reference: it locks elderly age-68 gaunt senior surgeon John Collins Warren (thin straight grey-white hair brushed back across a high "
        "forehead, high white collar, dark cravat, dark 1840s frock coat), matching adult Abbott, the upright red chair, and the warm wooden "
        "Ether Dome amphitheatre; do NOT copy Abbott's closed sleeping eyes or Warren leaning hunched over operating. Use Images 3 and 4 for "
        "character likeness, clothing, red chair and sunlit wooden Ether Dome room continuity ONLY: DO NOT reuse their tight face-to-face "
        "two-shot camera framing or poses. NEW WIDER PULL-BACK CAMERA ANGLE: a wider shot showing much more of the sunlit curved semicircular "
        "wooden Ether Dome amphitheatre, with packed dark-coated male doctors and medical students on the curved wooden tiers wrapping around "
        "the pit on both sides. NEW POST-OPERATION MOMENT: on the LEFT / CENTRE-LEFT beside the operating chair, age-68 John Collins Warren "
        "stands tall and straight with his BODY, SHOULDERS AND HEAD TURNED CLEARLY THREE-QUARTER FRONT-LEFT toward the viewer-left / "
        "front-left curved amphitheatre gallery, TURNING HIS SHOULDER AWAY FROM ABBOTT ON THE RIGHT, so his gaunt clean-shaven age-68 face "
        "is fully readable in three-quarter view facing screen-left / front-left (NEVER back-to-camera, NEVER near-profile facing screen-right "
        "toward Abbott). Warren's eyeline looks OUTWARD AND SLIGHTLY UPWARD toward screen-left / upper-left across the wider audience, with "
        "both hands relaxed at his sides OR one open hand raised calmly outward toward screen-left / the gallery (NEVER extending a hand or "
        "open palm screen-right toward Abbott); dark 1840s frock coat, high white collar, dark cravat; NO white coat, NO modern surgical "
        "apron, NO binaural stethoscope, NO gloves, mask or tubing. The seated dark-coated doctors and students lean forward subtly in quiet "
        "astonishment, with clean background separation behind Warren's head and collar. On the RIGHT side of the wider frame, seated "
        "UPRIGHT in the same red-upholstered wooden operating chair (NEVER a hospital bed or recliner), calm WAKING 21-year-old adult Abbott "
        "has his EYES GENTLY OPEN and a calm relieved expression, LOOKING PEACEFULLY FORWARD / SLIGHTLY OUTWARD TOWARD THE ROOM (NOT turning "
        "his head or eyes screen-left to stare into Warren's face), wearing the same open off-white linen shirt. On the LEFT lateral side of "
        "Abbott's neck beneath his left jaw, above the open shirt collar, rests a PERIOD 1846 neat small soft folded off-white woven linen "
        "cloth compress with natural cloth folds and visible woven texture, his bare front throat visible (NO modern square adhesive plaster, "
        "NO Band-Aid or island dressing, NO adhesive tape border, NO blood or gore).")
GUARD = ("CLEAN BACKGROUND: plain warm Ether Dome wooden amphitheatre benches and dark-coated male doctors and students only (NO white lab "
         "coats, NO binaural stethoscopes, NO modern blazers, NO glass plant or botanical jars and NO side tables with jars). Zero readable "
         "text, letters or numbers anywhere. Clear air everywhere: no smoke, steam, mist or vapour. NO EXPLORER character anywhere.")
REFS = [dict(slot='Image 3', role='accepted P3:06b v02 awake Abbott/red chair/Ether Dome continuity', file=A06, sha256=A06_SHA),
        dict(slot='Image 4', role='accepted P3:08a v02 Warren/Abbott/red chair/Ether Dome continuity', file=A08, sha256=A08_SHA)]
J5747 = json.load(open('/Users/benjaminoats/_desk/J5747/BRIEFS_v02.json'))['rows'][0]['full_prompt'].split('\n')
assert len(J5747) == 5 and J5747[0].startswith('THREE ATTACHED IMAGES')
for l in J5747[1:3] + [J5747[4]]: assert 'Explorer' not in l and 'EXPLORER' not in l, l
rid = 'P3:08b'
r = [x for x in B['rows'] if x['row_id'] == rid][0]
assert r['v02_source_sha256'] == '266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19' and r['v02_used_window_s'] == [0.0, 7.64]
assert r['image_inputs_at_still_call'] == ['ACCEPTED_STILL:P3:06b', 'ACCEPTED_STILL:P3:08a']
v03 = r['prompt_v03']; assert H(v03.encode()) == 'a1757a7c166b69760d7928dbb2c68f5c97e83779260639354b2ca9d052c99d3b'
brief = ' '.join((v03 + ' ' + GUARD).split())
assert ' '.join(v03.split()) in brief
for k in ['reconstruction', '21-year-old working-class Boston printer', 'clearly adult proportions', 'LEFT side of the neck', 'seated UPRIGHT',
          'red-upholstered wooden operating chair', 'Never a child, recliner or bed', 'NO glass plant', 'age 68', 'small neat white linen dressing']:
    assert k in brief, k
assert 'Explorer' not in v03 and 'Explorer' not in brief and '[EXPLORER]' not in brief and 'NO EXPLORER character anywhere' in brief  # preserved accepted no-Explorer assert is case-sensitive
prompt = '\n'.join([WRAP] + J5747[1:3] + [brief + ' Opening frame only. No readable words, numbers, letters or text anywhere.', J5747[4]])
assert 'Explorer' not in prompt and 'EYES GENTLY OPEN' in prompt and prompt.startswith('FOUR ATTACHED IMAGES.') and 'taped' not in WRAP.lower() and 'THREE-QUARTER FRONT-LEFT' in WRAP and 'DO NOT reuse their tight face-to-face two-shot' in WRAP and 'WIDER PULL-BACK' in WRAP
row = dict(row_id=rid, version='v03', replaces='P3:08b v02 da12bfc55bc9d1384cf4ea1c42c1aa55ab7a65c7072454381ab31237ac3fe871 (J5941 FIX); v01 a88a81cc3679f8f491c925956f8edf42e6445ad07fc36511bd1c7f29599206d1 (J5924 FIX)', anchor_row='P3:08a', anchor_file=A08, anchor_sha256=A08_SHA, extra_refs=REFS, n_images=4,
           detail_prefix='FOUR ATTACHED IMAGES', v02_source_sha256=r['v02_source_sha256'], v02_used_window_s=r['v02_used_window_s'],
           v02_timeline_s_historical=r['v02_timeline_s'], prompt_v03_sha256=H(v03.encode()), replaced=[], appended=[GUARD], wrapper_line1=WRAP,
           house_lines_from='J5747 BRIEFS_v02 P3:06a full_prompt lines 2-3 and 5 (unchanged)',
           brief=brief, brief_sha256=H(brief.encode()), full_prompt=prompt, full_prompt_sha256=H(prompt.encode()))
out = dict(job='J5943', author='claudecode (producer)', ruling='HOS jobs/reviews/J5941/CHIEF_REVIEW.md + STILL_DECISION.json (PR #1106, origin/main f7e424e8)',
           bindings=BP, bindings_sha256=H(open(BP, 'rb').read()), not_authorised='video; retries; any other row',
           rejected_not_input='P3:08b v02 da12bfc5 (J5941, rejected), P3:08b v01 a88a81cc (J5924, rejected), P3:07a v01 b0b89ce5, P3:08a v01 727acc35, P3:06b v01 ee1bcbd8, P3:06a v01 cc2161ec and archive pixels (warren_1855.jpg / L0018234) are not inputs', rows=[row])
open(J + '/BRIEFS_v03.json', 'w').write(json.dumps(out, indent=1) + '\n')
print(rid, row['full_prompt_sha256'], row['detail_prefix'], len(prompt))
