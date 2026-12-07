#!/usr/bin/env python3
"""J5050 (from J4212 768cf634) fresh private filter rehearsal. Preparation only: never pushes, never touches the source mirror or NAS.
Prints and records counts, paths and hashes only; the literal inventory stays mode 600 in scratch."""
import hashlib, json, os, re, subprocess, sys, datetime, pathlib, threading
HOS = "/Users/benjaminoats/YouTube/History Of Science"
sys.path.insert(0, HOS + "/scripts")
from test_email_ratchet import PATTERN  # studio personal-domain pattern (plain and escaped dots)
SRC = os.environ.get("J5050_SRC", "/Volumes/MiniWork/scratch/j5050-backup-20261207/hos-original.git")
OUT = pathlib.Path(os.environ.get("J5050_OUT", "/Volumes/MiniWork/scratch/j5050-rehearsal-20261207")); OUT.mkdir(exist_ok=True)
PINDIR = os.environ.get("J5050_PINDIR", HOS + "/jobs/reviews/J2537")
REH = OUT / "hos-rehearsal.git"
PRIV = OUT / "private"; PRIV.mkdir(mode=0o700, exist_ok=True)
RX = re.compile(PATTERN.encode(), re.I)
def git(repo, *a, inp=None):
    return subprocess.run(["git", "-C", str(repo), *a], input=inp, capture_output=True, check=True).stdout
def refs(repo):
    return dict(l.split(" ", 1)[::-1] for l in git(repo, "for-each-ref", "--format=%(objectname) %(refname)").decode().splitlines())
def scan(repo):
    oids = sorted({l.split()[0] for l in git(repo, "rev-list", "--objects", "--all").decode().splitlines()})
    p = subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def feed():  # feed from a thread: writing every oid before reading deadlocks on full pipes (v1 hung 30 Nov)
        p.stdin.write(("\n".join(oids) + "\n").encode()); p.stdin.close()
    th = threading.Thread(target=feed, daemon=True); th.start()
    objs, hit, occ, lits = {}, {}, 0, {}
    for _ in oids:
        oid, typ, size = p.stdout.readline().split(); data = p.stdout.read(int(size)); p.stdout.read(1)
        t = typ.decode(); objs[t] = objs.get(t, 0) + 1
        m = [x.group(0) for x in RX.finditer(data)]
        if m:
            hit[t] = hit.get(t, 0) + 1; occ += len(m)
            for x in m: lits[x] = lits.get(x, 0) + 1
    th.join(); p.wait()
    rn = sum(1 for r in refs(repo) if RX.search(r.encode()))
    distinct = {x.lower().replace(b"\\.", b".") for x in lits}
    return {"objects": objs, "affected_objects": hit, "occurrences": occ, "distinct_addresses": len(distinct),
            "ref_name_hits": rn}, lits
def tree(repo, ref):
    return {l.split(b"\t", 1)[1].decode(): l.split()[2].decode() for l in git(repo, "ls-tree", "-r", "-z", ref).split(b"\0") if l}
res = {"job": "J5050", "at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
       "scope": "private rehearsal only; studio personal-domain pattern, case-insensitive, plain and escaped dots; blobs, messages, author/committer/tagger identities",
       "source_mirror": SRC, "pushed": False, "notice_sent": False}
