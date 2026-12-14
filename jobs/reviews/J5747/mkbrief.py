"""J5747: corrected P3:06a v02 brief. Full accepted J5712/J5717 v03 Morton text, with the conflicting scene and
inhaler clauses REPLACED (J5746 ruling), plus one rewritten continuity clause. Full literal prompt = rewritten
three-image wrapper + base house lines + brief + base tail (built here, sent verbatim by the driver)."""
import json, hashlib
H = lambda b: hashlib.sha256(b).hexdigest()
B = json.load(open('/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json'))
r = [x for x in B['rows'] if x['row_id'] == 'P3:06a'][0]
v03 = r['prompt_v03']
ANCHOR = '/Users/benjaminoats/_desk/J5747/anchors/J5730_anchor_P3_05a_2e79dd51.png'
ANCHOR_SHA = '2e79dd519747e9f6679d82b2648226a455a66b3bc68c9af03d481b827670946f'
assert H(open(ANCHOR, 'rb').read()) == ANCHOR_SHA

OLD_SCENE = ("16 Oct 1846 morning, Morton (27) hurries through double doors into the hospital operating dome cradling the "
             "two-necked glass ether globe in both hands; one continuous room, no table or stand overlapping his body.")
NEW_SCENE = ("16 Oct 1846 morning. CAMERA POSITION: the camera is INSIDE the hospital operating room (the operating dome), "
             "looking toward its open double entry doors. Morton (27) crosses the threshold of those doors TOWARD the camera, "
             "arriving into the room, stepping in from a plain dim corridor that is visible behind him through the doorway; "
             "he cradles the two-necked glass ether globe in both hands in front of his chest. The tiered auditorium seating "
             "is on the camera's side of the room, visible only at the left and right edges of the frame and in the "
             "foreground, NEVER behind him and never through the doors; behind him there is only the corridor. He is "
             "entering, not leaving. One continuous room, no table or stand overlapping his body.")
OLD_GLOBE = ("Morton's ether inhaler per Wellcome L0018234 geometry (c.1945 replica of the 1846 device; J5667 v02 SRC-26): a "
             "small hand-held clear glass globe with exactly TWO necks - an open/stoppered top air-inlet neck and a lateral "
             "neck with a dark valve collar and flanged glass mouthpiece - holding natural sea sponges damp with clear "
             "colourless liquid; no third neck, no long hose, no ring stand, nothing white or cloudy inside.")
NEW_GLOBE = ("Morton's ether inhaler per Wellcome L0018234 geometry (c.1945 replica of the 1846 device; J5667 v02 SRC-26): a "
             "small hand-held CLEAR GLASS globe with exactly TWO necks. Neck 1: a short open/stoppered air-inlet neck on TOP "
             "of the globe. Neck 2: a lateral glass neck on the side, ending in a SHORT DARK VALVE COLLAR (a narrow dark "
             "band), and then, as a SEPARATE piece extending beyond that collar, a visibly TRANSPARENT FLANGED GLASS "
             "MOUTHPIECE: clear see-through glass with a flared lip, catching highlights like the globe. The mouthpiece is "
             "clear glass, NOT dark, NOT opaque, NOT a trumpet or horn; the only dark part is the short collar between the "
             "neck and the glass mouthpiece. Inside the globe: natural sea sponges damp with clear colourless liquid. No "
             "third neck, no long hose, no tube, no ring stand, no mist, nothing white or cloudy inside.")
CONT = ("CHARACTER-CONTINUITY REFERENCE: the third attached image is the accepted P3:05a start frame; it is the ONLY "
        "reference for Morton himself. Keep Morton's exact face, hair, chin-strap beard and costume as in that image, two "
        "years older. Do not copy its gallery setting, its pose, its layout or its objects; the operating room setting and "
        "the entry geometry above are new.")
assert v03.count(OLD_SCENE) == 1 and v03.count(OLD_GLOBE) == 1
brief = ' '.join((v03.replace(OLD_SCENE, NEW_SCENE).replace(OLD_GLOBE, NEW_GLOBE) + ' ' + CONT).split())
assert 'reconstruction, not verified likeness' in brief and OLD_SCENE not in brief and OLD_GLOBE not in brief
assert 'Explorer' not in brief

WRAP = ("THREE ATTACHED IMAGES. Images 1 and 2 are HOUSE-STYLE references: use them for look only (the same premium "
        "Animistry-class 3D cartoon look, rounded stylised shapes, soft finished materials, warm sunlit cinematic light); "
        "do not copy their objects, people or layout. Image 3 is a CHARACTER-CONTINUITY reference for Morton only (face, "
        "hair, beard, costume); do not copy its setting, pose or layout.")
# base lines 2..4 and tail as the accepted house wrapper (J5730 PLAN P3:06a prompt), unchanged
plan = json.load(open('/Users/benjaminoats/_desk/J5730/evidence/PLAN.json'))
old = [x for x in plan['rows'] if x['row_id'] == 'P3:06a'][0]['prompt'].split('\n')
assert old[0].startswith('STYLE LOCK') and len(old) == 5 and old[3].endswith('Opening frame only. No readable words, numbers, letters or text anywhere.'), len(old)
prompt = '\n'.join([WRAP] + old[1:3] + [brief + ' Opening frame only. No readable words, numbers, letters or text anywhere.', old[4]])
row = dict(row_id='P3:06a', anchor_row='P3:05a', anchor_file=ANCHOR, anchor_sha256=ANCHOR_SHA,
           v02_source_sha256=r['v02_source_sha256'], v02_used_window_s=r['v02_used_window_s'], v02_timeline_s_historical=r['v02_timeline_s'],
           prompt_v03_sha256=H(v03.encode()), replaced=[dict(old=OLD_SCENE, new=NEW_SCENE), dict(old=OLD_GLOBE, new=NEW_GLOBE)],
           continuity_clause=CONT, wrapper_line1=WRAP, wrapper_line1_replaced=old[0],
           brief=brief, brief_sha256=H(brief.encode()), full_prompt=prompt, full_prompt_sha256=H(prompt.encode()))
out = dict(job='J5747', author='claudecode (producer)', ruling='OWB jobs/reviews/J5730 REVIEW.md + STILL_DECISIONS.json + CORRECTION_BRIEF.md (J5746)',
           bindings='~/_desk/J5717/BINDINGS_v03_f6866ed.json', rejected_not_input='J5730 P3_06a_start_v01 cc2161ec (FIX) is not an image input or anchor',
           l0018234='cached L0018234 used for visual comparison only; not attached', rows=[row])
open('/Users/benjaminoats/_desk/J5747/BRIEFS_v02.json', 'w').write(json.dumps(out, indent=1) + '\n')
print(prompt); print(H(brief.encode())[:12], H(prompt.encode())[:12])
