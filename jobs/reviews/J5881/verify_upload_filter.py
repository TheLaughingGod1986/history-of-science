"""J5881: compare a Vercel CLI `deploy --dry --json` inventory with the closed .vercelignore allowlist.

Usage: python3 verify_upload_filter.py <repo-root checkout> <dry.json>. Prints counts and paths only (no file contents).
Exit 0 only if the dry file set equals the tracked allowlisted files, with nothing outside 07_Content-Ops,
no env/credential/linkage/log file and no media. Run from a clean checkout before any root deploy."""
import json, subprocess, sys, re
wt, dry = sys.argv[1], sys.argv[2]
d = json.load(open(dry))
got = {f['path'] for f in d['files']}
tracked = subprocess.run(['git','-C',wt,'ls-files','07_Content-Ops'],capture_output=True,text=True).stdout.split('\n')
A='07_Content-Ops/'
TOP={'package.json','package-lock.json','next.config.ts','tsconfig.json','postcss.config.mjs','prisma.config.ts','vercel.json'}
def allowed(p):
    r=p[len(A):]
    if r in TOP: return True
    if r.startswith(('src/','public/','prisma/migrations/')): return True
    return r in {'prisma/schema.prisma','scripts/with-direct-url.mjs','scripts/vercel-ignore-build.sh'}
MEDIA=re.compile(r'\.(png|jpe?g|webp|gif|mp4|mov|m4a|mp3|wav|aac|sf2)$',re.I)
FORBID=re.compile(r'(^|/)(\.env[^/]*|\.vercel|\.next|node_modules|[^/]*\.(pem|key|p12|log))(/|$)')
exp={p for p in tracked if p and allowed(p) and not MEDIA.search(p)}
outside=[p for p in got if not p.startswith(A)]
notallowed=[p for p in got if p.startswith(A) and not allowed(p)]
forb=[p for p in got if FORBID.search(p) or MEDIA.search(p)]
missing=sorted(exp-got); extra=sorted(got-exp)
print(json.dumps(dict(fileCount=d['fileCount'],totalSize=d['totalSize'],ignoredCount=d['ignoredCount'],
 expected_tracked=len(exp),missing_from_dry=missing,extra_in_dry=extra,outside_app=len(outside),
 not_in_allowlist=notallowed,forbidden=forb),indent=1))
sys.exit(1 if (missing or extra or outside or notallowed or forb) else 0)
