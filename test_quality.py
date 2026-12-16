import json
import unittest
from pathlib import Path
from quality import audit_8d, audit_whys, fmea, analyze

ROOT = Path(__file__).parent


class QualityTests(unittest.TestCase):
    def test_missing_fields(self):
        report = audit_8d({"D1":{"team":"Review team"}})
        self.assertTrue(report[0]["fields_present"])
        self.assertIn("problem", report[1]["missing"])

    def test_evidence_and_status(self):
        report = audit_whys([{"question":"Why?","answer":"Possibly poor seating","evidence":"Pending",
                              "status":"hypothesis"}])
        self.assertTrue(report[0]["review_needed"])
        self.assertEqual(report[0]["missing"], [])

    def test_missing_evidence(self):
        self.assertIn("evidence", audit_whys([{"question":"Why?","answer":"Unknown"}])[0]["missing"])

    def test_rpn_before_after(self):
        report = fmea([{"mode":"Seal leak","severity":8,"occurrence":3,"detection":4,
                        "after":{"severity":8,"occurrence":2,"detection":2}}])[0]
        self.assertEqual(report["rpn"], 96)
        self.assertEqual(report["after"]["rpn"], 32)
        self.assertEqual(report["rpn_reduction"], 64)
        self.assertTrue(report["review_needed"])

    def test_invalid_scores(self):
        with self.assertRaises(ValueError):
            fmea([{"mode":"x","severity":11,"occurrence":3,"detection":4}])
        with self.assertRaises(ValueError):
            fmea([{"mode":"x","severity":True,"occurrence":3,"detection":4}])

    def test_fixture(self):
        report = analyze(json.loads((ROOT/"example_case.json").read_text(encoding="utf-8")))
        self.assertEqual(report["8d_fields_present_count"], 2)
        self.assertEqual(report["fmea_rpn"][0]["rpn"], 96)
        self.assertTrue(report["why_evidence"][0]["review_needed"])


if __name__ == "__main__":
    unittest.main()
