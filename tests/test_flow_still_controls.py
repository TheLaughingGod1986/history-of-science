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
# J4863: the shared harness answers [] for the checked-radio query, so unknown_controls was never
# exercised. Teach this file's copy that query only; the production JS still runs unchanged.
RADIO_QUERY = "if (q === '[role=\"radio\"][aria-checked=\"true\"]') return controls.filter(n =>\n" \
    "      n.getAttribute('role') === 'radio' && n.getAttribute('aria-checked') === 'true');\n"
assert HARNESS.count("    return [];\n  },") == 1
HARNESS = HARNESS.replace("    return [];\n  },", "    " + RADIO_QUERY + "    return [];\n  },")
# Live Flow shape (J4863 probe): <button role=radio aria-checked=true> with innerText "image\nImage".
LIVE_IMAGE = {"role": "radio", "text": "image\nImage", "ariaChecked": "true"}
LIVE_VIDEO_OFF = {"role": "radio", "text": "videocam\nVideo", "ariaChecked": "false"}


def evidence(*, aspect="16:9", output="x1", ultra=True, price=0, account=ACCOUNT, label=None,
             quality="High", output_disabled=False, extra=(), obstructed=False, verify=False,
             mode=(LIVE_IMAGE, LIVE_VIDEO_OFF)):
    controls = [
        *mode,
        {"ariaLabel": "Google Account: " + account},
        {"ariaLabel": "Select model family", "text": "🍌 Nano Banana 2.1\narrow_drop_down"},
        {"ariaLabel": "Aspect ratio: " + (label or aspect), "text": aspect + "\narrow_drop_down"},
        {"role": "radio", "text": output, "ariaChecked": "true", "disabled": output_disabled},
        {"role": "radio", "text": quality, "ariaChecked": "true"},
        {"ariaLabel": "Start generation", "isCreate": True},
        *extra,
    ]
    body = ["Generating will use %s credits" % price, "12345 AI credits"] + (["ULTRA"] if ultra else [])
    result = subprocess.run(["node", "-e", HARNESS], input=json.dumps(dict(
        js=runner.STILL_EVIDENCE_JS, controls=controls, bodyLines=body, verifyTarget=True,
        obstructed=obstructed)),
        text=True, capture_output=True, check=True)
    data = json.loads(result.stdout)
    assert data["domClicks"] == 0
    return (data["ev"], data["out"]) if verify else data["ev"]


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

    def two_step_page(self, account_raw, settings_raw, *, after_account=None, after_settings=None,
                      open_account=True):
        """Scripted page: Account-only read, close, Settings-only read. No mouse."""
        page = Mock()
        queue = [
            {"backdrops": 0, "settings": 0},        # overlays closed before account read
            open_account,                            # OPEN_ACCOUNT_ONLY_JS
            account_raw,                             # STILL_EVIDENCE_JS with Account open
            after_account or {"backdrops": 0, "settings": 0},
            True,                                    # Settings trigger clicked
            after_settings or {"backdrops": 0, "settings": 1},
            settings_raw,                            # STILL_EVIDENCE_JS Settings-only
        ]
        def evaluate(script, arg=None):
            if "for (const b of document.querySelectorAll('.cdk-overlay-backdrop')) b.click()" in script:
                return None
            return queue.pop(0)
        page.evaluate.side_effect = evaluate
        return page

    def read_two_step(self, page):
        with patch.object(runner, "REQUIRED_ACCOUNT_SHA256", runner.account_sha256(ACCOUNT)):
            return runner.read_live_still_evidence(page, open_overlay=True)

    def test_two_step_account_then_settings_only_read(self):
        account_raw = dict(evidence(), models=[], prices=[], outputs=[], qualities=[], aspects=[])
        settings_raw = evidence(ultra=False)
        page = self.two_step_page(account_raw, settings_raw)
        result = self.read_two_step(page)
        self.assertTrue(result["ultra"])
        self.assertFalse(result["settings_snapshot_ultra"])
        self.assertIn("entitlement_read_at", result); self.assertIn("settings_read_at", result)
        self.assertEqual(result["balances"], [12345])
        page.mouse.click.assert_not_called()

    def test_two_step_refuses_missing_ultra_wrong_account_stale_or_backdrop(self):
        account_raw = dict(evidence(), models=[], prices=[])
        settings_raw = evidence(ultra=False)
        other = "other" + chr(64) + "example.invalid"
        cases = {
            "no ultra in account read": dict(account_raw=dict(account_raw, ultra=False)),
            "account changed between reads": dict(settings_raw=evidence(ultra=False, account=other)),
            "backdrop left after closing account": dict(after_account={"backdrops": 1, "settings": 0}),
            "settings obstructed by backdrop": dict(after_settings={"backdrops": 1, "settings": 1}),
            "account trigger missing": dict(open_account=False),
            "paid price in settings read": dict(settings_raw=evidence(ultra=False, price=20)),
        }
        for name, kw in cases.items():
            args = dict(account_raw=account_raw, settings_raw=settings_raw); args.update(kw)
            page = self.two_step_page(args.pop("account_raw"), args.pop("settings_raw"), **args)
            with self.subTest(name), self.assertRaises(runner.GuardError):
                self.read_two_step(page)
            page.mouse.click.assert_not_called()
        page = self.two_step_page(account_raw, settings_raw)
        clock = iter([1000.0, 1000.0 + runner.STILL_ENTITLEMENT_MAX_AGE_S + 1])
        with patch.object(runner.time, "monotonic", lambda: next(clock)), self.assertRaises(runner.GuardError):
            self.read_two_step(page)

    def test_account_backdrop_over_create_is_obstruction(self):
        # Review J4815 defect 1: the old single snapshot could never click; prove the guard
        # still refuses when Create is covered, and passes once only Settings is open.
        raw, out = evidence(obstructed=True, verify=True)
        self.assertEqual(out, {"ready": False, "reason": "Create obstructed", "evidence": raw})
        raw, out = evidence(ultra=False, verify=True)
        self.assertTrue(out["ready"])

    def test_disabled_x1_radio_refuses(self):
        raw = evidence(output_disabled=True)
        self.assertEqual(raw["outputs"], [])
        with self.assertRaises(runner.GuardError):
            self.validate(raw)

    def test_quality_drift_and_unknown_controls_refuse(self):
        for quality in ("Low", "Medium"):
            raw = evidence(quality=quality)
            self.assertEqual(raw["qualities"], [quality])
            with self.subTest(quality=quality), self.assertRaises(runner.GuardError):
                self.validate(raw)
        # High read, then drift to Low before Create: the synchronous check refuses.
        high = evidence()
        low = evidence(quality="Low")
        self.assertNotEqual(json.dumps(low), json.dumps(high))  # JS compares JSON.stringify
        for raw in (dict(evidence(), qualities=[]), dict(evidence(), unknown_controls=["Ultra HD"])):
            with self.assertRaises(runner.GuardError):
                self.validate(raw)

    def test_duplicate_or_malformed_aspect_trigger_refuses(self):
        dup = {"ariaLabel": "Aspect ratio: 16:9", "text": "16:9\narrow_drop_down"}
        raw = evidence(extra=(dup,))
        self.assertIn("DUPLICATE", raw["aspects"])
        with self.assertRaises(runner.GuardError):
            self.validate(raw)
        with self.assertRaises(runner.GuardError):
            self.validate(evidence(aspect="16:9", label="16:9 "))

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
        page.evaluate.return_value = {"aspects": ["16:9"], "outputs": ["x1"], "qualities": ["High"]}
        flow = SimpleNamespace(_open_prompt_settings_pill=Mock())
        with patch.dict(sys.modules, orbit_flow_veo_ui=flow):
            env["select_image_16x9"](page)
        for role, name in (("menuitemradio", "16:9 Widescreen"), ("radio", "x1"), ("radio", "High")):
            self.assertIn(((role,), {"name": name, "exact": True}), page.get_by_role.call_args_list)
        image = [c for c in page.get_by_role.call_args_list
                 if c.args == ("radio",) and isinstance(c.kwargs.get("name"), re.Pattern)]
        self.assertEqual(len(image), 1)
        pattern = image[0].kwargs["name"]
        for name in ("Image", "image Image"):
            self.assertTrue(pattern.search(name), name)
        for name in ("videocam Video", "Video", "image Images", "photo Image", "Image 2"):
            self.assertIsNone(pattern.search(name), name)
        page.mouse.click.assert_not_called()

    def test_unknown_dropdown_or_bad_output_readback_refuses(self):
        env = self.settings_env(); flow = SimpleNamespace(_open_prompt_settings_pill=Mock())
        for count, outputs in ((0, ["x1"]), (2, ["x1"]), (1, ["x2"])):
            page = Mock(); page.locator.return_value.count.return_value = count
            page.get_by_role.return_value.count.return_value = 1
            page.evaluate.return_value = {"aspects": ["16:9"], "outputs": outputs, "qualities": ["High"]}
            with patch.dict(sys.modules, orbit_flow_veo_ui=flow), self.assertRaises(RuntimeError):
                env["select_image_16x9"](page)

    def test_image_mode_radio_count_must_be_one(self):
        env = self.settings_env(); flow = SimpleNamespace(_open_prompt_settings_pill=Mock())
        for count in (0, 2):
            page = Mock(); page.locator.return_value.count.return_value = 1
            page.get_by_role.return_value.count.return_value = count
            page.evaluate.return_value = {"aspects": ["16:9"], "outputs": ["x1"], "qualities": ["High"]}
            with patch.dict(sys.modules, orbit_flow_veo_ui=flow), self.assertRaises(RuntimeError):
                env["select_image_16x9"](page)
            page.get_by_role.return_value.click.assert_not_called()


