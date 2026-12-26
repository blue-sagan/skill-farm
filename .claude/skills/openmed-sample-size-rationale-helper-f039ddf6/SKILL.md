---
name: openmed-sample-size-rationale-helper-f039ddf6
description: "Governed medical education, research, and documentation skill for sample size rationale helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/sample-size-rationale-helper/SKILL.md -->

# Sample Size Rationale Helper

## Purpose

A sample size section is read two ways: as a number, and as an argument. Reviewers
check the argument, because the number is only as honest as its inputs. This skill
drafts the structure of that argument: the inputs the calculation needs, the
assumptions each rests on, the adjustments for attrition and design, and the
justifications reviewers expect. It organizes the work; the statistician computes, and
the skill says so.

## The inputs, and where each one goes wrong

- **The target difference.** The smallest difference worth detecting, sourced from
  prior evidence, a pilot, or a stated anchor. The recurring defect is a difference
  chosen because it is detectable with a feasible number, then justified backwards.
  The draft asks for the source before the number.
- **The variability.** A standard deviation borrowed from a different population or
  instrument quietly changes the result. The draft asks whose standard deviation, from
  which studies, in which population.
- **Alpha and power.** Convention is fine; convention unstated is not. The draft asks
  for two-sided alpha, power, and the allocation ratio as explicit choices.
- **Attrition and design adjustments.** Inflation for expected dropout with its rate
  and source, design effects for cluster trials with the intracluster correlation, and
  multiplicity handling when there are several arms or interim looks.

The output's justification_prompts section ends with the sentence reviewers want to
see: what the trial is powered for, stated as the primary outcome and no more.

## Common failure modes

- The number appears with no inputs, so no reader can recompute it.
- A target difference justified by the recruitment that was achievable rather than the
  difference that matters.
- Attrition inflated uniformly when one arm loses participants faster.
- Secondary outcomes described as powered when only the primary was.

## Integration with other skills

The Statistical Analysis Plan Template carries this rationale into the analysis
section, the Research Question Builder fixes the primary outcome the calculation
rests on, and the Missing Data Strategy Checklist aligns the attrition assumptions
with the missing data plan.
