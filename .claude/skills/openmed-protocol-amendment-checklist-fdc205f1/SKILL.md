---
name: openmed-protocol-amendment-checklist-fdc205f1
description: "Governed medical education, research, and documentation skill for protocol amendment checklist. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/protocol-amendment-checklist/SKILL.md -->

# Protocol Amendment Checklist

## Purpose

A protocol amendment is a change to the study's contract, and every change carries
consequences: for the analysis, for the participants, for the oversight bodies, and
for the final report. This skill drafts the checklist of items that change touches,
so the team does not discover the impact when the IRB or the data safety board asks
the question.

## What the checklist covers

- **The change description and rationale.** A clear before-and-after statement of
  what the protocol said, what it now says, and why. The rationale is the most read
  part of the amendment.
- **Impact on the analysis plan.** A new endpoint changes the multiplicity
  adjustment. A changed inclusion criterion changes the analysis population. A
  sample size re-estimation changes the operating characteristics. Each impact
  is named.
- **Participant implications.** Does the change affect enrolled participants? Do
  they need re-consent? Do they need notification? The checklist differentiates.
- **Data collection and management.** The CRF that needs updating, the data
  dictionary that needs a version, the database that needs a migration rule.
- **Oversight bodies.** The ethics committee, the data safety monitoring board,
  the funder, the regulatory authority. Each has a different notification
  threshold.
- **Documentation trail.** The amendment number, the version date, the protocol
  version history table, and the archived prior version.

## How to use this skill

1. Describe the change and the current trial design in a few sentences.
2. Run the skill and review the checklist sections against the team's SOPs.
3. Assign each checklist item to the person responsible.
4. Use the checklist to prepare the amendment submission package.

## Common failure modes

- Submitting an amendment that changes the primary endpoint but does not disclose
  the change in the analysis plan.
- Adding a new safety assessment without considering the consent form update.
- Forgetting the version history table, which makes the amendment trail
  unreadable at audit.
- Assuming a change is non-substantial without checking the local regulator's
  definition.

## Integration with other skills

The Protocol Outline Helper provides the original protocol structure that the
amendment revises. The Spirit Checklist Helper covers the original protocol items
the amendment touches. The Consent Form Drafter structures the consent update if
the amendment requires re-consent.
