---
name: openmed-medical-figure-builder-7d5bf4a7
description: "Governed medical education, research, and documentation skill for medical figure builder. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/medical-figure-builder/SKILL.md -->

# Medical Figure and Graph Builder

## Purpose

This skill generates code templates for figures that are common in medical research:
forest plots, Kaplan-Meier curves, PRISMA flow diagrams, CONSORT flow diagrams, study
design diagrams, bar charts, scatter plots, survival curves, and graphical abstracts. It
is for researchers who need to produce publication-quality figures but do not want to
write plotting code from scratch or who want a structured starting point.

## What this skill covers

- **Statistical graphs**: forest plots, funnel plots, Kaplan-Meier curves, bar charts,
  scatter plots, box plots, survival curves, cumulative incidence plots.
- **Flow diagrams**: PRISMA 2020 flow diagrams for systematic reviews, CONSORT flow
  diagrams for clinical trials.
- **Study design diagrams**: timelines, randomization schemas, cohort definitions.
- **Graphical abstracts**: single-panel visual summaries for journal graphical abstracts.
- **Diagrams**: mechanism diagrams, intervention diagrams, theoretical frameworks.

Each output includes a code template with synthetic placeholder data, design notes, data
requirements, and accessibility notes.

## Best practices encoded in this skill

1. **No data fabrication.** Code templates use synthetic placeholder data that the user
   replaces with their real results. This is stated explicitly in every output.
2. **Accessibility.** Colorblind-safe palettes, minimum font sizes, and contrast
   requirements are in every design_notes section.
3. **Journal compliance.** The output includes journal-specific notes when a journal
   style is provided.
4. **Honest scaling.** Axes start at zero for bar charts, log scales for ratio measures,
   and the y-axis starts at 0 for survival curves per standard recommendations.

## Tools and languages

The skill generates code for:

- **Python**: matplotlib, seaborn, plotly, statannotations
- **R**: ggplot2, survminer, forestplot, gridExtra
- **Graphviz**: DOT language for flow diagrams
- **SVG**: inline SVG for web-based figures and graphical abstracts
- **TikZ**: LaTeX-friendly diagram code
- **draw.io**: XML export for flow diagrams

## Common failure modes

- **Hardcoded values** that look like real data. The templates use synthetic values and
  label them as such.
- **Missing accessibility**. Output that does not address colorblind safety or font size.
- **Tool-specific assumptions** that might not work in the user's environment (for
  example, assuming a specific Python version or package).
- **Overdesigning graphical abstracts**: producing a layout that is visually complex but
  consumes the journal's graphic budget without adding clarity.

## Integration with other skills

The Medical Figure Builder pairs with the Evidence Synthesis skills (forest plots from
data extraction tables, PRISMA flow diagrams from screening numbers) and the Clinical
Trial Literacy skills (CONSORT flow diagrams from trial enrollment data). It is also
useful for the Medical Education Pack (diagrams for teaching materials, graphical
abstracts for student projects).
