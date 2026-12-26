---
name: openmed-effect-estimate-explainer-5c7a8697
description: "Governed medical education, research, and documentation skill for effect estimate explainer. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/effect-estimate-explainer/SKILL.md -->

# Effect Estimate Explainer

## Purpose

Results sections are written in a shorthand that most readers half-know: risk ratio,
odds ratio, hazard ratio, NNT, standardized mean difference, with confidence intervals
attached like decoration. Half-knowledge is where misreadings live. This skill explains
an estimate in plain language for researchers, students, and journal clubs: what the
number means in this design, what the interval adds, the misreadings the measure
invites, and the questions a careful reader asks next. It explains constructs using
only the numbers given; it never interprets a real patient's results.

## The measures and their traps

- **Risk ratio.** The ratio of risks between groups; interpretable, and only
  computable when risks are. Case-control designs cannot supply it directly, which is
  why they report odds ratios instead.
- **Odds ratio.** The ratio of odds; mathematically convenient and clinically
  treacherous. With rare outcomes it approximates the risk ratio, and with common
  outcomes it overstates it. The explanation always states which situation applies.
- **Hazard ratio.** A rate ratio over time under a proportional-hazards assumption;
  it is not a risk ratio, it depends on the follow-up window, and an average hazard
  over time can mislead when the effect changes. The explanation names the assumption
  rather than assuming it.
- **Number needed to treat.** A risk-based construct that reads well and inherits
  every assumption of the baseline risk it was computed from; it travels badly between
  populations.
- **Standardized mean difference.** A scale-free comparison for pooled different
  instruments; it has no natural clinical units, and the explanation says what that
  costs.

## What the interval is for

The confidence interval is the estimate's uncertainty made visible, and the
explanation reads it as a range of effect sizes compatible with the data rather than a
verdict line. Whether the interval includes the null is the least interesting thing
about it; its width tells the reader how much the study could actually say, and its
position near a decision-relevant boundary tells them what remains uncertain.

## Common failure modes

- Point estimates quoted without intervals, or intervals read as significance verdicts.
- Odds and risks conflated, especially for common outcomes.
- Hazard ratios quoted across studies with different follow-up windows as if they
  were the same quantity.
- Any of these numbers presented as advice about an individual patient; estimates
  describe groups, and this skill stops there.

## Integration with other skills

In the registry this is the quantitative-literacy companion to the Cardiology Trial
Endpoint Educator and Oncology Response Criteria Vocabulary Helper, and it supports
the Meta-Analysis Planner's effect measure choices. The Journal Club Prep Helper uses
it for the results discussion segment.
