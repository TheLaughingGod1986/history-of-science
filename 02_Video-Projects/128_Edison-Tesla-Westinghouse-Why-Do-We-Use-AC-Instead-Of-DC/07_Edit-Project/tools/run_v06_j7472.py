"""J7472 no-spend v06 assembly and gates; never overwrites earlier versions."""
from pathlib import Path
import subprocess,json,hashlib,shutil,sys,importlib.util,collections
SLUG='128_Edison-Tesla-Westinghouse-Why-Do-We-Use-AC-Instead-Of-DC'
S=Path(__file__).resolve().parent
WT=Path('/Volumes/MiniWork/scratch/J7472-hos')
P=Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects')/SLUG
V5=P/'07_Edit-Project/cut_v05'; OUT=P/'07_Edit-Project/cut_v06'
ARC=Path('/Volumes/data/mac-mini-archive/YouTube/History Of Science/02_Video-Projects')/SLUG/'07_Edit-Project/cut_v06'
OWB=Path.home()/'YouTube/orbit-with-ben/scripts'; V4=Path('/Volumes/MiniWork/scratch/J6862cc-v04')
E=WT/'02_Video-Projects'/SLUG/'07_Edit-Project'
def run(args,log):
 print('START',log,flush=True)
 with (S/log).open('w') as f:r=subprocess.run([str(a) for a in args],stdout=f,stderr=subprocess.STDOUT)
 print('END',log,r.returncode,flush=True);return r.returncode
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
assert not OUT.exists(),'refuse existing v06'
assert not (S/'hos128_cut_v06_with_music.mp4').exists(),'refuse existing final'
c=json.load(open(V5/'cuts_v05.json'));pool=json.load(open(V5/'pool_v01.json'))
for r in c:
 if r['row']=='P2:02d':
  r.update(source='code_graphic_p2_02d_v06',upscale=1.5,note='J7472: animated heat comparison overlay on kept P2:04a lamp circuit, real speed, 0–4.933 s; no new VO')
  r['underlying_sources']=[{'id':'flow_p2_04a','offset':0,'duration':148/30}]
 if r['row']=='N2:SAFETYa':
  r.update(source='archive_n2_safetya',upscale=1.0,note='J7472: contextual Broadway wires etching, Book of Old New York (1913), unknown artist; credited and uncropped over moving P2:09a 2.15–7.75 s')
  r['framing']={'offset':0,'src_w':774,'src_h':960,'scale':680/960}
  r['underlying_sources']=[{'id':'flow_p2_09a','offset':2.15,'duration':168/30}]
pool += [{'id':'code_graphic_p2_02d_v06','title':'HOS 128 own code_graphic heat comparison overlay on real-speed kept moving lamp circuit'}, {'id':'archive_n2_safetya','title':'Historical etching: Broadway overhead telephone and telegraph wires depicted 1890, Book of Old New York (1913), artist unknown, PD-US'}]
(S/'cuts_v06.json').write_text(json.dumps(c,indent=1)+'\n');(S/'pool_v06.json').write_text(json.dumps(pool,indent=1)+'\n')
fc='[0:v]split=2[a][z];[a]trim=end_frame=3439,setpts=PTS-STARTPTS[a0];[1:v]setpts=PTS-STARTPTS[b];[2:v]setpts=PTS-STARTPTS[c];[z]trim=start_frame=3755,setpts=PTS-STARTPTS[z0];[a0][b][c][z0]concat=n=4:v=1:a=0,format=yuv420p[v]'
mp4=S/'hos128_cut_v06_with_music.mp4'
rc=run(['ffmpeg','-hide_banner','-nostats','-n','-i',V5/'hos128_cut_v05_with_music.mp4','-i',S/'teach_p2_02d_v06.mp4','-i',S/'archive_n2_safetya_v06.mp4','-filter_complex',fc,'-map','[v]','-map','0:a:0','-c:a','copy','-c:v','libx264','-preset','medium','-crf','14','-r','30','-fps_mode','cfr','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',mp4],'render.log')
assert rc==0,'render failed'
# Accepted encoded audio packets must remain byte-identical.
def audio_hash(p):
 return subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','-']).decode().strip()
ah5=audio_hash(V5/'hos128_cut_v05_with_music.mp4');ah6=audio_hash(mp4);assert ah5==ah6,(ah5,ah6)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(mp4)]))
vs=next(s for s in probe['streams'] if s['codec_type']=='video');assert int(vs['nb_frames'])==18981 and vs['avg_frame_rate']=='30/1'
(S/'IDENTITY_v06.json').write_text(json.dumps({'v05_audio_packets':ah5,'v06_audio_packets':ah6,'identical':True,'v05_sha256':sha(V5/'hos128_cut_v05_with_music.mp4'),'v06_sha256':sha(mp4),'frames':18981,'duration':probe['format']['duration'],'replaced_frames':[[3439,3587],[3587,3755]],'other_frames':'Original v05 picture sequence retained; video re-encoded, audio packets copied'},indent=2)+'\n')
# Snapshot all gate inputs and results into the new version only.
OUT.mkdir()
for n in ['hos128_cut_v06_with_music.mp4','cuts_v06.json','pool_v06.json','SOURCE_AND_REPAIR_J7472.json','IDENTITY_v06.json','REVIEWED_OK_CUT_J7470_v02.json','prepare.py','run_v06.py','New_York_utility_lines_in_1890.jpg','archive_n2_safetya_v06.mp4','teach_p2_02d_v06.mp4']:
 shutil.copy2(S/n,OUT/n)
