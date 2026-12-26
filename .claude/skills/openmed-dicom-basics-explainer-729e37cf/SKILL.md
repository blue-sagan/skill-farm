---
name: openmed-dicom-basics-explainer-729e37cf
description: "Governed medical education, research, and documentation skill for dicom basics explainer. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/dicom-basics-explainer/SKILL.md -->

# DICOM Basics Explainer

## Purpose

Imaging research teams meet DICOM as a pile of files that mysteriously resist spreadsheet
thinking. The standard is old, large, and mostly sensible: a file is pixel data plus a
header of tagged metadata, and almost everything that matters for research data
management follows from that structure. This skill explains it in plain language, with
special attention to de-identification, where the failures are quiet and consequential.
It explains; it never reads or interprets real images.

## The structure in four words: patient, study, series, instance

An instance is one image file. A series is a set of instances from one acquisition. A
study is the imaging session. These levels are carried by identifiers in every file's
header, which is why re-identifying or breaking them ripples through a dataset: change
a study UID inconsistently and a series no longer belongs to its exam. The header's
tags follow a public dictionary (patient, acquisition, equipment, image parameters)
plus private vendor tags, which are the part no default tool can be trusted to
understand.

## What de-identification actually involves

Text in headers is the easy part. The honest checklist has three hard cases:

- **Burned-in annotation.** Identity can live inside the pixels (name overlays on
  ultrasound, patient demographics printed on secondary captures). Handling requires
  confirmed absence, manual review, or automated detection with a documented error
  rate. Pretending pixels are clean because the header is clean is the classic breach
  pattern.
- **UIDs.** Replacing identifiers with consistent pseudonyms rather than random values
  keeps series and studies joined. Random per-file replacement shreds the dataset's
  structure.
- **Dates.** Removing dates destroys temporal analysis; consistent date offsetting
  preserves it while removing the calendar. The choice and the offset policy belong in
  a written profile.

A written profile (what is removed, what is changed, what is kept and why) is what
makes a deposit defensible. Maintained tools implement known profiles; hand-written
tag stripping is where leaks come from.

## Common failure modes

- Trusting a default tool run without checking private tags and pixel data.
- Inconsistent UID replacement that silently orphans series.
- Date removal that ruins longitudinal analysis the study depended on.
- Depositing without the profile description, so users cannot tell what was done.

## Integration with other skills

The De-identification Checklist covers the text-data counterpart and the privacy
framing, the Data Sharing Plan Builder schedules the deposit and its access tier, and
the Diagnostic Accuracy Study Planner is where imaging-based index tests meet study
design.
