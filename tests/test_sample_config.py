from __future__ import annotations

import copy
import importlib.util
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "preflight.py"
SPEC = importlib.util.spec_from_file_location("preflight", SCRIPT)
assert SPEC and SPEC.loader
PREFLIGHT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PREFLIGHT)


class SampleConfigTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "assets" / "pipeline.example.json").open(encoding="utf-8") as handle:
            cls.config = json.load(handle)

    def test_sample_is_structurally_valid_when_placeholders_are_allowed(self):
        errors, warnings = PREFLIGHT.validate_config(
            self.config, allow_placeholders=True
        )
        self.assertEqual(errors, [])
        self.assertTrue(any("placeholder remains" in item for item in warnings))

    def test_live_mode_rejects_placeholders(self):
        errors, _ = PREFLIGHT.validate_config(
            self.config, allow_placeholders=False
        )
        self.assertTrue(any("placeholder remains" in item for item in errors))

    def test_invalid_duration_is_rejected(self):
        config = copy.deepcopy(self.config)
        config["video"]["minDurationSeconds"] = 80
        errors, _ = PREFLIGHT.validate_config(config, allow_placeholders=True)
        self.assertTrue(any("duration" in item for item in errors))

    def test_personal_absolute_path_is_rejected(self):
        config = copy.deepcopy(self.config)
        config["projectRoot"] = str(Path.home() / "private-project")
        errors, _ = PREFLIGHT.validate_config(config, allow_placeholders=True)
        self.assertTrue(any("personal absolute path" in item for item in errors))

    def test_automatic_publishing_is_rejected(self):
        config = copy.deepcopy(self.config)
        config["compliance"]["automaticPublishing"] = True
        errors, _ = PREFLIGHT.validate_config(config, allow_placeholders=True)
        self.assertTrue(any("automaticPublishing" in item for item in errors))

    def test_streamlined_delivery_defaults_are_valid(self):
        delivery = self.config["delivery"]
        self.assertEqual(
            delivery["userFacingArtifacts"],
            ["coverIntegratedVideo", "publishingPlanText"],
        )
        self.assertEqual(delivery["coverIntro"]["fullHoldSeconds"], 0.45)
        self.assertEqual(delivery["coverIntro"]["fadeEndSeconds"], 0.6)
        self.assertEqual(delivery["coverIntro"]["audioStartsAtSeconds"], 0)
        self.assertEqual(
            delivery["publishingPlan"]["fields"],
            ["title", "body", "tags"],
        )
        self.assertFalse(delivery["publishingPlan"]["includePublishingStatus"])

    def test_delayed_audio_or_extra_publishing_field_is_rejected(self):
        config = copy.deepcopy(self.config)
        config["delivery"]["coverIntro"]["audioStartsAtSeconds"] = 0.6
        config["delivery"]["publishingPlan"]["fields"].append("status")
        errors, _ = PREFLIGHT.validate_config(config, allow_placeholders=True)
        self.assertTrue(any("audio and the first keyframe start at 0" in item for item in errors))
        self.assertTrue(any("exactly title, body, and tags" in item for item in errors))


if __name__ == "__main__":
    unittest.main()
