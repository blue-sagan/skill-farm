---
name: openmed-data-quality-checklist-a8d9dcc3
description: "Governed medical education, research, and documentation skill for data quality checklist. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/data-quality-checklist/SKILL.md -->

# Data Quality Checklist

## Purpose

Data quality is designed before collection and verified during it; bolting a quality
review onto a finished dataset finds only the errors that survived. This skill drafts
a quality plan for a study or registry dataset, organized by the dimensions quality
frameworks agree on: completeness, validity, consistency, timeliness, and provenance.
Each dimension becomes concrete checks, and the checks become a query process with an
owner. It plans; it never runs on real data.

## The dimensions as concrete checks

- **Completeness.** Form-level (is the expected form present, and if not, is the
  missingness reason coded), field-level (required fields, documented skip patterns),
  and site-level (completeness by site, so the lagging site surfaces while the study
  can still fix it). Missingness that is recorded is data; missingness that is blank
  is a defect.
- **Validity.** Per-field range, format, and dictionary checks. Validity is cheap at
  the field level and expensive nowhere else.
- **Consistency.** Cross-form logic (a recorded death ends the follow-up forms) and
  longitudinal plausibility (within-participant changes that need either an
  explanation or a query). This is where single-form validation misses most errors.
- **Timeliness and provenance.** Entry lag against the protocol window, and a value's
  ancestry: which source, which form version, entered when and by whom. The ALCOA+
  principles are the framing regulators use; the plan names where each principle is
  satisfied.
- **Query resolution.** Every check produces a query routed to a named role with a
  deadline, resolved with both values retained and the reason recorded. The audit
  trail is what makes later corrections trustworthy.

## Common failure modes

- Quality checks run once, at database lock, when nothing can be fixed.
- Missingness left blank instead of coded, so completeness is unknowable.
- Queries resolved by overwriting values with no retained original or reason.
- Site-level performance invisible until the analysis.

## Integration with other skills

The Case Report Form Designer builds the edit checks this plan monitors, the
Missing Data Strategy Checklist turns coded missingness into analysis decisions, and
the Data Sharing Plan Builder covers what version of the cleaned dataset is deposited.
