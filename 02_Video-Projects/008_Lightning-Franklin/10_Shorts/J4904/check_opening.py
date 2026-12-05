"""J4904: bounded, no-spend opening audit and local AV ripple-cut drafts.

Run from the HOS checkout. Never changes uploaded masters or release records.
All cuts are whole 30-fps frames inside measured VO silence; no speech retiming.
"""
import hashlib
import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAS = Path('/Volumes/data/studio-live/History Of Science/02_Video-Projects/008_Lightning-Franklin/10_Shorts')
CASES = [
    ('G0IcPkqhDCg', 'J4258/v02', 'hos_008_s05_franklins_bells_v02', 'qa/words.json',
     '99f840df76606a06ab27f20602d4696b1d82c1360502b4428a79d436584d6357', [(66/30,72/30),(170/30,175/30)]),
    ('Q06JznmpgyE', 'J4322/v03', 'hos_008_s06_marly_lightning_v03', 'words.json',
     'ca4e890b2838e6df1b6a7ccb665e6e050808d971dc1ca52bfd55b9a08ee4a384', [(61/30,71/30),(168/30,172/30)]),
    ('WRbU25M0joY', 'J4413/v04-final', 'hos_008_s07_leyden_jar_v04', None,
     'e08bd1ded93bd7c25ef4d3bfaa591c44341c37e1b2fa4e70d878c72cd817f4ff', []),
]

def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True)

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()

def silence(p):
    s=run(['ffmpeg','-hide_banner','-i',str(p),'-af','silencedetect=noise=-40dB:d=0.04','-f','null','-']).stderr
    events=[]; start=None
    for line in s.splitlines():
        m=re.search(r'silence_start: ([0-9.]+)',line)
        if m: start=float(m[1])
        m=re.search(r'silence_end: ([0-9.]+)',line)
        if m and start is not None:
            events.append({'start':start,'end':float(m[1]),'duration':round(float(m[1])-start,6)})
            start=None
    return events

def words(p):
    w=json.loads(p.read_text())
    return w.get('words',w) if isinstance(w,dict) else w

def word_summary(w):
    return {'first_word':w[0]['word'],'first_word_s':w[0]['start'],
      'gaps_over_0_4_s':[{'after':a['word'],'before':b['word'],'start':a['end'],'end':b['start'],
        'duration':round(b['start']-a['end'],6)} for a,b in zip(w,w[1:]) if a['end']<6 and b['start']-a['end']>0.400001]}

def shifted(t,cuts): return round(t-sum(max(0,min(t,b)-a) for a,b in cuts),6)

def main():
    results=[]
    for video_id,d,stem,wpath,expected,cuts in CASES:
        folder=NAS/d; master=folder/(stem+'.mp4'); vo=folder/'stems/vo.wav'
        actual=sha(master)
        assert actual==expected,(stem,actual)
        wp=folder/wpath if wpath else HERE.parent/'J4413/v04/words.json'
        w=words(wp); sil=silence(vo)
        result={'youtube_id':video_id,'master':str(master),'master_sha256':actual,
          'vo_sha256':sha(vo),'words_source':str(wp),'words_sha256':sha(wp),
          'before':word_summary(w),'acoustic_silences_opening_s':[e for e in sil if e['start']<6],
          'cuts_removed_s':cuts}
        if cuts:
            for a,b in cuts:
                assert any(e['start']<=a<b<=e['end'] for e in sil),'cut touches non-silence'
            out=NAS/'J4904'; out.mkdir(exist_ok=True)
            dest=out/(stem+'_gapclosed_J4904.mp4')
            destvo=out/(stem+'_gapclosed_J4904_vo.wav')
            assert not dest.exists() and not destvo.exists(),'never overwrite a draft'
            duration=float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(master)]).stdout)
            intervals=[]; pos=0
            for a,b in cuts: intervals.append((pos,a));pos=b
            intervals.append((pos,duration))
            fc=[]
            for i,(a,b) in enumerate(intervals):
                fc += [f'[0:v]trim=start={a:.9f}:end={b:.9f},setpts=PTS-STARTPTS[v{i}]',
                       f'[0:a]atrim=start={a:.9f}:end={b:.9f},asetpts=PTS-STARTPTS[a{i}]']
            fc.append(''.join(f'[v{i}][a{i}]' for i in range(len(intervals)))+f'concat=n={len(intervals)}:v=1:a=1[v][a]')
            run(['ffmpeg','-hide_banner','-loglevel','error','-i',str(master),'-filter_complex_threads','1','-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-movflags','+faststart',str(dest)])
            af=';'.join(f'[0:a]atrim=start={a:.9f}:end={b:.9f},asetpts=PTS-STARTPTS[a{i}]' for i,(a,b) in enumerate(intervals))+';'+''.join(f'[a{i}]' for i in range(len(intervals)))+f'concat=n={len(intervals)}:v=0:a=1[a]'
            run(['ffmpeg','-hide_banner','-loglevel','error','-i',str(vo),'-filter_complex',af,'-map','[a]','-c:a','pcm_s16le',str(destvo)])
            nw=[dict(x,start=shifted(x['start'],cuts),end=shifted(x['end'],cuts)) for x in w]
            (HERE/(video_id+'_words.json')).write_text(json.dumps({'words':nw},indent=2)+'\n')
            aftersil=silence(destvo)
            assert not [e for e in aftersil if e['start']<6 and e['duration']>.4]
            assert not word_summary(nw)['gaps_over_0_4_s']
            run(['ffmpeg','-v','error','-i',str(dest),'-f','null','-'])
            result['draft']={'file':str(dest),'sha256':sha(dest),'vo_file':str(destvo),'vo_sha256':sha(destvo),
              'duration_s':float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(dest)]).stdout),
              'after':word_summary(nw),'acoustic_silences_opening_s':[e for e in aftersil if e['start']<6],
              'decode':'PASS','speech_samples_removed':False,'removed_s':sum(b-a for a,b in cuts),
              'note':'AV ripple edit: burned captions, date card and title all advance after each cut. Full title now begins before 9 s; draft only, Chief review required. Existing sidecar captions must be retimed before any upload.'}
            assert 16<=result['draft']['duration_s']<=19
        assert sha(master)==expected
        results.append(result)
    (HERE/'MEASUREMENTS.json').write_text(json.dumps({'job':'J4904','agent':'macbook','noise_threshold_db':-40,'results':results},indent=2)+'\n')
    print(json.dumps([{'id':r['youtube_id'],'before':r['before'],'draft':r.get('draft',{}).get('file')} for r in results],indent=2))

# J4907 correction (Acting Chief Codex ruling, 5 Dec 2026): the single-pass loudnorm finish
# that used to be suggested here FAILED the unmodified opening gate (+2.4 dBTP), and the later
# limiter/clipping experiments also FAILED (-15.4 LUFS/-0.5 dBTP; -13.7 LUFS/+1.7 dBTP). None
# is a known fix; do not reuse them. Re-mixing a cut final AAC is the wrong layer: J4907 rebuilds
# from the source stems with the original builders' two-pass loudnorm (see 10_Shorts/J4907).
if __name__=='__main__':main()
