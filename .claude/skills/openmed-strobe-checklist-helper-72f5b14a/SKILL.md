---
name: openmed-strobe-checklist-helper-72f5b14a
description: "Governed medical education, research, and documentation skill for strobe checklist helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/strobe-checklist-helper/SKILL.md -->

# STROBE Checklist Helper

## Purpose

STROBE is the reporting standard for observational studies: cohort, case-control, and
cross-sectional designs. It does not tell researchers how to run a study; it tells them
what a report must contain so that readers can judge what was done. This skill drafts a
section-by-section checklist for a manuscript, from the study design and a summary, so
authors can verify coverage before submission rather than after a reviewer request.

## What STROBE covers and what it does not

The statement organizes its checklist items into six sections: title and abstract,
introduction, methods, results, discussion, and other information (funding, conflicts,
data availability). Several items are design-specific: cohort reports follow
participants and person-time, case-control reports justify the selection of cases and
controls and the matching strategy, and cross-sectional reports describe how the
single-timepoint sample was assembled. The skill adapts the item list to the design
named in the input.

Two boundaries matter when using the checklist. First, STROBE is a completeness
standard, not a quality score: ticking every item does not make a study valid, and a
completed checklist is not evidence of validity. Second, STROBE has no 2025 or 2026
revision; the 2007 statement remains current, unlike CONSORT and SPIRIT, which were
revised in 2025. Authors should cite the statement itself and check the STROBE website
for any extensions that apply to their study.

## The items reviewers most often find missing

Experience from editorial review suggests where observational manuscripts fall short of
STROBE, and the draft gives these items extra prominence:

- **Missing dates**: setting and dates of recruitment, follow-up, and data collection.
- **Handling of missing data**: unreported, though it shapes every estimate.
- **Loss to follow-up**: numbers and reasons per arm or group, not a single global rate.
- **Unadjusted estimates**: adjusted-only reporting hides the raw data pattern.
- **Confounding rationale**: variables adjusted for with no justification for why those
  and not others (see the Confounder List Generator skill for the reasoning structure).
- **Cautious interpretation**: correlational language claimed causally in the abstract.

For studies using routinely collected health data, the RECORD extension adds items for
the provenance of the data, the validation of codes, and the flow of the cohort through
the database, which general STROBE does not cover.

## Common failure modes

- **Treating the checklist as a formality**: filling the page with page-number
  references while the underlying text remains vague.
- **Design confusion**: reporting case-control results with cohort language (risk
  ratios from a case-control study, for instance) which no checklist placement can
  repair.
- **Ignoring extensions**: using routine data without RECORD, or qualitative components
  without COREQ, where they apply.
- **Post hoc checklist completion**: retrofitting the checklist at submission instead
  of using it during drafting, when its items are cheap to satisfy.

## Integration with other skills

The Confounder List Generator produces the adjustment-set rationale that STROBE's
methods and results items demand. The Research Question Builder fixes the objectives
the introduction must state. The Equator Network hosts the official STROBE materials,
and the Data Extraction Table Generator feeds systematic reviews that will cite the
published study.
