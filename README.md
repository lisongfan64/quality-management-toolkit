# Quality Management Toolkit

Local-first quality engineering education tools for documenting investigations and reviewing report completeness.

**Current scope:** initial public educational prototype, v0.2 development. This is neither a certification tool nor a safety assessment or production-approval system.

## Try it

Python 3.9+; standard library only. Download/clone and run:

```bash
python quality.py --self-test
python quality.py example_case.json
```

The included fictional case has only D1 and D2 complete according to the checklist. Possible causes are explicitly labeled hypotheses. Its illustrative FMEA values produce an initial conventional RPN of 96 and a proposed RPN of 32. The missing validation evidence triggers a review flag. None of those numbers represent a real customer's product or risk assessment.

## Input and output

The input JSON accepts three sections: `8d` for D1–D8 records, `whys` for a sequence of questions, answers, evidence and **declared** status, and `fmea` for failure modes, S/O/D and optional proposed scores and verification evidence. Review the complete example file for the schema.

- D1–D8: team, problem/scope, containment, occurrence and escape root cause, corrective action selection, implementation/effectiveness, preventive deployment, and closure.
- 5 Whys: checks each evidence field and reports hypotheses or unresolved items as requiring review.
- FMEA: calculates the conventional severity × occurrence × detection RPN; validates integer scores from 1–10 and displays before/after RPN. A severity change or absent verification evidence requires review.

## Repository map

| File | Purpose |
|---|---|
| quality.py | JSON checklist and RPN CLI |
| test_quality.py | Unit and fixture tests |
| example_case.json | Fictional investigation for learning |
| CONTRIBUTING.md | Contribution and maintenance process |
| CHANGELOG.md | Version changes |

## Limits

Completeness is not proof, a declared verified status is not independently verified, and RPN is not AIAG-VDA Action Priority or risk acceptance. Confirm causal hypotheses with appropriate evidence and qualified personnel; use applicable standards and approved processes. Do not commit actual customer complaints, engineering drawings or other confidential information.

## Next steps

Add report export, structured input schemas and training scenarios with explicit evidence. Refine review workflows based on reproducible issue reports.

## 中文简介

面向质量工程学习与客诉分析的本地工具：检查 8D 关键字段，标记 5Why 证据与假设，计算传统 FMEA RPN 及改善前后对照。不能替代根因验证、专业评审或风险批准。

## Evidence-aware case triage (experimental)

A separate deterministic matcher demonstrates how event/version provenance, explicit evidence and abstention can coexist in a local workflow. The matcher distinguishes a single candidate, a partial version match, no match, and a manual-review hold (ambiguity, conflict or an explicit safety hold). These are retrieval outcomes, **not causal diagnoses**.

```bash
python evidence_match.py synthetic_cases.json
python -m unittest discover -v
```

The example contains only fabricated inspection records. This is new independent educational code; it does not contain or reproduce any employer's internal software, documents or benchmark results. A future direction is to add authorization-bound ingestion and a synthetic evaluation set with stable regression cases.
