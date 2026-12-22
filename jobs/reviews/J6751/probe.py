"""Code-only regression probe; no audio perception or media processing."""
import json, subprocess, sys, types
from pathlib import Path
root = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(root / "00_Brand/Channel-Setup/tools"))
import test_vo_check
head = "ca77d27d68f46e7041a7f37a5a8ba8cfe64e51bf"
pairs = [("in twenty-one twenty-five", "in 2125"), ("one forty-second of the sample", "one 42nd of the sample")]
results = []
for rev in [head + "^", head]:
    module = types.ModuleType("vo_check_probe")
    module.__file__ = str(root / "00_Brand/Channel-Setup/tools/vo_check.py")
    code = subprocess.check_output(["git", "-C", str(root), "show", rev + ":00_Brand/Channel-Setup/tools/vo_check.py"], text=True)
    exec(compile(code, module.__file__, "exec"), module.__dict__)
    test_vo_check.vo_check = module
    for script, heard in pairs:
        exit_code, result = test_vo_check.Verdict().verdict(script, heard)
        results.append(dict(revision=rev, script=script, heard=heard, script_tokens=module.norm(script), heard_tokens=module.norm(heard), exit_code=exit_code, verdict=result["verdict"], fails=result["fails"]))
print(json.dumps(results, indent=2))
assert [r["verdict"] for r in results] == ["PASS", "PASS", "FAIL", "FAIL"]
