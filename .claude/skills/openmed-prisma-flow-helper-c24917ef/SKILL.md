---
name: openmed-prisma-flow-helper-c24917ef
description: "Governed medical education, research, and documentation skill for prisma flow helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/prisma-flow-helper/SKILL.md -->

# PRISMA Flow Description Helper

## Purpose

This skill turns screening counts into a draft PRISMA 2020 flow description: the running
text that accompanies the flow diagram figure in a review report. Reviewers, editors, and
guideline panels read the flow diagram before they read anything else, and most flow
descriptions in submitted manuscripts contain at least one
arithmetic inconsistency, which is avoidable with a small set of checks this skill
applies.

## The structure the numbers must follow

PRISMA 2020 separates records from reports from studies, and getting these three words
right is the main skill of a correct flow description.

- **Records** are what databases and registers return: deduplication happens here.
- **Reports** are individual documents retrieved for assessment. One study can generate
  several reports (a main paper, a secondary analysis, a conference abstract).
- **Studies** are the units of synthesis. The count of studies included can be smaller
  than the count of reports assessed.

The 2020 template has four stages: identification, screening, retrieval, and inclusion,
with separate streams for records from databases and registers versus records from other
methods (websites, organizations, citation searching). Reviews that report only one
stream because "everything came from PubMed" are still expected to show the template
structure.

## Number hygiene

The description is only as good as the arithmetic behind it. The template implies
identities the skill checks before writing a sentence:

- records identified minus records removed before screening equals records screened;
- records screened minus records excluded at screening equals reports sought;
- reports sought minus reports not retrieved equals reports assessed;
- reports assessed minus reports excluded (with reasons) equals studies included.

When the numbers a team supplies break an identity, the skill reports the mismatch
instead of papering over it, because the mismatch is the finding. The most common
causes are double-counting records across databases, subtracting duplicates twice, and
counting multiple reports of the same study as separate studies.

## How to use the output

The draft text is a companion to the figure, not a replacement for it. Use the official
PRISMA 2020 flow diagram template for the figure itself (available in Word and PDF from
the PRISMA Statement site), paste the final numbers into it, and keep the text and the
figure numerically identical. Review teams should record where every number came from:
export counts from the screening platform, deduplication logs from the reference
manager, and the full-text decision log.

## Common failure modes

- **Mixing records, reports, and studies** in one stage, usually by reporting "studies
  screened" when records were screened.
- **Arithmetic mismatch** between stages, which reviewers of the manuscript will find.
- **Omitting reports not retrieved**, a template field teams skip because the number is
  small or awkward.
- **No reasons at full-text exclusion**: PRISMA 2020 requires the reasons, ideally
  mirroring the eligibility criteria.
- **Multiple publications, one study, counted inconsistently** between the diagram and
  the study characteristics table.

## Integration with other skills

The PubMed Search Builder produces the searches that generate the identification counts,
and the Inclusion/Exclusion Criteria Generator defines the reasons recorded at full-text
exclusion. The Data Extraction Table Generator picks up at the included-studies stage.
The PICO Extractor frames the question the whole flow serves.
