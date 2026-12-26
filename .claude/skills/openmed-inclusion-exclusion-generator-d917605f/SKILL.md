---
name: openmed-inclusion-exclusion-generator-d917605f
description: "Governed medical education, research, and documentation skill for inclusion exclusion generator. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/inclusion-exclusion-generator/SKILL.md -->

# Inclusion/Exclusion Criteria Generator

## Purpose

This skill drafts eligibility criteria for a systematic review from a structured research
question. Eligibility criteria are the contract between the review protocol and the
screening team: they decide, record by record, what the review's evidence base will be.
Criteria written loosely produce inconsistent screening; criteria written as operational
rules can be applied the same way by every screener and defended at protocol review.

## How the criteria map to the research question

Each element of a PICO question becomes one or more inclusion criteria. Population
elements define who or what was studied, intervention and comparator elements define what
was compared, outcome elements define what was measured, and the study design element
defines the evidence class the review accepts. For exposure questions in observational
synthesis, the intervention slot becomes the exposure and the criteria must state how
exposure is defined and measured.

The exclusion list then follows a strict rule: a record is excluded only because it
fails one or more inclusion criteria. Exclusions are operational complements, not a
separate wish list. "Excluded: studies in children" is valid only if inclusion says
"adults". An exclusion that has no matching inclusion criterion is a signal that the
inclusion list is incomplete or that the review team is silently adding constraints.

## What makes a criterion operational

- **Every threshold is stated.** Age ranges, follow-up minimums, exposure durations, and
  sample-size floors are numbers or explicit rules, never adjectives. "Adequate
  follow-up" is a disagreement generator.
- **Every construct is measurable from the record.** Screeners at title and abstract
  stage see what the abstract states. A criterion the abstract cannot address belongs at
  full text, or the protocol says the criterion is applied at full text only.
- **Language and publication constraints are named**, not assumed. If the review accepts
  only English-language publications, that is an inclusion criterion with a limitation
  the team accepts knowingly.
- **Ambiguity is pushed into notes_for_review.** Where a rule needs domain judgment
  (which comorbidity definitions count, how mixed populations are handled), the skill
  flags it for the review team rather than inventing a rule.

## Screening in practice

Criteria are applied in two stages: title and abstract screening, then full text. At
full text, every excluded report needs a recorded reason, because PRISMA 2020 reporting
requires counts of reports excluded with reasons. The common convention is to let
exclusion reasons mirror the criteria list, so the flow diagram's reasons are the
criteria by name.

Before screening starts, teams calibrate: two or more screeners independently apply the
criteria to the same sample of records, compare decisions, and refine wording until
agreement is acceptable. Screening automation and AI-assisted prioritization tools can
reorder the screening queue, but the criteria, not the tool, remain the decision standard.

## Common failure modes

- **Criteria that restate the topic instead of stating rules.** "Studies about diabetes"
  is a topic; "adults (18 or over) diagnosed with type 2 diabetes by any stated criterion"
  is a rule.
- **Exclusions that smuggle in new constraints** with no matching inclusion criterion.
- **Time windows left undefined**, so screeners each pick their own.
- **Criteria that cannot be applied from the information available** at the stage where
  they are assigned.
- **Changing criteria mid-screening** without a documented protocol amendment and
  re-screening of already-screened records.

## Integration with other skills

The PICO Extractor produces the structured question these criteria operationalize. The
PubMed Search Builder turns the same PICO into database searches whose recall the
criteria then test. The PRISMA Flow Description Helper reports the screening numbers the
criteria generate, and the Data Extraction Table Generator takes over for the records
that pass.
