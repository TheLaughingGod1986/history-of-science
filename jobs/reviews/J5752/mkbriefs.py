import json, hashlib
P='/Users/benjaminoats/_desk/J5752/PROMPTS_v02.json'
assert hashlib.sha256(open(P,'rb').read()).hexdigest()=='8e21836adff1a820daa56950aea827d1c1c710002e31b2373ff89cb485be01fd'
SUFFIX="The supplied schematic specifies placement and contact only. Rebuild every shape as a finished premium 3D cartoon scene in the supplied house style. Do not reproduce schematic lines, red or blue markings, circles, axes, borders, stick figures or flat diagram fills."
GH={'P4:08a':'c96229c65bb4d5bfd33dd5523cad3378ebbb06780624192e6e58bf1333348d8b','P4:09a':'0a01489ec3375b92b15bec6b1c294b56bb1d32a7b61d39bb085be5ba9c6c4f5f',
    'P5:07b':'494afd658efa488d3cca494ecaaedb1aef2129335bec105b9713516c3b8ed8f6','P5:15a':'bc6116c5091aae143c82ac61bc5418aa31b43f7453528b7f83c9f12f6288c834'}
rows=[]
for r in json.load(open(P))['rows']:
    assert hashlib.sha256(r['prompt'].encode()).hexdigest()==r['prompt_sha256']
    g='/Users/benjaminoats/_desk/J5752/guides/'+r['clean_guide']; assert 'clean' in r['clean_guide']
    assert hashlib.sha256(open(g,'rb').read()).hexdigest()==GH[r['row_id']]
    brief=r['prompt']+' '+SUFFIX
    rows.append(dict(row_id=r['row_id'],v02_prompt_sha256=r['prompt_sha256'],anchor_row='CLEAN_GUIDE_v02',anchor_file=g,anchor_sha256=GH[r['row_id']],
      suffix=SUFFIX,brief=brief,brief_sha256=hashlib.sha256(brief.encode()).hexdigest()))
out=dict(job='J5752',author='claudecode (producer)',ruling='OWB jobs/reviews/J5737/CHIEF_REVIEW.md + NEXT_STILLS_BRIEF.md (PR1976, merged fb3d8f9b)',
 prompts='OWB PR1959 head 848565a1 jobs/reviews/J5737/PROMPTS_v02.json sha256 8e21836a',
 basis='Literal v02 prompt + the Chief literal schematic instruction, unchanged. Image inputs: existing HOS house style refs + the matching CLEAN v02 guide (exact hash) as geometry/composition reference only. Labelled guides never attached. No archive pixels.',rows=rows)
open('/Users/benjaminoats/_desk/J5752/BRIEFS_v01.json','w').write(json.dumps(out,indent=1)+'\n')
for r in rows: print(r['row_id'],len(r['brief']),r['brief_sha256'])
