#!/usr/bin/env python3
"""J5946: PROMPTS_v05.json for HOS 011 P3:08b v05 ONLY (J5945 Chief FIX ruling, gemini, HOS PR #1110).
Guide-assisted 4-chip row: 1-2 house style, 3 accepted P3:08a v02 (continuity only), 4 clean pure-PIL guide.
prompt_v03 (a1757a7c) from BINDINGS_v03_f6866ed.json + the J5945 GUARD = brief 36833657 unchanged; J5737 suffix
(15a9bea3) and guided_style_lock (f64f0247) asserted verbatim. The guided lock names THREE images with the guide as
Image 3; v05 has FOUR, so the sent wrapper is the lock with ONLY: 'THREE'->'FOUR', guide 'image 3'->'image 4', and one
inserted Image-3 continuity sentence. The script proves the reverse substitution returns the f64f0247 bytes exactly."""
import hashlib, json, sys
from pathlib import Path
H = lambda b: hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()
J = Path('/Users/benjaminoats/_desk/J5946')
BP = '/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json'
B = json.load(open(BP))
r = [x for x in B['rows'] if x['row_id'] == 'P3:08b'][0]
assert r['v02_source_sha256'] == '266c67e073d69c3bfb35e4d108d3dccb99c5c438304cf62d5bb5449cbc6f0c19' and r['v02_used_window_s'] == [0.0, 7.64]
V03 = r['prompt_v03']; assert H(V03) == 'a1757a7c166b69760d7928dbb2c68f5c97e83779260639354b2ca9d052c99d3b'

# verbatim constants (J5932 mkprompts_v05.py / J5945 mkbrief.py)
LANDSCAPE = "LANDSCAPE 16:9 wide single still frame, the opening frame of a shot."
LOOK = "History of Science locked look: premium Animistry-class 3D cartoon, finished materials, warm cinematic period light."
CORE_TAIL = " Opening frame only. No readable words, numbers, letters or text anywhere."
HARD_REJECT = ("HARD REJECT: photoreal photo, live-action, flat 2D, letterbox bars, watermark, text, "
               "captions, signs, UI, logos, Orbit orange robot, DNA helix.")
CHIEF_SUFFIX = ("The supplied schematic specifies placement and contact only. Rebuild every shape as a finished premium "
                "3D cartoon scene in the supplied house style. Do not reproduce schematic lines, red or blue markings, "
                "circles, axes, borders, stick figures or flat diagram fills.")
GUIDED_STYLE_LOCK = (
    "THREE ATTACHED IMAGES. Images 1 and 2 are house-style references only: match their premium Animistry-class "
    "3D cartoon look, rounded stylised shapes, soft finished materials and warm sunlit cinematic light. "
    "Use images 1 and 2 for look only; do not copy their objects or layout. "
    "Image 3 is NOT a style reference: it is the placement, shape and contact schematic for this shot. "
    "Follow image 3 for where each object sits, its outline shape, its proportions and which parts touch; "
    "do not take any colour, line or drawing style from image 3.")
GUARD = ("CLEAN BACKGROUND: plain warm Ether Dome wooden amphitheatre benches and dark-coated male doctors and students only (NO white lab "
         "coats, NO binaural stethoscopes, NO modern blazers, NO glass plant or botanical jars and NO side tables with jars). Zero readable "
         "text, letters or numbers anywhere. Clear air everywhere: no smoke, steam, mist or vapour. NO EXPLORER character anywhere.")
assert H(GUIDED_STYLE_LOCK) == 'f64f02477a120542c7bf01921ad8f593dea793aca5989baf3903fc76697ab929'
assert H(CHIEF_SUFFIX) == '15a9bea35fdcd02d7881ca65fb38ba2c068b40139cb7fe9c04743675facf23f6'

IMG3 = ("Image 3 is the accepted P3:08a v02 CONTINUITY reference only: copy from it the likeness of elderly age-68 gaunt "
        "senior surgeon John Collins Warren (thin straight grey-white hair brushed back across a high forehead, high white collar, "
        "dark cravat, dark 1840s frock coat) and of adult Abbott (messy brown hair, open off-white linen shirt), the upright 1840s "
        "red-upholstered wooden operating chair, and the warm sunlit wooden Ether Dome materials; do NOT copy its layout, camera, "
        "poses or left-right positions, Abbott's closed sleeping eyes, or Warren leaning hunched over operating: in this shot "
        "Abbott's eyes are gently OPEN, calm and awake. ")
ANCHOR = "Use images 1 and 2 for look only; do not copy their objects or layout. "
LOCK4 = (GUIDED_STYLE_LOCK.replace("THREE ATTACHED IMAGES.", "FOUR ATTACHED IMAGES.")
         .replace("Image 3 is NOT a style reference", "Image 4 is NOT a style reference")
         .replace("Follow image 3 for", "Follow image 4 for").replace("drawing style from image 3.", "drawing style from image 4.")
         .replace(ANCHOR, ANCHOR + IMG3))
