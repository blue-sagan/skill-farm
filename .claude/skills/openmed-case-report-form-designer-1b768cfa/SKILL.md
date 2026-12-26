---
name: openmed-case-report-form-designer-1b768cfa
description: "Governed medical education, research, and documentation skill for case report form designer. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/case-report-form-designer/SKILL.md -->

# Case Report Form Designer

## Purpose

A CRF is the protocol translated into fields, and most data problems in a study are
translation errors: a symptom rating with no range check, a stop date that can precede
a start date, a medication name free-texted into unanswerable chaos. This skill drafts
the form structure from the protocol's data requirements: sections, fields with types
and checks, and the operational definitions that keep data collectors consistent. It
designs structure for human review; it enters no data and builds no database.

## What the draft specifies

- **Form sections** follow the protocol's visits and domains, with repeating groups
  for anything that occurs multiple times (medications, events, weekly assessments).
  Getting the repeating structure right early is what prevents the mid-study form
  redesign nobody wants.
- **Field specifications** name the type and constraints of every field: full versus
  partial dates, integer ranges with an explicit "not assessed" code, coded fields
  where a dictionary exists, and units carried on every measurement. A unitless number
  is a future analysis bug.
- **Edit checks** are the form's self-defense: cross-field logic (stop after start,
  outcome-versus-resolution consistency), out-of-window flagging, and missing-data
  queries that fire instead of silent gaps. The draft states each check as a rule a
  database builder can implement.
- **Operational definitions** are the part teams skip and audits find: what counts as
  a symptom being present, who assigns causality, what "resolved" means. Defined once
  and referenced, not re-invented per site.

CDISC CDASH gives the field naming and structure conventions for regulated studies;
the draft's field specifications align with its logic and say where the local
dictionary takes over. For regulated trials, validated systems and Part 11 controls
are the platform's job, not the form's.

## Common failure modes

- Collecting a number without units or a defined range.
- Free-text where a coded field was possible, making the analysis a cleaning project.
- Edit checks added after data collection started, so early records carry errors no
  query will ever catch.
- Operational definitions that live in a coordinator's head.

## Integration with other skills

The Protocol-to-Data Dictionary turns the same protocol into analysis-ready variable
definitions, the REDCap Field Generator drafts the platform-specific fields, and the
Data Quality Checklist covers the monitoring and query resolution the deployed form
will need.
