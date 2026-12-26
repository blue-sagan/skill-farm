---
name: openmed-plain-language-summary-writer-46a55818
description: "Governed medical education, research, and documentation skill for plain language summary writer. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/plain-language-summary-writer/SKILL.md -->

# Plain Language Summary Writer

## Purpose

A plain language summary is the only part of a study most readers will ever see,
and it is a legal requirement for European trial results. This skill drafts that
summary from a study description: the question, the method, the result with the
numbers explained, and the limitations, in words a non-specialist can follow.

## What the summary contains

- **The question and the method.** Who was studied, how many, what happened, and
  for how long, in everyday words. Randomization is explained as a coin flip
  with rules, not as a statistic.
- **The result, with the numbers explained.** Percentages appear beside everyday
  forms ("about 1 in 3"), and the confidence interval gets one plain sentence
  instead of being omitted.
- **The limitations, stated.** Duration, funding, measurement limits. A summary
  that hides the limitations is not plain language; it is marketing.
- **A descriptive "what this means".** The summary describes what the study
  found and never tells a reader what to do.

## How to use this skill

1. Describe the study: design, participants, outcome, and main result.
2. Run the skill and check every number in the draft against the actual study.
3. Add the funding statement and any specific disclosure requirements.
4. Have the study team review the draft, then a non-expert reader.

## Common failure modes

- Drafting the summary from the abstract instead of the actual results.
- Omitting the confidence interval because it is hard to explain.
- Burying a null result or a funding relationship.
- Using "statistically significant" without explaining what it means in the
  study's context.

## Integration with other skills

The Health Literacy Reviewer checks the summary's plain language quality. The
Effect Estimate Explainer supplies the plain framing for the numbers. The Trial
Registry Search Helper supports the registration record that the summary links
to. The Publication Ethics Checklist covers the disclosure requirements.
