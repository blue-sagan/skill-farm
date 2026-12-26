---
name: openmed-psychiatric-case-vignette-educator-00a60324
description: "Governed medical education, research, and documentation skill for psychiatric case vignette educator. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/psychiatric-case-vignette-educator/SKILL.md -->

# Psychiatric Case Vignette Educator

## Purpose

Case vignettes are how communication and clinical skills are practiced before
they matter, and in psychiatry the stakes include confidentiality: the person in
the vignette must never be a real person. This skill drafts fictional vignettes
with the framing that keeps them safe: fictional, non-diagnostic, and
non-advising.

## What the vignette contains

- **A setting and a person.** A fictional setting, a named fictional person, and
  the reason for the encounter, written so the discussion has a context without
  any real person in it.
- **The presentation as described.** Symptoms are presented as described in the
  vignette, never labeled with a diagnosis. The teaching question is how to
  explore, not what to call it.
- **The safety flags.** The vignette states its own boundaries: fictional,
  non-diagnostic, no care advice. The flags are part of the output, not a
  separate lecture.
- **The teaching prompts.** Questions that guide the discussion and reference
  institutional protocols for safety-related content without providing them.

## How to use this skill

1. State the teaching goal and the learner group.
2. Run the skill and adapt the vignette to the session.
3. Keep the safety flags visible during the discussion.
4. Replace any prompts that reference specific protocols with the institution's
   own.

## Common failure modes

- A vignette that implies a diagnosis, which turns the discussion into labeling.
- A vignette that resembles a real person, which defeats the purpose of
  fictionality.
- Teaching prompts that ask "what would you diagnose" instead of "how would you
  explore".

## Integration with other skills

The Synthetic Case Generator produces general medical cases; this skill is the
psychiatry-tagged variant with the explicit non-diagnostic framing. The OSCE
Station Generator can turn the vignette into a station. The Simulation Scenario
Designer extends it into an interactive scenario.
