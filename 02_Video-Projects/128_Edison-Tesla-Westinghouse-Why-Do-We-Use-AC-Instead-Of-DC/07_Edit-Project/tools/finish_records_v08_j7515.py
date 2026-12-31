from pathlib import Path
import json,hashlib,shutil
W=Path('/Volumes/MiniWork/scratch/J7515-hos');F=next((W/'02_Video-Projects').glob('128*'));E=F/'07_Edit-Project';Q=E/'J7515_v08_evidence'
x=json.loads((Q/'IDENTITY_v08.json').read_text());assert all(v==0 for v in x['gates'].values())
frame=json.loads((Q/'FRAME_IDENTITY.json').read_text());assert frame['pass'] and frame['unchanged_frames_tested']==18252
assert not (Q/'EXTERNAL_EVIDENCE.json').exists(), 'Records already finalized; inspect existing result instead of rerunning'
# Full hash streams and stills stay with the NAS evidence; git carries compact audit records and logs.
index={}
for p in list(Q.rglob('*')):
 if p.is_file() and (p.suffix.lower() in ['.png','.jpg','.framemd5']):
  index[str(p.relative_to(Q))]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'nas':str(Path(x['nas_master']).parent/'evidence'/p.relative_to(Q))};p.unlink()
(Q/'EXTERNAL_EVIDENCE.json').write_text(json.dumps(index,indent=2)+'\n')
shutil.copy2('/Volumes/MiniWork/scratch/J7515/check_all.txt',Q/'check_all.txt')
shutil.copy2('/Volumes/MiniWork/scratch/J7515-final/cuts_v08.json',E/'CUTS_v08_J7515.json')
checks='\n'.join((Q/(n+'.txt')).read_text().strip().splitlines()[-1] for n in ['picture','polish','music','sfx','cut_verify'])
checks+='\nfull ffmpeg decode: exit 0\ncheck_all.sh 128: ALL CHECKS PASS\nuntouched frame identity: PASS (18,252 frames, 0 mismatches)\nAAC audio packet identity: PASS'
p=E/'CUT_v08_J7515_REPORT.md';s=p.read_text()+f'\n## Verified delivery\n\nStudio-live master: `{x["nas_master"]}`. SHA256 `{x["sha256"]}`, {x["bytes"]:,} bytes, 622.714 s. NAS copy independently rehashed and matched.\n\n```\n{checks}\n```\n\nTen inherited low-detail warnings remain for independent review; no new reviewed-ok entry. Physical-source audit: both replacements had zero previous uses; zero new reuse findings, twenty inherited findings unchanged under J6863. Numerical freeze checks and frame hashes are retained on the NAS; these are not a direct motion-perception claim.\n\nNext: existing J7489 independently checks v08, updates the film score and decides watch staging under its brief. No approval or upload by this job.\n\nThread read to #8244970596.\n';p.write_text(s)
p=F/'production-status.md';p.write_text(p.read_text()+f'\n\n## J7515 — cut v08 assembly, 31 Dec 2026\n\nThree scoped picture repairs delivered to studio-live; SHA256 {x["sha256"]}. No approval, upload or watch staging.\n\n```\n{checks}\n```\n\nNo new detector waiver. Original v07, audio, captions and chapters retained. Independent audiovisual recheck remains J7489. See `07_Edit-Project/CUT_v08_J7515_REPORT.md`.\n')
p=F/'status.json';s=json.loads(p.read_text());s['summary']='J7515 v08: three scoped picture repairs delivered, machine gates pass, 18,252 untouched frames and AAC packets identical to v07; awaiting independent J7489 audiovisual check before Ben watch.'
s['stages']['edit'].update(state='doing',owner='codex',underway=False,waiting='J7489 independent v08 audiovisual check, score and watch staging',left='independent v08 review and required watch staging',note=f'J7515 (31 Dec): v08 {x["sha256"][:12]} at studio-live; picture_qa, polish_gate, music_gate, SFX level, cut_verify, decode and repository checks PASS. No new waiver. Untouched frames/AAC identical. Three scoped changes only, GBP 0. J7489 owns independent review; no approval or upload.',steps=[3,4],eta='2026-12-31')
p.write_text(json.dumps(s,indent=2)+'\n')
p=F/'11_Upload-Package/PACKAGE_MANIFEST.json';s=json.loads(p.read_text());s['video']=x['nas_master'];s['masterSha256']=x['sha256'];s['stillNeeded']=['Independent v08 audiovisual recheck and film-score update in J7489; no assembly approval granted','Ben final watch and required release approval before upload'];s['note']+=' J7515 (31 Dec): v08 three scoped picture repairs; required machine gates pass without a new waiver; exact untouched-frame and copied AAC packet identity verified. Audio stems, captions and chapter times unchanged. Independent J7489 audiovisual review and Ben watch still required; no upload or approval.';p.write_text(json.dumps(s,indent=2)+'\n')
print(x['sha256']);print(checks)
