---
name: openmed-discharge-summary-drafter-f260140f
description: "Governed medical education, research, and documentation skill for discharge summary drafter. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/discharge-summary-drafter/SKILL.md -->

# Discharge Summary Drafter

## Purpose

The discharge summary is the bridge between the hospital and whoever cares for
the patient next. When it is incomplete, the errors show up as re-admissions and
missed follow-ups. This skill drafts the section structure of that summary from a
fictional stay, so learners practice writing the bridge before they are
responsible for a real one.

## What the scaffold does

- **Covers the sections a safe handover needs.** Administrative details, the
  reason for admission, the hospital course, the discharge condition, the
  medication plan, the follow-up, and the handover notes.
- **Prompts the content that prevents errors.** Medication changes flagged as
  changes, pending results with a named reviewer, and handover notes that a
  receiving clinician can act on without calling the ward.
- **Flags the transition risks.** The silent medication swap, the pending test
  with no owner, the summary that assumes the reader knows the patient.

## How to use this skill

1. Write a fictional stay description. Never a real patient's information.
2. Run the skill and review the section list against the institution's template.
3. Draft each section with the writer's own words.
4. Review the handover flags before considering the draft complete.

## Common failure modes

- A medication list that changes during the stay without the change being
  flagged.
- Pending results with no named reviewer and no date.
- A summary written for the writer instead of the receiving clinician.
- Including real patient information in a practice exercise.

## Integration with other skills

The SOAP Note Structurer provides the documentation discipline the stay summary
extends. The Handover Communication Aid covers the spoken handover that
accompanies the written summary. The Health Literacy Reviewer ensures patient
copies of the summary use plain language.
