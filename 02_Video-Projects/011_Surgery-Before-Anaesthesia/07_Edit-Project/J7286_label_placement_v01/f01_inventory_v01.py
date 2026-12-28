import subprocess,io,sys,pathlib,hashlib,json
from PIL import Image,ImageDraw
C=pathlib.Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/04_Generated-Clips')
cands={'J7225_P1_01_t01':C/'J7225_f01_f03_clips_v01/P1_01_lite8s_t01_silent.mp4','J7225_P1_01_t01_raw':C/'J7225_f01_f03_clips_v01/P1_01_lite8s_t01_raw.mp4',
'hybrid_P1_05a_t01':C/'hybrid_v01/P1_05a_t01.mp4','J5668_P3_08a_t01':C/'../04_Generated-Clips/J5668_clips_v01/P3_08a_lite8s_t01_silent.mp4'}
OUT=pathlib.Path('/Volumes/MiniWork/scratch/j7286-evidence');ts=[0,1,2,3,4,5,6,7.5];rec={}
for n,p in cands.items():
    p=p.resolve();sh=Image.new('RGB',(400*len(ts),250),(20,20,20));d=ImageDraw.Draw(sh)
    for k,t in enumerate(ts):
        try:
            raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(p),'-frames:v','1','-f','image2pipe','-vcodec','png','-'])
            sh.paste(Image.open(io.BytesIO(raw)).convert('RGB').resize((400,225)),(k*400,0))
        except Exception as e: pass
        d.text((k*400+4,232),f'{n} {t}s',fill='white')
    o=OUT/f'F01_inv_{n}.jpg';sh.save(o,quality=88)
    rec[n]={'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'sheet':str(o)}
json.dump(rec,open(pathlib.Path(__file__).parent/'F01_INVENTORY_HASHES_v01.json','w'),indent=1);print(json.dumps(rec,indent=1))
