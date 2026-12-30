"""Historical J6883 music-part runner record (sanitized for portability under J7448; not authorization to rerun generation or spend credits)."""
import sys,json,time,subprocess,hashlib,shutil,os
from pathlib import Path
from datetime import datetime,timezone
OWB=Path.home()/'YouTube/orbit-with-ben'
WT=Path('/private/tmp/J6883-hos')
REL=Path('02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained/05_Music')
REC=WT/REL; OUT=Path('/private/tmp/J6883-parts-audio'); OUT.mkdir(exist_ok=True)
NAS=Path('/Volumes/data/studio-live/History Of Science')/REL
sys.path.insert(0,str(OWB/'04_Audio/tools'))
from el_auth import load_token
from el_client import request
TOKEN,MODE=load_token()
def now(): return datetime.now(timezone.utc).isoformat()
def log(d):
 d['at']=now()
 with (REC/'RECEIPTS_J6883_v02.jsonl').open('a') as f: f.write(json.dumps(d)+'\n')
 print(json.dumps(d),flush=True)
def balance():
 c,b,h=request('GET','/v1/user/subscription',TOKEN,MODE,timeout=60)
 if c!=200: raise RuntimeError('subscription read failed '+str(c))
 d=json.loads(b)
 r={k:d.get(k) for k in ['character_count','character_limit','can_extend_character_limit','allowed_to_extend_character_limit','current_overage']}
 r['remaining']=d['character_limit']-d['character_count']
 return r
def guard(d):
 assert d['remaining']>60000,'balance floor'
 assert d['can_extend_character_limit'] is False and d['allowed_to_extend_character_limit'] is False,'extensions not explicitly off'
 assert float((d['current_overage'] or {}).get('amount',-1))==0,'overage not zero'
def probe(p): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)],text=True))
completed={}
for line in (REC/'RECEIPTS_J6883_v02.jsonl').read_text().splitlines():
 r=json.loads(line)
 if r.get('stage')=='reconciled': completed[int(r['id'].split('-p')[1].split('-')[0])]=r
spent_total=2829+sum(r['spent'] for r in completed.values())
pieces=json.load(open(REC/'PIECES_J6883_v02.json'))
for p in pieces:
 stem=p['project']+'_score_bed_v01'; audio=OUT/(stem+'.mp3')
 marker=OUT/(stem+'.submitted')
 if p['part'] in completed:
  r=completed[p['part']]
  assert hashlib.sha256(audio.read_bytes()).hexdigest()==r['sha256'] and r['duration_s']>=p['trim_seconds']
  for file in [audio,OUT/(stem+'_plan.json')]:
   dest=NAS/file.name
   if not dest.exists(): shutil.copy2(file,dest)
   assert hashlib.sha256(file.read_bytes()).digest()==hashlib.sha256(dest.read_bytes()).digest()
  shutil.copy2(OUT/(stem+'_plan.json'),REC/(stem+'_plan.json'))
  print('Preserved reconciled piece; no new request',p['part'],flush=True)
  continue
 assert not marker.exists() and not audio.exists(),'existing submission: no automatic retry'
 assert not (OWB/'04_Audio/TTS_PAUSE').exists() and not (Path.home()/'_desk/TTS_PAUSE').exists(),'TTS pause'
 # Reserve at stop-rate ceiling, including safety tail, against the total film cap.
 assert spent_total+p['length_ms']/60000*1000<=11500,'film cap reservation'
 assert 11151+3510+spent_total+p['length_ms']/60000*1000<=33000,'three-film reservation'
 before=balance(); guard(before); log({'stage':'before','part':p['part'],**before})
 marker.write_text(now())
 log({'stage':'submitted','part':p['part'],'reserved_credits':p['length_ms']/60,'requested_ms':p['length_ms']})
 rc=subprocess.run(['python3',str(OWB/'04_Audio/tools/generate_music_bed.py'),'--out-dir',str(OUT),'--project',p['project'],'--prompt',p['prompt'],'--length-ms',str(p['length_ms']),'--generate']).returncode
 immediate=balance(); log({'stage':'after_immediate','part':p['part'],'rc':rc,**immediate})
 time.sleep(120)
 after=balance(); guard(after)
 delta=after['character_count']-before['character_count']
 tries=0
 while delta==0 and tries<10:
  time.sleep(60); tries+=1; after=balance(); guard(after); delta=after['character_count']-before['character_count']
  log({'stage':'late_read','part':p['part'],'try':tries,'delta':delta})
 if rc or not audio.exists(): log({'stage':'uncertain_stop','part':p['part'],'spent':delta,**after}); raise RuntimeError('uncertain result: no retry')
 duration=probe(audio); sha=hashlib.sha256(audio.read_bytes()).hexdigest(); spent_total+=delta
 receipt={'id':f"J6883-p{p['part']}-v02",'film':'HOS:136','kind':'music','model':'music_v2','spent':delta,'requested_ms':p['length_ms'],'duration_s':duration,'sha256':sha,'before':before,'after':after,'method':'locked subscription delta after two-minute reconciliation','at':now()}
 log({'stage':'reconciled','film_total':spent_total,**receipt})
 with (OWB/'04_Audio/elevenlabs_ledger.jsonl').open('a') as f: f.write(json.dumps(receipt)+'\n')
 subprocess.run(['python3',str(OWB/'scripts/ai_spend.py'),'record','--pool','elevenlabs','--left',str(after['remaining']),'--total',str(after['character_limit']),'--by','claudecode','--note',f"J6883 HOS136 Part {p['part']}: {delta} credits; {duration:.3f}s returned; film total {spent_total}; J7424"],cwd=OWB,check=True)
 for file in [audio,OUT/(stem+'_plan.json')]:
  dest=NAS/file.name
  assert not dest.exists(),'preserve NAS file'
  shutil.copy2(file,dest)
  assert hashlib.sha256(file.read_bytes()).digest()==hashlib.sha256(dest.read_bytes()).digest()
 shutil.copy2(OUT/(stem+'_plan.json'),REC/(stem+'_plan.json'))
 assert delta>0,'unreconciled zero debit: stop before another request'
 assert delta/(duration/60)<=1000 and spent_total<=11500,'debit ceiling'
 assert duration>=p['trim_seconds'],'short piece: preserve and return to Chief before more requests'
print('GENERATION COMPLETE; JOIN AND MUSIC GATE STILL REQUIRED',flush=True)
