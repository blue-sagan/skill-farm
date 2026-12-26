---
name: openmed-data-sharing-plan-builder-e615a631
description: "Governed medical education, research, and documentation skill for data sharing plan builder. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/data-sharing-plan-builder/SKILL.md -->

# Data Sharing Plan Builder

## Purpose

Data sharing plans fail in two directions: promises to share everything that collapse
at deposit time because the consent or the privacy review was never done, and plans so
closed that even the funder's reviewer cannot tell what is being withheld or why. This
skill drafts the plan's sections so both failure modes surface while the study can
still be designed around them.

## The sections a plan needs

- **Data types and standards.** What the study produces, in what formats, with which
  community standards. Open formats and documented code sets beat proprietary ones;
  where a standard exists for the data type, the plan names it.
- **Metadata and documentation.** The data dictionary covering every deposited
  variable, the instruments and their versions, and provenance notes. Metadata is what
  makes a deposit findable and reusable rather than merely available.
- **Storage and preservation.** Where the data live during the project and after it,
  with a repository that issues persistent identifiers. Backup arrangements and
  retention periods belong here, stated as commitments rather than intentions.
- **Access plan.** Open, controlled, or closed, per data type, with the reason each
  way. Controlled access through a repository's gating mechanism is a legitimate plan
  for sensitive health data; "available on request" without a named mechanism is the
  plan reviewers reject.
- **Privacy and ethics notes.** The disclosure-avoidance steps the team will apply, the
  consent language that covers sharing, and the items that need legal review. The plan
  marks these; it does not decide them.

The FAIR principles (findable, accessible, interoperable, reusable) are the quality
bar the sections aim at, and funder policies increasingly check plans against them.

## Deciding open versus controlled

The decision follows the disclosure risk of the data, not the team's enthusiasm.
Aggregate or synthetic derivatives can be open; record-level health data usually lands
in controlled access with documented de-identification review; free-text responses
often stay closed with the reason stated. Writing the reasoning into the plan is what
turns a restriction into a defensible position rather than an apology. Consent matters
before the data exist: participants' forms must have described sharing in terms that
match the plan, which is why the privacy notes section asks the question at design
time.

## Common failure modes

- "Available from the corresponding author" as an access mechanism.
- Deposit promised for data whose consent language never mentioned sharing.
- No data dictionary, so the deposit is a folder of unlabeled columns.
- Retention and preservation left unstated, so nothing is preserved.

## Integration with other skills

The De-identification Checklist carries out the review this plan schedules, the Survey
Design Checklist shapes the survey data the plan documents, and the Publication Ethics
Checklist aligns the journal's data availability statement with the plan.
