"""J6189: read-only snapshot of the shared Flow ledger under SharedFlowAccounting's writer lock. Never writes the ledger."""
import hashlib, importlib.util, json, sys, shutil, os
from pathlib import Path
# run from the HOS checkout root
BASE = Path('02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py')
assert hashlib.sha256(BASE.read_bytes()).hexdigest() == 'aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec'
spec = importlib.util.spec_from_file_location('j5730_base', BASE)
base = importlib.util.module_from_spec(spec); sys.modules[spec.name] = base; spec.loader.exec_module(base)
out = Path.home()/'_desk/J6189/private'
with base.SharedFlowAccounting() as acc:
    raw = acc.path.read_bytes()
    snap = acc.snapshot()
    snap2 = acc._parse_ledger_bytes(raw)
assert json.dumps(snap, sort_keys=True) == json.dumps(snap2, sort_keys=True)
h = hashlib.sha256(raw).hexdigest()
(out/'account.jsonl.snapshot').write_bytes(raw)
(out/'snapshot.json').write_text(json.dumps(snap, indent=1, sort_keys=True))
print('sha256', h, 'bytes', len(raw), 'lines', raw.count(b'\n'))
print('pending', snap['pending'], 'liability', snap['liability'], 'unposted', snap['unposted'], 'remaining', snap['remaining_reservations'])
print('active', sorted(k for k,v in snap['reservations'].items() if v['active']))
