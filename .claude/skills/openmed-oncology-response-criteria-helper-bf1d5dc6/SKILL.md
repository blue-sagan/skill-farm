---
name: openmed-oncology-response-criteria-helper-bf1d5dc6
description: "Governed medical education, research, and documentation skill for oncology response criteria helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/oncology-response-criteria-helper/SKILL.md -->

# Oncology Response Criteria Vocabulary Helper

## Purpose

Oncology trials speak in response criteria: categories (complete response, partial
response, stable disease, progression) assigned by rules that differ by tumor type,
trial design, and criteria version. Reading an oncology paper without that vocabulary
is hard, and documenting a trial without knowing which version the protocol uses is a
documentation defect. This skill explains the vocabulary in plain language for
education and research documentation. It interprets no imaging, assigns no responses,
and gives no clinical advice.

## The vocabulary and its families

- **RECIST 1.1** is the reference framework for solid tumor trials: target and
  non-target lesions, measurement rules, and the four standard categories. Its
  vocabulary (complete response, partial response, stable disease, progressive
  disease, objective response rate, duration of response) is the base grammar the
  other families modify.
- **iRECIST** extends RECIST for immunotherapy trials, where tumors can grow before
  shrinking (pseudo-progression) or respond after apparent progression. It adds
  "immune" categories (iUPD, iCPD and companions) and a confirmatory step before
  progression is declared. Explaining "progression" in an immunotherapy trial without
  this context is the confusion the output prevents.
- **Lugano** governs lymphoma response, mixing imaging with 18F-FDG PET findings and
  bone marrow assessment, so its categories are not interchangeable with RECIST's.
- **RANO** governs high-grade glioma response, where contrast-enhancing lesions,
  corticosteroid dosing, and non-measurable disease require different rules.

The common rule across families: the category comes from the criteria named in the
protocol, at the version the protocol cites. Two trials using the same word can mean
different things, which is why every explanation carries the protocol-version note.

## Words that need their ecosystem

Terms like objective response rate, progression-free survival, and duration of
response are endpoint constructs built from the response categories, and their
definitions inherit the criteria's version rules. The skill's related_terms field maps
a term into its ecosystem so a reader can see, for example, that "response" in a
solid tumor trial and "response" in a lymphoma trial are different judgments made
under different rules and different imaging.

For documentation support, the useful discipline is mechanical: state the criteria and
version once, use the version's terms exactly, and never mix vocabularies in one
document. The skill's review_notes field carries that reminder into every output.

## Common failure modes

- **Version silence**: citing RECIST without the version, when 1.0 and 1.1 differ in
  measurement rules that change category assignments.
- **Family mixing**: applying RECIST categories to lymphoma or glioma reporting, or
  reading iRECIST immune-unconfirmed progression as final progression.
- **Imaging interpretation**: the skill explains what categories mean; it never
  reads scans or assigns a response to a patient, and outputs that drift there fail
  the skill's boundary.
- **Pseudo-progression blindness**: explaining immunotherapy progression without the
  confirmatory step that distinguishes iUPD from iCPD.

## Integration with other skills

This is the counterpart of the Cardiology Trial Endpoint Educator in the Specialty
Research and Education category. The SPIRIT Checklist Helper verifies the protocol
section that names the response criteria and version, and the Data Extraction Table
Generator is where response categories are recorded per study in a systematic review.
