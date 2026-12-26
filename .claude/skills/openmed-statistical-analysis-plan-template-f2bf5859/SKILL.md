---
name: openmed-statistical-analysis-plan-template-f2bf5859
description: "Governed medical education, research, and documentation skill for statistical analysis plan template. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/statistical-analysis-plan-template/SKILL.md -->

# Statistical Analysis Plan Template

## Purpose

The statistical analysis plan (SAP) is the document that fixes, before data are
analyzed, what the primary result will be and how it will be produced. This skill drafts
a plan outline from a study summary so that a research team and its biostatistician have
a concrete document to argue over, rather than a blank page. The draft is a starting
point for expert review; it never replaces statistical consultation, and it never makes
final analytical decisions.

## What the plan must fix before analysis

Each section of the draft exists because analyses drift when these decisions are left
open.

- **Objectives and endpoints.** One primary objective with one primary endpoint, named
  with its measurement, timepoint, and unit. Secondary and exploratory endpoints are
  ranked beneath it, because the multiplicity strategy hangs off that ranking.
- **Analysis populations.** For trials: the full analysis set (usually
  intention-to-treat), the per-protocol set, and the safety set, each with a one-line
  definition. For observational studies: inclusion into the analytic sample, exclusions,
  and their ordering, since the order of filters changes the sample.
- **Statistical methods.** The model, its outcome link or distribution, the adjustment
  set, and the effect measure that will be reported. Methods are named concretely: not
  "regression will be used" but "Cox proportional hazards model with adjustment for age
  and sex, reported as hazard ratios with 95 percent confidence intervals".
- **Missing data plan.** The strategy, its assumption, and its sensitivity analyses;
  the Missing Data Strategy Checklist skill fills this section in detail.
- **Multiplicity and interim structure.** How the type I error is protected across
  endpoints and looks, and whether interim analyses exist with what stopping guidance.
- **Assumptions to check.** The diagnostics that will be examined (proportional hazards,
  model fit, distributional assumptions) and what happens when they fail, stated in
  advance.

## Estimands and the language of the plan

The ICH E9(R1) addendum changed how trial SAPs are written: the plan first states what
the result means (the estimand: population, variable, intercurrent event handling,
population-level summary), then chooses the estimator. In practice the plan's
objectives section now records how intercurrent events such as treatment discontinuation
are handled (treatment policy, hypothetical, while-on-treatment), because that choice,
not the software, determines the meaning of the effect estimate. For observational
plans, the equivalent discipline is stating the target population and the causal
contrast in words before any model is named.

## Timing, versioning, and blinding

A SAP is versioned like a protocol. Key decisions are frozen before data lock; the
document then may change only by dated amendment with a stated reason. In blinded
trials, the SAP is finalized and approved while the team is still blinded, which is the
strongest protection against analysis choices that track the result. Registration of the
SAP (or its key contents in the protocol) is increasingly expected by journals for
trials, and review teams read the SAP against the protocol for contradictions.

## Common failure modes

- **A methods catalogue instead of a plan**: listing every test the software can run
  rather than the one analysis that answers the primary question.
- **Endpoint drift**: a primary endpoint defined with a timepoint in the protocol but a
  different timepoint in the SAP, or neither defining the unit of measurement.
- **Multiplicity handled by silence**: many secondary endpoints with no stated error
  strategy.
- **Sensitivity analyses that are not**: re-runs of the same model labeled as sensitivity
  analyses, or sensitivity analyses chosen after seeing the result.
- **Undefined populations**: "participants with adequate data" without an operational
  definition.

## Integration with other skills

The Missing Data Strategy Checklist fills the missing data and sensitivity sections. The
Research Question Builder fixes the objectives the plan quantifies, and the SPIRIT
Checklist Helper aligns the plan with the protocol sections SPIRIT 2025 expects. For
trials, the Eligibility Parser connects the plan's analysis populations to the protocol's
enrollment rules.
