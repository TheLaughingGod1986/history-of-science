import json,pathlib,subprocess,concurrent.futures
p=pathlib.Path(__file__).resolve().parent.parent;o=p/'J5669_review_v01';plan=json.loads((p/'J5678_retime_v02/PICTURE_PLAN_v06b_j5678.json').read_text());rows={r['row_id']:r for r in plan['rows']};sc=json.loads((p/'J5668_clips_v01/FINAL_38ROW_DELIVERABLES_v01.json').read_text())['rows'];out={'corrected_binding_errors':[],'preserved_binding_errors':[]}
for r in sc:
 if not r['deliverable']:continue
 n=rows[r['row_id']]
 if n['media']['sha256']!=r['deliverable']['sha256'] or n['media']['source_window_s']!=r['source_interval_s']:out['corrected_binding_errors'].append(r['row_id'])
pr=json.loads((p/'ASSEMBLY_PRESERVED_SET_v03.json').read_text())['rows']
for r in pr:
 if r['row_id'].startswith('P1:'):continue
 n=rows.get(r['row_id'])
 if n and n['media']['sha256']!=r['sha256']:out['preserved_binding_errors'].append(r['row_id'])
def run(r):
 n=rows[r['row_id']];m=n['media'];a,b=m['source_window_s'];z=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',str(a),'-i',m['path'],'-t',str(b-a),'-an','-vf','scale=320:180','-f','framemd5','-'],capture_output=True,text=True);h=[x.split(',')[-1].strip() for x in z.stdout.splitlines() if x and not x.startswith('#')];best=cur=1
 for i in range(1,len(h)):
  cur=cur+1 if h[i]==h[i-1] else 1;best=max(best,cur)
 return {'row_id':r['row_id'],'decoded_frames':len(h),'longest_identical_frame_run':best,'exit':z.returncode,'errors':z.stderr}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:out['repeat_frame_checks']=list(pool.map(run,[r for r in sc if r['deliverable']]))
w=json.loads((p.parent/'02_Voiceover/J5702/stt_take02/stt_raw.json').read_text())['words'];out['milestones_independently_read_from_scribe']={x['text']:x['end'] for x in w if x['text'] in ['pain?','notice.','Speed.','possible.']};out['answer_image']='P1:01 has recognisable patient and ether apparatus at t=0; identity/continuity FIX prevents overall opening acceptance.'
(o/'BINDING_AND_FRAME_AUDIT.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
