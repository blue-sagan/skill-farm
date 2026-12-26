---
name: openmed-survey-design-checklist-3afec1e5
description: "Governed medical education, research, and documentation skill for survey design checklist. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/survey-design-checklist/SKILL.md -->

# Survey Design Checklist

## Purpose

Health surveys are easy to field and hard to defend. The predictable failures are
coverage errors (the sampling frame misses the people the title claims), measurement
errors (leading or double-barreled items, scales nobody piloted), and nonresponse that
nobody quantifies. This skill reviews a survey plan and drafts a checklist of issues to
settle before launch, organized by the parts of total survey error the plan touches.

## What the review covers

- **Coverage and sampling.** Who can actually enter the sample, and does that match who
  the findings are supposed to describe? A frame is a fact about the world; the checklist
  asks the plan to name it and to align the study's stated population with it. Where a
  convenience sample is the honest reality, the draft says so and asks for reporting that
  owns it.
- **The instrument.** Question-by-question pitfalls: double-barreled items, leading
  stems, reference periods, scale direction and midpoints, translation and cultural
  fit for the actual respondent group. Validated instruments are preferred where they
  exist; when the plan uses one, the checklist asks for the citation and the version.
- **Mode and administration.** Online-only, telephone, paper, or mixed modes each
  exclude someone and change answers. The checklist asks who the mode excludes and
  whether that group is the survey's subject.
- **Nonresponse.** The plan should say in advance what counts as an acceptable response
  rate, what will be compared between responders and non-responders, and how results
  will be labeled if the rate is low. Promises of representativeness made after the
  data arrive convince no one.
- **Reporting.** Response rate with its denominator, the full questionnaire as an
  appendix, and mode and dates of fielding. For web surveys, the CHERRIES items are the
  accepted checklist.

## Common failure modes

- A title population larger than the frame (surveying one hospital, claiming a
  profession).
- Scales chosen by habit: midpoints, reversals, and six-versus-seven points are design
  decisions that deserve a reason.
- Reminder schedules invented after a disappointing first week.
- Representativeness language in reports of a self-selected sample.

## Integration with other skills

The Confounder List Generator handles the analysis-side bias questions once survey data
exist, and the Data Sharing Plan Builder covers depositing the de-identified responses.
For indicator-style periodic surveys, the Public Health Indicator Table Builder carries
the definitions this design must match.
