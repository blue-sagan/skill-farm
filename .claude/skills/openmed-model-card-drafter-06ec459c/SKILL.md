---
name: openmed-model-card-drafter-06ec459c
description: "Governed medical education, research, and documentation skill for model card drafter. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/model-card-drafter/SKILL.md -->

# Model Card Drafter

## Purpose

A model card is the documentation a model carries into the world: what it does,
what it is for, what it was trained on, how it performed, and where it must not
be used. In health AI, that documentation is moving from good practice to
requirement. This skill drafts the card from the team's own description, so the
documentation exists before the deployment conversation starts.

## What the card contains

- **Overview and intended use.** What the model does, and the boundaries of
  where it may be used. The boundaries section is where health AI documentation
  lives or dies: a model card that does not say what the model must not do is
  incomplete.
- **Data and evaluation.** What the model saw in training and what it was
  evaluated on. The card flags the same-dataset evaluation when it occurs,
  because that is the difference between a report and a claim.
- **Performance, with its limits.** The reported metrics and the honest note on
  what they can and cannot support. Missing subgroup evaluation is stated as
  missing.
- **Governance notes.** Pilot status, review processes, update cadence, and the
  regulatory documentation context (EU AI Act Annex IV, CHAI assurance
  standards, NIST AI RMF).

## How to use this skill

1. Describe the model: what it does, its data, its evaluation, and its intended
   use.
2. Run the skill and review the card against the team's actual information.
3. Fill every section from the team's records; state absence explicitly when a
   section has no data.
4. Have a governance reviewer check the card before deployment discussions.

## Common failure modes

- A card with an intended-use section but no explicit boundaries section.
- Reporting same-dataset evaluation without the caveat.
- Omitting the data time period and provenance.
- Writing "the model does not make decisions" while the deployment plan says
  otherwise.

## Integration with other skills

The Healthcare AI Safety Checklist covers the safety dimensions the card
summarizes. The AI Bias Audit Planner produces the fairness evaluation the card
reports. The Privacy Impact Assessment Helper covers the data protection layer.
The Diagnostic AI Evaluation Checklist supports the evaluation design that the
performance section describes.
