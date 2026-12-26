---
name: openmed-pico-extractor-e2dc4494
description: "Governed medical education, research, and documentation skill for pico extractor. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/pico-extractor/SKILL.md -->

# PICO Extractor

## Purpose

The PICO Extractor converts free-text research abstracts, protocol excerpts, or clinical
questions into a structured object containing the population, intervention, comparator, and
outcome, plus study design, setting, and timeframe when they are present. It is the first
step in most evidence synthesis workflows: a review question must be explicit before a search
strategy can be built, and the search strategy must be explicit before screening begins.

## When to use this skill

- You are drafting a systematic review protocol and need to formalize the review question.
- You are building a screening form and need to define what counts as population,
  intervention, comparator, and outcome.
- You are constructing a literature matrix and need consistent extraction across studies.
- You are teaching evidence-based medicine and need worked examples of question formulation.

## When not to use this skill

- You need a clinical answer for an individual patient. This skill does not interpret
  patient data and is not a substitute for clinical judgment.
- The text contains identifiable patient information. Do not paste PHI into any tool.

## Framework selection

PICOT is the default framework and is appropriate for quantitative questions about
interventions. For other question types, switch the framework input:

- **PEO** (population, exposure, outcome) for questions about risk factors or exposures.
- **SPIDER** (sample, phenomenon of interest, design, evaluation, research type) for
  qualitative and mixed-method questions. SPIDER maps to the PICO keys as sample to
  population, phenomenon of interest to intervention, design to study design, evaluation
  to outcome, and research type to notes.

The choice of framework changes what the extractor looks for. If you extract a qualitative
question with PICOT you will get a comparator of null and a note that SPIDER fits better.
That is correct behavior, not a bug.

## Extraction rules

1. Ground every element in the source text. If the text does not state an element, the
   element is null, not a guess.
2. Distinguish stated from implied. A question that reads "how does X compare with Y" implies
   a comparison even when the design is not named. Put the implication in notes.
3. Preserve the level of specificity of the source. If the source says "adults over 60",
   do not write "elderly". If it says "patients with type 2 diabetes", do not write
   "diabetics".
4. List missing elements explicitly. Review teams use this field to decide whether a
   question is answerable and whether a full-text screen is needed.
5. Keep the output machine-readable. The JSON feeds directly into screening tools and
   evidence tables, so the values should be stable strings, not prose.

## Worked examples

### Example 1: simple trial abstract

Input:

> We reviewed randomized trials of low-dose aspirin for primary prevention of
> cardiovascular events in adults over 60.

The population is adults over 60, the intervention is low-dose aspirin, the outcome is
primary prevention of cardiovascular events, and the design is randomized trials. The
comparator is not stated and should be null, with a note that this is a common gap in
trial abstracts.

### Example 2: clinical question with comparator

Input:

> In patients with heart failure with reduced ejection fraction, how does
> sacubitril/valsartan compare with enalapril for reducing cardiovascular mortality?

Here the comparator is explicit (enalapril). The question format implies a trial but does
not state the design, so study_design is null and the note explains the implication.

### Example 3: qualitative study

Input:

> A qualitative study exploring the experience of telemedicine follow-up among rural
> patients with diabetes.

PICOT produces a workable object, but the note should recommend SPIDER for the eventual
review because qualitative evidence does not fit the intervention-comparison frame.

## Common failure modes

- **Overreading**: adding a comparator because one is implied in a review abstract. Use the
  notes field instead.
- **Normalizing language**: converting "adults over 60" into "elderly" or "type 2 diabetes"
  into "diabetics". Preserve the source.
- **Skipping missing_elements**: the field exists so that screening teams can see at a
  glance what a source does not tell them.
- **Ignoring framework mismatch**: extracting a qualitative study with PICOT and stopping.
  The note recommending SPIDER is part of the deliverable.

## Integration with other skills

The output of this skill feeds the PubMed Search Builder (terms for population and
intervention become search concepts) and the Data Extraction Table Generator (columns for
PICO elements). The Evidence Synthesis Pack chains these three skills into one workflow.
