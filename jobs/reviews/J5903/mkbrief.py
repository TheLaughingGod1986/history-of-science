"""J5903: P5:05b v01 sibling brief. Full literal J5712/J5717 v03 P5:05b text, Simpson cravat clause REPLACED with the J5744
locked wording, plus no-paper room guard, clear-air/no-violence guard and Image-3 (accepted P5:05a v01) continuity clause;
three-image wrapper (J5746/J5747/J5897 form)."""
import json, hashlib
H = lambda b: hashlib.sha256(b).hexdigest()
BP = '/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json'
B = json.load(open(BP))
r = [x for x in B['rows'] if x['row_id'] == 'P5:05b'][0]
v03 = r['prompt_v03']
assert r['v02_source_sha256'] == 'ff6339b359a39c25497acc0b5004584808f570c44d7625733d99c2254de0b0da' and r['v02_used_window_s'] == [0.0, 5.02]
ANCHOR = '/Users/benjaminoats/_desk/J5903/anchors/J5897_anchor_P5_05a_9b6774c3.png'
ANCHOR_SHA = '9b6774c3b24446cce8828256b0c795e49c443ae27af97ae1666114d56badad6b'
assert H(open(ANCHOR, 'rb').read()) == ANCHOR_SHA
A_OLD = 'crisp white collar and white cravat'
A_NEW = 'crisp white collar and a white folded cravat (neckcloth) wrapped around the neck and tied in a soft knot at the throat, never a black bow tie'
assert v03.count(A_OLD) == 1
ROOM = ("The room holds only the dining table with white dinner plates, small glass tumblers, cut-glass decanters and the brass "
        "oil lamp, and the carved wooden dining chairs: there are no papers, no books, no letters, no notes, no cards, no documents "
        "and no text anywhere in the room, on the table or on the floor.")
AIR = ("Clear air: no smoke, steam, mist, vapour curls or visible gas anywhere (ether/chloroform depiction rule, J5684). "
       "This is peaceful sleep beside the carved dining chairs: eyes closed, relaxed, no blood, no injury, no violence.")
CONT = ("CHARACTER-CONTINUITY REFERENCE: the third attached image is the accepted P5:05a start frame; it is the ONLY "
        "reference for all three men and for the room. Keep Simpson's exact face, thick wavy dark collar-length hair, "
        "side-whiskers with bare upper lip and bare vertical front/centre chin, dark frock coat and waistcoat, and white folded "
        "cravat (neckcloth); keep Keith's short straight mid-brown hair, clean-shaven face, dark green-black frock coat, grey "
        "waistcoat and black cravat; keep Duncan's slight build, curly dark-auburn hair, clean-shaven face, dark navy frock coat, "
        "black waistcoat and black cravat; and keep the same warm lamp-lit evening Edinburgh dining room. Do not copy the seated "
        "pose over the tumblers; here all three men are slumped peacefully asleep on the carpet beside the carved wooden dining chairs.")
brief = ' '.join((v03.replace(A_OLD, A_NEW) + ' ' + ROOM + ' ' + AIR + ' ' + CONT).split())
for k in ['J5684', 'FLAG reconstruction', 'consistent fictional reconstructions, not claimed likenesses', 'KEITH - late twenties',
          'DUNCAN - early twenties', 'Clear air: no smoke, steam, mist, vapour curls or visible gas anywhere', 'no blood', A_NEW,
          'slumped peacefully on the carpet beside carved chairs', 'age 36']:
    assert k in brief, k
assert A_OLD + ';' not in brief and 'never a black bow tie' in brief
WRAP = ("THREE ATTACHED IMAGES. Images 1 and 2 are HOUSE-STYLE references: use them for look only (the same premium "
        "Animistry-class 3D cartoon look, rounded stylised shapes, soft finished materials, warm sunlit cinematic light); "
        "do not copy their objects, people or layout. Image 3 is the CHARACTER-AND-ROOM CONTINUITY reference "
        "(P5_05a_start_v01.png): it locks all three men - Simpson (exact face, thick wavy dark collar-length hair, side-whiskers "
        "with bare upper lip and bare vertical front/centre chin, dark frock coat and waistcoat, white folded cravat/neckcloth), "
        "Keith (short straight mid-brown hair, clean-shaven, dark green-black frock coat, grey waistcoat, black cravat) and "
        "Duncan (slight build, curly dark-auburn hair, clean-shaven, dark navy frock coat, black waistcoat, black cravat) - and "
        "the warm lamp-lit evening Edinburgh dining room; do not copy its seated-over-tumblers pose: here all three men are "
        "slumped peacefully asleep on the carpet beside carved wooden dining chairs.")
J = json.load(open('/Users/benjaminoats/_desk/J5747/BRIEFS_v02.json'))['rows'][0]['full_prompt'].split('\n')
assert len(J) == 5 and J[0].startswith('THREE ATTACHED IMAGES')
prompt = '\n'.join([WRAP] + J[1:3] + [brief + ' Opening frame only. No readable words, numbers, letters or text anywhere.', J[4]])
row = dict(row_id='P5:05b', anchor_row='P5:05a', anchor_file=ANCHOR, anchor_sha256=ANCHOR_SHA,
           accepted_simpson_cravat_ref='P5:04b v03 12b2bf4c1e4d8a1a1943ed162a80facbdd0756a2f238991ae79ed941f06e3d0d (not attached; locked via P5:05a v01)',
           v02_source_sha256=r['v02_source_sha256'], v02_used_window_s=r['v02_used_window_s'], v02_timeline_s_historical=r['v02_timeline_s'],
           prompt_v03_sha256=H(v03.encode()), replaced=[dict(old=A_OLD, new=A_NEW)], appended=[ROOM, AIR, CONT],
           wrapper_line1=WRAP, house_lines_from='J5747 BRIEFS_v02 P3:06a full_prompt lines 2-3 and 5 (unchanged)',
           brief=brief, brief_sha256=H(brief.encode()), full_prompt=prompt, full_prompt_sha256=H(prompt.encode()))
out = dict(job='J5903', author='claudecode (producer)', ruling='HOS jobs/reviews/J5897/CHIEF_REVIEW.md + STILL_DECISION.json (PR #1086): P5:05b ONLY',
           bindings=BP, bindings_sha256=H(open(BP, 'rb').read()), rows=[row])
open('/Users/benjaminoats/_desk/J5903/BRIEFS_v01.json', 'w').write(json.dumps(out, indent=1) + '\n')
print(prompt); print(H(brief.encode())[:12], H(prompt.encode()))
