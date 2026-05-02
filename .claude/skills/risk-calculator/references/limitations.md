# CHA₂DS₂-VASc Limitations and Scope Boundaries

## Scope: Non-Valvular AF Only

The CHA₂DS₂-VASc score was derived and validated specifically in patients with
**non-valvular atrial fibrillation**. Do not apply it to:

- Patients with moderate-to-severe mitral stenosis
- Patients with mechanical prosthetic heart valves
- Patients without a confirmed or suspected AF diagnosis

For valvular AF, anticoagulation with warfarin is indicated regardless of score.

---

## This Score Does Not Address Bleeding Risk

CHA₂DS₂-VASc quantifies stroke risk only. Before initiating anticoagulation,
clinicians should also assess bleeding risk using a separate tool such as **HAS-BLED**:

- H — Hypertension (uncontrolled)
- A — Abnormal renal/liver function
- S — Stroke history
- B — Bleeding history or predisposition
- L — Labile INR
- E — Elderly (age > 65)
- D — Drugs (antiplatelets, NSAIDs) or alcohol

If a user asks about bleeding risk, decline to calculate it with this skill and
direct them to use HAS-BLED instead.

---

## Score Does Not Replace Clinical Judgment

A high score recommends anticoagulation but does not mandate it. Clinicians must
consider individual factors such as:

- Fall risk
- Patient preference
- Renal or hepatic function (affects DOAC dosing)
- Concurrent antiplatelet therapy
- Active bleeding or recent surgery

Always recommend that the clinician apply judgment alongside the score.

---

## Validation Limitations

- Original derivation cohort was a European population (Euro Heart Survey)
- Performance may vary across different ethnicities and healthcare settings
- Score has modest discrimination (C-statistic ~0.67) — it identifies high-risk
  patients well but is less precise in the intermediate range

---

## What to Do When Inputs Are Incomplete

If the user does not provide enough information to determine one or more factors,
**ask for clarification before running the script**. Do not assume a factor is
absent just because it was not mentioned. Missing data should be flagged explicitly
in the output rather than silently defaulted to zero.
