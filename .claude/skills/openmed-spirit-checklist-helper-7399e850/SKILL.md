---
name: openmed-spirit-checklist-helper-7399e850
description: "Governed medical education, research, and documentation skill for spirit checklist helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/spirit-checklist-helper/SKILL.md -->

# SPIRIT Checklist Helper

## Purpose

The trial protocol is the document that fixes what a trial will do before it does it,
and SPIRIT is the reporting standard that defines what a protocol must contain. This
skill drafts a section-by-section checklist from a trial summary so that protocol
writers can verify coverage while drafting, when items are cheap to add. It is an
educational and planning tool for trial teams and students; a completed draft is not an
ethics submission and not a regulatory approval.

## The 2025 statement replaces 2013

SPIRIT 2025 and CONSORT 2025 were published simultaneously in 2025 in five leading
medical journals, replacing SPIRIT 2013 and CONSORT 2010. The 2025 protocol checklist
is a 34-item minimum set; the updated pairing harmonizes protocol and results
reporting, and new protocols should be drafted against the 2025 statement, not the
2013 version still embedded in many institutional templates. Where an institution's
template predates 2025, the checklist draft should be reconciled against both, and the
reconciliation documented.

The companion CONSORT 2025 statement (30 items) governs the results reporting the
protocol anticipates. Writing the protocol against SPIRIT 2025 while planning the
report against CONSORT 2010 creates predictable gaps at publication time: outcomes,
analyses, and participant flow described differently than they were pre-specified.

## What the sections must nail down

The draft's section names follow the protocol's anatomy, and each has items that
protocols most often leave vague:

- **Administrative information**: registration number, versioned protocol with dates,
  funding, and the roles of sponsor and funders.
- **Methods**: eligibility with operational criteria, settings, the intervention and
  comparator described completely enough to replicate (the TIDieR logic), outcomes
  with measurement and timepoints, sample size assumptions, allocation sequence and
  concealment, and who is blinded to what.
- **Statistical methods**: the analyses for primary and secondary outcomes, and how
  interim looks and multiplicity are handled.
- **Ethics and dissemination**: consent procedures, safety reporting, and dissemination
  plans, including where results will be posted.

A protocol that cannot state its outcomes, analysis, and randomization mechanics in
the SPIRIT sections is not ready for registration, because registries ask for those
fields.

## Common failure modes

- **Checklist as afterthought**: completing the checklist at submission rather than
  drafting with it, which converts cheap fixes into author queries.
- **Registration-protocol mismatch**: outcomes or sample size differing between the
  registry entry and the protocol, a top cause of protocol-deviation criticism at
  publication.
- **Template lag**: institutional templates still citing SPIRIT 2013; the checklist
  draft should note which statement version it was built against.
- **Intervention vagueness**: "standard care" as comparator without describing it;
  TIDieR-style completeness is the fix.
- **Treating the draft as approval**: no checklist substitutes for ethics or regulatory
  review.

## Integration with other skills

The Statistical Analysis Plan Template fills the methods-statistical section in depth,
and the Missing Data Strategy Checklist supplies its missing data subsection. The
Plain-Language Trial Summary drafts the participant-facing text whose content must
match what this checklist verifies, and CONSORT 2025 governs the reporting the
protocol anticipates.
