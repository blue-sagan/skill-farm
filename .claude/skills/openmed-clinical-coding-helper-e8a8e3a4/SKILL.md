---
name: openmed-clinical-coding-helper-e8a8e3a4
description: "Governed medical education, research, and documentation skill for clinical coding helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/clinical-coding-helper/SKILL.md -->

# Clinical Coding Helper

## Purpose

Clinical coding is where a documented encounter becomes a code, and the code is
only as good as the documentation behind it. This skill drafts the decision notes
for that assignment: candidate codes, the rationale, and the queries a coder
should raise with the record. It exists for education and research data work, and
it never touches a real patient record.

## What the notes do

- **Propose candidate codes.** From the documented description, the skill names
  the code families that apply and the specific codes that fit the documented
  facts.
- **Carry the rationale.** The reason each candidate fits, including the pieces
  of the description that support it (site, laterality, encounter type, external
  cause). The rationale is where the coder's reasoning becomes visible and
  checkable.
- **Raise the queries.** Documentation gaps become coder_queries: the laterality
  not stated, the place of occurrence missing, the encounter type ambiguous.
  Queries are the professional norm, not a failure.
- **Respects the terminology.** ICD-11, ICD-10-CM, and SNOMED CT structure
  differently; the skill drafts for the named terminology and never mixes them.

## How to use this skill

1. Provide a fictional, documented description. Never real patient data.
2. Name the terminology.
3. Review the candidate codes against the current official guidelines for that
   terminology and year.
4. Use the coder_queries as the list of documentation questions to resolve.
5. Record the final codes under the coder's own judgment.

## Common failure modes

- Coding from memory instead of the current official guidelines, which change
  by fiscal year.
- Ignoring laterality, encounter type, or external cause, which are separate
  decision axes.
- Treating a proposed code as a certified code.
- Mixing ICD-10-CM and ICD-11 rules in one decision.

## Integration with other skills

The Terminology Systems Explainer covers how ICD-11, ICD-10, SNOMED CT, LOINC,
and RxNorm relate. The OMOP CDM Mapper consumes coded data as concept fields.
The Data Quality Checklist verifies the coded values in the dataset.
