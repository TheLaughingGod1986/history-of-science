#!/usr/bin/env python3
"""J4907: map an SRT through the gap cuts (pre-cut timeline). Asserts no cue boundary falls inside a cut."""
import re, sys
src, dst, cuts = sys.argv[1], sys.argv[2], eval(sys.argv[3])
def tmap(t):
    o = t
    for a, b in cuts:
        assert not (a < t < b), ("cue boundary inside cut", t, a, b)
        if t >= b: o -= b - a
    return o
def p(s):
    h, m, r = s.split(":"); sec, ms = r.split(","); return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000
def f(t):
    ms = int(round(t*1000)); return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"
txt = open(src, encoding="utf-8").read()
out = re.sub(r"(\d\d:\d\d:\d\d,\d{3}) --> (\d\d:\d\d:\d\d,\d{3})", lambda m: f"{f(tmap(p(m[1])))} --> {f(tmap(p(m[2])))}", txt)
open(dst, "w", encoding="utf-8").write(out); print(out)
