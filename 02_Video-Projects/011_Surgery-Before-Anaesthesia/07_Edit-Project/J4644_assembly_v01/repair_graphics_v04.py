#!/usr/bin/env python3
"""J7334 bounded stadium/callback repair; unchanged frame grid and ring onset."""
import importlib.util,json,pathlib,subprocess,hashlib
HERE=pathlib.Path(__file__).resolve().parent
OUT=pathlib.Path('/Volumes/MiniWork/scratch/J4644-graphics-v04')
NAS=pathlib.Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia')
spec=importlib.util.spec_from_file_location('graphics',HERE.parent/'render_free_graphics_v02.py')
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
def main():
 OUT.mkdir(exist_ok=False)
 plan=json.loads(pathlib.Path('/Volumes/MiniWork/scratch/J4644-picture-v02/ASSEMBLY_PLAN_v01.json').read_text())
 manifest=json.loads((NAS/'07_Edit-Project/J2563_free_graphics_v03/FREE_GRAPHICS_MANIFEST_v03.json').read_text())
 receipts=[]
 for index in [76,86]:
  row=plan['rows'][index];old=next(r for r in manifest['rows'] if r['row_id']==row['row_id'])
  cues=[dict(c) for c in old['cues']]
  # Original drawing code runs in its original local time; only reveal/hold changes.
  r=dict(row,in_s=row['old_in_s'])
  if index==76:
   cues[0]['in_s']=r['in_s']-.3
   cues[0]['out_s']=cues[1]['in_s']
  else:
   cues[0]['in_s']=r['in_s']-.35
  target=OUT/(row['row_id'].replace(':','_')+'.mp4')
  cmd=['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-an','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p',str(target)]
  proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  for n in range(row['output_frames']):
   image=g.frame(r,n/30,cues)
   if n in [0,row['output_frames']//2]:image.save(OUT/(target.stem+'_'+str(n)+'.png'))
   proc.stdin.write(image.tobytes())
  proc.stdin.close();assert proc.wait()==0
  receipts.append({'row_id':row['row_id'],'frames':row['output_frames'],'path':str(target),'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'cues':cues,'requires_review':True})
 (OUT/'REPAIRS.json').write_text(json.dumps(receipts,indent=2)+'\n')
if __name__=='__main__':main()
