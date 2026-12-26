---
name: openmed-ehr-cohort-definition-checklist-cacd39ad
description: "Governed medical education, research, and documentation skill for ehr cohort definition checklist. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/ehr-cohort-definition-checklist/SKILL.md -->

# EHR Cohort Definition Checklist

## Purpose

An EHR cohort definition is a theory about why records exist. Codes appear when care is
delivered, billing requires them, and someone ordered a test; none of those reasons is
"the patient has the condition". This skill reviews a cohort definition and drafts the
checklist that makes the assumptions visible: phenotype logic, capture, attrition, and
the documentation reviewers and reproducers will need. It reviews definitions; it
queries nothing and phenotypes no one.

## The three assumptions every definition makes

- **The phenotype assumption.** That the code rule identifies the condition. The
  checklist asks for the code set with its vocabulary and version, its provenance
  (validated algorithm, adaptation, or novel), and what the counting rule actually
  counts. Two codes within 18 months may confirm a chronic condition, or may confirm
  two billing events; the draft asks which, and whether telehealth or emergency
  encounters contribute.
- **The capture assumption.** That the data source would have recorded the event. EHR
  data describe encounters, not populations: care-seeking behavior, site catchment,
  ordering practice, and documentation habits all shape what appears. The absence of a
  measurement often means no test was ordered, not that the finding was absent. The
  capture_items section asks the team to state what presence and absence each mean.
- **The attrition assumption.** That the funnel is understood. Every definition is a
  sequence of filters, and each filter loses people differently: code rule, marker
  window, observation requirement. The attrition_items section asks for the funnel
  counts and the exclusions at each stage, reported rather than averaged away.

## Documentation as the deliverable

Cohort definitions become reusable only when written as logic: pseudo-code or explicit
rules with complete code lists, plus a validation statement (sampled chart review, or a
published performance figure for the code set in a comparable system). Registries and
journals increasingly expect the algorithm as supplementary material, and the OMOP
ecosystem's tooling made shareable cohort logic the norm in observational research.

## Common failure modes

- Billing frequency mistaken for clinical confirmation.
- Care-seeking baked into the case definition and then forgotten in interpretation.
- A marker window that quietly excludes the sickest patients, who died or transferred
  before measurement.
- An algorithm that exists only in an analyst's head.

## Integration with other skills

The RWE Suitability Checklist frames the study the cohort serves, the Confounder List
Generator drafts the covariate logic, the Data Quality Checklist covers the checks the
deployed definition needs, and the Terminology Systems Explainer explains the
vocabularies the code sets come from.