class LiveImageRadio(unittest.TestCase):
    """J4863: live Flow's checked Image radio reads "image Image"; it must not deadlock."""

    validate = StillControls.validate

    def test_live_image_radio_is_recognised(self):
        raw, out = evidence(verify=True)
        self.assertEqual(raw["unknown_controls"], [])
        self.assertEqual(self.validate(raw)["outputs"], ["x1"])
        self.assertTrue(out["ready"])
        plain = evidence(mode=({"role": "radio", "text": "Image", "ariaChecked": "true"},))
        self.assertEqual(plain["unknown_controls"], [])
        self.validate(plain)

    def test_video_or_unknown_mode_radio_refuses(self):
        for text in ("videocam\nVideo", "Video", "image\nImages", "photo\nImage", "image\nImage\nNew"):
            ctrl = {"role": "radio", "text": text, "ariaChecked": "true"}
            raw = evidence(mode=(ctrl,))
            with self.subTest(text=text):
                self.assertEqual(raw["unknown_controls"], [" ".join(text.split())])
                with self.assertRaises(runner.GuardError):
                    self.validate(raw)

    def test_disabled_image_radio_refuses(self):
        raw = evidence(mode=(dict(LIVE_IMAGE, disabled=True),))
        self.assertEqual(raw["unknown_controls"], ["DISABLED:Image"])
        with self.assertRaises(runner.GuardError):
            self.validate(raw)

    def test_live_image_with_x2_default_still_refuses(self):
        raw = evidence(output="x2")
        self.assertEqual(raw["unknown_controls"], [])
        with self.assertRaises(runner.GuardError):
            self.validate(raw)

    def test_duplicate_x1_radio_refuses(self):
        raw = evidence(extra=({"role": "radio", "text": "x1", "ariaChecked": "true"},))
        self.assertEqual(raw["outputs"], ["x1", "x1"])
        with self.assertRaises(runner.GuardError):
            self.validate(raw)


if __name__ == "__main__":
    unittest.main()
