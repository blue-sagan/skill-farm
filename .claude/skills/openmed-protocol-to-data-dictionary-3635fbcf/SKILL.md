---
name: openmed-protocol-to-data-dictionary-3635fbcf
description: "Governed medical education, research, and documentation skill for protocol to data dictionary. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/protocol-to-data-dictionary/SKILL.md -->

# Protocol-to-Data Dictionary

## Purpose

This skill converts a study protocol excerpt into a draft data dictionary: the variables
the protocol implies, with suggested names, human-readable labels, data types, allowed
values, timepoints, and units. It is a first-draft tool for study database planning. Every
field must be reviewed by a data manager or researcher before the dictionary is used to
build a database, a case report form, or a codebook.

## What a data dictionary contains

A usable data dictionary specifies, for every variable: a stable machine-friendly name; a
plain-language label; a data type (integer, number, categorical, text, date, or boolean);
the allowed values or plausible range for coded and bounded variables; the timepoint or
visit at which the value is collected; and the unit for measured quantities. Two
timepoints are two dictionary entries, not one. The skill also carries an
`uncertain_fields` list, which is where protocol ambiguity goes instead of guesswork.

## The standards behind the naming

- **CDISC CDASH** shapes how data are captured at the point of collection, and **SDTM**
  shapes how collected data are tabulated for analysis and submission. Draft variable
  names should anticipate the mapping between the two; the CDISC COSMoS guidance describes
  how collection-level variables map into tabulation datasets.
- **Controlled terminology**: where a CDISC or institutional codelist exists for a
  concept, the allowed_values field should point at that codelist rather than inventing a
  new one.
- **FAIR principles** (findable, accessible, interoperable, reusable): the labels, units,
  and definitions recorded in the dictionary are what let a second team reuse the dataset
  years later.

## Decision rules

1. Conservative types by default. If the protocol does not say whether a value can be
   fractional, prefer number over integer and note the question.
2. One variable, one timepoint. A measurement taken at baseline and again at 6 months
   becomes two entries with explicit timepoints, never one merged field.
3. Units travel with the variable. A blood pressure value without a unit is an incomplete
   dictionary row.
4. Uncertainty is explicit. Anything the excerpt does not settle, such as the blood
   pressure measurement method or the codelist for smoking status, goes into
   uncertain_fields rather than into a silent default.
5. Names are suggestions. The skill proposes plain snake_case names; the review step
   aligns them with CDISC, CDASH, or local institutional standards.

## What good output looks like

The output is a JSON object with a `variables` array and an `uncertain_fields` array. Each
variable entry is complete (name, label, type, allowed values, timepoint, unit) and each
notes field records genuine open questions rather than filler. A good draft never invents
protocol details: if the excerpt does not state the collection method, the range, or the
visit schedule, that gap appears in uncertain_fields. The draft is then reviewed against
the full protocol, aligned to naming standards, and versioned like any other study
document.

## How to use this skill

Paste a protocol excerpt into the `protocol_text` input. Excerpts of one to three
paragraphs work best; a full protocol dilutes the output. Compare the draft against the
protocol's schedule of assessments and outcome definitions, resolve every uncertain_fields
entry, and hand the corrected dictionary to the REDCap Field Generator or to the database
build process. Keep the dictionary under version control from the first draft onward.

## Common failure modes

- **Merged timepoints**: collapsing baseline and follow-up measurements into one variable,
  which loses the visit structure the analysis will need.
- **Invented precision**: adding ranges, methods, or codelists the protocol never states
  instead of recording the gaps in uncertain_fields.
- **Generic names that collide**: reusing names like value or result across different
  concepts, which breaks downstream merging and mapping.
- **Missing units and labels**: producing rows that a statistician cannot interpret
  without returning to the protocol.
- **Treating the draft as final**: the registry record requires human review, and the
  reviewer, not the tool, owns the alignment with CDISC or institutional standards.

## Integration with other skills

The Protocol-to-Data Dictionary sits at the start of the registry's data build chain: its
output feeds the REDCap Field Generator, which turns variables into draft collection
fields, and both skills are packaged with the Statistical Analysis Plan Template in the
Protocol Data pack. The Eligibility Parser extracts cohort criteria from the same protocol
text. The FHIR Resource Explainer covers the exchange standard that a finished dictionary
may need to map to, and the SPIRIT Checklist Helper supports the protocol itself.
