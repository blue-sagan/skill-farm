---
name: openmed-protocol-outline-helper-89595099
description: "Governed medical education, research, and documentation skill for protocol outline helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/protocol-outline-helper/SKILL.md -->

# Protocol Outline Helper

## Purpose

A protocol is the study's contract with itself: every decision made later in the study
is measured against what the protocol says now. This skill drafts the outline of that
document from a study idea, so the team argues about content while the skeleton is
already in place. The outline follows SPIRIT 2025 for interventional studies, notes
where observational studies need different sections, and collects the decisions the
team has not made yet into one visible list.

## What the outline does

- **Maps the idea onto sections.** The study idea becomes a section skeleton with a
  one-line content note per section. The skeleton is the SPIRIT 2025 structure for
  interventional studies; for observational work the skill marks which sections are
  replaced (no randomization section, for example) and which are added (data sources,
  exposure definition, confounding strategy).
- **Separates content from decisions.** Each section note names what must be decided
  before the section is written. The open_decisions list is the real deliverable: it
  is the list of fights the team has not had yet.
- **Flags design traps early.** A comparison of two care processes, an outcome that
  needs a death rule, an eligibility criterion written as an adjective. These appear
  in design_flags so the team meets them before the ethics review meets them.

## How to use this skill

1. Describe the study idea in two or three sentences, including the intended design.
2. State the setting as interventional or observational.
3. Review the sections list and rewrite the content notes in the team's own words.
4. Work through open_decisions and design_flags before writing any section fully.
5. Take the settled outline into the team's own protocol template or a SPIRIT
   checklist and fill it in.

## Common failure modes

- An outline that skips the analysis population definition, leaving the primary
  analysis ambiguous until the statistical review.
- A protocol that describes the intervention but not the control arm as delivered.
- Registration plans left out of the administrative section, which delays
  registration and can cost the study its prospective timestamp.
- An outline that imports sections from an unrelated template, carrying decisions
  the study never made.

## Integration with other skills

The Research Question Builder and PICO Extractor produce the objective and eligibility
material. The Sample Size Rationale Helper feeds the sample size section, the
Statistical Analysis Plan Template feeds the methods sections, the Consent Form
Drafter produces the consent material the ethics section points to, and the Trial
Registry Search Helper supports the registration plan.
