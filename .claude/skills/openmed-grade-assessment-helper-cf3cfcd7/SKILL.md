---
name: openmed-grade-assessment-helper-cf3cfcd7
description: "Governed medical education, research, and documentation skill for grade assessment helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/grade-assessment-helper/SKILL.md -->

# GRADE Assessment Helper

## Purpose

GRADE turns "the evidence looks okay" into a defensible rating, and the rating is
only as good as the rationale behind it. This skill drafts that rationale. From the
review team's own domain judgments it assembles the starting level, the downgrades
and upgrades, and the sentences that justify them, so the team argues about
judgments instead of about formatting.

## What the scaffold does

- **Starts from the design.** Randomized trials start at high certainty,
  observational studies at low. The skill states the starting level and only then
  applies adjustments.
- **Applies the five downgrade domains.** Risk of bias, inconsistency,
  indirectness, imprecision, and publication bias. Each downgrade gets a one-line
  rationale tied to the team's assessment, never a generic phrase.
- **Notes the upgrade domains.** Large effect, dose-response gradient, and
  residual confounding reducing an effect: these can raise certainty for
  observational bodies. The scaffold lists them so the team remembers to check,
  not to assume.
- **Flags what is not yet decided.** A confidence interval judgment depends on the
  threshold for a meaningful effect; an inconsistency judgment wants an I-squared
  with its confidence interval. Flags carry these open items.

## How to use this skill

1. Do the per-study risk-of-bias work first (the Risk of Bias Assistant covers
   that).
2. Write the team's judgment for each domain for one outcome at a time. GRADE
   ratings are per outcome, never per study or per review.
3. Run the skill and check the rationale sentences against the team's actual
   judgments.
4. Resolve the flags, then move the draft into the evidence profile table.

## Common failure modes

- Rating an entire review instead of one outcome at a time.
- Downgrading for risk of bias twice (once in the study appraisal, once in GRADE)
  and calling it rigor.
- Copying a rationale from another review whose judgments differ.
- Letting a single small study set the final certainty without the imprecision
  flag.

## Integration with other skills

The Risk of Bias Assistant produces the risk-of-bias judgments that feed the first
downgrade domain. The Meta Analysis Planner and Sensitivity Analysis Planner
provide the inconsistency and imprecision material, and the Effect Estimate
Explainer supplies the plain-language framing for the profile's summary row.
