---
name: openmed-implementation-framework-educator-b17209f7
description: "Governed medical education, research, and documentation skill for implementation framework educator. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/implementation-framework-educator/SKILL.md -->

# Implementation Science Framework Educator

## Purpose

An intervention that works in a paper and dies at rollout is a study-design failure,
not a clinic failure. Implementation science supplies the frameworks for thinking
about adoption, fidelity, and sustainment; this skill explains them in plain language
and helps a team pick the one that matches its actual question. It teaches methods for
people planning rollouts and evaluations; it does not design clinical care.

## The frameworks and their jobs

- **CFIR** (Consolidated Framework for Implementation Research, revised as CFIR 2.0 in
  2022) organizes the determinants of implementation: characteristics of the
  intervention itself, the outer setting (policy, funding, networks), the inner
  setting (the organization and its units), the individuals involved, and the process.
  It answers why uptake differs. Use it before and during rollout, typically with
  structured interviews mapped to its domains.
- **RE-AIM** organizes evaluation across five dimensions: Reach (who the intervention
  actually touches), Effectiveness, Adoption (which settings and staff take it up),
  Implementation (how faithfully), and Maintenance (what survives). It answers what
  happened, including the dimensions teams forget until a paper asks for them.
- **TIDieR logic** is borrowed from trial reporting but applies here: the intervention
  must be described completely enough that another site can reproduce it. A rollout
  whose "intervention" is a named document nobody versioned cannot be evaluated for
  fidelity at all.
- **StaRI** is the reporting standard for implementation studies; projects planning to
  publish should know its two-strand structure (implementation and effectiveness
  reporting) early.

## Matching the framework to the question

The most common mismatch is reaching for CFIR when the question is evaluative, or
RE-AIM when the question is diagnostic. The skill's fit_recommendation output states
which framework answers the question asked, and often the honest answer is a pairing:
CFIR to explain variation during rollout, RE-AIM to structure the evaluation, with
sustainment defined at the start because post hoc sustainment claims are unverifiable.

The operational definitions matter more than the framework labels. "Adoption" means
nothing until the team says which sites and which staff count as adopters by when;
"fidelity" means nothing until a completed, correct intervention episode is described
in observable terms. The evaluation_prompts section of the output exists to force
those definitions into writing.

## Common failure modes

- Framework theater: domain names in a slide deck, no operational definitions behind
  them.
- Sustainment measured for the first time when the pilot funding ends.
- Fidelity unmeasurable because the intervention was never described completely.
- Jargon leaking into materials frontline staff are supposed to use.

## Integration with other skills

The Quality Improvement Aim Statement Builder carries the measurement discipline into
QI-style projects, the Health Equity Impact Checklist adds the distributional
questions implementation projects should ask, and the Healthcare AI Safety Checklist
applies the same adoption questions to algorithmic tools.