video=OUT/mp4.name;cuts=OUT/'cuts_v06.json';reviewed=OUT/'REVIEWED_OK_CUT_J7470_v02.json'
results={}
checks=[('picture', ['python3',OWB/'picture_qa.py',video,'--cuts',cuts,'--pool',OUT/'pool_v06.json','--out-dir',OUT/'qa_full_v06','--reviewed-ok',reviewed]),('polish',['python3',OWB/'polish_gate.py',video,'--cuts',cuts,'--out',OUT/'polish_gate_v06.json','--reviewed-ok',reviewed]),('music',['python3',OWB/'music_gate.py',P,'--bed',P/'05_Music/hos128_joined_score_bed_v03.wav','--video',video,'--out',OUT/'music_gate_v06.json']),('sfx',['python3',OWB/'sfx_kit.py','level','--vo',V4/'hos128_vo_edit_v04.wav','--sfx',V4/'hos128_sfx_v04.wav','--bed',V4/'bed_v04_laid.wav','--minutes','10.55']),('loudness',['ffmpeg','-hide_banner','-nostats','-i',video,'-af','ebur128=peak=true','-f','null','-']),('cut_timing',['python3',Path.home()/'_desk/J7467/tools/cut_verify.py',video,cuts,V4/'hos128_vo_edit_v04.wav',OUT/'cut_verify_v06.json'])]
for name,args in checks:
 results[name]=run(args,name+'.log');shutil.copy2(S/(name+'.log'),OUT/(name+'.log'))
# Exact joins and the retained opening/accepted archive composites for independent review.
for t in [19.85,19.9,22.133,109.8,109.833,114.6,114.633,114.667,117.9,119.533,119.566,119.6,122.4,125.133,125.166,31.19,471.31]:
 q=OUT/f'join_{t:.3f}.jpg';run(['ffmpeg','-v','error','-y','-ss',t,'-i',video,'-frames:v','1',q],f'frame_{t}.log')
 from PIL import Image
 with Image.open(q) as im:im.resize((480,270)).save(OUT/f'join_{t:.3f}_phone.jpg')
(S/'GATE_EXIT_CODES.json').write_text(json.dumps(results,indent=2)+'\n');shutil.copy2(S/'GATE_EXIT_CODES.json',OUT/'GATE_EXIT_CODES.json')
# Capture full physical source appearances, including backgrounds hidden under graphics/archives.
spec=importlib.util.spec_from_file_location('assembler',E/'tools/assemble_v01_j6862.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
segments,_,_=m.load_segments(E,P);byrow={x['row']:x for x in segments};physical=[]
for r in c:
 if r['row']=='P2:02d':src='P2_04a_lite8s_t01_silent.mp4';offset=0
 elif r['row']=='N2:SAFETYa':src='P2_09a_lite8s_t01_silent.mp4';offset=2.15
 elif r['row']=='P1:03a2':src='N2_SAFETYa_lite8s_t01_silent.mp4';offset=0
 else:
  sg=byrow.get(r['row']);src=Path(sg['asset_path']).name if sg else r['source'];offset=sg.get('offset_s',0) if sg else 0
 physical.append({'row':r['row'],'in':r['timeline_in'],'out':r['timeline_out'],'physical_source':src,'offset':offset})
uses=collections.defaultdict(list)
for r in physical:uses[r['physical_source']].append(r)
(OUT/'PHYSICAL_SOURCE_USES_v06.json').write_text(json.dumps({'note':'Includes actual backgrounds under composites. Repeated sources listed for review, not hidden by code/archive IDs. Timing windows follow v05.', 'repeated_sources':{k:v for k,v in uses.items() if len(v)>1},'rows':physical},indent=2)+'\n')
# Hash every evidence file and verify archive copy. Never delete NAS files.
files=sorted(p for p in OUT.rglob('*') if p.is_file())
(OUT/'SHA256SUMS.txt').write_text(''.join(f'{sha(p)}  {p.relative_to(OUT)}\n' for p in files))
assert not ARC.exists(),'refuse existing archive v06'
shutil.copytree(OUT,ARC)
for p in files:assert sha(p)==sha(ARC/p.relative_to(OUT)),str(p)
print('COPIES VERIFIED',flush=True);print(json.dumps(results),flush=True)
# Nonzero gates remain visible and prohibit PASS; copy completion is not approval.
sys.exit(0 if all(v==0 for v in results.values()) else 4)
