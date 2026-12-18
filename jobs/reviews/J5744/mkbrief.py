import json, hashlib
src='/Users/benjaminoats/_desk/J5729/BRIEFS_v01.json'
S=json.load(open(src)); r=[x for x in S['rows'] if x['row_id']=='P5:04b'][0]
b=r['brief']; assert hashlib.sha256(b.encode()).hexdigest()==r['brief_sha256']
A_OLD='crisp white collar and white cravat'
A_NEW='crisp white collar and a white folded cravat (neckcloth) wrapped around the neck and tied in a soft knot at the throat, never a black bow tie'
B_OLD='small white cravat'
B_NEW='the same white folded cravat (neckcloth) at the throat; no black bow tie and no black neckwear of any kind'
assert b.count(A_OLD)==1 and b.count(B_OLD)==1 and b.count('cravat')==2
n=b.replace(A_OLD,A_NEW).replace(B_OLD,B_NEW)
assert 'bow tie' in n and n.count('white folded cravat')==2
row=dict(row_id='P5:04b', j5717_fix='J5742 FIX: v02 black bow tie replaced; both cravat clauses now one consistent white folded cravat/neckcloth, explicitly no black bow tie. Rest of J5729 v02 brief (full literal J5712 v03 Simpson age-36 spec + J5717 geometry clause + no-paper table clause) byte-identical.',
 geometry_refs=r['geometry_refs'], prompt_v03_sha256=r['prompt_v03_sha256'], source_brief_sha256=r['brief_sha256'],
 replacements=[[A_OLD,A_NEW],[B_OLD,B_NEW]], brief=n, brief_sha256=hashlib.sha256(n.encode()).hexdigest())
out=dict(job='J5744', author='claudecode (producer)', ruling='HOS jobs/reviews/J5742/CHIEF_REVIEW.md (PR #1061)', source_manifest=src,
 source_manifest_sha256=hashlib.sha256(open(src,'rb').read()).hexdigest(), basis='J5729 P5:04b v02 brief with only the two cravat clauses replaced (not appended). No archive pixels attached; house style refs only; no anchor.', rows=[row])
open('/Users/benjaminoats/_desk/J5744/BRIEFS_v03.json','w').write(json.dumps(out,indent=1)+'\n')
print(row['brief_sha256']); print(n)
