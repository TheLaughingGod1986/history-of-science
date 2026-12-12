import json, hashlib, pathlib, subprocess, concurrent.futures, re
base=pathlib.Path('/Volumes/MiniWork/scratch/j4643-picture-review/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project')
out=pathlib.Path('/Volumes/MiniWork/scratch/j4643-audit')
rows=[]
for name in ['J4640_PILOT_COMPLETE_v02.json','J4642_REMAINING_COMPLETE_v01.json']:
 for r in json.load(open(base/name))['completed_rows']:
  rows.append(dict(row_id=r['row_id'],path=r['mp4_path'],expected_sha256=r['mp4_sha256'],window=r['used_window_s'],timeline=[r['timeline_in_s'],r['timeline_out_s']],sheet=r['sheet_0p5s_path'],sheet_expected_sha256=r['sheet_0p5s_sha256'],kind='generated'))
for r in json.load(open(base/'HYBRID_SCOPE_v02_J4959.json'))['free_delivery']:
 rows.append(dict(row_id=r['row_id'],path=r['path'],expected_sha256=r['sha256'],window=[0,round(r['out_s']-r['in_s'],3)],timeline=[r['in_s'],r['out_s']],kind='free'))
def sha(p): return hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
def check(r):
 try:
  r['actual_sha256']=sha(r['path']); r['hash_matches']=r['actual_sha256']==r['expected_sha256']
  if r.get('sheet'): r['sheet_hash_matches']=sha(r['sheet'])==r['sheet_expected_sha256']
  probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',r['path']]))
  v=next(s for s in probe['streams'] if s['codec_type']=='video')
  r['technical']={'duration':float(probe['format']['duration']),'width':v['width'],'height':v['height'],'fps':v['r_frame_rate'],'audio_streams':sum(s['codec_type']=='audio' for s in probe['streams'])}
  tag=r['row_id'].replace(':','_')
  cmd=['ffmpeg','-v','error','-threads','1','-i',r['path'],'-t',str(r['window'][1]),'-vf','scale=320:-2,signalstats,metadata=print:file=-','-an','-f','null','-']
  proc=subprocess.run(cmd,capture_output=True,text=True)
  vals={k:[float(x) for x in re.findall('lavfi.signalstats.'+k+r'=([0-9.]+)',proc.stdout)] for k in ['YAVG','YDIF']}
  y=vals['YAVG'];diff=vals['YDIF'][1:]
  r['measurements']={'decode_exit':proc.returncode,'frames':len(y),'max_adjacent_mean_luma_jump':max([abs(a-b) for a,b in zip(y,y[1:])],default=0),'mean_frame_luma_difference':sum(diff)/len(diff) if diff else None,'near_static_fraction_YDIF_lt_0p1':sum(d<.1 for d in diff)/len(diff) if diff else None,'last_12_YDIF':diff[-12:],'note':'320px measurement only; not motion perception or acceptance'}
  if r['row_id'].startswith('P1:') or '16b' in r['row_id']:
   frame=out/(tag+'_mid.png')
   subprocess.run(['ffmpeg','-v','error','-ss',str(r['window'][1]/2),'-i',r['path'],'-frames:v','1','-y',str(frame)],check=True)
   r['full_resolution_mid_frame']=str(frame)
  r['visual_review']='NOT_REVIEWED'
 except Exception as e: r['error']=str(e)
 return r
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 results=list(pool.map(check,rows))
report={'job':'J4643','reviewer':'codex','perception':'image_input only; no audio or native moving-video perception','stage_approval':False,'rows':results}
(out/'technical.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'rows':len(results),'hash_mismatch':[r['row_id'] for r in results if not r.get('hash_matches')],'errors':[r for r in results if 'error' in r]},indent=2))
