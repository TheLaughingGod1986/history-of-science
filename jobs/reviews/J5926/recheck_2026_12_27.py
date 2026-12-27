"""Read-only source/eligibility recheck. No archive or removal operations.

Gate text corrected 27 Dec 2026 (J7193, Chief FIX from J7188) WITHOUT re-running
this script. recheck_2026-12-27.json is the historical output of the earlier
text: its measurements stand, but its file-only execution_reason ("metadata
repair proposals have independent FIX reviews, no accepted restart") is an
obsolete interpretation. Claude accepted the repaired preparation-only proposal
on 20 Dec (HOS PR #1131 at 7c7677d4 merged 38b00200; J6472 PR #1221 merged
941c3978). Restart is barred because the separately reviewed integration
controller and the other gates in RESUME_2026-12-27.md do not exist yet.
"""
import datetime
import importlib.util
import json
import os
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
HOS = HERE.parents[2]
OWB = Path.home() / 'YouTube/orbit-with-ben'
spec = importlib.util.spec_from_file_location('approved_preflight', HOS / 'jobs/reviews/J4981/r2_preflight.py')
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
rows = json.loads((HOS / 'jobs/reviews/J4981/roots_r2.json').read_text())
queue = json.loads((OWB / 'jobs/queue.json').read_text())['jobs']
byid = {j['id']: j for j in queue}
prs = json.loads(subprocess.check_output(['gh', 'pr', 'list', '--repo', 'TheLaughingGod1986/history-of-science', '--state', 'open', '--limit', '200', '--json', 'number,headRefName,title']))
processes = subprocess.check_output(['ps', '-axo', 'pid=,command='], text=True).splitlines()
worktrees = subprocess.check_output(['git', '-C', str(Path(p.HOS)), 'worktree', 'list', '--porcelain'], text=True)
results = []
for row in rows:
    root = row['root']
    expanded = os.path.expanduser(root)
    ids = row.get('jobs') or [row['job']]
    job_states = {i: byid.get(i, {}).get('status', 'missing') for i in ids}
    pr_hits = [x['number'] for x in prs if any(i.lower() in (x['headRefName']+' '+x['title']).lower() for i in ids)]
    aliases = [root, expanded]
    active_hits = []
    for j in queue:
        if j['id'] == 'J5926' or j.get('status') not in ('claimed', 'open', 'queued', 'waiting', 'blocked'):
            continue
        if any(a in json.dumps(j) for a in aliases):
            active_hits.append(j['id'])
    process_hits = [int(line.split(None, 1)[0]) for line in processes if any(a in line for a in aliases)]
    dest = row['archive_destination'].replace('<YYYY-MM-DD>', '2026-12-27').rstrip('/')
    verdict, reasons = p.dest_preflight(row, dest)
    rec = dict(root=root, job_status=job_states, open_pr_numbers=pr_hits,
               active_queue_references=active_hits, process_pids=process_hits,
               registered_live_worktree=f'worktree {expanded}\n' in worktrees,
               source_exists=os.path.lexists(expanded), marker_exists=os.path.lexists(os.path.join(expanded, 'MOVED_TO_NAS.txt')),
               destination=dest, destination_verdict=verdict, destination_reasons=reasons,
               execution='SKIPPED', copied=False, removed=False)
    if not row.get('file_only'):
        rec['preservation'] = 'EXCLUDED: approved metadata and commit-map missing; see preservation_2026-12-27.json'
    rec['execution_reason'] = ('source validation STOP' if verdict == 'STOP' else
                               'preservation EXCLUDED' if not row.get('file_only') else
                               'J5926 restart remains barred: preparation-only helper accepted 20 Dec (PR #1131/#1221), '
                               'but no independently reviewed integration controller or bounded proof exists')
    results.append(rec)
out = dict(checked_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
           mode='read only; original helper unchanged; no NAS writes or removals',
           roots=results)
(HERE / 'recheck_2026-12-27.json').write_text(json.dumps(out, indent=2)+'\n')
for x in results:
    print(x['root'], x['destination_verdict'], '; '.join(x['destination_reasons'][:2]))
