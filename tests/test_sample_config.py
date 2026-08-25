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

    def test_shotcraft_adapter_locks_order_assets_and_determinism(self):
        shotcraft = self.config["shotcraft"]
        self.assertEqual(shotcraft["adapter"], "shotcraft-bridge")
        self.assertEqual(shotcraft["profile"], "fyf-9x16")
        self.assertEqual(shotcraft["workflowVersion"], "shotcraft-fyf-v1")
        self.assertEqual(shotcraft["minimumReadHoldSeconds"], 0.65)
        self.assertEqual(
            shotcraft["productionOrder"],
            [
                "lock_brief_claims_delivery",
                "assign_shot_card_and_hold_beat",
                "freeze_assets_and_layout_manifest",
                "build_visual_timing",
                "add_narration_music_sfx",
                "assemble_captions_and_safe_area",
                "run_project_and_bridge_checks",
                "decode_review_and_manifest",
            ],
        )
        self.assertFalse(shotcraft["assetCapture"]["allowLiveDataAtRender"])
        self.assertFalse(shotcraft["assetCapture"]["allowSensitiveData"])
        self.assertFalse(shotcraft["determinism"]["networkFetchAtRender"])
        self.assertEqual(
            self.config["hybridLayout"]["problemInventoryVisualSystem"],
            "problem-inventory-dashboard",
        )

    def test_shotcraft_order_is_required(self):
        config = copy.deepcopy(self.config)
        config["shotcraft"]["productionOrder"] = list(reversed(config["shotcraft"]["productionOrder"]))
        errors, _ = PREFLIGHT.validate_config(config, allow_placeholders=True)
        self.assertTrue(any("productionOrder" in item for item in errors))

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
            ["coverIntegratedVideo", "publishingCopyText"],
        )
        self.assertEqual(delivery["coverIntro"]["mode"], "prepend_static_silent")
        self.assertEqual(delivery["coverIntro"]["durationSeconds"], 0.6)
        self.assertEqual(delivery["coverIntro"]["contentStartsAtSeconds"], 0.6)
        self.assertEqual(
            delivery["publishingCopy"]["fields"],
            ["title", "body", "tags"],
        )
        self.assertFalse(delivery["publishingCopy"]["includePublishingStatus"])

    def test_content_example_has_one_copy_ready_publish_copy(self):
        with (ROOT / "assets" / "content-package.example.json").open(
            encoding="utf-8"
        ) as handle:
            content = json.load(handle)
        self.assertNotIn("publishingPlan", content)
        self.assertEqual(content["visualSystem"], "semantic-knowledge-graph")
        self.assertEqual(content["shotPlan"]["adapter"], "shotcraft-bridge")
        self.assertTrue(all(scene["shotcraftCard"] for scene in content["visualPlan"]))
        self.assertTrue(all(scene["approvedHoldSeconds"] >= 0.65 for scene in content["visualPlan"]))
        self.assertEqual(
            list(content["publishCopy"]),
            ["title", "body", "tags"],
        )
        self.assertGreaterEqual(len(content["publishCopy"]["tags"]), 3)

    def test_early_content_or_extra_publishing_field_is_rejected(self):
        config = copy.deepcopy(self.config)
        config["delivery"]["coverIntro"]["contentStartsAtSeconds"] = 0
        config["delivery"]["publishingCopy"]["fields"].append("status")
        errors, _ = PREFLIGHT.validate_config(config, allow_placeholders=True)
        self.assertTrue(any("synchronized content starts after it" in item for item in errors))
        self.assertTrue(any("exactly title, body, and tags" in item for item in errors))


if __name__ == "__main__":
    unittest.main()
