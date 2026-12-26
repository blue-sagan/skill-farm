---
name: openmed-terminology-systems-explainer-34f17230
description: "Governed medical education, research, and documentation skill for terminology systems explainer. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/terminology-systems-explainer/SKILL.md -->

# Terminology Systems Explainer

## Purpose

Terminology choices decide what a health data system can answer ten years later. Teams
that pick codes by habit end up with collections that cannot count, map, or compare.
This skill explains the major systems in plain language and, more usefully, explains
what each is for, so the choice between them becomes obvious once the purpose is
stated. It is an education and planning tool for informaticians, data managers, and
developers; it assigns no codes to real data.

## The systems and their jobs

- **SNOMED CT** is clinical terminology: concepts for findings, procedures, organisms,
  and more, designed for recording care with enough precision for decision support.
  Country editions and extensions exist; licensing applies.
- **ICD-11** is the WHO's classification for statistics: mortality and morbidity
  counting, cross-country comparison, and in many systems payment. It came into force
  in 2022 and national transitions have continued through 2026; where a jurisdiction
  is on the transition, the reporting system's rules come from the national rollout,
  not from the WHO release alone.
- **LOINC** names laboratory tests and clinical observations: the reason two
  hospitals' sodium results can be compared at all.
- **RxNorm** normalizes drug naming, linking brand and ingredient vocabulary to a
  common spine, which is what medication data needs before any analysis.

The recurring confusion is between a terminology (rich, composable, for recording) and
a classification (coarser, stable, for counting). Both are needed; they are needed for
different jobs, and mapping between them is a designed artifact, not an accident.

## Mapping: where interoperability actually happens

Most real projects live in the mappings. The skill's how_it_relates_to_others section
explains the honest state: maps exist, they lose granularity in one direction, they
are version-dependent on both sides, and national edition differences mean a map that
works in one country may not exist in another. Planning questions worth answering
early: which release versions are in scope, who maintains the map, and what happens
when a source code has no target.

## Common failure modes

- Choosing a classification where recording precision is needed, then inventing local
  codes to fill the gaps.
- Freezing a map without versioning it, so a terminology update silently invalidates
  years of derived data.
- Licensing surprises: SNOMED CT and LOINC are free in many contexts but carry terms
  that apply to redistribution.

## Integration with other skills

The FHIR Resource Explainer shows where these vocabularies attach to resources (CodeableConcept, ValueSet, and the terminology service patterns), the Protocol-to-Data
Dictionary uses them at variable level, and the RWE Suitability Checklist flags the
code-set validation questions in observational research.
