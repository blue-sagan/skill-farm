---
name: openmed-deidentification-checklist-7ca0fa55
description: "Governed medical education, research, and documentation skill for deidentification checklist. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/deidentification-checklist/SKILL.md -->

# De-identification Checklist

## Purpose

This skill generates a structured checklist for reviewing whether a text sample contains
protected health information (PHI) before the text is shared, reused, or published. It is
a training and review aid for research teams, not a legal tool and not a certification of
de-identification. The output organizes what a reviewer must check, flags specific concerns
found in the sample, and records recommendations that a human reviewer and, where required,
an institutional privacy office must confirm.

## The two HIPAA routes

In the United States, the HIPAA Privacy Rule recognizes two methods for de-identifying
health information (45 CFR 164.514):

- **Safe Harbor** (45 CFR 164.514(b)(2)) requires removal of 18 categories of identifiers,
  including names, geographic subdivisions smaller than a state, all date elements (except
  year) directly related to an individual, contact details, record numbers, health plan and
  account numbers, certificate and license numbers, device and vehicle identifiers, web and
  IP addresses, biometric identifiers, full-face images, and any other unique identifying
  number, characteristic, or code. Ages over 89 and dates indicating such an age must be
  aggregated into a single category of 90 or older.
- **Expert Determination** (45 CFR 164.514(b)(1)) requires a qualified statistical expert
  to determine that the risk of re-identification is very small, given the data and the
  context in which it will be used.

The checklist this skill produces is aligned with the Safe Harbor categories because they
are enumerable and teachable. It does not decide between the two routes; that decision
belongs to the institution.

## Jurisdictional scope

Safe Harbor and Expert Determination are US concepts. Under the GDPR (Regulation (EU)
2016/679), pseudonymised data (Article 4(5)) is still personal data, and Recital 26 states
that anonymised data falls outside the regulation only when re-identification is not
reasonably possible. A dataset that passes HIPAA Safe Harbor can therefore still be
personal data in Europe. The recommendations field of the checklist should always carry a
prompt to confirm the applicable jurisdictional standard, and this skill's limitations
state plainly that the two frameworks differ.

## Decision rules for the checklist

1. Treat free text as the highest-risk component. Structured fields can be dropped by name;
   narrative notes carry dates, ages, places, and rare characteristics incidentally.
2. Flag direct identifiers immediately and stop the review until they are removed or
   replaced. If a sample appears to contain real identifiers, the recommendation is to stop
   and escalate, not to continue editing.
3. Check indirect identifiers as a set. An admission date plus a postal code plus a rare
   diagnosis can re-identify a person even when every field looks harmless in isolation.
   NIST IR 8053 describes this combinatorial risk in detail.
4. Record residual risk, never zero risk. The safety notes of this skill state that
   re-identification risk cannot be eliminated, only reduced, and the checklist output
   should say the same.
5. Prefer synthetic data when the purpose is teaching, software testing, or demonstration.
   Synthetic data avoids most re-identification risk when it meets the fidelity needs of
   the task.

## What good output looks like

The output is a JSON object with three keys. `identifier_categories_to_check` lists the
categories that apply to the sample type, such as names, dates, contact information, and
record numbers. `flagged_concerns` names specific items in the sample that look like
identifiers, quoted or located precisely. `recommendations` gives next actions that a human
can verify, phrased as review steps rather than approvals. A good checklist never declares
a text de-identified; it records what was checked and what remains for human judgment.

## How to use this skill

Paste a synthetic or already de-identified text sample into the `text_sample` input. Read
the generated checklist, then walk through each category against the sample yourself. Use
the checklist to structure a second-reviewer pass, to train new staff on the identifier
categories, or to document what a review covered. Escalate to the institutional privacy
office or the data sharing agreement for the final decision; this skill supports that
decision, it does not make it.

## Common failure modes

- **Checking only structured fields**: free-text notes are where dates, places, and rare
  characteristics survive de-identification attempts.
- **Treating Safe Harbor as a guarantee**: removing 18 identifier categories reduces risk,
  it does not make re-identification impossible, and the GDPR analysis can still differ.
- **Reviewing identifiers in isolation**: combinations of quasi-identifiers carry risk
  that no single field reveals.
- **Letting the tool approve its own output**: the checklist is a review aid; a human with
  institutional authority owns the de-identification decision.
- **Pasting real PHI to test the tool**: test with synthetic samples such as Patient One,
  born 1970-01-01, MRN-000000. Never paste real patient data into any tool.

## Integration with other skills

The De-identification Checklist runs before data sharing steps in the registry: the
Synthetic Case Generator produces teaching material that should not need real PHI, and this
skill reviews text destined for sharing or publication. It appears in the Healthcare AI
Governance pack alongside the Healthcare AI Safety Checklist, where de-identification is
part of governance review. The Consent Simplifier is the upstream companion for plain
language consent content about data reuse, and the FHIR Resource Explainer covers the data
exchange formats that de-identified datasets often need to travel in.
