---
name: openmed-survival-analysis-explainer-cb3a89a0
description: "Governed medical education, research, and documentation skill for survival analysis explainer. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/survival-analysis-explainer/SKILL.md -->

# Survival Analysis Explainer

## Purpose

Survival analysis is where statistics is most often misread: a hazard ratio gets
called a relative risk, "median not reached" gets called a cure, and censoring
gets ignored. This skill drafts plain-language explanations of the concepts and
results from a study context, so readers and presenters can say what the numbers
mean without inventing what they do not.

## What the explanation covers

- **The core concepts.** Censoring, the median time to event, the hazard ratio,
  the Kaplan-Meier curve, and the proportional-hazards assumption. Each gets a
  plain definition with the common misreading named next to it.
- **The results, with their limits.** A hazard ratio is explained as a rate
  comparison, with the confidence interval attached. A "not reached" median is
  explained as a summary of the curve, not a promise.
- **The misreadings.** The list of what people usually get wrong, so the reader
  can check their own first reading.

## How to use this skill

1. Describe the study: design, time-to-event outcome, and the reported result.
2. Run the skill and check the concepts against the actual analysis in the paper.
3. Use the results_explained as the plain-language summary in a journal club or
   a methods section.
4. Keep the common_misreadings as the discussion prompt.

## Common failure modes

- Reading a hazard ratio as a probability ratio at one timepoint.
- Treating censored participants as event-free for the whole study.
- Reporting the median follow-up as the minimum follow-up.
- Quoting the tail of a Kaplan-Meier curve with a handful of participants as if
  it were robust.

## Integration with other skills

The Effect Estimate Explainer covers the general framing of effect estimates.
The Meta Analysis Planner and GRADE Assessment Helper consume the time-to-event
results that this skill explains. The Journal Club Prep Helper can use the
explanation as the teaching material for a survival paper.
