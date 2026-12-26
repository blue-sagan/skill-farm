---
name: openmed-privacy-impact-assessment-helper-7ad0e175
description: "Governed medical education, research, and documentation skill for privacy impact assessment helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/privacy-impact-assessment-helper/SKILL.md -->

# Privacy Impact Assessment Helper

## Purpose

A Data Protection Impact Assessment is the document that shows a processing
activity was thought through before it started: what data, for what purpose, what
risks, and what mitigations. This skill drafts the structure of that DPIA from a
processing description, so the conversation about data protection starts with a
document instead of a meeting.

## What the DPIA covers

- **Data description and purpose.** What data is collected, from where, and for
  what purpose. The purpose is stated narrowly because a broader purpose can make
  the legal basis harder to defend.
- **Legal basis.** The lawful basis under GDPR Article 6 and the special category
  condition under Article 9 for health data. The draft does not decide the basis;
  it prompts the team to state it.
- **Risk assessment and mitigations.** Re-identification risk, access control
  risk, and the measures that address them. The risk level is proportionate to
  the data sensitivity and volume.
- **Governance flags.** The DPO consultation, the data sharing agreements, the
  EHDS requirements, and the retention rule.

## How to use this skill

1. Describe the processing activity.
2. Run the skill and review the sections against the actual processing.
3. Fill each section with the team's information.
4. Have the DPO review the draft before processing starts.

## Common failure modes

- Writing a DPIA after processing has started.
- Describing the purpose in broad terms that make the legal basis harder to
  defend.
- Not flagging re-identification risk when the data includes dates and codes.
- Using a DPIA template from a different context and keeping the wrong sections.

## Integration with other skills

The Deidentification Checklist covers the de-identification procedure the DPIA
references. The Data Sharing Plan Builder produces the sharing agreement terms
the DPIA requires. The Model Card Drafter and AI Bias Audit Planner cover the
AI documentation that the DPIA's processing description may refer to.
