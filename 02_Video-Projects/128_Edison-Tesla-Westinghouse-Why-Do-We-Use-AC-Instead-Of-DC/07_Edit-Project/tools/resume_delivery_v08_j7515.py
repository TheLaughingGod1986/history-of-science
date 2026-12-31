from pathlib import Path
import json
script=Path(__file__).with_name('check_v08_j7515.py').read_text()
# Resume only after the exact completed render and passing checks; never rerender.
exec(compile(script[:script.index('# Verify ALL')],str(Path(__file__)), 'exec'))
r=json.loads((Q/'GATE_EXIT_CODES.json').read_text())
assert len(r)==6 and all(v==0 for v in r.values()), r
assert json.loads((Q/'FRAME_IDENTITY.json').read_text())['pass']
exec(compile(script[script.index("print('GATES COMPLETE;"):],str(Path(__file__)), 'exec'))
