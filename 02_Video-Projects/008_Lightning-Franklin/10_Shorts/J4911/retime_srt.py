#!/usr/bin/env python3
"""J4911: map an SRT through verified VO-silence gap cuts (pre-cut timeline).
Asserts no cue boundary falls inside a cut."""
from __future__ import annotations

import ast
import re
import sys
from pathlib import Path


def tmap(t: float, cuts: list[tuple[float, float]]) -> float:
    out = t
    for a, b in cuts:
        assert not (a < t < b), ("cue boundary inside cut", t, a, b)
        if t >= b:
            out -= b - a
    return out


def parse_ts(s: str) -> float:
    h, m, r = s.split(":")
    sec, ms = r.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000.0


def fmt_ts(t: float) -> str:
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main() -> None:
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2])
    cuts = ast.literal_eval(sys.argv[3])
    txt = src.read_text(encoding="utf-8")
    out = re.sub(
        r"(\d\d:\d\d:\d\d,\d{3}) --> (\d\d:\d\d:\d\d,\d{3})",
        lambda m: f"{fmt_ts(tmap(parse_ts(m[1]), cuts))} --> {fmt_ts(tmap(parse_ts(m[2]), cuts))}",
        txt,
    )
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(out, encoding="utf-8")
    print(f"wrote {dst}")


if __name__ == "__main__":
    main()
