---
name: openmed-rwe-suitability-checklist-1ae80fc2
description: "Governed medical education, research, and documentation skill for rwe suitability checklist. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/rwe-suitability-checklist/SKILL.md -->

# Real-World Evidence Suitability Checklist

## Purpose

Real-world evidence requests usually arrive backwards: someone has a database and asks
what it can prove. The useful question runs the other way. This skill reviews a
proposed RWE plan and drafts a checklist in four parts: is the question ready to be
asked of data, is the data source fit for it, which design threats must be handled,
and what transparency items the output must carry. It is a planning and education tool
for pharmacoepidemiology and health data teams.

## Question readiness: start from the target trial

The single most useful discipline in this field is writing the randomized trial you
would have run: who is eligible, what is assigned, when follow-up starts, what the
contrasts are, and what the analysis would be. The observational plan then emulates
that trial with the data available. Where the emulation is impossible (no eligible
population in the data, no plausible assignment time), the checklist says the question
is not answerable with this source, which is a finding rather than a failure. Plans
that skip the target trial step usually discover their design problems at peer review.

## Data source fitness

Claims and EHR sources differ in what they capture well. Dispensing and diagnoses are
usually strong; laboratory values, over-the-counter exposure, lifestyle, and care
outside the system are the usual gaps. The checklist asks for the outcome's code set,
any published validation of that code set in that database type, and the linkage
required to close the gaps. Prevalence and capture drift over the data years also
belong in the assessment.

## Design threats worth naming in advance

Three threats account for most retractions in this literature, and the draft names
each with its standard counter:

- **Confounding by indication**: the reason for treatment predicts the outcome.
  Record what severity proxies the source captures and state what remains unmeasured;
  sensitivity analysis (E-value style) belongs in the plan.
- **Immortal time**: any person-time between cohort entry and first treatment that is
  counted as treated biases toward benefit. Cohort entry at dispensing, follow-up from
  the same day.
- **Channeling**: systematic allocation of newer or costlier drugs to different
  patients. New-user designs for both groups, and active comparators from the same
  care setting, are the standard responses.

## Transparency items

Pre-registration of the protocol, published code sets, the propensity model
specification with diagnostics, and control outcomes are the transparency expectations
regulators and journals now apply. Formal regulatory use of RWE runs under dedicated
frameworks (ICH's real-world data suitability guideline work among them); the
checklist points there rather than pretending a checklist is a pathway.

## Common failure modes

- Database-first questions: "what does this dataset show" is not a study.
- Unvalidated outcome code sets presented as clinical events.
- Bias controlled in the model but created by the cohort definition.

## Integration with other skills

The Confounder List Generator drafts the covariate logic, the De-identification
Checklist covers the data handling, the Data Sharing Plan Builder covers what can be
deposited, and the FHIR Resource Explainer covers the interoperability side of
extracting EHR data for research.
