---
name: openmed-redcap-field-generator-598cd1f9
description: "Governed medical education, research, and documentation skill for redcap field generator. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/redcap-field-generator/SKILL.md -->

# REDCap Field Generator

## Purpose

This skill converts a list of research variables into a draft REDCap-style field list: for
each variable, a field name, a field label, a suggested field type, choice lists where the
type needs them, and validation rules where the value has structure. It is a planning and
education tool for form design. The project owner must review the draft and test it in a
development REDCap project before anything reaches production data collection.

## How REDCap structures data collection

REDCap (Research Electronic Data Capture) is a metadata-driven platform: a project's data
dictionary defines the fields, and the platform renders forms, validates entries, and
stores the data. The fields this skill drafts are dictionary rows. A field name is the
variable name used in exports; the field label is what a data collector reads; the field
type determines the widget (text box, radio button, dropdown, checkbox, date picker,
calculated field, or note box); and validation applies range or format checks such as
integer, number, or date_ymd. Harris and colleagues described the platform's
metadata-driven workflow in 2009, and that paper remains the standard citation.

## Field type and validation decisions

1. Text with integer validation for counts and whole-number measurements; text with
   number validation when decimals are possible.
2. Radio for single-choice questions with a short, fixed codelist; dropdown when the
   codelist is long; checkbox when multiple answers are legitimate.
3. date_ymd, or the project's configured format, for dates, matched to the project's date
   validation settings rather than assumed.
4. Every coded field carries an explicit choice list including an unknown option where
   the protocol distinguishes missing values from unanswered questions.
5. Calculated fields (for example BMI from height and weight) are flagged for the project
   owner, because calculation syntax and quality checks are project-specific.

## Beyond single fields

A REDCap project is more than a list of fields, and the draft in this skill's output is
one input to a larger design. The record identifier field (usually record_id) is the
project's key and is defined once. Fields are grouped into instruments (forms), and
instruments are scheduled on events for longitudinal projects; a variable collected at
several visits usually becomes one field on a repeating instrument or event rather than
several dated copies. Branching logic shows or hides fields based on earlier answers, and
required-field settings control what must be entered before saving. The field list this
skill drafts deliberately stays at the field level: instrument structure, event
scheduling, and branching logic are project design decisions that the project owner and
data manager make with the protocol in hand. Note the intended grouping in the notes
fields so that the structure decisions have something accurate to build on.

## What good output looks like

Each field in the output has a snake_case field_name that matches the source variable, a
field_label a data collector can read at a glance, a field_type consistent with the value
structure, a complete choices array for coded fields, and a validation entry for
structured values. Notes fields carry the open questions (range, units, codelist source)
rather than hiding them. A good draft is importable into a development project as a data
dictionary and produces a form a coordinator could pilot without rewriting every row.

## How to use this skill

Paste a variable list or a data dictionary excerpt into the `variables` input, ideally
the output of the Protocol-to-Data Dictionary. Review the drafted fields against the
study's schedule of assessments, confirm validation ranges in the protocol, and build a
test form in a development REDCap project. Run the platform's own data dictionary checks
and a pilot data entry session before the form is used for real collection. The project
owner approves the final design; this skill does not replace REDCap's validation testing.

## Common failure modes

- **Choice lists without an unknown option**, which forces data entry staff to invent
  workarounds when a value is genuinely missing.
- **Free text where a coded field belongs**, such as a yes or no question typed as a text
  field, which makes analysis harder than the question requires.
- **Assumed date formats**: drafting date fields without confirming the project's
  configured date validation setting.
- **Skipping the pilot**: the registry record requires review, and REDCap's own
  dictionary checks plus a test entry session are part of that review.
- **Naming drift**: letting field names diverge from the data dictionary, which breaks
  the link between the collection and analysis datasets.

## Integration with other skills

The REDCap Field Generator consumes the output of the Protocol-to-Data Dictionary, and
the two skills are packaged with the Statistical Analysis Plan Template in the Protocol
Data pack. The Synthetic Case Generator can produce synthetic test entries for a pilot
data collection session. The FHIR Resource Explainer is the reference for mapping
collected fields toward exchange standards later in the study lifecycle, and the Data
Extraction Table Generator shows the same naming discipline applied in evidence
synthesis.
