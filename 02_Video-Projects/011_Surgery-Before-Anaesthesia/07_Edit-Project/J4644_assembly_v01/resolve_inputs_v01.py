"""J4644 v01: resolve and hash-verify the accepted HOS 011 assembly inputs (read-only)."""
import json,hashlib,pathlib,sys,os
E=pathlib.Path(sys.argv[1]); OUT=pathlib.Path(sys.argv[2])
NAS=pathlib.Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
plan=json.loads((E/'J5669_review_v02/RESOLVED_REVIEW_PLAN.json').read_text())
rows=plan['rows']; OPEN='afd8cdabfd23f794bc5e8628a37e354582280f5d86c0ca6aef1d2500061b67e6'
out=[];bad=[]
for r in rows:
    m=dict(r['media']); src='J5669_v02_resolved'
    if r['row_id']=='P1:01':
        m={'path':str(NAS/'07_Edit-Project/J7319_opening_v01/P1_01_opening_two_shot_v01.mp4'),'sha256':OPEN,'source_window_s':[0.0,4.2],'width':1920,'height':1080,'fps':30.0,'frames':126}
        src='J7319_opening_v01 (J5669 v04 KEEP)'
    p=pathlib.Path(m['path']); ok=p.exists(); h=sha(p) if ok else None
    match=(h==m['sha256'])
    if not match: bad.append(r['row_id'])
    out.append({'row_id':r['row_id'],'part':r['part'],'in_s':r['in_s'],'out_s':r['out_s'],'duration_s':r['duration_s'],
      'frame_in':round(r['in_s']*30),'frame_out_excl':round(r['out_s']*30),'binding_source':src,
      'path':str(p).replace(str(NAS),'<NAS_011>'),'sha256':m['sha256'],'sha256_verified':match,
      'source_window_s':m['source_window_s'],'src_wh_fps':[m.get('width'),m.get('height'),m.get('fps')]})
vo=plan['vo_derivative']; vp=pathlib.Path(vo['path']); vh=sha(vp) if vp.exists() else None
# contiguity
gaps=[(a['row_id'],b['row_id']) for a,b in zip(out,out[1:]) if abs(a['out_s']-b['in_s'])>1e-6]
res={'job':'J4644','version':'v01','producer':'claudecode','purpose':'resolved assembly inputs; read-only; no media made',
 'base_plan':'J5669_review_v02/RESOLVED_REVIEW_PLAN.json','base_plan_sha256':sha(E/'J5669_review_v02/RESOLVED_REVIEW_PLAN.json'),
 'overrides':{'P1:01':'J7319 two-shot opening '+OPEN},
 'overlay_schedule':'J7177_repairs_v07/OVERLAY_CUE_SCHEDULE_v07_j7177.json','overlay_schedule_sha256':sha(E/'J7177_repairs_v07/OVERLAY_CUE_SCHEDULE_v07_j7177.json'),
 'label_placements':'J7286_label_placement_v01/OVERLAY_PLACEMENTS_v01_j7286.json','label_placements_sha256':sha(E/'J7286_label_placement_v01/OVERLAY_PLACEMENTS_v01_j7286.json'),
 'vo_derivative':{'path':str(vp).replace(str(NAS),'<NAS_011>'),'expected_sha256':vo['sha256'],'sha256_verified':vh==vo['sha256'],'duration_s':vo['duration_s'],'film_end_s':vo['film_end_s']},
 'rows_total':len(out),'rows_hash_verified':sum(o['sha256_verified'] for o in out),'rows_failed':bad,'timeline_gaps':gaps,
 'timeline_end_s':out[-1]['out_s'],'distinct_hashes':len({o['sha256'] for o in out}),'rows':out}
OUT.write_text(json.dumps(res,indent=1)+'\n')
print(res['rows_total'],res['rows_hash_verified'],bad,gaps,res['timeline_end_s'],res['distinct_hashes'],res['vo_derivative']['sha256_verified'])
