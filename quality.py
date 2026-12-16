"""Educational 8D completeness, 5 Whys evidence and conventional FMEA RPN checklist."""
import argparse
import json
import sys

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
        missing = [key for key in ("question","answer","evidence") if not nonempty(item.get(key))]
        status = item.get("status", "unverified")
        if status not in ("unverified", "hypothesis", "verified", "rejected"):
            raise ValueError("status must be unverified, hypothesis, verified, or rejected")
        result.append({"step": index, "missing": missing, "declared_status": status,
                       "review_needed": bool(missing) or status != "verified"})
    return result


def scores(data):
    if not isinstance(data, dict):
        raise ValueError("FMEA score must be an object")
    result = {}
    for key in ("severity","occurrence","detection"):
        score = data.get(key)
        if type(score) is not int or not 1 <= score <= 10:
            raise ValueError(key + " must be an integer in 1..10")
        result[key] = score
    result["rpn"] = result["severity"]*result["occurrence"]*result["detection"]
    return result


def fmea(rows):
    if not isinstance(rows, list):
        raise ValueError("fmea must be a list")
    result = []
    for row in rows:
        if not isinstance(row, dict) or not nonempty(row.get("mode")):
            raise ValueError("each FMEA row needs a failure mode")
        before = scores(row)
        entry = {"mode": row["mode"], **before}
        if "after" in row:
            after = scores(row["after"])
            entry["after"] = after
            entry["rpn_reduction"] = before["rpn"] - after["rpn"]
            entry["review_needed"] = not nonempty(row.get("verification_evidence")) or after["severity"] != before["severity"]
        result.append(entry)
    return sorted(result, key=lambda row: (-row["rpn"], -row["severity"], row["mode"]))


def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    checklist = audit_8d(data.get("8d", {}))
    return {"8d_fields_present_count": sum(r["fields_present"] for r in checklist),
            "8d_checklist": checklist,
            "why_evidence": audit_whys(data.get("whys", [])),
            "fmea_rpn": fmea(data.get("fmea", [])),
            "notice": "Presence is not proof. RPN is not Action Priority or risk acceptance."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        import unittest
        return int(not unittest.TextTestRunner(verbosity=2).run(
            unittest.defaultTestLoader.loadTestsFromName("test_quality")).wasSuccessful())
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
