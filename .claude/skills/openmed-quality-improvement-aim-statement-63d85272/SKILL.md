---
name: openmed-quality-improvement-aim-statement-63d85272
description: "Governed medical education, research, and documentation skill for quality improvement aim statement. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/quality-improvement-aim-statement/SKILL.md -->

# Quality Improvement Aim Statement Builder

## Purpose

An aim statement is a promise a team makes to its own measurement plan: what will
change, by how much, for whom, where, and by when. Vague aims ("improve discharge
communication") produce projects that cannot fail visibly and therefore cannot learn.
This skill drafts an aim statement in the SMART pattern from the team's problem and
setting, and returns the questions the team must answer before the aim is real: the
baseline, the owner, and the barriers. It is a planning tool for clinicians, QI teams,
and administrators.

## The five-part aim grammar

Improvement methodology has settled on a grammar for aims. A complete aim states:

1. **How much**: a numeric target, often a percentage improvement over baseline or an
   absolute rate. "Reduce median turnaround time from 52 hours to under 24 hours" is
   numeric; "reduce turnaround time" is a direction, not an aim.
2. **By when**: an explicit date. A target without a date cannot anchor a PDSA schedule.
3. **For whom**: the population, defined enough to count members. "All patients
   discharged from the general medicine ward" is countable; "patients" is not.
4. **Of what**: the process or outcome, with its operational definition.
5. **Where**: the site, unit, or service where the work happens.

The SMART fields in the draft (specific, measurable, achievable, relevant, timebound)
map onto this grammar. Achievable is the field teams skip most often, and the one that
needs baseline data: a target chosen before the baseline exists is a wish, and the
draft marks the field as pending until the team has measured.

## From aim to measures and tests

The Model for Improvement poses three questions: what are we trying to accomplish (the
aim), how will we know a change is an improvement (measures), and what changes can we
make (change concepts). The aim statement answers the first; a complete project then
selects measures in three families: outcome measures (does the result change),
process measures (are we doing the new thing), and balancing measures (what else moves
when we optimize). An aim to speed discharge summaries needs a balancing measure for
summary quality, because a process optimized for speed alone can degrade accuracy.

The aim then drives Plan-Do-Study-Act cycles: small-scale tests of the changes most
likely to move the process measure, scaled as learning accumulates. The draft's
questions_for_team field is the bridge from aim to cycles, because the baseline and
ownership questions it asks are what the first PDSA cycle needs.

## Common failure modes

- **Multiple aims in one statement**: two numeric targets in one sentence cannot share
  one measurement plan; split them.
- **Baseline-free targets**: "90 percent" chosen with no baseline measurement; the draft
  marks achievable as pending.
- **Outcome-only measurement**: no process measure, so the team cannot see whether the
  changes were actually delivered.
- **Aim drift**: the target changes after data appear; QI reporting standards expect the
  aim and its amendments to be documented.
- **Unowned processes**: no one is named as responsible for the process the aim
  measures.

## Integration with other skills

In the registry, this skill sits in Clinical Documentation and Operations. The Public
Health Indicator Table Builder drafts the structured measurement tables that a QI
project's process and outcome measures feed, and the Health Equity Impact Checklist
prompts teams to check whether the improvement distributes its benefits and burdens
fairly across patient groups. Reporting of the completed project follows SQUIRE 2.0.
