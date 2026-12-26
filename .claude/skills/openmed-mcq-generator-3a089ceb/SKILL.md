---
name: openmed-mcq-generator-3a089ceb
description: "Governed medical education, research, and documentation skill for mcq generator. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/mcq-generator/SKILL.md -->

# Medical Education MCQ Generator

## Purpose

The Medical Education MCQ Generator produces draft multiple-choice questions for medical
education from a topic or learning objective. The output is a structured JSON item set
with stems, options, a keyed response, an explanation, and the learning objective each
item serves. Every item is a draft for educator review: the skill writes assessment
material, it does not certify it. Items describe fictional educational scenarios, and
the skill never advises on the care of a real patient.

## How to use this skill

1. Supply a topic, a difficulty level (basic, intermediate, or advanced), and an
   optional question count. A learning objective phrased as an observable behavior
   ("explain the mechanism of...", "interpret the finding of...") produces a sharper
   draft than a bare topic word.
2. Review each draft against the item-writing standards below. Expect to rewrite stems,
   replace distractors, and occasionally discard the item.
3. Verify the key. A second reviewer should be able to defend the keyed answer against
   every distractor without reading the explanation field.
4. Route the set through institutional peer review before any use in assessment.
5. After administration, run item analysis (difficulty and discrimination indices) and
   feed the results back into item revision.

## Clinical vignette stems

Strong items open with a focused clinical vignette: the age of a fictional patient, the
presenting concern, its duration, and only the context needed to answer the question.
The stem ends with a lead-in that states the task unambiguously ("Which of the following
best explains the finding?"). Vignettes move an item up the cognitive ladder described
in Bloom's taxonomy, from recall of an isolated fact to application of knowledge in a
stated situation, and basic-science items benefit from the same treatment: embed the
mechanism in a scenario rather than asking for a definition. Identifying details, when
an item needs them at all, use synthetic placeholders (for example Patient One, born
1970-01-01) or are omitted entirely; real records and real identifiers never enter item
writing.

## Single-best-answer format

The default format is the single-best-answer item used by the National Board of Medical
Examiners: a vignette stem, five options, exactly one keyed answer, and options that are
homogeneous (all mechanisms, all findings, all next steps within the educational
scenario). Options are grammatically parallel with the stem and sorted logically
(alphabetically when there is no natural order) so that key position carries no signal.
Avoid "all of the above", "none of the above", and options that are subsets of one
another. Each item carries its learning objective so that the examination blueprint can
be audited after drafting.

## Distractors and testwiseness cues

Distractors are drawn from documented misconceptions and common reasoning errors, not
invented absurdities; a distractor no informed candidate would select measures nothing.
The item-writing literature gives recurring rules: keep options similar in length and
detail, because the longest and most qualified option is usually the key; avoid
repeating distinctive wording from the stem in the keyed option only; avoid clang
associations between the stem and the key; and avoid double negatives, which measure
reading endurance rather than knowledge. The generator can flag these patterns, but the
educator owns the final judgment on every option.

## Blueprinting to learning objectives

A question set is only as good as its match to the curriculum. Map every item to an
explicit learning objective, then assemble the set so that objectives are covered in
proportion to their teaching weight and difficulty levels are distributed deliberately
rather than by accident. Within a programmatic assessment system, MCQ results are one
data point among many; they are interpreted over time and in combination with other
evidence of competence, never as a standalone verdict. The learning_objective field in
the output exists to make that mapping explicit and checkable.

## Common failure modes

- **Vague stems**: a generic question ("Which of the following is true of X?") that
  tests recall of trivia instead of application in a scenario.
- **Giveaway distractors**: implausible options, or one option conspicuously longer and
  more qualified than the rest, so the key is findable without knowledge.
- **Ambiguous keys**: two defensible answers. Reviewer disagreement before
  administration detects this, and it is a mandatory rewrite.
- **Cue-driven items**: repeated stem wording in the key, clang associations, or
  grammatical mismatches that leak the answer.
- **Treating drafts as finished items**: skipping educator review, key verification, or
  item analysis. The output is a first draft by definition.

## Integration with other skills

The generator sits in the Medical Education Pack with the Synthetic Case Generator and
the OSCE Station Generator. A synthetic case produced by the Synthetic Case Generator
can be the source vignette for a parallel item set, and the OSCE Station Generator can
assess the same learning objective at the bedside so that written and clinical
assessment stay aligned. Explanations that cite evidence can be framed with the PICO
Extractor before they quote a trial. When an item bank is reviewed for scenario
diversity and fairness, the Health Equity Impact Checklist provides a structured
worksheet.
