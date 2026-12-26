---
name: openmed-soap-note-structurer-b17ad2b9
description: "Governed medical education, research, and documentation skill for soap note structurer. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/soap-note-structurer/SKILL.md -->

# SOAP Note Structurer

## Purpose

The SOAP note is the workhorse of clinical documentation, and its four sections
exist to separate what the patient said, what the clinician observed, what the
clinician thinks, and what the clinician plans to do. This skill drafts the
structure and section prompts of that note from a fictional encounter, so learners
practice the separation without touching real records.

## What the scaffold does

- **Separates the four sections.** Subjective holds what the patient reported;
  Objective holds what was measured and observed; Assessment holds the working
  interpretation; Plan holds the next actions. The skill keeps the boundary
  explicit.
- **Prompts completeness.** Each section gets a checklist of what it should
  contain: the chief concern, the symptom review, the measured findings, the
  reasoning, the follow-up. The prompts come from the encounter description, so
  nothing is invented.
- **Flags the structure traps.** The assessment copied from the plan, the
  interpretation buried in the objective section, the note padded with
  information the encounter did not provide.

## How to use this skill

1. Write a fictional encounter description. Never use a real patient's
   information.
2. Run the skill and review the section prompts against the description.
3. Draft each section into the scaffold with the writer's own words.
4. Have an instructor review the draft note against the structure flags.

## Common failure modes

- Copying the assessment into the plan, which hides the reasoning.
- Writing interpretations in the objective section, which breaks the separation
  the format exists to enforce.
- Padding a practice note with invented findings.
- Including any real patient information in a practice exercise.

## Integration with other skills

The Discharge Summary Drafter extends the same documentation discipline to the
end of the stay. The Handover Communication Aid covers the spoken counterpart.
The Health Literacy Reviewer checks that written notes meant for patients use
plain language.
