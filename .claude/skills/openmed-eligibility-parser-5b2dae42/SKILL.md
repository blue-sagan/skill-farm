---
name: openmed-eligibility-parser-5b2dae42
description: "Governed medical education, research, and documentation skill for eligibility parser. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/eligibility-parser/SKILL.md -->

# Clinical Trial Eligibility Parser

## Purpose

This skill turns eligibility text into structured inclusion and exclusion criteria that a
research team can review, summarize, and use in documentation. It is a structuring tool,
not an eligibility engine. The single most important boundary: the output never states
whether a specific person qualifies.

## Why structured criteria matter

Eligibility criteria are among the least standardized parts of trial documentation. The
same idea appears as prose, bullet points, or tables across protocols and registries. The
movement toward structured eligibility criteria (2015 onward) aims to make criteria
machine-readable: bounded age ranges, coded conditions, explicit exclusion windows. This
skill supports that direction by producing a structured_mapping when the source allows,
while always keeping the original wording attached.

In practice, most protocol text is still free-form. The skill therefore treats the
structured mapping as a draft that depends on definitions the source may not state, and it
flags those dependencies in review_notes.

## Sources

- **clinicaltrials.gov**: criteria come from the registry's structured fields; parsing is
  usually straightforward, and the ClinicalTrials.gov API v2 exposes eligibility text for
  programmatic use.
- **protocol**: criteria are embedded in protocol prose, often with definition-dependent
  terms ("as determined by the investigator", "in the opinion of the investigator").
  These are the highest-risk criteria and must be flagged.
- **structured**: input is already partially structured; the skill normalizes it and
  checks consistency.

## What the parser must preserve

1. The exact meaning of each criterion. If the protocol says "history of stroke within the
   past six months", the parser must not shorten it to "history of stroke".
2. The distinction between inclusion and exclusion. Misclassifying one changes the meaning
   of the trial.
3. Conditional language. "As determined by the investigator" is not the same as a fixed
   threshold, and the output must not turn one into the other.

## Common failure modes

- **Inferring eligibility**: stating or implying whether a person qualifies. The notes
  field should always carry the line about not determining eligibility.
- **Flattening conditions**: converting "HFrEF as determined by the investigator" into a
  fixed ejection fraction threshold. That is a review note, not a fact.
- **Merging criteria**: combining separate inclusion items into one vague item.
- **Dropping exclusion windows**: losing "within the past six months" when extracting the
  exclusion criterion.

## Integration with other skills

The Eligibility Parser is part of the Clinical Trial Literacy Pack alongside the Consent
Simplifier and the Plain-Language Trial Summary. Together they support understanding and
communicating trial information without determining eligibility or providing medical advice.
