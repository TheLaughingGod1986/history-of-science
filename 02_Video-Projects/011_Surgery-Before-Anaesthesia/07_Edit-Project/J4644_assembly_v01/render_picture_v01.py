#!/usr/bin/env python3
"""Resumable J4644 accepted-picture assembly. No generation, music, approval or upload.
Outputs a silent review intermediate plus a narration-only intermediate, never a watch copy.
"""
import argparse, ast, concurrent.futures, hashlib, importlib.util, json, math, pathlib, subprocess, sys, types
from PIL import Image, ImageDraw, ImageFont
HERE=pathlib.Path(__file__).resolve().parent
EDIT=HERE.parent
NAS=pathlib.Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
OUT=pathlib.Path('/Volumes/MiniWork/scratch/J4644-picture-v02')
FPS=30

def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()

def write(p,d):p.write_text(json.dumps(d,indent=2)+'\n')
def run(cmd):subprocess.run(cmd,check=True)
def probe(p):
 return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]))
def functions_only(path,names,env):
 tree=ast.parse(path.read_text());nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
 assert len(nodes)==len(names)
 exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec'),env)
 return env

def prepare():
 OUT.mkdir(parents=True,exist_ok=True)
 plan=json.loads((EDIT/'J5669_review_v02/RESOLVED_REVIEW_PLAN.json').read_text())
 rows=plan['rows'];assert len(rows)==89
 opening=NAS/'07_Edit-Project/J7319_opening_v01/P1_01_opening_two_shot_v01.mp4'
 rows[0]['media']={**rows[0]['media'],'path':str(opening),'sha256':'afd8cdabfd23f794bc5e8628a37e354582280f5d86c0ca6aef1d2500061b67e6','source_window_s':[0,4.2],'fps':30,'frames':126}
 repairs=json.loads((HERE/'FRAME_REPAIRS_v02.json').read_text())
 for fix in repairs['rows']:
  hits=[r for r in rows if r['row_id']==fix['row_id']];assert len(hits)==1
  r=hits[0]
  assert fix['frames']==round(r['out_s']*FPS)-round(r['in_s']*FPS)
  r['media']={**r['media'],'path':fix['path'],'sha256':fix['sha256'],'frames':fix['frames'],'fps':30}
 assert round(rows[-1]['out_s'],2)==521.38
 for i,r in enumerate(rows):
  assert i==0 or abs(rows[i-1]['out_s']-r['in_s'])<1e-6
  r['start_frame']=round(r['in_s']*FPS);r['end_frame']=round(r['out_s']*FPS)
  r['output_frames']=r['end_frame']-r['start_frame']
  r['render_path']=str(OUT/f'{i:02d}_{r["row_id"].replace(":","_")}.mp4')
  # Absolute boundary quantization: no per-row duration rounding or cumulative drift.
  assert r['output_frames']>0
 schedule=json.loads((EDIT/'J7177_repairs_v07/OVERLAY_CUE_SCHEDULE_v07_j7177.json').read_text())
 placement=json.loads((EDIT/'J7286_label_placement_v01/OVERLAY_PLACEMENTS_v01_j7286.json').read_text())
 cues=schedule['external_overlays'];assert len(cues)==29
 for c in placement['cues']:
  hits=[q for q in cues if q['text']==c['text'] and q['in_s']==c['in_s'] and q['out_s']==c['out_s']]
  assert len(hits)==1,c;hits[0]['placement']=c['placement']
 tl=sorted(schedule['unified_timeline'],key=lambda c:c['in_s'])
 assert all(b['in_s']>=a['out_s']-1e-8 for a,b in zip(tl,tl[1:]))
 env={'Image':Image,'ImageDraw':ImageDraw,'ImageFont':ImageFont,'FONT':'/System/Library/Fonts/Supplemental/Didot.ttc'}
 functions_only(EDIT/'J5678_retime_v02/build_retimed_package_v02.py',{'draw_external_overlay'},env)
 env['R']=types.SimpleNamespace(FONT=env['FONT'])
 functions_only(EDIT/'J7286_label_placement_v01/render_label_placements_v01.py',{'draw_label_at'},env)
 for i,c in enumerate(cues):
  im=Image.new('RGBA',(1920,1080),(0,0,0,0))
  if 'placement' in c:im,box=env['draw_label_at'](im,c['text'],c['placement']);c['box']=box
  else:im=env['draw_external_overlay'](im,c['text'],c['kind'])
  path=OUT/f'cue_{i:02d}.png';im.save(path);c['png']=str(path)
 def check(r):
  got=sha(pathlib.Path(r['media']['path']));assert got==r['media']['sha256'],r['row_id']
  d=probe(pathlib.Path(r['media']['path']));v=next(s for s in d['streams'] if s['codec_type']=='video')
  num,den=v['r_frame_rate'].split('/');r['actual_fps']=int(num)/int(den);r['actual_frames']=int(v['nb_frames'])
  return {'row_id':r['row_id'],'sha256':got,'path':r['media']['path']}
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:verified=list(pool.map(check,rows))
 vo=plan['vo_derivative'];assert sha(pathlib.Path(vo['path']))==vo['sha256']
 shortfalls=[{'row_id':r['row_id'],'needed':r['output_frames'],'available':round(r['actual_frames']/r['actual_fps']*FPS)} for r in rows if r['output_frames']>round(r['actual_frames']/r['actual_fps']*FPS)]
 result={'source_frame_shortfalls':shortfalls,'job':'J4644','status':'PICTURE_AND_NARRATION_INTERMEDIATES_ONLY','fps':FPS,'output_frames':rows[-1]['end_frame'],'duration_s':rows[-1]['end_frame']/FPS,'nominal_end_s':521.38,'rows':rows,'external_overlays':cues,'vo_derivative':vo,'verified_inputs':verified,'limitations':['No music or SFX yet; no final-film gates or independent review','Opening title composite still needs explicit review; no invented title card added','Original locked WAV unchanged','No motion or listening judgment by this renderer']}
 write(OUT/'ASSEMBLY_PLAN_v01.json',result)
 return result

