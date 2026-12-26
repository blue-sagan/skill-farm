---
name: openmed-outbreak-investigation-checklist-e8cdd68a
description: "Governed medical education, research, and documentation skill for outbreak investigation checklist. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/outbreak-investigation-checklist/SKILL.md -->

# Outbreak Investigation Checklist

## Purpose

Outbreak investigation is taught as a sequence for a reason: each step protects the
next from a premature story. This skill teaches the sequence and drafts step checklists
for training scenarios, tabletop exercises, and after-action review education. It works
on fictional situations by design; live outbreaks belong to public health authorities,
and the output says so.

## The steps, and why the order matters

- **Verify first.** Confirm the diagnosis and compare the count against the expected
  baseline. Half of "outbreaks" fail this step, and the checklist treats that as a
  successful use of the step.
- **Define a case, twice.** A broad working case definition catches the early shape of
  the event; a tightened case definition (confirmed cases, likely cases, excluded
  persons) drives the analysis. Definitions evolve, and recording both versions is part
  of the method, not an inconsistency.
- **Describe before you theorize.** The line list and the epidemic curve come before
  hypotheses. Curve shapes carry meaning: a single peak with one exposure window
  suggests a point source; successive waves suggest propagation. The descriptive
  epidemiology by time, place, and person generates the hypotheses; intuition generates
  candidates for it to test.
- **Test where warranted.** An analytical study (cohort at a defined event,
  case-control when the population is diffuse) separates the plausible from the
  likely. The checklist asks which design fits the scenario's population structure.
- **Control and communicate throughout.** Control measures start before the
  investigation concludes when the situation demands it; communication runs at every
  step, and the checklist keeps it in the loop rather than at the end.

## Teaching with the checklist

For training use, the teaching_prompts section poses the questions an instructor would:
what the curve shape implies, why the case definition moved, who is told what and when.
The line_list_fields section gives students the columns that make the exercise real
(identifier, onset, symptoms, exposures, role, outcome). After-action review use flips
the direction: each step becomes a question about what the real team did and what the
next team inherits.

## Common failure modes in exercises

- Hypotheses before the epidemic curve.
- Case definitions that never get tightened, so the analysis sample is mush.
- Control measures treated as a step six instead of a running obligation.
- Students planning live-sounding response actions on fictional data without the
  authority framing that separates the exercise from reality.

## Integration with other skills

The Public Health Indicator Table Builder structures the surveillance denominators
that the verify-against-baseline step needs, and the Survey Design Checklist covers
the analytical study instrument where the scenario warrants one.
