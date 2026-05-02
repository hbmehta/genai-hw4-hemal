# HW4 — Reusable AI Skill: CHA₂DS₂-VASc Risk Calculator

## What the skill does

This skill calculates the **CHA₂DS₂-VASc score** for stroke risk in patients with
atrial fibrillation (AF). Given a patient description, it returns:

- The total score (0–9)
- Estimated annual stroke risk percentage
- Anticoagulation recommendation based on 2023 ACC/AHA guidelines

It accepts both natural language input ("65-year-old female with hypertension and
diabetes") and structured input (factor-by-factor yes/no).

## Why I chose it

The CHA₂DS₂-VASc score involves two deterministic steps that a language model
cannot perform reliably on its own: (1) mapping clinical factors to exact integer
points using a validated lookup table, and (2) converting a total score to a
specific annual stroke risk percentage from published cohort data. Models routinely
make arithmetic errors or confuse point values for similar-sounding factors (e.g.,
A₂ = 2 points vs. A = 1 point). A Python script eliminates these errors entirely,
making the script genuinely load-bearing rather than decorative.

The score is also widely used in clinical practice and public health research,
making it a realistic tool that could be reused across many patient encounters.

## How to use it

Invoke the skill in Claude Code by describing a patient with AF:

> "Calculate the CHA₂DS₂-VASc score for a 72-year-old male with hypertension,
> type 2 diabetes, and a prior stroke."

Or with structured input:

> "CHA₂DS₂-VASc: C=No, H=Yes, A2=No, D=Yes, S2=Yes, V=No, A=Yes, Sc=No"

The skill will extract the factors, run the script, and return the score,
risk percentage, and guideline-based recommendation.

## What the script does

`scripts/calculate.py` takes a JSON file with boolean values for each of the
8 CHA₂DS₂-VASc factors and:

1. Assigns points per factor using the validated scoring table
2. Enforces mutual exclusivity between A₂ (age ≥ 75) and A (age 65–74)
3. Sums the total score
4. Looks up the annual stroke risk from the published Lip et al. cohort table
5. Selects the appropriate ACC/AHA guideline recommendation, including the
   female-sex-alone edge case
6. Prints a formatted report and writes a `_result.json` file

No external dependencies are required — the script uses only the Python standard library.

**Example:**
```bash
python .claude/skills/risk-calculator/scripts/calculate.py input.json
```

## Skill structure

```
.claude/
└── skills/
    └── risk-calculator/
        ├── SKILL.md
        ├── scripts/
        │   └── calculate.py
        ├── references/
        │   ├── cha2ds2-vasc-guide.md
        │   └── limitations.md
        └── assets/
```

## What worked well

- The script eliminates scoring errors that language models commonly make on
  this type of point-based clinical calculation
- Supporting both natural language and structured input makes the skill flexible
  for real clinical workflows
- The female-sex-alone edge case (score = 1 but no anticoagulation needed) is
  handled correctly in both the script and the guideline recommendation logic
- The `references/` files allow the SKILL.md to stay concise while providing
  deeper clinical context when needed

## Limitations

- Applies only to **non-valvular** atrial fibrillation; not valid for valvular AF
  or mechanical heart valve patients
- Does not calculate bleeding risk (HAS-BLED is a separate score)
- Annual stroke risk percentages are from the original European derivation cohort
  and may not generalize to all populations
- Does not account for renal/hepatic function when recommending specific DOACs
- A score alone should never replace full clinical assessment

## Video walkthrough

[Watch the demo on YouTube](https://youtu.be/98Lw5w0jW_U)
