"""Reproduce J6244 findings at the reviewed PR head; no media or network."""
import json
import subprocess
import sys
import types
from pathlib import Path

HEAD = "fe40a47fcfbc1b1399796d3405cb1319233294a2"
ROOT = Path(__file__).resolve().parents[3]
REL = "00_Brand/Channel-Setup/tools/vo_check.py"
sys.path.insert(0, str(ROOT / Path(REL).parent))
module = types.ModuleType("reviewed_vo_check")
module.__file__ = str(ROOT / REL)
source = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{HEAD}:{REL}"], text=True)
exec(compile(source, module.__file__, "exec"), module.__dict__)
pairs = [
    ("missing decimal digit", "pulsed for one point eight milliseconds", "pulsed for one point milliseconds"),
    ("missing percentage", "Ninety percent of testers", "percent of testers"),
    ("missing currency amount", "two hundred thousand dollars in debt", "dollars in debt"),
    ("wrong day 3/23", "On the third of September, Fleming returned", "On 23 September, Fleming returned"),
    ("wrong day 25/5", "On Saturday the twenty-fifth of May, Florey injected", "On Saturday 5 May, Florey injected"),
    ("modal may mistaken for month", "We may first inspect the flask", "We first of May inspect the flask"),
]
results = []
for name, script, heard in pairs:
    a, b = module.norm(script), module.norm(heard)
    results.append(dict(case=name, script=script, heard=heard, script_tokens=a,
                        heard_tokens=b, incorrectly_equal=a == b))
print(json.dumps(dict(reviewed_head=HEAD, cases=results), indent=2))
assert all(row["incorrectly_equal"] for row in results), "Reviewed behaviour changed"
