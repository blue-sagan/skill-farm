---
name: openmed-health-literacy-reviewer-93b5d689
description: "Governed medical education, research, and documentation skill for health literacy reviewer. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/health-literacy-reviewer/SKILL.md -->

# Health Literacy Reviewer

## Purpose

Patient-facing text fails when it reads like the methods section of a paper. This
skill reviews such text against plain language principles, flags the specific
issues (long sentences, jargon, passive voice, missing actions), and proposes
plain rewrites, so the review is a checklist rather than a feeling.

## What the review does

- **Flags the concrete issues.** Long sentences, jargon, impersonal
  constructions, and instructions without actions. Each flag names the problem
  in the actual text.
- **Proposes plain rewrites.** A rewrite that keeps the meaning in short,
  reader-first sentences.
- **Names the strengths.** Plain language review is not only about problems;
  noting what already works keeps good text from being rewritten into mush.
- **Provides the review notes.** The principles behind the flags: one idea per
  sentence, the reader's point of view, say the action, and test with teach-back.

## How to use this skill

1. Paste the patient-facing text. Never real patient identifiers.
2. Review the flagged issues and decide which to address.
3. Use the rewrites as starting points, then adjust to the institution's voice.
4. Test the result with teach-back before it reaches readers.

## Common failure modes

- Rewriting good plain text into something that sounds "more professional",
  which is backwards.
- Flagging every passive sentence without checking whether the active form is
  actually clearer.
- Improving readability while keeping the clinical content unreviewed.

## Integration with other skills

The Teach-Back Script Writer verifies that a rewritten instruction is
understood. The Plain Language Summary Writer produces the initial draft that
this reviewer then checks. The Consent Form Drafter applies the same principles
to consent language.
