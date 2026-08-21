from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class RoutingExamplesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "assets" / "routing-examples.example.json").open(
            encoding="utf-8"
        ) as handle:
            cls.examples = json.load(handle)["examples"]

    def test_all_routes_are_represented(self):
        routes = {item["contentRoute"] for item in self.examples}
        self.assertEqual(
            routes, {"explanatory", "opinion", "courier_knowledge", "mixed"}
        )

    def test_every_example_declares_confirmation_and_reference(self):
        for item in self.examples:
            self.assertIn(item["confirmationStatus"], {"awaiting_user", "blocked_route"})
            self.assertTrue(item["reference"].startswith("references/"))
            self.assertTrue((ROOT / item["reference"]).is_file())
            self.assertTrue(item["viewerOutcome"])

    def test_mixed_route_stays_blocked(self):
        mixed = next(item for item in self.examples if item["contentRoute"] == "mixed")
        self.assertEqual(mixed["confirmationStatus"], "blocked_route")
        self.assertEqual(mixed["routeConfidence"], "low")


if __name__ == "__main__":
    unittest.main()
