"""J4806: current Flow dropdown fixtures; no network or generation."""
import ast
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
RUNNER_PATH = ROOT / "02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py"
spec = importlib.util.spec_from_file_location("j4806_runner", RUNNER_PATH)
runner = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = runner
spec.loader.exec_module(runner)
STILL = ROOT / "02_Video-Projects/006_Trees-Are-Made-Of-Air/07_Edit-Project/_flow_still_v01.py"

# Reuse the existing DOM simulator, executing the production JS unchanged.
tree = ast.parse((ROOT / "tests/test_hos013_pass1_runner.py").read_text())
HARNESS = next(n.value.value for n in ast.walk(tree) if isinstance(n, ast.Assign)
               and any(isinstance(t, ast.Name) and t.id == "dom_harness" for t in n.targets))
ACCOUNT = "studio" + chr(64) + "example.invalid"


def evidence(*, aspect="16:9", output="x1", ultra=True, price=0, account=ACCOUNT, label=None):
    controls = [
        {"ariaLabel": "Google Account: " + account},
        {"ariaLabel": "Select model family", "text": "🍌 Nano Banana 2.1\narrow_drop_down"},
        {"ariaLabel": "Aspect ratio: " + (label or aspect), "text": aspect + "\narrow_drop_down"},
        {"role": "radio", "text": output, "ariaChecked": "true"},
        {"ariaLabel": "Start generation", "isCreate": True},
    ]
    body = ["Generating will use %s credits" % price, "12345 AI credits"] + (["ULTRA"] if ultra else [])
    result = subprocess.run(["node", "-e", HARNESS], input=json.dumps(dict(
        js=runner.STILL_EVIDENCE_JS, controls=controls, bodyLines=body, verifyTarget=True)),
        text=True, capture_output=True, check=True)
    data = json.loads(result.stdout)
    assert data["domClicks"] == 0
    return data["ev"]


class StillControls(unittest.TestCase):
    def validate(self, raw):
        page = Mock()
        page.evaluate.return_value = raw
        with patch.object(runner, "REQUIRED_ACCOUNT_SHA256", runner.account_sha256(ACCOUNT)):
            return runner.read_live_still_evidence(page)

    def test_current_dropdown_proves_exact_aspect(self):
        raw = evidence()
        self.assertEqual(raw["aspects"], ["16:9"])
        self.assertEqual(self.validate(raw)["outputs"], ["x1"])

    def test_wrong_or_conflicting_dropdown_refuses(self):
        for kwargs in ({"aspect": "4:3"}, {"label": "9:16"}, {"aspect": "UNKNOWN"}):
            with self.subTest(kwargs=kwargs), self.assertRaises(runner.GuardError):
                self.validate(evidence(**kwargs))

    def test_x2_missing_entitlement_paid_price_and_wrong_account_refuse(self):
        for kwargs in ({"output": "x2"}, {"ultra": False}, {"price": 20},
                       {"account": "other" + chr(64) + "example.invalid"}):
            with self.subTest(kwargs=kwargs), self.assertRaises(runner.GuardError):
                self.validate(evidence(**kwargs))
        for key in ("accounts", "aspects", "outputs", "prices", "balances"):
            raw = evidence(); raw[key] = []
            with self.subTest(missing=key), self.assertRaises(runner.GuardError):
                self.validate(raw)

    def test_reopen_uses_single_fresh_snapshot_never_copies_entitlement(self):
        raw = evidence(); closed = dict(raw, ultra=False, balances=[], models=[], prices=[])
        page = Mock(); page.evaluate.side_effect = [closed, True, True, raw]
        with patch.object(runner, "REQUIRED_ACCOUNT_SHA256", runner.account_sha256(ACCOUNT)):
            result = runner.read_live_still_evidence(page, open_overlay=True)
        self.assertTrue(result["ultra"])
        page.mouse.click.assert_not_called()
        page = Mock(); page.evaluate.side_effect = [closed, True, True, dict(raw, ultra=False)]
        with patch.object(runner, "REQUIRED_ACCOUNT_SHA256", runner.account_sha256(ACCOUNT)):
            with self.assertRaises(runner.GuardError):
                runner.read_live_still_evidence(page, open_overlay=True)

    def settings_env(self):
        tree = ast.parse(STILL.read_text())
        nodes = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in
                 {"select_image_16x9", "_pill_is_image_wide"}) or
                 (isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and
                  t.id == "STILL_SETTINGS_JS" for t in n.targets))]
        env = dict(re=re, v02=SimpleNamespace(pill_text=lambda p: "Nano Banana 2.1 crop_16_9 x1"))
        exec(compile(ast.Module(body=nodes, type_ignores=[]), str(STILL), "exec"), env)
        return env

    def test_landscape_fast_path_always_explicitly_sets_x1_and_aspect(self):
        env = self.settings_env(); page = Mock()
        page.locator.return_value.count.return_value = 1
        page.get_by_role.return_value.count.return_value = 1
        page.evaluate.return_value = {"aspects": ["16:9"], "outputs": ["x1"]}
        flow = SimpleNamespace(_open_prompt_settings_pill=Mock())
        with patch.dict(sys.modules, orbit_flow_veo_ui=flow):
            env["select_image_16x9"](page)
        for role, name in (("radio", "Image"), ("menuitemradio", "16:9 Widescreen"), ("radio", "x1")):
            self.assertIn(((role,), {"name": name, "exact": True}), page.get_by_role.call_args_list)
        page.mouse.click.assert_not_called()

    def test_unknown_dropdown_or_bad_output_readback_refuses(self):
        env = self.settings_env(); flow = SimpleNamespace(_open_prompt_settings_pill=Mock())
        for count, outputs in ((0, ["x1"]), (2, ["x1"]), (1, ["x2"])):
            page = Mock(); page.locator.return_value.count.return_value = count
            page.get_by_role.return_value.count.return_value = 1
            page.evaluate.return_value = {"aspects": ["16:9"], "outputs": outputs}
            with patch.dict(sys.modules, orbit_flow_veo_ui=flow), self.assertRaises(RuntimeError):
                env["select_image_16x9"](page)


if __name__ == "__main__":
    unittest.main()