back = (LOCK4.replace(IMG3, "").replace("FOUR ATTACHED IMAGES.", "THREE ATTACHED IMAGES.").replace("Image 4 is NOT", "Image 3 is NOT")
        .replace("Follow image 4 for", "Follow image 3 for").replace("drawing style from image 4.", "drawing style from image 3."))
assert H(back) == H(GUIDED_STYLE_LOCK), "4-image lock is not a pure substitution of f64f0247"

BLOCK = (
 "CAMERA AND BLOCKING (follow image 4): medium-wide shot from INSIDE the sunlit curved wooden Ether Dome amphitheatre, the camera "
 "sitting among the gallery: the curved semicircular wooden tiers wrap behind both men and sweep down both sides toward the camera, "
 "with a near tier of seated spectators at the lower-left corner beside the camera; tall arched mullioned sunlit windows and a warm "
 "dome skylight glow above. LEFT OF CENTRE (about 0.20 to 0.44 of the frame width), age-68 John Collins Warren stands tall and upright, "
 "his right shoulder turned away from Abbott, his body and gaunt clean-shaven face turned clearly THREE-QUARTER FRONT-LEFT toward the "
 "camera and the gallery on the viewer's left. The camera sees his FRONT: dark frock-coat lapels framing a crisp white shirt front, high "
 "white collar and a dark cravat or bow tie at the centre of his chest, the front coat buttons, and his fully readable face with nose and "
 "eyes turned toward the viewer's left (NEVER back-to-camera, NEVER the back seam or rear tail buttons of his coat, NEVER strict profile). "
 "His chin and lower jaw are strictly CLEAN-SHAVEN: at most short trimmed sideburns beside the ears, zero chin beard, zero white stubble. "
 "His right arm opens calmly outward and slightly down toward the gallery on the viewer's left, palm open; his left hand rests calmly at "
 "his own lapel. Between Warren and Abbott (about 0.45 to 0.58 of the frame width) is a clean open vertical gap: no arm, hand or "
 "gesture crosses it toward Abbott, and the two men do not look at each other. RIGHT MIDGROUND (about 0.60 to 0.85 of the frame width), "
 "calm WAKING 21-year-old adult Abbott sits UPRIGHT in the red-upholstered wooden operating chair (never a bed or recliner), body and "
 "head angled gently THREE-QUARTER FRONT-LEFT, eyes gently OPEN and calm, gazing peacefully forward and slightly downward toward the "
 "room, NOT up or across at Warren. Because Abbott faces gently front-left, his anatomical LEFT lateral neck (the side of his neck on "
 "the viewer's right) faces the camera: there, tucked low below his left jaw and clearly separate from his open pale V-neck linen "
 "shirt collar, rests ONE small, compact, low, neatly folded off-white woven linen cloth compress with soft folds, leaving his bare "
 "front throat clearly exposed (NO tall stiff collar strip, NO band or wrap around the front of the throat, NO modern adhesive plaster, "
 "NO blood). The gallery on every tier is strictly 100% ADULT MALE 1846 Boston physicians, surgeons and medical students: broad-shouldered "
 "men in dark period frock coats, vests, white collars and dark cravats or bow ties; NO women, NO female hairstyles, buns or shawls, "
 "NO children or young boys anywhere.")
LINE1 = LOCK4 + " " + BLOCK
brief = ' '.join((V03 + ' ' + GUARD).split())
assert H(brief) == '36833657525d6bb10270817860df4c8e81bcf63ea295ec1b881b1524fcb37b7f'  # J5945 brief, unchanged
core = ' '.join((brief + ' ' + CHIEF_SUFFIX).split())
full = '\n'.join([LINE1, LANDSCAPE, LOOK, core + CORE_TAIL, HARD_REJECT])
assert full.startswith('FOUR ATTACHED IMAGES.') and ' '.join(V03.split()) in full and CHIEF_SUFFIX in full and GUARD in full
assert 'taped' not in full.lower() and 'Explorer' not in full and 'NO EXPLORER character anywhere' in full
for k in ['THREE-QUARTER FRONT-LEFT', 'CLEAN-SHAVEN', 'eyes gently OPEN', 'anatomical LEFT lateral neck', 'viewer\'s right', 'ADULT MALE',
          'NO women', 'NO children', 'NEVER back-to-camera', 'clean open vertical gap']:
    assert k in full, k
