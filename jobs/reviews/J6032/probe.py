import contextlib, importlib.util, io, json, sys
from pathlib import Path
from unittest.mock import patch
root=Path(sys.argv[1])
sys.path.insert(0,str(root/'00_Brand/Channel-Setup/tools'))
import subprocess, types
v=types.ModuleType('vo_check_review_probe')
v.__file__=str(root/'00_Brand/Channel-Setup/tools/vo_check.py')
sys.modules[v.__name__]=v
source=subprocess.check_output(['git','show','ac4ac946adee9433717f32d87f2277309b83eb09:00_Brand/Channel-Setup/tools/vo_check.py'],cwd=root,text=True)
exec(compile(source,v.__file__,'exec'),v.__dict__)
cases=[('wrong year','In nineteen twenty-eight he returned','In 1929 he returned'),('missing thousand','two hundred thousand dollars in debt','two hundred dollars in debt'),('wrong day','On the twenty-fifth of May he returned','On the twenty-fourth of May he returned'),('correct year','In nineteen twenty-eight he returned','In 1928 he returned'),('missing eight','one point eight milliseconds elapsed','one point milliseconds elapsed')]
out=[]
for name,script,heard in cases:
 words=[(i*.2,i*.2+.15,w) for i,w in enumerate(heard.split())]
 stream=io.StringIO()
 with patch.object(sys,'argv',['vo_check','fixture.wav','--script','fixture.md','--part','2','--json']), patch.object(v,'probe_duration',return_value=3), patch.object(v,'loudness',return_value=(-23,-3)), patch.object(v,'silences',return_value=[]), patch.object(v,'script_lines',return_value=[script]), patch.object(v,'transcribe',return_value=words), patch.object(v.vo_endpoint,'measure_audio_endpoint',return_value={}), patch.object(v.vo_endpoint,'evaluate_endpoint_gate',return_value={'fails':[],'warns':[]}), contextlib.redirect_stdout(stream):
  code=v.main()
 result=json.loads(stream.getvalue())
 out.append(dict(case=name,script=script,heard=heard,exit=code,verdict=result['verdict'],fails=result['fails'],warns=result['warns']))
print(json.dumps({'note':'Deterministic main() decision-path probe; media measurements and ASR mocked. No audio perception or claim about real takes.','cases':out},indent=2))