def render_row(item):
 i,r,cues=item;p=pathlib.Path(r['render_path']);n=r['output_frames']
 receipt=p.with_suffix('.json')
 fingerprint=hashlib.sha256(json.dumps({'row':r,'cues':cues,'renderer':sha(pathlib.Path(__file__))},sort_keys=True).encode()).hexdigest()
 if p.exists() and receipt.exists():
  old=json.loads(receipt.read_text())
  if old.get('fingerprint')==fingerprint and sha(p)==old['sha256']:return old
 cmd=['ffmpeg','-v','error','-y','-threads','2','-ss',str(r['media']['source_window_s'][0]),'-i',r['media']['path']]
 active=[c for c in cues if c['in_s']<r['end_frame']/FPS and c['out_s']>r['start_frame']/FPS]
 for c in active:cmd+=['-loop','1','-framerate','30','-i',c['png']]
 # Limit native input to the approved window rounded to its native frame grid.
 native=r['actual_fps'];maxframes=math.ceil((r['media']['source_window_s'][1]-r['media']['source_window_s'][0])*native-1e-7)
 fc=[f'[0:v]trim=end_frame={maxframes},setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,fps=30:round=near,trim=end_frame={n},setsar=1,format=yuv420p,setpts=PTS+{r["start_frame"]}/(30*TB)[v0]']
 for j,c in enumerate(active,1):
  a=c['in_s'];b=c['out_s']
  fc.append(f'[{j}:v]format=rgba,setpts=PTS+{r["start_frame"]}/(30*TB),fade=t=in:st={a:.6f}:d=0.3:alpha=1,fade=t=out:st={b-.3:.6f}:d=0.3:alpha=1[c{j}]')
  fc.append(f"[v{j-1}][c{j}]overlay=0:0:enable='gte(t,{a:.6f})*lt(t,{b:.6f})':shortest=1[v{j}]")
 fc.append(f'[v{len(active)}]setpts=PTS-STARTPTS[final]')
 cmd+=['-filter_complex_threads','1','-filter_complex',';'.join(fc),'-map','[final]','-an','-c:v','libx264','-threads','2','-preset','fast','-crf','18','-pix_fmt','yuv420p','-frames:v',str(n),'-r','30','-movflags','+faststart',str(p)]
 run(cmd);d=probe(p);v=next(s for s in d['streams'] if s['codec_type']=='video')
 assert int(v['nb_frames'])==n,(r['row_id'],v['nb_frames'],n)
 rec={'row_id':r['row_id'],'fingerprint':fingerprint,'frames':n,'sha256':sha(p),'path':str(p),'cue_texts':[c['text'] for c in active]};write(receipt,rec)
 print(f'ROW {i+1}/89 {r["row_id"]} {n} frames',flush=True);return rec

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--preflight',action='store_true');parser.add_argument('--limit',type=int);args=parser.parse_args()
 plan=prepare();print('VERIFIED 89 picture sources, accepted opening, derivative narration and six placement overrides',flush=True)
 if args.preflight:
  print(json.dumps({'source_frame_shortfalls':plan['source_frame_shortfalls']}),flush=True)
  return
 assert not plan['source_frame_shortfalls'],plan['source_frame_shortfalls']
 rows=plan['rows'][:args.limit] if args.limit else plan['rows']
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:receipts=list(pool.map(render_row,[(i,r,plan['external_overlays']) for i,r in enumerate(rows)]))
 write(OUT/'RENDER_RECEIPTS_v01.json',receipts)
 if args.limit:return
 concat=OUT/'concat.txt';concat.write_text(''.join("file '"+r['render_path']+"'\n" for r in plan['rows']))
 silent=OUT/'hos011_picture_v01_SILENT_INTERMEDIATE.mp4'
 run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(concat),'-map','0:v','-c','copy',str(silent)])
 d=probe(silent);v=next(s for s in d['streams'] if s['codec_type']=='video');assert int(v['nb_frames'])==plan['output_frames']
 narrated=OUT/'hos011_picture_vo_v01_INCOMPLETE.mp4'
 run(['ffmpeg','-v','error','-y','-i',str(silent),'-i',plan['vo_derivative']['path'],'-map','0:v','-map','1:a','-c:v','copy','-af','apad','-c:a','aac','-b:a','192k','-t',str(plan['duration_s']),'-movflags','+faststart',str(narrated)])
 write(OUT/'OUTPUTS_v01.json',{'status':'INCOMPLETE_NO_MUSIC_OR_SFX_NOT_FOR_BEN','outputs':{p.name:{'path':str(p),'sha256':sha(p)} for p in [silent,narrated]},'frames':plan['output_frames'],'duration_s':plan['duration_s']})
 print('PICTURE COMPLETE; sound design, title check, all final gates, master copy and independent review remain.',flush=True)
if __name__=='__main__':main()
