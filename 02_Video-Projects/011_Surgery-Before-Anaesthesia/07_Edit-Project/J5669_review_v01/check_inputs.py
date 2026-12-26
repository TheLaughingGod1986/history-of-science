"""Independent read-only J5669 file, decode, timing and PCM audit. No acceptance inferred."""
import concurrent.futures as cf
import hashlib
import json
import pathlib
import subprocess
import wave

HERE = pathlib.Path(__file__).resolve().parent
EDIT = HERE.parent
FILM = EDIT.parent
def read(p): return json.loads(p.read_text())
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1048576), b''): h.update(b)
    return h.hexdigest()
def audit(r):
    m = r['media']; p = m['path']; a,b = m['source_window_s']
    out = {'row_id':r['row_id'], 'path':p, 'expected_sha256':m['sha256'], 'source_window_s':[a,b], 'timeline_s':[r['in_s'],r['out_s']]}
    try:
        out['actual_sha256'] = sha(p)
        raw = json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',p]))
        v = next(s for s in raw['streams'] if s['codec_type']=='video')
        n,d = map(int,v['r_frame_rate'].split('/')); fps=n/d
        out.update(frames=int(v['nb_read_frames']), fps=fps, width=v['width'], height=v['height'],audio_streams=sum(s['codec_type']=='audio' for s in raw['streams']))
        out['native_duration_s']=out['frames']/fps
        out['shortfall_s']=max(0,b-out['native_duration_s'])
        out['hash_matches']=out['actual_sha256']==out['expected_sha256']
        proc=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',str(a),'-i',p,'-t',str(b-a),'-an','-f','null','-'],capture_output=True,text=True)
        out['decode_exit']=proc.returncode;out['decode_errors']=proc.stderr
    except Exception as e: out['error']=str(e)
    return out
def main():
    planpath=EDIT/'J5678_retime_v02/PICTURE_PLAN_v06b_j5678.json'
    plan=read(planpath); rows=plan['rows']; baseline=read(EDIT/'PICTURE_PLAN_v03.json')['rows']
    # J4643 accepted a dedicated closing source, replacing the rejected reuse proposal.
    def canonical(rid): return rid.replace('P5:16b_reuse_pocket_watch_to_globe','P5:16b_closing_watch_and_globe')
    old={canonical(r['row_id']):r for r in baseline}
    errors=[]
    for a,b in zip(rows,rows[1:]):
        if abs(a['out_s']-b['in_s'])>1e-6: errors.append(['gap',a['row_id'],b['row_id']])
    downstream=[r for r in rows if r['part']>1]
    if [r['row_id'] for r in downstream]!=[canonical(r['row_id']) for r in baseline if r['part']>1]: errors.append('downstream order')
    for r in downstream:
        o=old[r['row_id']]
        if any(abs(r[k]-(o[k]-13.92))>1e-6 for k in ['in_s','out_s']): errors.append(['retime',r['row_id']])
        if abs((r['out_s']-r['in_s'])-(r['media']['source_window_s'][1]-r['media']['source_window_s'][0]))>1e-6: errors.append(['source duration',r['row_id']])
    result={'job':'J5669','perception':'tools only; no motion or listening assessment','plan_sha256':sha(planpath),'baseline_rows':len(baseline),'final_rows':len(rows),'downstream_rows':len(downstream),'timing_errors':errors,'max_row_s':max(r['out_s']-r['in_s'] for r in rows),'unique_media_hashes':len(set(r['media']['sha256'] for r in rows))}
    result['input_hashes']=[{'path':p,'expected':h,'actual':sha(FILM/p)} for p,h in plan['input_hashes'].items()]
    with cf.ThreadPoolExecutor(max_workers=4) as pool: result['rows']=list(pool.map(audit,rows))
    scope=read(EDIT/'J5661_scene_scope_v01/SCENE_REPAIR_SCOPE.json')
    result['originals']=[{'row_id':r['row_id'],'expected':r['source_sha256'],'actual':sha(r['source_path'])} for r in scope['rows']]
    root=pathlib.Path(plan['vo_derivative']['path']).parents[1]
    op=root/'hos_011_vo_v01.wav';dp=pathlib.Path(plan['vo_derivative']['path'])
    with wave.open(str(op),'rb') as a,wave.open(str(dp),'rb') as b:
        a.setpos(round(86.8*a.getframerate()));b.setpos(round(72.88*b.getframerate()))
        at=a.readframes(a.getnframes());bt=b.readframes(b.getnframes())
        result['vo']={'original_sha256':sha(op),'derivative_sha256':sha(dp),'tail_equal':at==bt,'original_tail_sha256':hashlib.sha256(at).hexdigest(),'derivative_tail_sha256':hashlib.sha256(bt).hexdigest(),'original_frames':a.getnframes(),'derivative_frames':b.getnframes()}
    cues=read(EDIT/'J5678_retime_v02/OVERLAY_CUE_SCHEDULE_v05_j5678.json')['unified_timeline']
    result['cue_overlaps']=[]
    for i,a in enumerate(cues):
        for b in cues[i+1:]:
            if min(a['out_s'],b['out_s'])-max(a['in_s'],b['in_s'])>1e-6:result['cue_overlaps'].append([a,b])
    (HERE/'INPUT_AUDIT.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'rows':len(rows),'timing_errors':errors,'decode_or_hash_errors':[r['row_id'] for r in result['rows'] if r.get('error') or not r.get('hash_matches') or r.get('decode_exit') or r.get('decode_errors')], 'shortfalls':[(r['row_id'],r.get('shortfall_s')) for r in result['rows'] if r.get('shortfall_s',0)>0], 'cue_overlaps':len(result['cue_overlaps']),'tail_equal':result['vo']['tail_equal']},indent=2))
if __name__=='__main__': main()
