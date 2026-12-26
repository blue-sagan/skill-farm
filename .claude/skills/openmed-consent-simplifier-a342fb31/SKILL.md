---
name: openmed-consent-simplifier-a342fb31
description: "Governed medical education, research, and documentation skill for consent simplifier. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/consent-simplifier/SKILL.md -->

# Consent Form Simplifier

## Purpose

This skill rewrites research consent language into plainer language without changing its
meaning. The output is a draft for the ethics, clinical, or governance team: the skill
flags what it changed, what it preserved, and which terms need a human decision. It is a
readability tool, not a legal tool.

## The 2025-2026 context

Two developments changed how consent simplification should be approached:

1. **Dynamic consent.** The literature and practice around dynamic consent models (where
   participants control granular permissions over time) matured through 2025-2026. The
   practical implication: consent language is increasingly expected to explain options
   and updates, not just a one-time grant. Simplified language should support that.

2. **The European Health Data Space (EHDS).** The EHDS Regulation (adopted 2025) creates a
   framework for secondary use of health data in the EU. Consent language in European
   research now interacts with EHDS secondary-use provisions, which are complex and still
   being implemented through 2026 and beyond. This skill flags jurisdiction-specific terms
   such as "secondary research purposes" and "applicable law" for legal review rather than
   resolving them itself.

## The non-negotiable rules

1. Never remove risk information. If the original says "risk of bleeding, infection, and
   death", the simplification must keep all three.
2. Never change consent scope. If the consent covers specific procedures or data uses, the
   simplification must not broaden or narrow them.
3. Never add or remove legal obligations. The simplification is a translation, not an edit
   of the agreement.
4. Flag, never decide. Anything uncertain goes into flagged_terms for human review.

## How to use this skill

1. Paste one paragraph or section at a time. Simplifying a whole form in one pass risks
   losing meaning.
2. Provide the jurisdiction when you know it. This changes which terms get flagged.
3. Review the flagged terms with the ethics, legal, or governance team.
4. Compare the simplified version against the original to confirm nothing was lost.

## Reading level

The skill estimates a reading level from the output and targets grade 6-8 by default when
a target is not given. Reading level estimates are approximations: they measure surface
features (word length, sentence length), not comprehension. Treat them as a starting point
and test with actual readers where possible.

## Common failure modes

- **Risk removal**: dropping or softening risk information. This is the most serious
  failure and the reason the preserve-risk rule exists.
- **Scope drift**: narrowing or broadening what the participant is consenting to.
- **Jargon replacement without verification**: swapping a technical term for a plainer one
  that means something different (for example, "withdrawal" in a treatment context).
- **Deciding instead of flagging**: resolving a legal question in the output rather than
  listing it for human review.

## Integration with other skills

The Consent Simplifier is part of the Clinical Trial Literacy Pack alongside the
Eligibility Parser and the Plain-Language Trial Summary. In that workflow it handles the
consent communication piece while the other skills handle trial information.
