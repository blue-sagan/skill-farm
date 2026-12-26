---
name: openmed-data-extraction-table-generator-77754ea9
description: "Governed medical education, research, and documentation skill for data extraction table generator. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/data-extraction-table-generator/SKILL.md -->

# Data Extraction Table Generator

## Purpose

This skill drafts the column structure of a data extraction table for a systematic review.
Everything a review reports in its results section traces back to a cell in this table. A
well-designed table makes
extraction faster, reduces reviewer disagreement, and makes the review reproducible. A
poorly designed one forces reviewers to re-extract studies mid-review, which is the most
common source of delay and error in synthesis projects.

## What an extraction table must capture

Every table for an intervention or exposure question needs at least these column groups.
The skill maps the research question onto them and proposes the specific columns.

1. **Identification**: study ID (author and year, or an internal ID), country, setting,
   registration number if the design requires one, and funding and conflict-of-interest
   fields. Reviewers consistently underestimate how often funding context matters at the
   interpretation stage.
2. **Methods**: design, allocation or sampling approach, blinding of participants and
   assessors, and analysis set where relevant (for example, intention-to-treat).
3. **Participants**: eligibility as applied in the study, demographics, sample size
   randomized and analyzed, and how missing participants were handled.
4. **Intervention and comparator**: exact intervention, dose or intensity where the
   question involves it, duration, and comparator definition.
5. **Outcomes**: the primary and secondary outcomes as defined by the review protocol,
   with timepoints. Extract outcomes as reported, even when the reporting is imperfect.
6. **Effect measures and results**: the estimate with its precision interval, the unit
   and timepoint, and the analysis population it comes from.
7. **Linkage to appraisal**: a column that carries the risk-of-bias judgment or its
   domain-level inputs, so the extraction and appraisal stay aligned.

## Designing the columns

Three design rules prevent most extraction problems.

- **One row per unit of analysis, decided up front.** Decide whether a row is a study, an
  arm, an outcome, or a report. Multi-arm trials and multiple publications of one study
  break naive tables; add a study-linkage column rather than redefining rows later.
- **Separate "as reported" from "derived" columns.** Verbatim extraction goes in reported
  columns. Calculations (unit conversions, event counts derived from percentages) go in
  clearly marked derived columns, with the derivation recorded. This separation makes
  verification possible.
- **Every column has an operational definition.** "Adequate follow-up" is not a column.
  "Follow-up duration in weeks" with a protocol rule for how it is measured is. Vague
  column names are the single largest source of between-reviewer disagreement.

## Piloting and double extraction

Cochrane guidance and general review methodology converge on the same process: pilot the
form on a small sample (commonly three to five studies, spanning designs if the review
has several), revise the form, and freeze it before full extraction. From that point,
extraction proceeds with two independent reviewers per study and a documented conflict
resolution step, usually adjudication by a third reviewer or by discussion with a
recorded decision.

Agreement is worth measuring during the pilot. Percent agreement is the simplest metric;
kappa-style statistics are used when agreement needs to be adjusted for chance. What the
number is matters less than that disagreements are examined: they almost always point to
columns that are ambiguously defined.

Software is a workflow choice, not a methodology choice. Review platforms (Covidence,
Rayyan for screening-stage work), structured databases (REDCap), and simple spreadsheets
all work if the form is versioned and the audit trail is preserved.

## Common failure modes

- **Column creep**: adding columns mid-review without re-extracting completed studies.
  If a column must be added, re-extract everything already done and record the amendment.
- **Extracting derived values as if they were reported**: a computed relative risk saved
  into a column that should hold the reported estimate.
- **Losing the timepoint**: recording an outcome result without the measurement time,
  which makes the row useless for meta-analysis.
- **No version control on the form**: the extraction form is a protocol document and
  needs version history.
- **Single extraction under time pressure**: the review then has no internal check on
  transcription error, which studies of extraction accuracy show is common.

## Integration with other skills

The PICO Extractor defines the research question this table serves, and its population,
intervention, comparator, and outcome fields map directly onto column groups. The Risk
of Bias Assistant supplies the appraisal columns, and the PRISMA Flow Description Helper
reports the numbers behind the review's screening stages. The Inclusion/Exclusion
Criteria Generator defines which studies ever reach extraction.