src_refs = refs(SRC); res["source_ref_count"] = len(src_refs)
res["source_refs_sha256"] = hashlib.sha256("".join(f"{v} {k}\n" for k, v in sorted(src_refs.items())).encode()).hexdigest()
res["source_main"] = src_refs["refs/heads/main"]; res["source_hos_desk"] = src_refs.get("refs/heads/hos-desk")
print("cloning private copy", flush=True)
if REH.exists(): sys.exit("rehearsal copy exists; refusing to reuse")
subprocess.run(["git", "clone", "--mirror", "--no-local", "-q", SRC, str(REH)], check=True)
git(REH, "remote", "remove", "origin")
print("scan before", flush=True)
res["before"], lits = scan(REH)
order = sorted(lits, key=len, reverse=True)
rep = PRIV / "replacements.txt"
with open(os.open(rep, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "wb") as f:
    for x in order: f.write(x + b"==>the account holder\n")
(PRIV / "pattern.txt").write_bytes(PATTERN.encode()); os.chmod(PRIV / "pattern.txt", 0o600)
pat = str(PRIV / "pattern.txt")
email_cb = (f"import re,hashlib\nP=re.compile(open({pat!r},'rb').read(),re.I)\n"
            "return (b'acct-'+hashlib.sha256(email.lower()).hexdigest()[:12].encode()+b'@example.invalid') if P.fullmatch(email.strip()) or P.search(email) else email")
name_cb = (f"import re\nP=re.compile(open({pat!r},'rb').read(),re.I)\nreturn P.sub(b'the account holder',name)")
print("filter-repo", flush=True)
subprocess.run(["git", "-C", str(REH), "filter-repo", "--force", "--replace-text", str(rep), "--replace-message", str(rep),
                "--email-callback", email_cb, "--name-callback", name_cb], check=True)
print("scan after", flush=True)
res["after"], left = scan(REH)
new_refs = refs(REH)
res["ref_count"] = len(new_refs); res["refs_unchanged_set"] = set(new_refs) == set(src_refs)
res["branches"] = sum(r.startswith("refs/heads/") for r in new_refs); res["tags"] = sum(r.startswith("refs/tags/") for r in new_refs)
res["other_refs"] = res["ref_count"] - res["branches"] - res["tags"]
cm = (REH / "filter-repo" / "commit-map").read_text().split("\n")[1:]
pairs = [l.split() for l in cm if l.strip()]
res["commits_mapped"] = len(pairs); res["commits_changed"] = sum(a != b for a, b in pairs)
res["commits_dropped"] = sum(set(b) == {"0"} for a, b in pairs)
for n in ("commit-map", "ref-map"):
    data = (REH / "filter-repo" / n).read_bytes(); (OUT / f"REHEARSAL_{n}.txt").write_bytes(data)
    res[f"{n}_sha256"] = hashlib.sha256(data).hexdigest()
res["rewritten_main"] = new_refs["refs/heads/main"]
st, nt = git(SRC, "rev-parse", "refs/heads/main^{tree}").decode().strip(), git(REH, "rev-parse", "refs/heads/main^{tree}").decode().strip()
res["main_tree"] = st; res["rewritten_main_tree"] = nt; res["main_tree_unchanged"] = st == nt
res["fsck"] = subprocess.run(["git", "-C", str(REH), "fsck", "--full", "--no-progress"], capture_output=True).returncode == 0
retained = []
for n in (551, 561, 651, None):
    if n:
        pin = json.load(open(f"{PINDIR}/RETAINED_PR_{n}_TREE" + ("_44cbd78a" if n == 561 else "") + ".json")); ref = "refs/heads/" + pin["headRefName"]
    else:
        pin = None; ref = "refs/heads/hos-desk"
    e = {"ref": ref, "pr": n or 180, "present": ref in src_refs}
    if e["present"]:
        a, b = tree(SRC, src_refs[ref]), tree(REH, new_refs[ref])
        e.update(old_commit=src_refs[ref], new_commit=new_refs[ref], files=len(a), paths_equal=set(a) == set(b),
                 unchanged_blobs=sum(a[p] == b.get(p) for p in a), changed_blobs=sum(a[p] != b.get(p) for p in a),
                 changed_paths=sorted(p for p in a if a[p] != b.get(p)))
        if pin:
            e["head_matches_pin"] = src_refs[ref] == pin["headRefOid"]
            e["pinned_inputs"] = len(pin["files"])
            e["pinned_inputs_changed"] = sorted(f["path"] for f in pin["files"] if b.get(f["path"]) != f["oid"])
    retained.append(e)
res["retained"] = retained
res["pinned_inputs_total"] = sum(e.get("pinned_inputs", 0) for e in retained)
res["pinned_inputs_changed_total"] = sum(len(e.get("pinned_inputs_changed", [])) for e in retained)
res["passed"] = bool(res["after"]["occurrences"] == 0 and res["after"]["ref_name_hits"] == 0 and res["refs_unchanged_set"]
                     and res["commits_dropped"] == 0 and res["fsck"] and res["main_tree_unchanged"] and res["pinned_inputs_changed_total"] == 0)
(OUT / "REHEARSAL_RESULT.json").write_text(json.dumps(res, indent=2))
print(json.dumps({k: v for k, v in res.items() if k != "retained"}, indent=2))
print("retained", [(e["ref"], e.get("files"), e.get("changed_blobs"), len(e.get("pinned_inputs_changed", []))) for e in retained])
sys.exit(0 if res["passed"] else 5)
