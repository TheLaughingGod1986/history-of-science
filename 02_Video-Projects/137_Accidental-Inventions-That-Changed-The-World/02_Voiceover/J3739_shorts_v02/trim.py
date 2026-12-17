from pathlib import Path
import subprocess,re,json,hashlib
w=Path('/private/tmp/J3739-shorts-v02');f=Path('02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World');e=w/f/'02_Voiceover/J3739_shorts_v02';base=Path('/Volumes/data/studio-live/History Of Science')/f/'02_Voiceover';m=base/'J3739_shorts_v02'
rows=[]
for i in (1,2):
 stem=f'hos137_s{i:02d}_v01';a=base/'J3739_v01'/f'{stem}.wav'
 d=json.loads((w/f/f'02_Voiceover/J3739_v01/stt/{stem}/stt_raw.json').read_text());words=[x for x in d['words'] if x.get('type')=='word']
 boundaries=[(x['end'],y['start']) for x,y in zip(words,words[1:]) if x['text'].endswith('.')]
 s=subprocess.run(['ffmpeg','-hide_banner','-i',str(a),'-af','silencedetect=n=-45dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
 sil=[(float(x),float(y)) for x,y in re.findall(r'silence_start: ([\d.]+).*?silence_end: ([\d.]+)',s,re.S)]
 dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(a)],text=True))
 cuts=[]
 for start,end in sil:
  inter=any(start <= (left+right)/2 <= end for left,right in boundaries)
  floor=.318 if inter else .6
  if end-start>floor:
   mid=(start+end)/2;remove=end-start-floor;cuts.append((mid-remove/2,mid+remove/2))
 segments=[];prev=0
 for start,end in cuts:segments.append((prev,start));prev=end
 segments.append((prev,dur))
 graph=';'.join(f'[0:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS[s{k}]' for k,(a,b) in enumerate(segments))+';'+''.join(f'[s{k}]' for k in range(len(segments)))+f'concat=n={len(segments)}:v=0:a=1,atempo=1.06[out]'
 out=m/f'hos137_s{i:02d}_fallback_v01.wav'
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-n','-i',str(a),'-filter_complex',graph,'-map','[out]','-c:a','pcm_s16le',str(out)],check=True)
 final=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(out)],text=True))
 rows.append({'source':str(a),'output':str(out),'cuts_s':cuts,'sentence_boundaries_s':boundaries,'atempo':1.06,'inter_sentence_floor_before_atempo_s':.318,'duration_s':final,'sha256_wav':hashlib.sha256(out.read_bytes()).hexdigest(),'length_verdict':'PASS' if 16<=final<=19 else 'FAIL','filter':graph})
 print(out.name,final,flush=True)
(e/'FALLBACK.json').write_text(json.dumps(rows,indent=2)+'\n')
