---
name: openmed-meta-analysis-planner-9581943f
description: "Governed medical education, research, and documentation skill for meta analysis planner. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/meta-analysis-planner/SKILL.md -->

# Meta-Analysis Planner

## Purpose

A meta-analysis that is improvised at the analysis stage produces defensible-looking
numbers attached to indefensible decisions. This skill drafts the planning sections a
review team should fix in the protocol: which effect measure per outcome, how
heterogeneity will be quantified and handled, which subgroups are pre-specified and
why, what sensitivity analyses will run, and which reporting items the output must
satisfy. The draft gives a biostatistician and review team something concrete to revise.

## Effect measures follow the outcome, not the software

The choice of effect measure is dictated by the outcome's structure. Binary outcomes
take risk ratios or odds ratios (risk ratios for interpretability, odds ratios where
the design demands them, for example case-control data); continuous outcomes take a
mean difference when scales match and a standardized mean difference when they do not,
with the interpretability cost stated; time-to-event outcomes take hazard ratios with
attention to how trials reported them, because some report hazards, some report
survival curves, and the conversion needs to be documented. The planner's job is to put
these decisions in writing before anyone opens software.

One trap the draft flags explicitly: pooling a mix of cluster-randomized and
individually randomized trials, or trials reporting multiple arms, needs a declared
approach (effective sample size adjustments, arm combination rules), not an accident
of the extraction table.

## Heterogeneity: quantify it, then say what you will do

Heterogeneity is expected; the plan's job is to quantify it (I-squared and
Tau-squared per outcome), judge it against a stated threshold, and commit to a pooling
model decision rule written before results are seen. A plan that says "random effects
will be used if heterogeneity is high" without naming the estimator or the threshold
has deferred the decision, not specified it.

The draft also asks the uncomfortable question: what if pooling is not sensible? A
review whose studies differ clinically in ways no subgroup explains should say so and
narrate instead of pooling. Writing that possibility into the plan protects the team
from the sunk-cost pull toward a forest plot.

## Subgroups, sensitivity, and the honest labels that go with them

Subgroups are pre-specified with a reason each. The output labels them
hypothesis-generating, because interaction tests across trials are usually
underpowered and subgroup claims from a single review travel too far. Sensitivity
analyses each change one thing: excluding high risk-of-bias studies, an alternative
model or measure, excluding unpublished data. Publication bias assessment (funnel
plot asymmetry and its formal tests) needs enough studies to mean anything; the plan
should state the minimum rather than promise a test on four trials.

## Common failure modes

- Choosing the effect measure after seeing the estimates.
- Treating I-squared as a verdict rather than a description, with no plan attached.
- Post hoc subgroups presented as pre-specified.
- Pooling when the studies answer different questions.

## Integration with other skills

The PICO Extractor frames the question, the Data Extraction Table Generator carries
the per-study values that feed pooling, and the Risk of Bias Assistant feeds the
sensitivity plan. For scoping reviews that will not pool, see the Scoping Review
Checklist instead.
