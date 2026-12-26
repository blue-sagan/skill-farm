---
name: openmed-causal-diagram-builder-be27caf0
description: "Governed medical education, research, and documentation skill for causal diagram builder. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/causal-diagram-builder/SKILL.md -->

# Causal Diagram Builder

## Purpose

A DAG makes the team's causal assumptions visible: which variables affect the
exposure, which affect the outcome, and which do both. Once the DAG is drawn, the
minimal adjustment set follows from the back-door criterion. This skill drafts the
specification from the team's research question and variable list, so the
discussion is about which edges exist, not about which adjustment formula is
correct.

## What the specification does

- **Names the nodes and edges.** The exposure, the outcome, and every measured and
  unmeasured variable the team names. Each edge is a proposed causal direction
  that the team can accept or reject.
- **Derives the minimal adjustment set.** The smallest set of variables that blocks
  every back-door path from exposure to outcome. The set is a recommendation, not
  a mandate.
- **Flags colliders.** A variable that is a common effect of two other variables
  is a collider, and adjusting for it opens a selection bias path. The specification
  flags every potential collider.
- **Names unmeasured confounders.** The variables that the team believes matter but
  cannot measure. The sensitivity recommendations (E-value, quantitative bias
  analysis) estimate how much those unmeasured paths would need to matter to change
  the conclusion.

## How to use this skill

1. State the research question as an exposure and an outcome.
2. List every variable the team thinks is relevant, measured or not.
3. Run the skill and review each proposed edge. Accept, reject, or add edges.
4. Review the adjustment set and the collider flags.
5. Plan the sensitivity analysis for the unmeasured confounders.

## Common failure modes

- Adjusting for a variable that is on the causal pathway (a mediator) and
  blocking the very effect the study aims to estimate.
- Adjusting for a collider and introducing selection bias that was not there.
- Not including an unmeasured confounder in the DAG and assuming the adjustment
  set is sufficient.
- Using the DAG as a regression variable selection tool instead of a causal
  assumption document.

## Integration with other skills

The Confounder List Generator feeds the variable list that the DAG maps. The
EHR Cohort Definition Checklist supplies the variable definitions that become
nodes. The Effect Estimate Explainer frames the interpretation once the
adjustment set is applied.
