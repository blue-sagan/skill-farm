---
name: openmed-health-economics-checklist-9fb9f284
description: "Governed medical education, research, and documentation skill for health economics checklist. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/health-economics-checklist/SKILL.md -->

# Health Economics Evaluation Checklist

## Purpose

Economic evaluations are decided by framing long before any cost is counted: whose
perspective, over what horizon, and with which outcome converted into what currency of
value. Change any of those and the conclusion moves. This skill reviews a planned
evaluation and drafts the checklist that forces those choices into the open, then maps
the plan onto CHEERS 2022 reporting. It plans and checks; it computes nothing and
recommends no coverage decision.

## The framing choices that decide everything

- **Perspective.** Health system, payer, societal: each includes different costs. The
  checklist asks for the perspective, the exclusion it implies, and whether the
  excluded costs would plausibly change the conclusion. A patient-time-heavy
  intervention analyzed from a narrow system perspective is a conclusion waiting to
  embarrass its authors.
- **Horizon.** The time horizon should cover the period over which costs and outcome
  differences accrue, not the period the data happen to cover. Where benefits persist
  beyond follow-up, the extrapolation method is a modeling decision that needs its own
  justification and disclosure.
- **Discounting and currency.** The discount rate with its source, and costs in a
  stated currency year. Small choices, routinely forgotten, routinely flagged by
  reviewers.

## Measurement and the honesty about sources

The measurement plan enumerates cost categories with their data sources, and states
the outcome instrument and the tariff that converts it to QALYs (or the alternative
outcome metric). Two checks catch the most: whether patient-borne costs appear
anywhere the perspective implies they should, and whether program records give the
payer's view only. Preference-based instruments carry population-specific validation
questions the plan should name.

## Uncertainty as an output, not a footnote

A cost-effectiveness ratio without uncertainty is a claim. The checklist asks for
one-way sensitivity on the cost drivers named in advance, probabilistic analysis with
stated distributions, and presentation that shows the uncertainty (plane and
acceptability curve) rather than hiding it in a point estimate. CHEERS 2022 asks for
the same, plus the model specification or code so the analysis can be reviewed.

## Common failure modes

- Perspective chosen for convenience after the costs were collected.
- Horizon shorter than the outcome difference, with silent extrapolation.
- Single-ratio reporting with no uncertainty presentation.
- QALY tariffs applied to populations they were never validated in.

## Integration with other skills

The Public Health Indicator Table Builder carries the outcome definitions the cost
model consumes, the Quality Improvement Aim Statement Builder aligns program measures
for operational evaluations, and the Data Sharing Plan Builder covers depositing the
model and code.
