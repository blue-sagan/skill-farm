---
name: openmed-health-equity-impact-checklist-7fcb33c0
description: "Governed medical education, research, and documentation skill for health equity impact checklist. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/health-equity-impact-checklist/SKILL.md -->

# Health Equity Impact Checklist

## Purpose

Programs and studies that look neutral on average are rarely neutral in effect: access,
uptake, and benefit are distributed across social groups, and an intervention that
helps the well-connected most can widen the gaps it was funded to close. This skill
drafts a health equity impact checklist for a research study or program so that teams
surface these distributional questions at design time, when they are cheap to act on.
It is a planning and education tool for public health researchers and program planners.

## What the checklist asks, section by section

- **Population considerations.** Who is the program for, and which groups within that
  population are systematically less likely to be reached or served? The PROGRESS-Plus
  convention names the equity-relevant characteristics to check: place of residence,
  race, ethnicity, culture, and language; occupation; gender and sex; religion;
  education; socioeconomic status; social capital; plus plus-placeholders for
  characteristics relevant to the context (age, disability, and others where they
  matter for the program).
- **Access and barriers.** The practical frictions that distribute unevenly:
  transportation, cost, scheduling, digital access, language, disability access, and
  the trust a community has in the offering. A barrier checklist that names only cost
  misses the barriers that actually bind.
- **Data and measurement.** Whether the data plan can even see inequity: which social
  determinants are collected, whether outcomes will be reported disaggregated by
  relevant groups, and whether the sample sizes support that disaggregation. Disaggregated
  reporting raises privacy questions (small cells can identify people), which the
  checklist asks teams to resolve with suppression rules decided in advance.
- **Community engagement.** Whether affected communities have a voice in design,
  delivery, and interpretation, and at which stage engagement happens. Engagement after
  the design is locked is consultation, not co-design.
- **Evaluation.** Whether the evaluation plan can detect a widening or narrowing gap:
  subgroup comparisons specified in advance, and an explicit criterion for what the
  program will do if it finds that it is widening them.

## Designing so the gap can be seen

An equity assessment fails silently when the data cannot support it. Three design
commitments make the difference: collect the social variables the framework names at
enrollment (not later by linkage alone); power and plan for disaggregated reporting
rather than promising it in the limitations; and pre-specify the subgroup comparisons,
because post hoc subgroup equity findings carry the same weight as any other
unplanned analysis, which is to say very little. For systematic reviews, PROGRESS-Plus
serves the same role on the evidence side: describing which equity dimensions the
included studies reported, and which they ignored.

## Common failure modes

- **Equity as a paragraph**: a limitations-section mention with no design consequence.
- **Aggregation blindness**: reporting only overall averages when the data could have
  been disaggregated.
- **Engagement theater**: a community advisory board convened after key decisions.
- **Unplanned small cells**: promising disaggregation without a suppression rule,
  which creates either a privacy risk or an empty promise.
- **No response plan**: the evaluation could find a widening gap, but no one has
  decided what happens then.

## Integration with other skills

The Public Health Indicator Table Builder drafts the structured tables that
disaggregated monitoring feeds, and the Quality Improvement Aim Statement Builder
carries equity questions into QI projects through its measures and balancing sections.
Both sit in the Public Health and Epidemiology category alongside this checklist, and
the Healthcare AI Safety Checklist applies the same distributional questions to
algorithmic tools through its population and equity section.
