---
name: openmed-trial-registry-search-helper-4109e174
description: "Governed medical education, research, and documentation skill for trial registry search helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/trial-registry-search-helper/SKILL.md -->

# Trial Registry Search Helper

## Purpose

Trial registries answer a question bibliographic databases cannot: what trials exist,
including the finished, terminated, and never-published ones. But registry searching
has its own grammar, and a free-text blob misses trials a fielded expression would
find. This skill drafts structured search strategies for ClinicalTrials.gov and the
WHO ICTRP portal from a research question, with the filter logic and the
reproducibility notes that make the search a citable method rather than a one-off
click. It drafts; the researcher runs it and reads the results.

## What the strategy specifies

- **Fielded expression.** Registry searches work best built from the registry's own
  fields: condition, intervention, and eligibility fields joined with explicit Boolean
  logic, rather than one free-text string. The draft proposes the expression with
  synonyms and marks terms that need verification against the registry's thesaurus;
  brand names, withdrawal codes, and generic names coexist inconsistently in registry
  records.
- **Filters.** Recruitment status, study type, phase, enrollment, and date ranges map
  to the API's or portal's terms. The draft expresses filters in the registry's
  vocabulary and keeps protocol-driven filters separate from convenience filters, so
  the protocol can be checked against the search.
- **Reproducibility.** Registries change daily. The strategy is only complete with the
  exact expression, the date it was run, and the API or portal version recorded. For
  systematic reviews, registry searches complement bibliographic searches and the
  PRISMA flow reports them as a separate stream.

## Common failure modes

- One free-text string for everything, relying on the registry's relevance ranking.
- Synonym sets that miss the intervention's code name, which is how unpublished and
  terminated trials escape reviews.
- Results quoted without the run date, so the numbers cannot be reproduced or updated.
- Treating registry completeness as fact; registries contain what sponsors submitted,
  with the enforcement gaps that implies.

## Integration with other skills

The PubMed Search Builder covers the bibliographic half of a review's searches, the
PRISMA Flow Description Helper reports the registry stream's numbers separately, and
the Eligibility Parser is where identified trial protocols meet the review's criteria.
