---
name: openmed-confounder-list-generator-718c66c5
description: "Governed medical education, research, and documentation skill for confounder list generator. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/confounder-list-generator/SKILL.md -->

# Confounder List Generator

## Purpose

Confounder selection is where observational studies are won or lost. Adjust for too
little and the estimate absorbs the confounders' effects; adjust for the wrong
variables and a different bias appears. This skill drafts a candidate list of
confounders from the exposure, outcome, and population of a research question. It is a
starting document for the design discussion, a DAG drawing session, and the analysis
plan. The final adjustment set is a methodological decision that belongs to the study
team.

## What makes a variable a confounder

A variable confounds when it is associated with the exposure, associated with the
outcome, and not on the causal pathway between them. The third condition is the one
lists tend to ignore, and it is where most adjustment errors live. The draft list
therefore separates three roles that superficially similar variables play:

- **Confounders**: common causes of exposure and outcome. Age, sex, smoking, and
  socioeconomic position belong on most lists because they cause or proxy causes of
  both the exposure and most outcomes.
- **Mediators**: variables on the pathway from exposure to outcome. Adjusting for a
  mediator removes part of the effect the study is trying to estimate (overadjustment).
  Whether a variable is a mediator depends on the question being asked, which is why
  the skill flags it rather than sorting it.
- **Colliders**: common effects of exposure and outcome (or of their causes).
  Conditioning on a collider can induce association where none exists. Colliders
  usually enter analysis silently through selection or inclusion criteria, which makes
  them the most dangerous category on the list.

## Why the adjustment set needs a diagram

Directed acyclic graphs (DAGs) turn the list into an explicit causal argument: each
arrow states a belief about who causes whom, and the minimal adjustment set follows
from the drawing. The discipline matters for two reasons. First, a DAG exposes
assumptions that a prose paragraph hides; reviewers can dispute an arrow, which is a
more productive argument than disputing a regression table. Second, DAG formalism
settles classical confusions: a variable associated with the exposure but not the
outcome does not need adjusting, and a good predictor of the outcome that is unrelated
to the exposure usually does not belong in the primary model either.

Tools such as DAGitty make the drawing testable: given a graph, they compute adjustment
sets and identify forbidden paths. The skill's notes_for_review field steers teams
toward this workflow rather than toward a regression with every available covariate.

## Measurement, timing, and data realities

A confounder must be measured to be adjusted. The draft's data_considerations section
asks the practical questions: is each candidate measured at or before exposure (for
baseline confounders), is the measurement reliable enough to adjust rather than
attenuate, and what happens to participants with missing confounder values. Time
additionally complicates: exposures and confounders that vary over time need
time-varying methods, and a variable measured after exposure starts may be a mediator
even if it looks like a baseline characteristic.

## Common failure modes

- **Adjusting for mediators** and reporting the shrunken estimate as the total effect.
- **Conditioning on colliders** through selection criteria, restricting to a healthy
  subpopulation, or adding a post-exposure variable to a regression.
- **List maximization**: adding every covariate available; precision and interpretability
  degrade, and some additions introduce bias rather than remove it.
- **Proxy confusion**: adjusting for a proxy (risk scores, insurance status) while the
  underlying cause is absent from the data, then over-interpreting the residual.
- **Unmeasured confounding left unquantified**: when a known confounder is unmeasured,
  the honest analysis reports a sensitivity analysis (for example, E-value style
  quantification) rather than silence.

## Integration with other skills

The Research Question Builder fixes the exposure and outcome this list serves, and the
STROBE Checklist Helper expects the final adjustment set to be reported with rationale.
For questions where confounding by indication is the dominant threat (medications,
devices), the Specialty Research skills provide domain-specific endpoint definitions
that the confounder list must respect.
