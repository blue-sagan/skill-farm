---
name: openmed-plain-language-trial-summary-c0420baf
description: "Governed medical education, research, and documentation skill for plain language trial summary. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/plain-language-trial-summary/SKILL.md -->

# Plain-Language Trial Summary

## Purpose

Trial participants and the public meet clinical research through its summaries, and
those summaries are usually written in register that excludes the people they describe.
This skill drafts a plain-language summary of a trial from structured inputs: the
condition, the intervention, the purpose, and the phase. It is a drafting tool for
researchers and patient education teams; the draft is never public-facing until the
study team, ethics reviewers, and (where applicable) patient reviewers have approved
it.

## What a good plain-language summary does

The skill's structure follows the practices plain-language standards converge on.

- **One idea per sentence, active voice, common words.** "The trial compares the new
  medication with a placebo" survives; "a randomized, double-blind, placebo-controlled
  parallel-group design is employed" does not. Where a technical term is unavoidable
  (randomized, placebo), it is defined in the sentence that introduces it.
- **Purpose before procedure.** A reader decides whether to care before they decide
  whether to participate. The draft leads with what the trial wants to learn, not with
  its design vocabulary.
- **Honest uncertainty.** A trial is a question, not a promise. The draft keeps the
  verbs tentative ("is being tested", "researchers want to find out") and never
  states or implies benefit, because at recruitment the answer does not exist yet.
- **Voluntariness and reviewability.** Key points name that participation is voluntary
  and that risks and benefits are explained before any decision. These lines carry the
  summary's ethical weight; they are not filler.

## Regulatory context

Plain-language summaries are increasingly a legal requirement rather than a courtesy.
Under the EU Clinical Trials Regulation, trials must publish a summary for laypersons
with defined content, and the EU trial portal hosts them. Results summaries posted to
public registries must also include plain-language sections. A draft produced by this
skill can support those workflows, but the official summary lives with the sponsor and
the registry, and the skill's output says so.

## Testing and review

Understandability is measurable. The CDC Clear Communication Index scores materials
against plain-language practices, and the AHRQ PEMAT rates understandability and
actionability; teams that can, test the draft with members of the target audience and
revise. The draft's closing note (review by the study team and ethics or governance
reviewers before use) is part of the output precisely because the skill cannot know
the audience, jurisdiction, or review pathway.

## Common failure modes

- **Optimism creep**: describing a possibility as a benefit, or a hypothesis as an
  expected result.
- **Jargon residue**: acronyms and brand names that survive from the protocol draft.
- **False urgency or persuasion**: language that pressures participation; a summary is
  information, not recruitment copy.
- **Consistency drift**: numbers or claims that diverge from the registered protocol
  or the results report; the draft should never add facts the inputs did not supply.

## Integration with other skills

The SPIRIT Checklist Helper aligns the protocol content the summary must stay
consistent with, and CONSORT 2025 governs the results reporting that a results-time
summary must match. The Consent Simplifier, in the Patient Communication category,
covers the consent document itself; both are patient-facing R2 skills with the same
review-before-use rule.
