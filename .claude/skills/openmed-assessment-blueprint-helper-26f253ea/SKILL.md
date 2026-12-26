---
name: openmed-assessment-blueprint-helper-26f253ea
description: "Governed medical education, research, and documentation skill for assessment blueprint helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/assessment-blueprint-helper/SKILL.md -->

# Assessment Blueprint Helper

## Purpose

An assessment blueprint is a before-the-fact map of what the course tests and how.
Without it, the exam is a collection of questions that happen to be asked, and the
results are hard to interpret for anyone who cares about competence. This skill
drafts that map from the course objectives and the available methods, so the
design decisions are visible before the exam is written.

## What the blueprint does

- **Maps objectives to methods.** Each learning outcome is matched to the
  assessment methods that can actually assess it. OSCE assesses construction of
  a differential; MCQ assesses recognition of the correct option. The distinction
  is the point.
- **Notes coverage.** Which methods cover which objectives, and whether the
  planned assessment load is realistic. One OSCE station covering three objectives
  is a coverage note, not a blueprint.
- **Flags the gaps.** An objective with no method that can assess it. A method
  that claims to assess an objective it cannot reach. The gap flags are the
  honest output, not the failure.

## How to use this skill

1. List the course objectives in plain language.
2. List the assessment methods available.
3. Run the skill and review the coverage notes for each objective-method pair.
4. Take the gap flags to the curriculum committee: either add a method or
   change the objective.

## Common failure modes

- Mapping an objective to a method that cannot assess it (MCQ for communication).
- A blueprint that covers all objectives on paper but relies on a single method
  that the course cannot actually deliver.
- Ignoring the gap flags and running the assessment anyway, then wondering why
  the results do not measure what the course taught.

## Integration with other skills

The MCQ Generator and OSCE Station Generator produce the assessment instruments
the blueprint calls for. The Simulation Scenario Designer produces the training
that precedes the assessment. The Journal Club Prep Helper covers the critical
appraisal dimension.
