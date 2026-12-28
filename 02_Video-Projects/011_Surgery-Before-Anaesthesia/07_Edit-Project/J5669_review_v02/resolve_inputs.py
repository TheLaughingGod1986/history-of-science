"""Resolve published overrides for review only; no production plan or media changes."""
from pathlib import Path
import json, hashlib, copy
E=Path(__file__).resolve().parent.parent
O=Path(__file__).resolve().parent
base=E/'J5678_retime_v02/PICTURE_PLAN_v06b_j5678.json'
plan=json.loads(base.read_text()); original=copy.deepcopy(plan)
root=Path('/Volumes/data/studio-live/History Of Science')
files=['J7177_repairs_v01/REPAIR_MANIFEST_v01.json','J7177_repairs_v07/BINDING_MANIFEST_v07.json','J7225_f01_f03_v01/BINDING_MANIFEST_v01.json','J7243_stillpush_v01/BINDING_MANIFEST_v02.json','J7230_p4_07a_v08/BINDING_MANIFEST_v08.json']
inputs={}; resolved={}
for f in files:
 p=E/f; d=json.loads(p.read_text()); inputs[f]=hashlib.sha256(p.read_bytes()).hexdigest()
 for b in d.get('bindings',d.get('binding_replacements',[])):
  if 'new_path' not in b: continue
  r=next(r for r in plan['rows'] if r['row_id']==b['row_id'])
  assert [r['in_s'],r['out_s']]==b['timeline_s']
  path=b['new_path'];path=path if path.startswith('/') else str(root/path)
  r['media'].update(path=path,sha256=b['new_sha256'],source_window_s=b.get('source_window_s',r['media']['source_window_s']))
  resolved[b['row_id']]=f
assert len(resolved)==7
for r,b in zip(plan['rows'],original['rows']):
 assert {k:v for k,v in r.items() if k!='media'}=={k:v for k,v in b.items() if k!='media'}
 if r['row_id'] not in resolved: assert r==b
plan['review_only']='Resolved published bindings for J5669 v02; not production authorization.'
(O/'RESOLVED_REVIEW_PLAN.json').write_text(json.dumps(plan,indent=2)+'\n')
(O/'RESOLUTION.json').write_text(json.dumps({'base_sha256':hashlib.sha256(base.read_bytes()).hexdigest(),'manifest_hashes':inputs,'changed_rows':resolved,'unchanged_rows':len(plan['rows'])-len(resolved),'row_timing_metadata_unchanged':True},indent=2)+'\n')
print(resolved)
