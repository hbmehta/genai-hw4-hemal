---
name: risk-calculator
description: >
  Calculates the CHA₂DS₂-VASc score for stroke risk in patients with atrial fibrillation.
  Returns the total score, estimated annual stroke risk percentage, and anticoagulation
  recommendation based on current ACC/AHA guidelines. Use this skill whenever the user
  provides patient information and asks about AF stroke risk, CHA₂DS₂-VASc score,
  anticoagulation decision-making, or thromboembolic risk in atrial fibrillation.
  Accepts both natural language descriptions ("65-year-old female with diabetes") and
  structured input (factor: yes/no lists).
---

# CHA₂DS₂-VASc Risk Calculator

## What this skill does

Calculates the CHA₂DS₂-VASc score for a patient with atrial fibrillation and returns:
- The total score (0–9)
- Estimated annual stroke risk (%)
- Anticoagulation recommendation per ACC/AHA guidelines

## When NOT to use this skill

- Patient does not have atrial fibrillation — this score applies only to AF
- User is asking about bleeding risk — that requires HAS-BLED (different score)
- User asks for a specific drug recommendation — provide guideline-based class recommendations only, not prescriptions

## Inputs

Accept either format:

**Natural language:**
> "65-year-old female with hypertension, diabetes, and a prior stroke"

**Structured:**
> C: No, H: Yes, A2: No, D: Yes, S2: Yes, V: No, A: No, Sc: Yes

If any factor is ambiguous or not mentioned, ask the user to clarify before running the script.

## CHA₂DS₂-VASc Factors

| Factor | Criteria | Points |
|--------|----------|--------|
| C — Congestive heart failure | History of CHF or LVEF < 40% | 1 |
| H — Hypertension | BP > 140/90 or on antihypertensive therapy | 1 |
| A₂ — Age ≥ 75 years | Age 75 or older | 2 |
| D — Diabetes mellitus | Fasting glucose > 125 mg/dL or on treatment | 1 |
| S₂ — Stroke / TIA / thromboembolism | Prior history | 2 |
| V — Vascular disease | Prior MI, peripheral artery disease, or aortic plaque | 1 |
| A — Age 65–74 years | Age between 65 and 74 | 1 |
| Sc — Sex category | Female sex | 1 |

**Maximum score: 9**
Note: A₂ and A are mutually exclusive — a patient aged ≥75 gets 2 points (A₂), not 3.

## Steps

1. Extract each CHA₂DS₂-VASc factor from the user's input (yes/no for each)
2. Write the inputs to a temp JSON file:

```json
{
  "chf": true,
  "hypertension": false,
  "age_gte_75": false,
  "diabetes": true,
  "stroke_tia": false,
  "vascular_disease": false,
  "age_65_74": true,
  "female": true
}
```

3. Run the script:

```bash
python .claude/skills/risk-calculator/scripts/calculate.py input.json
```

4. Present the output to the user in the format below.

## Output format

```
CHA₂DS₂-VASc Score: X / 9

Breakdown:
  C  Congestive heart failure   → X pt
  H  Hypertension               → X pt
  A₂ Age ≥ 75                   → X pts
  D  Diabetes mellitus          → X pt
  S₂ Stroke / TIA               → X pts
  V  Vascular disease           → X pt
  A  Age 65–74                  → X pt
  Sc Female sex                 → X pt

Annual Stroke Risk: X.X%

Recommendation (ACC/AHA Guidelines):
  [Guideline text here]

⚠️ This is a clinical decision-support tool. Always apply clinical judgment.
```

## Guideline recommendations

Based on 2023 ACC/AHA Atrial Fibrillation Guidelines:

| Score | Male | Female | Recommendation |
|-------|------|--------|----------------|
| 0 | Low risk | — | No anticoagulation recommended |
| 1 | Low-moderate | Low (score is only for female sex) | No anticoagulation recommended; reassess periodically |
| 2+ | High risk | High risk | Oral anticoagulation recommended (DOAC preferred over warfarin) |

Female sex alone (score = 1, all other factors = 0) does not warrant anticoagulation.
