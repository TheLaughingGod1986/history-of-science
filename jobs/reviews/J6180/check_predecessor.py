"""Read-only J6180 commissioning check; never invokes the adapter or a browser."""
import hashlib, importlib.util, json, sys
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
D=ROOT/'jobs/reviews/J6158_S1_v03'
BASE=ROOT/'02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def load(name,p):
 s=importlib.util.spec_from_file_location(name,p); m=importlib.util.module_from_spec(s); sys.modules[name]=m; s.loader.exec_module(m); return m
assert sha(BASE)=='aa1a51166be7b09e5a9a5034741a1e98438e755ba5375d28f1394fc07202d1ec'
hashes=json.loads((D/'HASHES.json').read_text())
assert all(sha(D/n)==h for n,h in hashes.items())
base=load('j5730_base',BASE); pc=load('j6180_predecessor',D/'predecessor_check.py')
with base.SharedFlowAccounting() as acc:
 before=acc.path.read_bytes(); snap=acc.snapshot(); checked=pc.verify(snap); after=acc.path.read_bytes()
 assert before==after
 out=dict(at=datetime.now(timezone.utc).isoformat(),accepted_hashes_verified=len(hashes),writer_lock_held=True,ledger_unchanged=True,ledger_sha256=hashlib.sha256(before).hexdigest(),ledger_bytes=len(before),ledger_events=len(before.splitlines()),pending=snap['pending'],liability=snap['liability'],unposted=snap['unposted'],active_reservations=sorted(k for k,v in snap['reservations'].items() if v['active']),predecessor=checked,creates=0,attachments=0,credits=0,browser_invoked=False)
print(json.dumps(out,indent=2))
