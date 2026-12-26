---
name: openmed-variant-nomenclature-explainer-7c17ca6e
description: "Governed medical education, research, and documentation skill for variant nomenclature explainer. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/variant-nomenclature-explainer/SKILL.md -->

# Variant Nomenclature Explainer

## Purpose

Variant names are instructions, and most nomenclature mistakes are instructions whose
reference was never stated. This skill explains HGVS syntax, reference sequence types,
transcript selection, and database sharing practice in plain language for genomics
students, researchers, and documentation writers. It explains how variants are named
and shared; it never interprets a variant's meaning for a patient.

## The core idea: a name is relative to a stated reference

Every HGVS name answers two questions: what changed, and relative to what. The
reference prefix carries the second answer: g. for a genomic coordinate on a stated
genome build, c. for position within a specific transcript (which must carry its
version number), p. for the protein consequence, and others for specialized contexts.
The same change genuinely has different correct names under different references, and
two names that appear to disagree are often the same variant described against
different transcripts.

Transcript choice is where practice diverges: databases, guidelines, and laboratories
follow designated transcripts per gene, and an out-of-date transcript version can shift
numbering enough to break automated cross-referencing. The explanation's
check_before_use section always asks which transcript the relevant guideline or
database uses, and which genome build the analysis ran on.

## How variants are shared

ClinVar is the public archive where submitters record relationships between variants
and phenotypes, with review statuses that distinguish a single submission from expert-
panel-reviewed consensus. Submission preparation has its own discipline: the variant
name against the correct reference, the assertion criteria named, and the consistency
between what the record asserts and what the underlying evidence supports. For
research documentation, the habit that pays is simple: full names with reference and
version, every time, in every document.

## Common failure modes

- Names with no reference sequence type or transcript version, unverifiable by
  construction.
- Cross-document inconsistency: different transcripts used in the same report without
  note.
- Predicted protein consequences described as established findings.
- Genome build mismatches between coordinates and the interpretation text.

## Integration with other skills

The FHIR Resource Explainer covers where genomics concepts attach to interoperability
resources, and the Data Sharing Plan Builder covers depositing genomic research data
under controlled access. Both stay at the documentation layer, like this skill.