G = json.load(open(J / 'out_hashes.json'))
SW = ('04_sunny_window_v01.jpg', 'cdb8b421fa121454bb62d9b6dfc1c782c7c95b1634d80c856bb95555cfdc4b45')
MJ = ('10_mint_jar_v01.jpg', '311fe7b886f391eaabe32aabc0be1b1989e483dd814237c7095e3a118d423720')
A08 = ('J5920_abbott_descendants_v02/P3_08a_start_v02.png', 'a2172c31d4973096f92a8b521a6280b9600fb53a1a49df60b7210a30453bf27f')
order = [dict(slot=1, file=SW[0], sha256=SW[1], role='house style, look only'),
         dict(slot=2, file=MJ[0], sha256=MJ[1], role='house style, look only'),
         dict(slot=3, file=A08[0], sha256=A08[1], role='accepted P3:08a v02: likeness (age-68 Warren + adult Abbott), period clothing, red chair, sunlit wooden Ether Dome material continuity ONLY'),
         dict(slot=4, file='J5946_p3_08b_guide_v05/P3_08b_guide_clean_v05.png', sha256=G['P3_08b_guide_clean_v05.png'], role='clean zero-lettering pure-PIL blocking/camera/pose/left-neck compress/all-male gallery guide')]
row = dict(row_id='P3:08b', version='v05', n_images=4, exact_ref_count=True, detail_prefix='FOUR ATTACHED IMAGES',
           v02_source_sha256=r['v02_source_sha256'], v02_used_window_s=r['v02_used_window_s'],
           prompt_v03=V03, prompt_v03_sha256=H(V03), guard=GUARD, brief=brief, brief_sha256=H(brief),
           chief_suffix=CHIEF_SUFFIX, chief_suffix_sha256=H(CHIEF_SUFFIX),
           guided_style_lock=GUIDED_STYLE_LOCK, guided_style_lock_sha256=H(GUIDED_STYLE_LOCK),
           four_image_lock=LOCK4, four_image_lock_sha256=H(LOCK4), image3_sentence=IMG3,
           four_image_lock_derivation="guided_style_lock with 'THREE'->'FOUR', guide 'Image/image 3'->'Image/image 4' (3 places), image3_sentence inserted after 'Use images 1 and 2 for look only; do not copy their objects or layout. '; reverse substitution re-hashes to f64f0247 (asserted)",
           blocking=BLOCK, blocking_sha256=H(BLOCK),
           resolved_full_prompt=full, resolved_full_prompt_sha256=H(full), taped_count=full.lower().count('taped'),
           resolved_layout="four_image_lock + ' ' + blocking \\n landscape \\n look \\n (brief + ' ' + chief_suffix, whitespace-collapsed) + core_tail \\n hard_reject",
           attachment_order=order,
           guide='P3_08b_guide_v05.png', guide_sha256=G['P3_08b_guide_v05.png'], guide_use='Chief review ONLY, never attached to Flow',
           clean_guide='P3_08b_guide_clean_v05.png', clean_guide_sha256=G['P3_08b_guide_clean_v05.png'])
doc = dict(job='J5946', producer='claudecode',
  status='PROPOSED v05 - P3:08b ONLY - for independent non-producer Chief review; no Create authorised; guide NOT to be attached to Flow until a Chief rules',
  ruling='HOS jobs/reviews/J5945/CHIEF_REVIEW.md + STILL_DECISION.json (gemini acting Chief, HOS PR #1110)',
  revises='J5945 BRIEFS_v04.json (HOS draft PR #1109 @ 271882e3; full_prompt b615761d)',
  bindings=BP, bindings_sha256=H(open(BP, 'rb').read()),
  never_attach=['P3:08b v01 a88a81cc', 'P3:08b v02 da12bfc5', 'P3:08b v03 d3057360', 'P3:08b v04 9d5cc385', 'P3:06b v02 8133e3fb (dropped for v05)',
                'P3_08b_guide_v05.png (labelled)', 'b0b89ce5', '727acc35', 'ee1bcbd8', 'cc2161ec', 'warren_1855.jpg', 'L0018234', 'any archive pixels'],
  changes_vs_v04=['P3:06b v02 (8133e3fb) dropped; P3:08a v02 moves to Image 3 (continuity only); clean pure-PIL guide added as Image 4',
                  'wrapper line 1 = guided_style_lock (f64f0247) adapted to four images by substitution only + v05 blocking paragraph (replaces the J5945 WRAP)',
                  'camera moved INSIDE the tiers; Warren LEFT of centre three-quarter FRONT-LEFT to the camera-left gallery; Abbott RIGHT, faces front-left so his LEFT lateral neck (viewer-right side) shows the compress',
                  'J5737 chief_suffix appended to the brief (guide-assisted rows, J5921/J5932 layout); brief 36833657 itself unchanged',
                  'house lines LANDSCAPE / LOOK / HARD_REJECT unchanged'],
  rows=[row])
out = J / 'PROMPTS_v05.json'
out.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + '\n')
print(out, H(out.read_bytes()), 'full', H(full), len(full))
