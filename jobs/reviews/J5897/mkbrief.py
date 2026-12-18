"""J5897: P5:05a v01 sibling brief. Full literal J5712/J5717 v03 P5:05a text, Simpson cravat clause REPLACED with the J5744
locked wording, plus no-paper table guard and Image-3 continuity clause; three-image wrapper (J5746/J5747 form)."""
import json, hashlib
H = lambda b: hashlib.sha256(b).hexdigest()
BP = '/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json'
B = json.load(open(BP))
r = [x for x in B['rows'] if x['row_id'] == 'P5:05a'][0]
v03 = r['prompt_v03']
assert r['v02_source_sha256'].startswith('a850131a') and r['v02_used_window_s'] == [0.0, 5.98]
ANCHOR = '/Users/benjaminoats/_desk/J5897/anchors/J5744_anchor_P5_04b_12b2bf4c.png'
ANCHOR_SHA = '12b2bf4c1e4d8a1a1943ed162a80facbdd0756a2f238991ae79ed941f06e3d0d'
assert H(open(ANCHOR, 'rb').read()) == ANCHOR_SHA
A_OLD = 'crisp white collar and white cravat'
A_NEW = 'crisp white collar and a white folded cravat (neckcloth) wrapped around the neck and tied in a soft knot at the throat, never a black bow tie'
assert v03.count(A_OLD) == 1
TABLE = ("The dining table holds only white dinner plates, small glass tumblers, cut-glass decanters and a cut-glass bottle, "
         "and the brass oil lamp: there are no papers, no books, no letters, no notes, no cards, no documents and no text "
         "anywhere on the table or in the foreground.")
CONT = ("CHARACTER-CONTINUITY REFERENCE: the third attached image is the accepted P5:04b start frame; it is the ONLY "
        "reference for Simpson himself and for the room. Keep Simpson's exact face, thick wavy dark collar-length hair, "
        "side-whiskers with bare upper lip and bare front/centre chin, dark frock coat and waistcoat, and white folded "
        "cravat (neckcloth), and keep the same warm lamp-lit evening Edinburgh dining room. Keith and Duncan are NOT in "
        "that image: draw them new, exactly as described above, each with a black cravat. Do not copy Simpson's raised-"
        "bottle pose; here all three lean over the tumblers.")
brief = ' '.join((v03.replace(A_OLD, A_NEW) + ' ' + TABLE + ' ' + CONT).split())
for k in ['J5684', 'FLAG reconstruction', 'consistent fictional reconstructions, not claimed likenesses', 'KEITH - late twenties',
          'DUNCAN - early twenties', 'Clear air: no smoke, steam, mist, vapour curls or visible gas', 'black cravat; DUNCAN', A_NEW]:
    assert k in brief, k
assert A_OLD + ';' not in brief and brief.count('black cravat') == 3  # Keith, Duncan, continuity clause
WRAP = ("THREE ATTACHED IMAGES. Images 1 and 2 are HOUSE-STYLE references: use them for look only (the same premium "
        "Animistry-class 3D cartoon look, rounded stylised shapes, soft finished materials, warm sunlit cinematic light); "
        "do not copy their objects, people or layout. Image 3 is a CHARACTER-CONTINUITY reference for Simpson and the room "
        "(P5_04b_start_v03.png): it locks Simpson's face, wavy dark collar-length hair, side-whiskers with bare upper lip and "
        "bare front/centre chin, dark frock coat and waistcoat, white folded cravat/neckcloth, and the warm lamp-lit evening "
        "Edinburgh dining room; do not copy its pose or layout.")
J = json.load(open('/Users/benjaminoats/_desk/J5747/BRIEFS_v02.json'))['rows'][0]['full_prompt'].split('\n')
assert len(J) == 5 and J[0].startswith('THREE ATTACHED IMAGES')
prompt = '\n'.join([WRAP] + J[1:3] + [brief + ' Opening frame only. No readable words, numbers, letters or text anywhere.', J[4]])
row = dict(row_id='P5:05a', anchor_row='P5:04b', anchor_file=ANCHOR, anchor_sha256=ANCHOR_SHA,
           v02_source_sha256=r['v02_source_sha256'], v02_used_window_s=r['v02_used_window_s'], v02_timeline_s_historical=r['v02_timeline_s'],
           prompt_v03_sha256=H(v03.encode()), replaced=[dict(old=A_OLD, new=A_NEW)], appended=[TABLE, CONT],
           wrapper_line1=WRAP, house_lines_from='J5747 BRIEFS_v02 P3:06a full_prompt lines 2-3 and 5 (unchanged)',
           brief=brief, brief_sha256=H(brief.encode()), full_prompt=prompt, full_prompt_sha256=H(prompt.encode()))
out = dict(job='J5897', author='claudecode (producer)', ruling='HOS jobs/reviews/J5744/CHIEF_REVIEW.md + STILL_DECISION.json (PR #1082)',
           bindings=BP, bindings_sha256=H(open(BP, 'rb').read()), not_authorised='P5:05b (until P5:05a independently accepted)', rows=[row])
open('/Users/benjaminoats/_desk/J5897/BRIEFS_v01.json', 'w').write(json.dumps(out, indent=1) + '\n')
print(prompt); print(H(brief.encode())[:12], H(prompt.encode()))
