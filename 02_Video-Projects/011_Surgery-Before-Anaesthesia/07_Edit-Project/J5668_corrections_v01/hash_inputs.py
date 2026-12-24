import json,hashlib,subprocess,sys
S="/Users/benjaminoats/YouTube/History Of Science/02_Video-Projects/011_Surgery-Before-Anaesthesia/07_Edit-Project/J5661_scene_scope_v01/SCENE_REPAIR_SCOPE.json"
d=json.load(open(S)); out=[]
for r in d['rows']:
    p=r['source_path']; h=hashlib.sha256(open(p,'rb').read()).hexdigest()
    pr=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-count_packets','-show_entries','stream=width,height,r_frame_rate,nb_read_packets,duration','-of','json',p],capture_output=True,text=True).stdout)['streams'][0]
    out.append(dict(row_id=r['row_id'],source_path=p,sha256=h,match_scope=h==r['source_sha256'],probe=pr,used_window=r['used_window'],timeline=r['timeline']))
    print(r['row_id'],h==r['source_sha256'],pr.get('nb_read_packets'),pr.get('duration'),flush=True)
json.dump(out,open(sys.argv[1],'w'),indent=1)
