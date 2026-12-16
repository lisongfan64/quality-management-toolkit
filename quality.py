#!/usr/bin/env python3
"""Educational 8D, 5 Whys and conventional FMEA RPN checklist CLI.
Flags missing information rather than declaring root causes or approving actions.
Input: UTF-8 JSON object, see README for schema. No external services.
"""
import argparse
import json
import sys
import unittest

STAGES = {
    "D1": ("team",), "D2": ("problem", "scope", "quantification"),
    "D3": ("containment", "verification"),
    "D4": ("occurrence_cause", "escape_cause", "evidence"),
    "D5": ("corrective_action", "validation_plan"),
    "D6": ("implementation", "effectiveness_evidence"),
    "D7": ("prevention", "horizontal_deployment"),
    "D8": ("closure_review", "lessons_learned"),
}


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def audit_8d(report):
    if not isinstance(report, dict):
        raise ValueError("8d must be an object")
    result = []
    for stage, fields in STAGES.items():
        data = report.get(stage, {})
        if not isinstance(data, dict):
            raise ValueError(stage + " must be an object")
        missing = [key for key in fields if not nonempty(data.get(key))]
        result.append({"stage": stage, "missing": missing, "fields_present": not missing})
    return result


def audit_whys(items):
    if not isinstance(items, list):
        raise ValueError("whys must be a list")
    result = []
    for index, item in enumerate(items, 1):
        if not isinstance(item, dict):
            raise ValueError("why entries must be objects")
        missing = [key for key in ("question", "answer", "evidence") if not nonempty(item.get(key))]
        result.append({"step": index, "missing": missing})
    return result


def fmea(rows):
    if not isinstance(rows, list):
        raise ValueError("fmea must be a list")
    result = []
    for row in rows:
        if not isinstance(row, dict) or not nonempty(row.get("mode")):
            raise ValueError("each FMEA row needs a failure mode")
        scores = []
        for key in ("severity", "occurrence", "detection"):
            score = row.get(key)
            if type(score) is not int or not 1 <= score <= 10:
                raise ValueError(key + " must be an integer in 1..10")
            scores.append(score)
        result.append({"mode": row["mode"], "severity": scores[0], "occurrence": scores[1],
                       "detection": scores[2], "rpn": scores[0]*scores[1]*scores[2]})
    return sorted(result, key=lambda row: (-row["rpn"], -row["severity"], row["mode"]))


def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    return {"8d_checklist": audit_8d(data.get("8d", {})),
            "why_evidence": audit_whys(data.get("whys", [])),
            "fmea_rpn": fmea(data.get("fmea", [])),
            "notice": "Presence is not proof. RPN is not Action Priority or risk acceptance."}


class Tests(unittest.TestCase):
    def test_missing_8d(self):
        result = audit_8d({"D1":{"team":"Review team"}})
        self.assertTrue(result[0]["fields_present"])
        self.assertIn("problem", result[1]["missing"])

    def test_evidence(self):
        self.assertEqual(audit_whys([{"question":"Why?", "answer":"Unknown"}])[0]["missing"], ["evidence"])

    def test_rpn(self):
        row = fmea([{"mode":"Seal leak", "severity":8, "occurrence":3, "detection":4}])[0]
        self.assertEqual(row["rpn"], 96)
        with self.assertRaises(ValueError):
            fmea([{"mode":"Seal leak", "severity":11, "occurrence":3, "detection":4}])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful() else 1
    if not args.input:
        parser.error("provide JSON input or --self-test")
    try:
        with open(args.input, encoding="utf-8") as f:
            report = analyze(json.load(f))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
