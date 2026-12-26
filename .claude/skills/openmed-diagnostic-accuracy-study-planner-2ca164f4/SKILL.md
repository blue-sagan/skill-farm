---
name: openmed-diagnostic-accuracy-study-planner-2ca164f4
description: "Governed medical education, research, and documentation skill for diagnostic accuracy study planner. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/diagnostic-accuracy-study-planner/SKILL.md -->

# Diagnostic Accuracy Study Planner

## Purpose

Diagnostic accuracy studies fail in predictable ways: healthy volunteers stand in for
patients, thresholds are chosen after the fact, index tests and reference standards
read each other's results, and indeterminate outcomes quietly vanish. This skill helps
a team plan a test accuracy study that avoids those traps and draft the STARD reporting
skeleton a journal will check. It works from the index test, the reference standard,
and the intended setting.

## Design choices that decide credibility

- **Sampling.** A consecutive or random sample of clinically plausible patients is the
  backbone. Case-control designs with extreme groups can only estimate accuracy in a
  population that does not exist, and reviewers with QUADAS-3 in hand will find it in
  the Participants domain.
- **Thresholds.** The positivity cutoff belongs in the protocol, with its rationale,
  before results exist. Post hoc threshold optimization is the most common self-inflicted
  bias in this literature.
- **Blinding between tests.** Whoever applies the reference standard should not know
  the index test result, and vice versa. State who was blinded to what.
- **Flow.** Every participant gets both tests, and every indeterminate result has a
  documented destination. Indeterminates dropped from the 2x2 table are a reporting
  defect under STARD item 17-19 territory.
- **Design variant.** Paired designs (both tests in everyone) are the default;
  randomized designs (each participant gets one of two index tests) exist and change
  the analysis; the plan should name which it is.

The plan's quadas3_alignment section maps these choices onto the QUADAS-3 phase
structure (synthesis question, ideal trial definition, flow diagram, estimate
selection, domain assessments, overall judgment) so the study can be appraised
honestly later, by its own team or by a review that includes it.

## Reporting under STARD

STARD 2015 organizes a manuscript into a 30-item checklist with a flow diagram, and
journals that endorse STARD ask for the completed form. The draft's stard_items
section pre-populates the items the study design already answers, and leaves the rest
as named gaps for the authors. Two items deserve early attention: the item asking
whether the study is a full evaluation or a partial one (a single reference standard
applied to all, versus split or partial verification), and the item on cross-tabulation
with indeterminate results handled explicitly.

## Common failure modes

- Spectrum collapse: verifying the index test only in patients the clinician already
  suspected, so the study never sees the hard cases.
- Incorporation bias: the index test result feeding the reference standard.
- Threshold drift between protocol and analysis.
- Prevalence surprises: a primary care setting with too few cases to give the intervals
  any width worth reporting.

## Integration with other skills

The Risk of Bias Assistant applies QUADAS-3 to published accuracy studies, including
yours once written, and the Screening Test Evaluation Educator (Public Health category)
teaches the sensitivity and specificity vocabulary this design produces. STARD-AI
extensions apply when the index test is an algorithm; see the Diagnostic AI Evaluation
Checklist for that case.
