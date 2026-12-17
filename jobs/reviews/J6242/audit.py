"""Read-only independent timing and provenance audit of J6235's exact proposal."""
import hashlib,json,sys
from pathlib import Path
root=Path(sys.argv[1]); rel=Path('02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World'); p=root/rel
nas=Path('/Volumes/data/studio-live/History Of Science')/rel
load=lambda f:json.loads(f.read_text())
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
boards=[load(f) for f in sorted((p/'07_Edit-Project/parts').glob('*v03.json'))]+[load(p/f'10_Shorts/S0{i}_plates_v03.json') for i in (1,2)]
a={'input_head':'9fed99b4b8b5330819318d458aa4390e3961b8e2','hashes':[],'cuts_inside_words':[],'holds_outside_4_6':[],'overlay_overlaps':[],'static_over_4':[]}
allrows=[]
for b in boards:
 name=b.get('part',b.get('short'));rows=b['plates'];allrows+=rows
 for field,hfield in [('vo_file','vo_wav_sha256'),('vo_words_file','vo_words_sha256')]:
  rp=b[field].split(' (')[0]; candidates=[nas/rp,p/rp];f=next((f for f in candidates if f.exists()),None)
  a['hashes'].append({'board':name,'kind':field,'matches':f is not None and sha(f)==b[hfield]})
 wf=next(f for f in [nas/b['vo_words_file'],p/b['vo_words_file']] if f.exists());words=[w for w in load(wf)['words'] if w.get('type')=='word']
 if 'part' in b:
  video=[r for r in rows if r.get('source_kind','').startswith('flow_')]
  for r in video:
   if not 4-1e-6<=r['hold_s']<=6+1e-6:a['holds_outside_4_6'].append(r['id'])
  for r in video[1:]:
   for w in words:
    if w['start']+.005<r['vo_in_s']<w['end']-.005:a['cuts_inside_words'].append([r['id'],w['text']])
  if name in ('01','03','04'):
   windows={'01':[(52,65)],'03':[(79,86)],'04':[(79,93)]}[name]
   a.setdefault('spoken_windows',{})[name]=[{'start':w['start'],'end':w['end'],'text':w['text']} for w in words if any(lo<=w['start']<hi for lo,hi in windows)]
ov=load(p/'07_Edit-Project/OVERLAY_TIMELINE_v03.json');a['long_overlay_count']=sum(map(len,ov['long_parts'].values()));a['short_overlay_count']=sum(map(len,ov['shorts'].values()))
for group,rs in list(ov['long_parts'].items())+list(ov['shorts'].items()):
 start='part_in_s' if group in ov['long_parts'] else 'in_s';end='part_out_s' if start=='part_in_s' else 'out_s'
 for x,y in zip(rs,rs[1:]):
  if x[end]>y[start]+1e-6:a['overlay_overlaps'].append([x['id'],y['id']])
 for r in rs:
  if r['static_hold_s']>4:a['static_over_4'].append({'id':r['id'],'seconds':r['static_hold_s']})
video=[r for r in allrows if r.get('source_kind','').startswith('flow_')]
a['rows']=len(allrows);a['distinct_video_rows']=len(video);a['unique_prompts']=len(set(r['prompt'] for r in video));a['video_credits_lp']=sum(r['video_credits_try1_planned'] for r in video)
a['generation_authorized']=any(b['generation_authorized'] for b in boards)
a['runtime_recalculated_s']=round(sum(b['vo_duration_s'] for b in boards if 'part' in b)+4*(.6+1.5)+.6+3.5,2)
manifest=load(p/'07_Edit-Project/ASSET_MANIFEST_v03.json');a['reference_hashes']=[{'reference':k,'matches':sha(root/v['path'])==v['sha256']} for k,v in manifest['approved_shared_references'].items()]
a['verdict']='FIX: Shorts static holds exceed 4 s; editorial coverage requires separate review.'
print(json.dumps(a,indent=2))
