---
name: openmed-cardiology-trial-endpoint-educator-c2bcb242
description: "Governed medical education, research, and documentation skill for cardiology trial endpoint educator. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/cardiology-trial-endpoint-educator/SKILL.md -->

# Cardiology Trial Endpoint Educator

## Purpose

Cardiovascular trial vocabulary is a barrier to everyone outside the field: MACE, HR,
non-inferiority margins, win ratios, and endpoints that mean different things in
different protocols. This skill explains endpoint concepts in plain language for
education and research planning, for cardiology researchers, students, and trial teams.
It interprets no individual patient data and gives no clinical advice; it explains the
language trials use.

## The endpoints the field leans on

- **Composite endpoints (MACE and relatives).** Grouping cardiovascular death,
  non-fatal myocardial infarction, and non-fatal stroke into one endpoint buys
  statistical power and reflects outcomes patients care about. The cost is
  interpretability: components can move in opposite directions, and a trial can "win"
  on a composite because of a component that matters less than another that did not
  move. Component definitions vary across trials, so the plain-language explanation
  always ends with the same instruction: read the protocol's own definitions.
- **Time-to-event measures.** Hazard ratios describe relative event rates over time
  under a proportional-hazards assumption; the plain-language explanation includes
  what the assumption means and that a hazard ratio is not a risk ratio.
- **Superiority and non-inferiority.** A non-inferiority trial asks whether a new
  treatment is not unacceptably worse than a standard, by a margin chosen before the
  trial. The margin, not the interval's position, determines the conclusion, which is
  the part explanations most often omit.
- **Win ratio and other novel constructs.** Hierarchical composite strategies rank
  outcomes and compare pairs of patients; they answer a different question than a
  time-to-event hazard, and the skill says which question each answers.

## Standardized definitions matter

Endpoint events (myocardial infarction, stroke, bleeding) have standardized research
definitions, most prominently the ACC/AHA standardized definitions for cardiovascular
and stroke endpoint events in clinical trials, developed with the FDA. Two trials can
report "MI" under different definitions and count different things; adjudication
committees, definition versions, and whether events were centrally adjudicated are the
details that make a trial's endpoint legible. The explanation output's review_notes
field exists to point readers at these details rather than at the acronym.

For reporting, CONSORT 2025 (published 2025, replacing CONSORT 2010) governs how
endpoint results are reported, and its participant-flow and outcome items are what a
reader checks first.

## Common failure modes

- **Acronym passthrough**: explaining MACE as "major adverse cardiovascular events"
  and stopping, without the component-variation warning that makes the term usable.
- **Composite blindness**: presenting a composite result as if each component
  improved.
- **Margin amnesia**: explaining non-inferiority without the pre-specified margin.
- **Overreach into advice**: the skill explains trial constructs; it never suggests
  what treatment a patient should receive, and outputs that drift there fail the
  skill's own boundary.

## Integration with other skills

In the registry this is a Specialty Research and Education skill alongside the
Oncology Response Criteria Vocabulary Helper, its counterpart for tumor-response
vocabulary. The Research Question Builder and Statistical Analysis Plan Template are
where an endpoint choice becomes a study design and an analysis, and the SPIRIT
Checklist Helper verifies the protocol section that defines the endpoint.
