import json, hashlib
P='/Users/benjaminoats/YouTube/History Of Science/jobs/reviews/J5946/PROMPTS_v05.json'
sha=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
assert sha(P)=='9421d05cd225acad81fd03dc00316e623ac9327941c6e104fc7fae56a38fa0b6'
src=json.load(open(P)); r=src['rows'][0]
assert r['row_id']=='P3:08b' and r['exact_ref_count'] is True and r['taped_count']==0 and r['n_images']==4
p=r['resolved_full_prompt']; assert hashlib.sha256(p.encode()).hexdigest()==r['resolved_full_prompt_sha256']=='81c5f3922d83abb0f35d5c0a0edaa3dcbe88ce5be164065ee029794d8e52c418'
ao=r['attachment_order']; assert [a['sha256'][:8] for a in ao]==['cdb8b421','311fe7b8','a2172c31','c010a113']
A='/Users/benjaminoats/_desk/J6044/anchors/'
ex=[dict(slot='Image 3',role=ao[2]['role'],file=A+'J5920_anchor_P3_08a_a2172c31.png',sha256=ao[2]['sha256']),
    dict(slot='Image 4',role=ao[3]['role'],file=A+'J5946_guide_clean_P3_08b_c010a113.png',sha256=ao[3]['sha256'])]
for e in ex: assert sha(e['file'])==e['sha256']
out=dict(job='J6044',author='claudecode (producer)',ruling='J6042 elected Chief codex after J6041 independent review (HOS PR 1138)',
  source_prompts=P,source_prompts_sha256=sha(P),never_attach=src['never_attach'],
  rows=[dict(row_id='P3:08b',version='v05',anchor_row='P3:08a',anchor_file=ex[0]['file'],anchor_sha256=ex[0]['sha256'],extra_refs=ex,
    style_order=[ao[0],ao[1]],n_images=4,exact_ref_count=True,taped_count=r['taped_count'],detail_prefix=r['detail_prefix'],
    labelled_guide_sha256_review_only=r['guide_sha256'],v02_source_sha256=r['v02_source_sha256'],v02_used_window_s=r['v02_used_window_s'],
    brief=r['brief'],brief_sha256=r['brief_sha256'],full_prompt=p,full_prompt_sha256=r['resolved_full_prompt_sha256'])])
json.dump(out,open('BRIEFS_v05.json','w'),indent=1,ensure_ascii=False)
print('ok', sha('BRIEFS_v05.json'))
