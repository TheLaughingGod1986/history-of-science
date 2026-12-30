"""Historical J6883 Part 2 reconciliation runner record (sanitized for portability under J7448; not authorization to rerun generation or ledger writes)."""
import json,subprocess,sys
from pathlib import Path
from datetime import datetime,timezone
OWB=Path.home()/'YouTube/orbit-with-ben'
REC=Path('/private/tmp/J6883-hos/02_Video-Projects/136_Oppenheimer-Teller-Bethe-Trinity-Test-Explained/05_Music/RECEIPTS_J6883_v02.jsonl')
rows=[json.loads(l) for l in REC.read_text().splitlines()]
r=[x for x in rows if x.get('stage')=='reconciled' and x['id']=='J6883-p2-v02'][-1]
assert r['spent']==0
after=json.loads(sys.argv[1])
delta=after['character_count']-r['before']['character_count']
assert delta>0 and delta/(r['duration_s']/60)<=1000, delta
now=datetime.now(timezone.utc).isoformat()
rec={k:r[k] for k in ['id','film','kind','model','requested_ms','duration_s','sha256','before']}
rec.update(spent=delta,after=after,method='late balance read (no new request): subscription delta 11:03Z to now; no other ElevenLabs spend logged in between; supersedes the 0-credit row',at=now,by='claudecode')
rec['id']='J6883-p2-v02-reconciled'
with REC.open('a') as f: f.write(json.dumps({'stage':'reconciled','film_total':2829+delta,**{**rec,'id':'J6883-p2-v02'}})+'\n')
with (OWB/'04_Audio/elevenlabs_ledger.jsonl').open('a') as f: f.write(json.dumps(rec)+'\n')
subprocess.run(['python3',str(OWB/'scripts/ai_spend.py'),'record','--pool','elevenlabs','--left',str(after['remaining']),'--total',str(after['character_limit']),'--by','claudecode','--note',f"J6883 HOS136 Part 2 late reconcile: {delta} credits for {r['duration_s']:.3f}s returned (earlier row said 0); film total {2829+delta}; J7424"],cwd=OWB,check=True)
print('p2 spent',delta,'film total',2829+delta)
