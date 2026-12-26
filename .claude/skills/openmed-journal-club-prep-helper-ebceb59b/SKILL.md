---
name: openmed-journal-club-prep-helper-ebceb59b
description: "Governed medical education, research, and documentation skill for journal club prep helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/journal-club-prep-helper/SKILL.md -->

# Journal Club Prep Helper

## Purpose

Journal club fails in two familiar ways: the presenter summarizes the paper and
everyone nods, or the discussion collapses into one loud opinion. A good worksheet
prevents both, by putting design-matched appraisal prompts and real discussion
questions on the table before the meeting. This skill drafts that worksheet from the
presenter's description of the paper and the audience. It prompts the group to appraise;
it does not appraise the paper itself.

## What the worksheet contains

- **Appraisal prompts matched to the design.** A cluster trial gets clustering
  questions; an accuracy study gets reference-standard questions; a cohort gets
  confounding questions. Generic checklists waste the group's time on questions that
  do not fit; the draft selects by design, using the same design-matched logic as the
  registry's checklist skills.
- **Discussion questions that have answers.** The best questions are arguable from the
  paper itself: which practices this intervention would fail in, what the weakest link
  is, what the group would need to see to care about the outcome. Questions with no
  answer available from the paper drift into opinion exchanges.
- **Teaching points.** One or two quantitative or methods concepts the paper carries
  (design effects, process versus clinical outcomes), explained at the audience's
  level, so the meeting teaches something that transfers to the next paper.
- **A presenter outline.** Time-bounded: context, methods walk-through with the
  prompts, results with the effect estimate in plain language, then discussion. The
  practice-implication question is kept open as discussion; the worksheet does not
  decide it, because translating evidence into practice belongs to the group and its
  context.

## Common failure modes

- Design-mismatched appraisal (randomized-trial questions on a cohort paper).
- The presenter appraising their own summary instead of the paper.
- Discussion questions with no answer available in the paper.
- Practice recommendations stated as conclusions rather than discussed.

## Integration with other skills

The Effect Estimate Explainer supports the results segment, the Outbreak Investigation
and Implementation Framework skills supply design-specific prompts where the paper is
that kind of study, and the PICO Extractor helps the presenter state the paper's
question precisely on the worksheet's first line.
