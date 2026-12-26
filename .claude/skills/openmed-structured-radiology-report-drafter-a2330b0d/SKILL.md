---
name: openmed-structured-radiology-report-drafter-a2330b0d
description: "Governed medical education, research, and documentation skill for structured radiology report drafter. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/structured-radiology-report-drafter/SKILL.md -->

# Structured Radiology Report Drafter

## Purpose

The radiology report is the permanent record of an imaging study, and structured
reporting exists because freeform reports drop information. This skill drafts
the structure of a report from an imaging study description, so trainees
practice the sections before they are responsible for a real one.

## What the scaffold does

- **Builds the report structure.** Indication, technique, comparison, findings,
  impression, and recommendations. The sections stay the same across studies
  for comparability, which is the point of structured reporting.
- **Separates findings from impression.** The findings section describes what is
  visible; the impression section is the interpretation. The separation is the
  discipline the scaffold enforces.
- **Prompts without interpreting.** The section prompts ask for the content each
  section carries; the scaffold never interprets the imaging findings.
- **Flags the structure traps.** The findings-impression separation, the no-real-
  identifiers rule, and the comparability note.

## How to use this skill

1. Describe the imaging study and the available findings.
2. Run the skill and review the structure against the institution's template.
3. Draft each section with the writer's own words.
4. Have an instructor review the draft against the structure flags.

## Common failure modes

- Writing the interpretation into the findings section.
- Omitting the technique section, which structured reporting templates require.
- A practice report that includes real patient information.
- A report with no comparison note when a prior study exists.

## Integration with other skills

The DICOM Basics Explainer covers the imaging data structure this report
describes. The Medical Figure Builder produces the imaging-related figures.
The Deidentification Checklist covers the safe handling of imaging data in
research.
