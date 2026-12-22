import sys, json, re, difflib
script_md, asr_json, out_srt, out_rep = sys.argv[1:5]
lines = open(script_md, encoding="utf-8").read().split("\n")
prose = []
for l in lines:
    if l.strip() == "---": break
    s = l.strip()
    if not s or s.startswith("[") or s.startswith("#"): continue
    prose.append(s.replace("*", ""))
text = " ".join(prose)
stoks = text.split()
def norm(t): return re.sub(r"[^a-z0-9]", "", t.lower().replace("unlabelled","unlabeled"))
asr = json.load(open(asr_json))["words"]
an = [norm(w["w"]) for w in asr]; sn = [norm(t) for t in stoks]
sm = difflib.SequenceMatcher(None, sn, an, autojunk=False)
times = [None]*len(stoks); matched = 0; unmatched_asr = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2-i1):
            times[i1+k] = (asr[j1+k]["s"], asr[j1+k]["e"]); matched += 1
    else:
        if j2 > j1:
            if i2 > i1:  # spread the asr span over the script span
                s0, e0 = asr[j1]["s"], asr[j2-1]["e"]; n = i2-i1
                for k in range(n):
                    times[i1+k] = (s0+(e0-s0)*k/n, s0+(e0-s0)*(k+1)/n)
            unmatched_asr.append({"tag":tag,"script":" ".join(stoks[i1:i2]),"asr":" ".join(w["w"] for w in asr[j1:j2]),"t":asr[j1]["s"]})
        else:
            unmatched_asr.append({"tag":tag,"script":" ".join(stoks[i1:i2]),"asr":"","t":None})
# fill script words with no asr (deletes) by neighbours
for i in range(len(times)):
    if times[i] is None:
        p = next((times[k][1] for k in range(i-1,-1,-1) if times[k]), 0.0)
        n = next((times[k][0] for k in range(i+1,len(times)) if times[k]), p)
        times[i] = (p, max(p, n))
# cue building: sentence-aware, <=2 lines x 42 chars, <=6.5 s
cues = []; cur = []
def flush():
    if cur: cues.append(list(cur)); cur.clear()
for i, t in enumerate(stoks):
    cand = " ".join(stoks[j] for j in cur+[i])
    if cur and (len(cand) > 80 or times[i][1]-times[cur[0]][0] > 6.5): flush()
    cur.append(i)
    if re.search(r'[.?!]["”]?$', t) and len(" ".join(stoks[j] for j in cur)) > 30: flush()
    elif re.search(r'[.?!]["”]?$', t) and i+1 < len(times) and times[i+1][0]-times[i][1] > 0.6: flush()
flush()
def wrap(s):
    if len(s) <= 42: return s
    ws = s.split(); best = None
    for k in range(1, len(ws)):
        a, b = " ".join(ws[:k]), " ".join(ws[k:])
        sc = max(len(a), len(b))
        if best is None or sc < best[0]: best = (sc, a, b)
    return best[1] + "\n" + best[2]
def ts(x):
    ms = int(round(x*1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"
out = []; rows = []
for n, c in enumerate(cues):
    st = times[c[0]][0]; en = times[c[-1]][1] + 0.25
    nxt = times[cues[n+1][0]][0] if n+1 < len(cues) else 515.0
    en = min(en, nxt - 0.04); en = max(en, st + 0.8)
    txt = wrap(" ".join(stoks[j] for j in c)); rows.append((st, en, txt))
for n, (st, en, txt) in enumerate(rows, 1):
    out.append(f"{n}\n{ts(st)} --> {ts(en)}\n{txt}\n")
open(out_srt, "w", encoding="utf-8").write("\n".join(out))
rep = {"script_words": len(stoks), "asr_words": len(asr), "matched": matched, "match_ratio": round(matched/len(stoks), 4),
       "cues": len(rows), "first": rows[0][0], "last_end": rows[-1][1],
       "max_line": max(len(l) for r in rows for l in r[2].split("\n")),
       "max_lines": max(len(r[2].split("\n")) for r in rows),
       "overlaps": sum(1 for a, b in zip(rows, rows[1:]) if a[1] > b[0]),
       "min_dur": round(min(r[1]-r[0] for r in rows), 3), "max_dur": round(max(r[1]-r[0] for r in rows), 3),
       "diffs": unmatched_asr}
json.dump(rep, open(out_rep, "w"), indent=1, ensure_ascii=False)
print({k: v for k, v in rep.items() if k != "diffs"}); print("diff spans", len(unmatched_asr))
