---
name: openmed-surveillance-case-definition-builder-dac05e98
description: "Governed medical education, research, and documentation skill for surveillance case definition builder. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/surveillance-case-definition-builder/SKILL.md -->

# Surveillance Case Definition Builder

## Purpose

A case definition is the contract that makes surveillance comparable: it decides
what counts as a case, and therefore what the numbers mean. This skill drafts a
case definition document from a condition description, so planners argue about
the criteria before the data starts coming in.

## What the document contains

- **Clinical criteria.** The symptoms and signs that count, stated as observable
  findings rather than as interpretations.
- **Laboratory criteria.** The test and the result threshold that count, stated
  so an automated system could apply them.
- **Epidemiological criteria.** The link to a confirmed case or a known cluster,
  with the time window.
- **Classification rules.** The suspected, probable, and confirmed tiers, each
  with the combination of criteria that earns it. The rules are about
  surveillance comparability, never about diagnosis.
- **Surveillance notes.** The version date, the purpose, and the boundary: the
  definition exists for surveillance, not for clinical care.

## How to use this skill

1. Describe the condition, its presentation, the available tests, and the
   purpose.
2. Run the skill and draft each section with the team's criteria.
3. Verify the draft against the official definitions of the relevant authority.
4. Record the version date and use the definition consistently.

## Common failure modes

- Writing criteria so vague that different reporters classify the same case
  differently.
- Confusing a surveillance definition with a clinical diagnosis.
- Forgetting the epidemiological link criterion in an outbreak.
- Drafting the definition from memory instead of the current official version.

## Integration with other skills

The Outbreak Investigation Checklist uses the case definition during
investigations. The Public Health Indicator Table Builder uses the surveillance
counts the definition produces. The Health Equity Impact Checklist checks that
the definition does not systematically exclude groups.
