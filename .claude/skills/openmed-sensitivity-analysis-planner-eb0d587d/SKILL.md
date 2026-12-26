---
name: openmed-sensitivity-analysis-planner-eb0d587d
description: "Governed medical education, research, and documentation skill for sensitivity analysis planner. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/sensitivity-analysis-planner/SKILL.md -->

# Sensitivity Analysis Planner

## Purpose

A meta-analysis pools studies under assumptions: that the data are right, that the
model fits, that no single study decides the answer. Sensitivity analyses test
those assumptions. This skill drafts the test list from the review design, so the
team decides in the protocol which analyses will be reported in the final review,
not at the analysis desk when the result is already half-known.

## Building the plan

- **Leave-one-out and influence diagnostics.** The basic check: does any one study
  decide the direction or the magnitude? An analysis that collapses when one study
  is removed is fragile, and the fragility is a finding, not a glitch.
- **Model sensitivity.** Fixed versus random effects, common-effect versus
  random-effects, alternative heterogeneity estimators (DerSimonian-Laird, REML,
  Sidik-Jonkman). Where the model choice changes the estimate, the conclusion
  depends on a statistical decision.
- **Risk of bias.** Repeating the analysis restricted to studies at low risk of
  bias tests whether the included flaws matter.
- **Subgroup analysis as a test of heterogeneity sources.** Prespecified subgroups
  with an interaction test, not post-hoc slicing with separate estimates compared
  by direction alone. The plan names the subgroup hypothesis and the minimum
  studies per subgroup.
- **Publication bias assessment.** Egger's test, funnel plot, trim-and-fill.
  The plan notes that these tests have low power with few studies and should be
  interpreted as descriptors, not verdicts.

## How to use this skill

1.  State the review's design, the planned effect measure, and the expected
    heterogeneity sources.
2.  Run the skill and review each proposed analysis against the review's protocol.
3.  Add or remove analyses based on the team's knowledge of the evidence base.
4.  Record the plan in the protocol before the analysis starts.

## Common failure modes

- Pre-specifying ten subgroup analyses with no stated hypothesis and calling it
  exploratory (it is p-hacking).
- Reporting a sensitivity analysis that contradicts the primary result but
  choosing the sensitivity result anyway.
- Leaving out the risk-of-bias sensitivity, which hides whether study quality
  affects the conclusion.

## Integration with other skills

The Meta Analysis Planner defines the primary pooling approach that this plan
tests. The Risk of Bias Assistant supplies the judgments for the RoB sensitivity.
The GRADE Assessment Helper uses the sensitivity results to inform downgrades for
inconsistency and imprecision.
