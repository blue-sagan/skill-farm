---
name: openmed-review-registration-helper-628f9064
description: "Governed medical education, research, and documentation skill for review registration helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/review-registration-helper/SKILL.md -->

# Review Registration Helper

## Purpose

Registering a review protocol is a promise with a timestamp: the methods the registry
records are the methods the published review will be measured against. This skill
drafts the field content for that registration from the team's review plan, in wording
that fits registry forms. It prepares the submission; the team submits, and the
registry decides whether the review is in scope.

## What the fields must contain

- **The question, in PICO form.** Registries expect the question stated with
  population, intervention, comparator, and outcome in one sentence, plus the primary
  outcome with its operational definition and timepoint. A question that cannot be
  stated this way is not ready to register.
- **Eligibility as operational rules.** Designs, population thresholds, permitted
  comparators, and exclusions that map onto the inclusions. The same rule from the
  Inclusion/Exclusion Criteria Generator applies here: an exclusion with no matching
  inclusion is an undeclared constraint, and registration locks it in public.
- **Methods as commitments.** Sources with coverage dates, screening stages and
  reviewers, the named risk-of-bias tool, and the synthesis plan. Anything written
  with "will be" becomes a deviation if it changes, so the draft pushes vague wording
  to flags_before_submission rather than registering it.
- **Flags before submission.** The adjectives that need operationalizing, the date
  consistencies, and the amendment rule: changes after registration are legitimate
  when dated and justified, and evasions when not.

## Common failure modes

- Registering after screening has started, which defeats the timestamp.
- Criteria copied from a similar review with mismatches to the actual question.
- Outcome definitions locked in the registry that differ from the protocol document.
- Silent amendments discovered at publication.

## Integration with other skills

The PICO Extractor and Research Question Builder produce the question fields, the
Inclusion/Exclusion Criteria Generator drafts the eligibility fields, the PubMed
Search Builder supports the sources and dates, and the Risk of Bias Assistant names
the appraisal tool the methods field records.
