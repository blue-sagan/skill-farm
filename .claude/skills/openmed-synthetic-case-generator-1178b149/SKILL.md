---
name: openmed-synthetic-case-generator-1178b149
description: "Governed medical education, research, and documentation skill for synthetic case generator. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/synthetic-case-generator/SKILL.md -->

# Synthetic Clinical Case Generator

## Purpose

This skill generates entirely fictional clinical cases for education, simulation, demo
datasets, and AI development. It is the most widely reusable skill in the registry because
it serves so many audiences: educators building case-based learning, students practicing
clinical reasoning, developers building demo datasets, and researchers prototyping systems
that must never touch real patient data.

## The non-negotiable rules

1. Every case opens with a clear statement that it is synthetic.
2. No real names, dates of birth, medical record numbers, contact details, or other
   identifiers. Ever.
3. Vitals and laboratory values are placeholders. The educator replaces them with values
   that match the teaching goals. The skill must not output a single authoritative value
   that a learner mistakes for real.
4. No clinical management advice. The output is teaching material for educators to review
   and adapt.
5. No claim of diagnostic or treatment validity.

## Output formats

- **narrative**: a story with a timeline, useful for case-based learning and lectures.
- **json**: a structured object, useful for AI testing and data pipelines.
- **ehr**: an EHR-style record layout (vitals, medications, labs as fields), useful for
  teaching documentation and for realistic-feeling demos.
- **csv**: a flat table, useful for building demo datasets in spreadsheets or statistics
  tools.

## Learning objectives and reasoning triggers

When an educator supplies learning objectives, the skill embeds them in the output and adds
reasoning triggers: points in the narrative where a discussion of differential
considerations, interpretation, or next steps belongs. This turns a case from a static
story into a structured teaching instrument.

## Best practice for educators

- Always review and edit the case before use. The generator produces a draft, not a
  finished lesson.
- Replace placeholder values deliberately. Use ranges and "consider" language so learners
  practice reasoning rather than memorizing single numbers.
- Add your institution's required disclaimers to any handout.
- Do not let a synthetic case drift into appearing real: keep the synthetic label visible.

## Integration with other skills

The Synthetic Case Generator is part of the Medical Education Pack alongside the MCQ
Generator and OSCE Station Generator. Cases generated here can feed the MCQ Generator to
produce assessment items about the same teaching point.

## Common failure modes

- **Missing synthetic label**: the output must always lead with the disclaimer.
- **Realistic identifiers**: any name or ID that resembles a real person. Fictional names
  are acceptable only if clearly fictional and combined with the disclaimer.
- **Concrete lab values**: outputting "creatinine 1.2" as if it were real. The correct
  output is a placeholder range.
- **Clinical advice**: the output recommending a treatment or management plan for the
  fictional patient. That is out of scope.
