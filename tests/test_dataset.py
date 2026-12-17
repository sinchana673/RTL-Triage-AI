import csv
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestSyntheticData(unittest.TestCase):
    def test_data_is_well_formed_and_separate(self):
        with (ROOT / "data/train.csv").open(encoding="utf-8", newline="") as f:
            train = list(csv.DictReader(f))
        with (ROOT / "data/test.jsonl").open(encoding="utf-8") as f:
            test = [json.loads(x) for x in f]
        self.assertGreaterEqual(len(train), 1000)
        self.assertEqual(len(test), 270)
        prompts = {x["prompt"] for x in train}
        self.assertEqual(len(prompts), len(train), "Unexpected exact train prompt duplicates")
        self.assertTrue(prompts.isdisjoint(x["prompt"] for x in test))
        self.assertEqual(len({x["id"] for x in test}), len(test))
        for item in train:
            completion = json.loads(item["completion"])
            self.check_label(item["prompt"], completion)
        for item in test:
            self.check_label(item["prompt"], item["expected"])

    def check_label(self, prompt, label):
        self.assertIn(label["evidence"], prompt)
        self.assertIn(label["blocker_class"], {
            "missing_module", "syntax_error", "include_not_found", "package_not_found",
            "parameter_width", "multiple_drivers", "width_mismatch", "unsupported_construct",
            "insufficient_log"})
        self.assertTrue(label["next_action_code"])
        self.assertIs(type(label["needs_more_context"]), bool)


if __name__ == "__main__":
    unittest.main()
