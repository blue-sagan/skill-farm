---
name: openmed-public-health-indicator-table-builder-c5f50e3f
description: "Governed medical education, research, and documentation skill for public health indicator table builder. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/public-health-indicator-table-builder/SKILL.md -->

# Public Health Indicator Table Builder

## Purpose

Indicator tables are how public health programs see themselves: a fixed set of
measures, each with a definition precise enough that two people filling it in would get
the same number. Most indicator disagreements are definition disagreements discovered
late. This skill drafts the table for a health topic: candidate indicators with names,
operational definitions, numerators, denominators, candidate data sources, and notes.
It is a planning and education tool for surveillance planning, program evaluation, and
indicator selection.

## What makes an indicator definition operational

An indicator is not a concept; it is a counting rule. The draft's fields exist to force
the counting rule into the open.

- **Numerator**: who or what events are counted, over what period, ascertained how
  (diagnosed, measured, reported, coded). A prevalence numerator and an incidence
  numerator are different indicators that share a name until the numerator says which.
- **Denominator**: who is eligible, and where the denominator comes from (census,
  survey, registry, program enrollment). Denominator choice drives the number as much
  as the numerator does.
- **Data source**: named as a placeholder until verified. The draft never asserts that
  a source exists or contains the data; verification is a human step.
- **Notes**: the definitional forks that change comparability: diagnostic criteria
  versions, screening intervals, age bounds, and whether self-report counts.

Where national or international standards exist (the WHO Global Reference List of Core
Health Indicators, OECD health definitions, national surveillance case definitions),
the indicator should adopt their definitions verbatim and note the version. Local
adaptation is sometimes necessary; silent divergence is always a comparability loss.

## Choosing the indicator set

A good table balances three measure families, echoing improvement methodology:
outcome indicators (is the health event becoming less common), process or coverage
indicators (is the program reaching the population), and structural or context
indicators (does the system have what the process needs). Coverage indicators deserve
the most skepticism during drafting: an "eligible adults" denominator hides
eligibility rules that determine the number, and the notes field should name them.

Comparability over time matters as much as comparability across places: definitions,
sources, and case definitions should be recorded with their dates so a trend is a
trend and not a series of definition changes. Disaggregation plans (by age, sex,
residence, socioeconomic group) belong in the table as design decisions, connecting
the table to equity monitoring.

## Common failure modes

- **Definition drift**: the same indicator name measured differently across years or
  units.
- **Numerator-denominator mismatch**: counting events in one population while drawing
  the denominator from another.
- **Self-report conflation**: mixing measured and self-reported prevalence in one trend.
- **Unverified sources**: a source named in a plan that turns out not to publish the
  data; the draft marks every source as a placeholder for this reason.
- **Aggregation without plan**: no disaggregation columns, so inequities stay invisible
  until someone asks.

## Integration with other skills

The Health Equity Impact Checklist defines the disaggregation this table should carry.
The Quality Improvement Aim Statement Builder consumes process and outcome indicators
as its measurement plan. Both live in the Public Health and Epidemiology category, and
the Data Extraction Table Generator applies the same discipline (operational
definitions, as-reported values) to study-level evidence.
