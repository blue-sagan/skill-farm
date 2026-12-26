---
name: openmed-missing-data-strategy-checklist-64774372
description: "Governed medical education, research, and documentation skill for missing data strategy checklist. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/missing-data-strategy-checklist/SKILL.md -->

# Missing Data Strategy Checklist

## Purpose

Missing data are close to universal in health research, and the way a study handles them can
change effect estimates, widen uncertainty intervals, and alter the conclusions a reader draws.
This skill produces a draft checklist for planning missing data handling before an analysis is
run. It prompts a research team to describe the missingness, state the assumptions, consider
candidate primary strategies, plan sensitivity analyses, and document the decisions. The output
is a planning artifact for discussion with a biostatistician. It does not select the final
method for a study, and it does not replace statistical consultation.

## Missingness mechanisms as decision context

Three mechanisms describe how data can be missing. They are assumptions to be justified, not
properties that can be proven from the data, and they frame every later choice in the
checklist.

- **Missing completely at random (MCAR)**: the probability that a value is missing does not
  depend on observed or unobserved values. This is rarely defensible in real studies, but it is
  a useful reference case, because under MCAR a complete-case analysis is unbiased at a cost in
  precision.
- **Missing at random (MAR)**: the probability of missingness depends on observed data, such as
  treatment arm or baseline severity, but not on the unobserved value once those observed data
  are accounted for. Most standard methods, including multiple imputation and likelihood-based
  mixed models, assume MAR.
- **Missing not at random (MNAR)**: the probability of missingness depends on the unobserved
  value itself even after conditioning on observed data, as when participants with worse
  outcomes are more likely to drop out. MNAR requires assumptions that cannot be checked
  against the observed data.

Two cautions apply. First, one dataset can contain variables governed by different mechanisms,
so the mechanism is judged variable by variable and occasion by occasion. Second, because the
mechanism cannot be verified, the checklist asks the team to state the assumed mechanism
explicitly and to pair it with sensitivity analyses that explore plausible departures.

## Complete-case analysis versus imputation

A complete-case analysis restricts the sample to participants with all required variables
observed. It is simple, transparent, and easy to report. Its behavior depends on the
mechanism: under MCAR it loses precision but remains unbiased; under MAR it can be biased;
under MNAR it is generally biased. Dropping cases also changes the analysis population, which
matters when the study question concerns all randomized participants rather than the subset
who completed every measurement.

Imputation retains participants with missing values by filling them in. Single-value
imputation, such as carrying the last observation forward, treats filled values as if they had
been observed and understates uncertainty, which is why current guidance discourages it.
Multiple imputation instead creates several completed datasets with different plausible
values, runs the analysis on each, and combines the results so that imputation uncertainty is
carried into the final inference.

The trade-offs are practical as well as statistical. Complete-case analysis may discard a
large fraction of the data and shift the population, while imputation uses all observed
information and preserves the population but requires an imputation model that includes the
variables driving missingness. Neither approach recovers information that was never collected;
both rest on assumptions the analysis plan should make explicit.

## Principles of multiple imputation

Multiple imputation behaves well when a small number of conditions are met, and the checklist
asks the team to confirm each one:

- The imputation model includes every variable in the analysis model, including the outcome,
  plus auxiliary variables associated with missingness or with the unobserved values.
- The imputation model respects the structure of the data, including skip patterns, bounds,
  and repeated measures within participants.
- The number of imputations is adequate for the fraction of missing information and is stated
  in the plan.
- Each completed dataset is analyzed with the identical primary analysis, so the combined
  result answers the study question.
- The stated MAR assumption is paired with at least one sensitivity analysis that explores a
  departure toward MNAR, described in the plan before it is run.

Derived variables deserve attention. A quantity computed from other variables, such as a ratio
or a summary score, should be imputed in a way that preserves its relationships, typically by
imputing the components rather than the derived value.

## Why the strategy must be prespecified

Missing data handling is an analysis decision, and analysis decisions made after results are
visible tend to drift toward favorable choices. Writing the strategy into the statistical
analysis plan before data lock fixes the primary approach, the assumptions it rests on, and
the sensitivity analyses that will accompany it. This protects the credibility of the primary
result and gives reviewers a dated account of what was decided and when. The checklist closes
with documentation prompts for that reason: where the plan is recorded, who reviewed
it, and how departures will be reported. Reporting guidance such as CONSORT 2025 expects
trials to describe how missing data were handled, which is difficult to do convincingly when
the handling was never planned.

## How to use this skill

1. Write a short study summary covering the design, the outcome, the visit schedule, and where
   missingness is expected.
2. Run the skill to obtain the draft checklist as JSON.
3. Review each section with the study biostatistician. The draft is a prompt for decisions,
   not a set of decisions.
4. Record the agreed strategy in the statistical analysis plan, then file the checklist with
   the protocol documents so the plan and its rationale stay together.

The skill is most useful during protocol and analysis plan drafting, before outcome data have
been inspected. A design summary is sufficient input; do not paste identifiable patient data
into any tool.

## Common failure modes

- **Choosing a method before characterizing the missingness**: proportions missing, patterns,
  and comparisons of completers with non-completers inform every later choice, which is why
  description comes first.
- **Treating MAR as verified**: the data cannot confirm MAR. State the assumption and defend
  it with subject-matter reasoning.
- **Defaulting to single imputation or last observation carried forward**: both understate
  uncertainty and are discouraged in current guidance.
- **Imputing derived variables directly or excluding the outcome from the imputation model**:
  both distort the analysis that follows.
- **Leaving the strategy undocumented**: an unstated plan cannot be reviewed, replicated, or
  reported faithfully.

## Integration with other skills

The Statistical Analysis Plan Template skill generates the surrounding plan outline, and this
checklist fills its missing data and sensitivity sections. The Research Question Builder skill
fixes the population and outcome definitions that determine whether a complete-case population
would even answer the question. The Clinical Trial Eligibility Parser and De-identification
Checklist skills support the same workflow on the data side, by defining the analysis
population and keeping planning data synthetic. For trials, the SPIRIT Checklist Helper aligns
the protocol content that the missing data plan must match.
