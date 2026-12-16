"""Read-only module probe, temporary synthetic fixtures only; no driver/browser import."""
import importlib.util, json, os, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('pred_review', HERE.parent/'J6158_S1_v02/predecessor_check.py')
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
results = []
for case in ('baseline', 'symlink_exit_record', 'symlink_predecessor_evidence_directory', 'successor_evidence_regular_file', 'successor_output_regular_file'):
    with tempfile.TemporaryDirectory() as td:
        root = Path(td).resolve(); ev = root/'old_evidence'; ev.mkdir()
        attempt = ev/'P3_08b.attempt.json'; attempt.write_bytes(b'old attempt\n')
        log = root/'stop.log'; log.write_bytes(b'stopped\n')
        armed = root/'armed.py'; armed.write_bytes(b'old armed\n')
        done = root/'exit.done'; done.write_bytes(b'1\n')
        out = root/'old_output'; out.mkdir()
        se = root/'successor_evidence'; so = root/'successor_output'
        pins = {p: P._sha(p) for p in (attempt, log, armed)}
        if case == 'symlink_exit_record':
            real = root/'moved_exit.done'; done.rename(real); done.symlink_to(real)
        elif case == 'symlink_predecessor_evidence_directory':
            real = root/'moved_old_evidence'; ev.rename(real); ev.symlink_to(real, target_is_directory=True)
        elif case == 'successor_evidence_regular_file': se.write_bytes(b'collision\n')
        elif case == 'successor_output_regular_file': so.write_bytes(b'collision\n')
        try:
            rec = P.verify(dict(pending=False,liability=0,reservations={},charges={}),pinned=pins,done=done,j6115_evid=ev,j6115_out=out,s1_evid=se,s1_out=so)
            outcome = 'ACCEPTED' if rec['ok'] else 'OTHER'
        except SystemExit as e: outcome = 'STOP: '+str(e)
        results.append(dict(case=case,expected='ACCEPTED' if case=='baseline' else 'STOP',actual=outcome))
print(json.dumps(results,indent=2))
