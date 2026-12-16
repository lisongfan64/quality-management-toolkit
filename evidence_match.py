"""Explainable evidence triage over user-authorized, structured case records.

A candidate is never a root-cause determination. No fuzzy retrieval or network use.
"""
from typing import Dict, List, Any

REQUIRED = ("case_id", "event", "version", "evidence")


def triage(query: Dict[str, Any], cases: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Return a deterministic status, candidates, and evidence; abstain on conflicts."""
    for case in [query] + cases:
        if any(not isinstance(case.get(k), str) or not case[k].strip() for k in REQUIRED):
            raise ValueError("case_id, event, version and evidence must be nonempty strings")
    if len({case["case_id"] for case in cases}) != len(cases):
        raise ValueError("case IDs must be unique")
    if query.get("safety_hold") is True or query.get("conflict") is True:
        return {"status": "hold", "reason": "manual evidence or safety review required", "candidates": []}
    candidates = [
        {"case_id": c["case_id"], "evidence": c["evidence"],
         "version_match": c["version"] == query["version"]}
        for c in cases if c["event"] == query["event"]
    ]
    candidates.sort(key=lambda c: (not c["version_match"], c["case_id"]))
    exact = [c for c in candidates if c["version_match"]]
    if any(c.get("conflict") is True or c.get("safety_hold") is True
           for c in cases if c["event"] == query["event"]):
        status, reason = "hold", "a matching record requires manual review"
    elif len(exact) == 1:
        status, reason = "candidate", "one record shares the event and version"
    elif len(exact) > 1:
        status, reason = "hold", "multiple equally applicable records"
    elif candidates:
        status, reason = "partial", "event matches but version differs"
    else:
        status, reason = "no_match", "no record shares the event"
    return {"status": status, "reason": reason, "candidates": candidates}


if __name__ == "__main__":
    import json
    import sys
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python evidence_match.py synthetic_cases.json")
    with open(sys.argv[1], encoding="utf-8") as file:
        data = json.load(file)
    print(json.dumps(triage(data["query"], data["cases"]), indent=2, ensure_ascii=False))
