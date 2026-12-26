---
name: openmed-regression-modeling-helper-b7a1f09b
description: "Governed medical education, research, and documentation skill for regression modeling helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/regression-modeling-helper/SKILL.md -->

# Regression Modeling Helper

## Purpose

A regression model is a decision made visible. The model family, the functional
form, the covariates, and the diagnostics are all choices that a reader should be
able to see in the analysis plan. This skill drafts that plan from a research
question, so the choices are made before the results exist.

## What the plan covers

- **The model family.** The outcome type drives the choice: linear for continuous,
  logistic for binary, Cox for time-to-event, Poisson or negative binomial for
  counts. For common binary outcomes, the plan notes when logistic is not the
  obvious default.
- **The assumption checks.** Linearity, independence, multicollinearity,
  influential points. Each check is named with what it would catch.
- **The diagnostics to report.** Effect estimates with intervals, and the
  descriptive performance measures (c-statistic, calibration) labeled as
  descriptive, not as proof.
- **The pre-specification.** What is decided before seeing results: the primary
  model, the functional form, the sensitivity analyses. The plan treats
  pre-specification as part of the model, not an afterthought.

## How to use this skill

1. Describe the outcome type and the predictor structure.
2. Run the skill and review the model family choice against the actual data.
3. Turn the assumption checks into a diagnostics checklist for the analyst.
4. Record the pre-specification notes in the statistical analysis plan.
5. Run the checks and report honestly what failed.

## Common failure modes

- Fitting the model family first and asking what the outcome was later.
- Dichotomizing a continuous predictor and losing power without deciding it.
- Presenting a c-statistic as a claim of clinical usefulness.
- Discovering the functional form after seeing the results, then calling it
  pre-specified.

## Integration with other skills

The Statistical Analysis Plan Template carries this plan into the full SAP. The
Missing Data Strategy Checklist covers the handling rules the plan assumes. The
Effect Estimate Explainer frames how the results will be communicated. The
Survival Analysis Explainer handles the time-to-event case.
