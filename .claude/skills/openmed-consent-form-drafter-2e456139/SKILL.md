---
name: openmed-consent-form-drafter-2e456139
description: "Governed medical education, research, and documentation skill for consent form drafter. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/consent-form-drafter/SKILL.md -->

# Consent Form Drafter

## Purpose

A consent form is the written record of what a participant was told, and ethics
committees read it the way auditors read a ledger: every risk the protocol names
must appear, and nothing may appear that the protocol does not support. This skill
drafts the scaffold of that form from a protocol summary, so the study team argues
about the facts while the structure is already in place.

## What the scaffold does

- **Covers the elements that recur across consent frameworks.** Invitation and
  purpose, procedures with time demands, risks and discomforts, benefits, options,
  confidentiality, voluntariness, contacts, and the signature block. The 2018 US
  Common Rule's eight basic elements and the Helsinki and CIOMS expectations map
  onto the same skeleton, which is why the scaffold works across jurisdictions as
  a starting point.
- **Keeps every claim traceable.** Each section prompts for content that the
  protocol summary must support. The open_items list collects the facts the team
  has not decided, so nothing is invented at the writing desk.
- **Flags the language traps.** "Minimal risk" is an ethics-committee term, not a
  participant sentence. "De-identified" needs an explanation. A consent form that
  reads like a methods section fails the reader it exists for.

## How to use this skill

1. Write a plain protocol summary: what happens, for how long, how often, what is
   stored, who sees it.
2. Run the skill and review the sections list against the institution's required
   elements.
3. Resolve every open item before drafting section text.
4. Draft each section in first person addressed to the participant, in the team's
   own words.
5. Have a second reader test the draft with the Consent Simplifier's plain-language
   lens before submission.

## Common failure modes

- A form that lists risks the protocol does not mention, or omits one the protocol
  does.
- Research language left in ("randomization", "de-identified", "adverse events")
  without plain explanations.
- A form written as one dense paragraph instead of short labeled sections.
- The withdrawal rule left vague, which later becomes a dispute about participant
  data.

## Integration with other skills

The Protocol Outline Helper produces the study facts this scaffold fills in. The
Consent Simplifier and the Health Literacy Reviewer provide the plain-language
pass, the Plain Language Summary Writer covers results sharing, and the Ethics
Submission Checklist carries the form into the submission package.
