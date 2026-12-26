---
name: openmed-omop-cdm-mapper-9ed98eb8
description: "Governed medical education, research, and documentation skill for omop cdm mapper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/omop-cdm-mapper/SKILL.md -->

# OMOP CDM Mapper

## Purpose

The OMOP Common Data Model turns many source databases into one structure, so a
single analysis can run across them. The cost is a mapping plan: every source
table and field must land in a CDM table with a standard concept. This skill
drafts that plan from a source schema, naming the target tables, the field
mappings, and the places where a terminologist must decide.

## What the plan does

- **Maps tables to tables.** Each source table is assigned a CDM target. The
  mapping is rarely one-to-one: a source table may split into two CDM tables, or
  two sources may feed one.
- **Maps fields to fields.** Field-level mappings name the target field and the
  transformation question. Gender, visit type, and diagnosis codes all land in
  concept fields that need standard concepts.
- **Identifies concept candidates.** Sex codes, ICD codes, procedure codes: each
  needs a standard concept. The plan names the likely vocabulary (SNOMED CT,
  CPT, LOINC) and flags non-1:1 mappings.
- **Flags the decisions.** The visit type rule, the date rules, the null-time
  decisions. The flags are the list of questions the ETL team must answer before
  writing code.

## How to use this skill

1. Describe the source schema: tables, key fields, and code systems.
2. State the target CDM tables (or accept the defaults).
3. Review the mapping plan and the flags with the data team.
4. Hand the concept candidates to a terminologist for the actual concept
   resolution.
5. Use the plan as the ETL design document.

## Common failure modes

- Treating the mapping as 1:1 table-to-table without checking for split or merge
  cases.
- Mapping ICD codes to SNOMED CT without acknowledging non-1:1 mappings and
  preferring a standard map.
- Writing ETL before the visit-type rule exists.
- Not versioning the source schema, so the mapping plan goes stale silently.

## Integration with other skills

The Protocol to Data Dictionary and Case Report Form Designer produce the source
structure that maps into the CDM. The Data Quality Checklist verifies the mapped
data. The Terminology Systems Explainer covers the vocabulary relationships the
mapping depends on.
