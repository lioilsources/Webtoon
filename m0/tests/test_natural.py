"""Photoreal (natural) prompts: an object insert must not ask for people."""
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import prompts  # noqa: E402

DATA = HERE.parent.parent / "data"


class NaturalEmptyPanel(unittest.TestCase):
    def setUp(self):
        self.styles = json.loads((DATA / "styles.json").read_text(encoding="utf-8"))
        self.world = json.loads((DATA / "stories/gb_cekarna_real_p8/world.json").read_text(encoding="utf-8"))

    def build(self, panel):
        return prompts.build(panel, self.world, self.styles, preset_id="cekarna_real")

    def test_object_insert_drops_people(self):
        out = self.build({"shot": "close-up", "location_id": "l_obchodak", "characters": [],
                          "visual_tags": ["gold wristwatch on a table"]})
        self.assertNotIn("actors in costume", out["positive"])
        self.assertNotIn("skin", out["positive"])
        self.assertNotIn("performance", out["positive"])
        self.assertIn("person", out["negative"])

    def test_character_panel_keeps_actors(self):
        out = self.build({"shot": "medium", "location_id": "l_obchodak",
                          "characters": [{"id": "putin_cekarna"}], "visual_tags": ["standing"]})
        self.assertIn("actors in costume", out["positive"])


if __name__ == "__main__":
    unittest.main()
