---
name: openmed-pharmacovigilance-narrative-writer-c2973a93
description: "Governed medical education, research, and documentation skill for pharmacovigilance narrative writer. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/pharmacovigilance-narrative-writer/SKILL.md -->

# Pharmacovigilance Narrative Writer

## Purpose

Case narrative writing is the pharmacovigilance skill that teaching curricula cover
least and practitioners need most: a short document that must be complete, dated
relative to the right anchors, and scrupulously free of identifiers. This skill drafts
the narrative scaffold and the causality reasoning prompts for a synthetic case sketch,
for training and documentation planning. It writes scaffolds for teaching; real case
reports are written by qualified professionals under legal obligations, and the output
repeats that boundary.

## What a narrative must carry

The scaffold's sections follow the logic reviewers expect, in the order they read:

- **Patient context without identifiers.** Age band, sex, and the history that bears
  on the event. Nothing that could re-identify.
- **Suspect product.** Name, indication, start date, dose as reported, and the action
  taken with dates. The action-with-date is where most teaching drafts are thin.
- **The event.** Described in the reporter's own terms, with onset expressed relative
  to a named anchor (days after starting), its course, what was done for it, and the
  outcome with follow-up status.
- **Alternatives and context.** Other exposures and considerations the reporter noted,
  and those they excluded.
- **Assessment, separated.** The reporter's view and the assessor's causality
  statement are different sentences, and the scaffold keeps them visibly apart.

Completeness checks are mechanical by design: every date relative to a named anchor,
outcome stated, seriousness criteria named, no identifiers anywhere. These are the
checks a reviewer runs first, and a scaffold that passes them lets the reasoning
content carry the quality.

## Causality reasoning as prompts, not verdicts

Causality assessment is a professional judgment against defined methods (WHO-UMC
categories, Naranjo-style structured questions, or an organization's own algorithm).
The skill teaches the reasoning structure through prompts: temporality and
plausibility, dechallenge and what it supports, rechallenge and what it would add,
alternative causes and whether they were excluded or merely unrecorded, and the
literature and label context. The prompts are the teaching; the verdict stays with the
qualified assessor.

## Common failure modes in training drafts

- Narratives that embed identifiers in the service of realism.
- Dates given as absolutes with no relative anchor, so the timeline cannot be checked.
- Causality conclusions that leap from temporality to attribution.
- Missing follow-up status, which leaves the outcome unverifiable.

## Integration with other skills

The Publication Ethics Checklist covers the disclosure norms where case series reach
journals, and the Healthcare AI Safety Checklist applies where automated triage of
safety reports is proposed. Both sit at the boundary this skill teaches: automation
and AI support the workflow, qualified humans own the report.
