import json, hashlib
B=json.load(open('/Users/benjaminoats/_desk/J5717/BINDINGS_v03_f6866ed.json')); by={r['row_id']:r for r in B['rows']}
A={'P3:03a':('/Users/benjaminoats/_desk/J5730/anchors/J5730_anchor_P3_03a_d01e0d65.png','d01e0d657d2b9deffab851295d2feef4417a703a3affe6210e7b37036fe8d0b0'),
   'P3:05a':('/Users/benjaminoats/_desk/J5730/anchors/J5730_anchor_P3_05a_2e79dd51.png','2e79dd519747e9f6679d82b2648226a455a66b3bc68c9af03d481b827670946f')}
CONT={'P3:03b':"Continuity image input: the third attached image is the accepted P3:03a start frame; keep the same Hartford office, red plush chair, Wells's exact face, hair, side-whiskers and costume, and Riggs's exact face and costume as in that image. The two attached house-style images set look only.",
 'P3:04b':"Continuity image input: the third attached image is the accepted P3:03a start frame; keep Wells's exact face, hair, side-whiskers and costume as in that image. The Boston gallery setting is new; do not copy the Hartford office or Riggs. The two attached house-style images set look only.",
 'P3:06a':"Continuity image input: the third attached image is the accepted P3:05a start frame; keep Morton's exact face, hair, chin-strap beard and costume as in that image, two years older. The operating dome setting is new; do not copy the gallery. The two attached house-style images set look only."}
rows=[]
for rid,anc in (('P3:03b','P3:03a'),('P3:04b','P3:03a'),('P3:06a','P3:05a')):
    b=by[rid]; assert b['image_inputs_at_still_call']==['ACCEPTED_STILL:'+anc]
    assert hashlib.sha256(open(A[anc][0],'rb').read()).hexdigest()==A[anc][1]
    brief=' '.join((b['prompt_v03']+' '+CONT[rid]).split()); assert 'Explorer' not in brief
    rows.append(dict(row_id=rid,anchor_row=anc,anchor_file=A[anc][0],anchor_sha256=A[anc][1],v02_source_sha256=b['v02_source_sha256'],v02_used_window_s=b['v02_used_window_s'],v02_timeline_s=b['v02_timeline_s'],
      prompt_v03_sha256=hashlib.sha256(b['prompt_v03'].encode()).hexdigest(),continuity_clause=CONT[rid],brief=brief,brief_sha256=hashlib.sha256(brief.encode()).hexdigest()))
out=dict(job='J5730',author='claudecode (producer)',ruling='OWB jobs/reviews/J5717 REVIEW.md + STILL_DECISIONS.json + SIBLINGS_BRIEF.md',bindings='~/_desk/J5717/BINDINGS_v03_f6866ed.json',
 basis='Full literal accepted v03 prompt per row, unchanged; one appended continuity clause naming the attached accepted anchor. Image inputs: two house style refs + the accepted anchor (exact hash). No archive pixels attached; v02 windows unchanged.',rows=rows)
open('/Users/benjaminoats/_desk/J5730/BRIEFS_v01.json','w').write(json.dumps(out,indent=1)+'\n')
for r in rows: print(r['row_id'],len(r['brief']),r['brief_sha256'][:12])
