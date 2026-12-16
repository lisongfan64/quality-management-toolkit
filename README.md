# Quality Management Toolkit

Practical local-first quality engineering helpers for training, investigation documentation and reproducible checks.

**Status:** Initial educational prototype. Not a certification, safety assessment or production approval tool.

## Quick start

Python 3.9+; no dependencies.

    python quality.py --self-test

Create case.json with a fictional quality case:

    {
      "8d": {"D1":{"team":"Quality and process engineers"},
              "D2":{"problem":"Leak found at inspection","scope":"Pilot lot","quantification":"2 of 20 samples"}},
      "whys": [{"question":"Why did the joint leak?","answer":"Possible insufficient seating","evidence":"Pending dimensional inspection"}],
      "fmea": [{"mode":"Seal leak","severity":8,"occurrence":3,"detection":4}]
    }

Run:

    python quality.py case.json

The resulting JSON shows missing D1–D8 fields, missing evidence entries in the why-chain, and conventional FMEA RPN (severity × occurrence × detection). In this fictional example the RPN is 96.

## Interpretation

- D1–D8 covers team, problem, containment, cause and escape cause, correction selection, implementation and effectiveness, prevention/horizontal deployment, and closure/lessons.
- A filled evidence field is not verified evidence. Confirm root causes with appropriate investigation and testing. Five Whys may need fewer or more questions.
- The RPN calculator uses 1–10 inputs. Equal RPNs may conceal different severity profiles. It does not calculate AIAG-VDA Action Priority or approve risk acceptance. Use the applicable standard and qualified personnel.

## Roadmap

- Add structured sample cases and JSON schema validation.
- Export Markdown or CSV evidence checklists.
- Extend training examples based on reviewer feedback.

Contributions using fictional or authorized nonconfidential cases are welcome. MIT license.

## 中文简介

针对质量工程学习与客诉分析的辅助工具：检查 8D 报告关键字段是否齐全，梳理 5Why 证据，计算传统 FMEA 风险优先数（RPN）。不能代替根因验证或风险批准。
