---
name: openmed-osce-station-generator-5aea0e43
description: "Governed medical education, research, and documentation skill for osce station generator. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/osce-station-generator/SKILL.md -->

# OSCE Station Generator

## Purpose

The Objective Structured Clinical Examination (OSCE) assesses clinical competence
through a circuit of timed stations, each sampling a defined skill with a structured
scoring approach. Writing a station is a design task with many parts: scenario, tasks,
checklist, equipment, examiner instructions, and timing. This skill drafts the outline
so educators start from a structured document rather than a blank page. Every scenario
is fictional, and every draft requires educator review before it approaches an
assessment.

## What a well-designed station contains

The draft returns the parts in the order they should be settled.

- **Blueprinting first.** A station exists to sample a competency at a defined level.
  The skill_area and level inputs anchor the station to a curriculum outcome, which is
  what examiners later verify when they ask whether the circuit covers the syllabus.
- **A scenario with fidelity, not complexity.** The scenario gives the standardized
  patient (or model, or simulator) exactly enough detail to make the target skill
  visible. Extra clinical detail adds cognitive load and scoring noise without adding
  measurement value.
- **Tasks written as observable behaviors.** "Takes a focused history" is not
  observable; "asks about onset, quality, and radiation within the first three minutes"
  is. Tasks define what a candidate must do for the checklist to be scored fairly.
- **A checklist plus global judgment.** Checklists capture discrete behaviors; a global
  rating scale captures overall competence, and the two formats are complementary.
  Station drafts mark which items are behavioral (checkable) and which require
  examiner judgment.
- **Examiner notes and standardization.** The standardized patient script, the probes
  the candidate should not need, the behavior to display, and the boundary of the
  station (what it deliberately does not test) belong in examiner notes.

## Scoring considerations

Checklist items should be behaviorally anchored, mutually exclusive where possible, and
weighted only when the blueprint justifies weights. A station scored by a long
undifferentiated checklist rewards thoroughness over competence; the global rating is
the counterweight that examiners' judgment contributes. Timing is a scoring parameter:
stations that most candidates cannot finish measure speed, and the draft's
duration_minutes field exists so timing is a decision rather than an accident.

Piloting is part of design. A new station is run with a small group, item performance
is reviewed (items everyone passes or nobody passes carry little information), the
script is tightened, and only then does the station enter a live examination.

## Common failure modes

- **Scenario drift toward diagnosis and management** when the blueprint calls for
  history or communication skills; the station then measures something it was not
  designed to measure.
- **Checklist bloat**: twenty items for an eight-minute station rewards checklist
  racing rather than clinical behavior.
- **Unstandardized standardized patients**: a script without fixed cues lets patient
  behavior vary across candidates, which is the measurement equivalent of changing the
  exam between candidates.
- **Real clinical detail in scenarios**: station material is synthetic by rule; real
  cases carry confidentiality and dignity problems and belong in the skill's hard no.
- **Skipping the pilot**: untested timing and ambiguous items surface at scale, in
  front of candidates.

## Integration with other skills

The MCQ Generator drafts the written items that often accompany an OSCE circuit, and
the Synthetic Case Generator produces case narratives that can seed station scenarios.
Both live in the Medical Education category; the trio covers knowledge, applied
reasoning, and clinical skills with the same review-before-use discipline.
