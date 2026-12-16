import unittest
from evidence_match import triage

def entry(identifier, event="E-01", version="v1", **kwargs):
    return dict(case_id=identifier, event=event, version=version, evidence="synthetic fixture", **kwargs)

class TriageTests(unittest.TestCase):
    def test_candidate(self):
        self.assertEqual(triage(entry("q"), [entry("a")])["status"], "candidate")
    def test_partial_version(self):
        self.assertEqual(triage(entry("q"), [entry("a", version="v2")])["status"], "partial")
    def test_no_match(self):
        self.assertEqual(triage(entry("q"), [entry("a", event="E-02")])["status"], "no_match")
    def test_ambiguous(self):
        self.assertEqual(triage(entry("q"), [entry("a"), entry("b")])["status"], "hold")
    def test_safety(self):
        self.assertEqual(triage(entry("q", safety_hold=True), [entry("a")])["status"], "hold")
    def test_conflict(self):
        self.assertEqual(triage(entry("q"), [entry("a", conflict=True)])["status"], "hold")
    def test_evidence_required(self):
        bad = entry("a")
        bad["evidence"] = ""
        with self.assertRaises(ValueError):
            triage(entry("q"), [bad])

if __name__ == "__main__":
    unittest.main()
