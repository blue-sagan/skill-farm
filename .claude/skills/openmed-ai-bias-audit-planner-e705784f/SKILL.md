---
name: openmed-ai-bias-audit-planner-e705784f
description: "Governed medical education, research, and documentation skill for ai bias audit planner. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/ai-bias-audit-planner/SKILL.md -->

# AI Bias Audit Planner

## Purpose

A bias audit finds where a model's performance differs across groups, and the
finding is a governance decision, not a statistical one. This skill drafts the
plan for that audit: the metrics, the subgroup analysis, the data limitations,
and the flags. It does not run the audit; it makes the plan visible before the
analysis starts.

## What the plan covers

- **Data availability.** What demographic data the team has, what is missing, and
  what the missing data means for the audit's scope.
- **Fairness metrics.** The metrics that fit the model's output type and the
  use case. Demographic parity for assignment fairness, equalized odds for error
  fairness, with a note on what each metric checks and what it does not.
- **Subgroup analysis.** The groups and the performance dimensions (accuracy,
  precision, recall, error rates) to compare.
- **Audit flags.** The limitations: small subgroups, missing dimensions, base-rate
  disparities that make some metrics misleading.

## How to use this skill

1. Describe the model and the available demographic data.
2. Run the skill and review the metrics against the model's output.
3. Pre-specify the minimum subgroup size before the audit.
4. Run the audit and report the metrics honestly, including the limitations.

## Common failure modes

- Claiming a model is fair because one metric is satisfied, without checking
  other dimensions.
- Auditing without demographic data and calling it a fairness evaluation.
- Reporting disparities without a governance decision on what to do about them.
- Using a single metric that does not match the model's output type.

## Integration with other skills

The Model Card Drafter reports the audit results this plan produces. The
Healthcare AI Safety Checklist covers the governance framework the audit feeds.
The Diagnostic AI Evaluation Checklist covers the performance evaluation that
the bias audit complements.
