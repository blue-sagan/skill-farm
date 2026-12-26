---
name: openmed-risk-of-bias-assistant-6cc6ee5b
description: "Governed medical education, research, and documentation skill for risk of bias assistant. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/risk-of-bias-assistant/SKILL.md -->

# Risk of Bias Assistant

## Purpose

This skill produces structured signals about possible risk-of-bias domains from a study
summary. It exists because appraisal should start with a structured look at the methods
before a reviewer forms an overall opinion. It never issues a final judgment: the final
judgment belongs to trained reviewers applying a validated tool to the full text.

## The tools this skill is anchored to

- **ROB-2** (Cochrane risk-of-bias tool for randomized trials, revised 2019, with updated
  guidance) covers five domains: the randomization process, deviations from intended
  interventions, missing outcome data, measurement of the outcome, and selection of the
  reported result.
- **ROBINS-I** (for non-randomized studies of interventions) covers seven domains,
  starting with confounding and selection of participants.
- **QUADAS-3** (published February 2026 in Annals of Internal Medicine) is the current
  tool for diagnostic accuracy studies. It works in six phases: state the synthesis
  questions, define the ideal test accuracy trial, draw a flow diagram, identify the
  accuracy estimates to assess, then assess risk of bias and concerns regarding
  applicability in four domains (Participants, Index test, Target condition, Analysis),
  and finish with an overall judgment per estimate.
- **QUADAS-2** and **QUADAS-C** remain widely used for diagnostic accuracy studies and
  cover patient selection, index test, reference standard, and flow and timing. Many
  registered protocols still specify QUADAS-2, so this skill supports both tools and
  always uses the tool the protocol names.

The tool selection matters. This skill takes a tool input and uses the matching domain
list. If no tool is given, it recommends one from the described design.

## How to use this skill

1. Paste a study summary that includes design and methods details. The more methods
   information you include, the more useful the output.
2. Select the tool, or let the skill recommend one.
3. Use the output as a pre-appraisal worksheet: each domain lists a signal, the text that
   supports it, and the open questions a reviewer must resolve from the full text.
4. Do the actual appraisal with the full text and the tool's published guidance. This
   skill is preparation, not the appraisal.

## Why the output never contains a final judgment

Risk-of-bias judgments require information that is usually absent from an abstract:
whether allocation was concealed, whether analyses were intention-to-treat, whether
missingness was balanced, and whether outcomes were specified in advance. A summary cannot
support a final judgment. The skill therefore produces signals and open questions. If an
output contains a final "high risk" or "low risk" verdict for the study as a whole, that is
a failure of the skill.

## Common failure modes

- **Issuing a final judgment** from a summary. The output must stay at the level of signals
  and questions.
- **Wrong domain list**: using ROB-2 domains for an observational study, or QUADAS domains
  for a trial. The tool input and design should drive the domain list.
- **Overconfidence on missing information**: a domain is "not addressed in the text" when
  the summary is silent, not "low risk".
- **Ignoring selection of the reported result**: registration timing and outcome
  specification are common sources of reporting bias that a summary can sometimes signal.

## Integration with other skills

The Risk of Bias Assistant is part of the Evidence Synthesis Pack alongside the Research
Question Builder, PICO Extractor, and PubMed Search Builder. It feeds the Data Extraction
Table Generator, where risk-of-bias assessments are often recorded per study.
