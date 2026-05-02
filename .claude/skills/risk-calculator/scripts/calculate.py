#!/usr/bin/env python3
"""
CHA2DS2-VASc Score Calculator for Atrial Fibrillation Stroke Risk
Usage: python calculate.py input.json
"""

import json
import sys


# Annual stroke risk by total score (%, from validated Lip et al. cohort data)
STROKE_RISK = {
    0: 0.0,
    1: 1.3,
    2: 2.2,
    3: 3.2,
    4: 4.0,
    5: 6.7,
    6: 9.8,
    7: 9.6,
    8: 6.7,
    9: 15.2,
}


def get_recommendation(score, female):
    if score == 0:
        return "No anticoagulation recommended (low risk)."
    if score == 1 and female:
        return (
            "No anticoagulation recommended. A score of 1 due to female sex alone "
            "does not confer increased stroke risk. Reassess periodically."
        )
    if score == 1:
        return (
            "Anticoagulation may be considered (low-moderate risk). "
            "Reassess risk factors periodically per ACC/AHA guidelines."
        )
    return (
        "Oral anticoagulation recommended (high risk). "
        "A direct oral anticoagulant (DOAC) is preferred over warfarin "
        "in eligible patients per 2023 ACC/AHA guidelines."
    )


def calculate(data):
    chf             = bool(data.get("chf", False))
    hypertension    = bool(data.get("hypertension", False))
    age_gte_75      = bool(data.get("age_gte_75", False))
    diabetes        = bool(data.get("diabetes", False))
    stroke_tia      = bool(data.get("stroke_tia", False))
    vascular        = bool(data.get("vascular_disease", False))
    age_65_74       = bool(data.get("age_65_74", False))
    female          = bool(data.get("female", False))

    # Age 65-74 and age >=75 are mutually exclusive; >=75 takes precedence
    if age_gte_75:
        age_65_74 = False

    points = {
        "C  Congestive heart failure": (1 if chf else 0),
        "H  Hypertension":             (1 if hypertension else 0),
        "A2 Age >= 75":                (2 if age_gte_75 else 0),
        "D  Diabetes mellitus":        (1 if diabetes else 0),
        "S2 Stroke / TIA":             (2 if stroke_tia else 0),
        "V  Vascular disease":         (1 if vascular else 0),
        "A  Age 65-74":                (1 if age_65_74 else 0),
        "Sc Female sex":               (1 if female else 0),
    }

    total = sum(points.values())
    risk  = STROKE_RISK.get(total, 15.2)
    rec   = get_recommendation(total, female)

    return {
        "score": total,
        "max_score": 9,
        "annual_stroke_risk_pct": risk,
        "breakdown": points,
        "recommendation": rec,
    }


def format_output(result):
    lines = []
    lines.append(f"CHA2DS2-VASc Score: {result['score']} / {result['max_score']}")
    lines.append("")
    lines.append("Breakdown:")
    for factor, pts in result["breakdown"].items():
        lines.append(f"  {factor:<30} {pts} pt{'s' if pts != 1 else ''}")
    lines.append("")
    lines.append(f"Annual Stroke Risk: {result['annual_stroke_risk_pct']}%")
    lines.append("")
    lines.append("Recommendation (ACC/AHA 2023 Guidelines):")
    lines.append(f"  {result['recommendation']}")
    lines.append("")
    lines.append("⚠️  This is a clinical decision-support tool. Always apply clinical judgment.")
    return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: python calculate.py input.json")
        sys.exit(1)

    with open(sys.argv[1]) as f:
        data = json.load(f)

    result = calculate(data)
    print(format_output(result))

    # Also write structured JSON output alongside the input file
    out_path = sys.argv[1].replace(".json", "_result.json")
    with open(out_path, "w") as f:
        json.dump(result, f, indent=2)


if __name__ == "__main__":
    main()
