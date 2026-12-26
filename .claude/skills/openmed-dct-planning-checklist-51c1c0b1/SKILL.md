---
name: openmed-dct-planning-checklist-51c1c0b1
description: "Governed medical education, research, and documentation skill for dct planning checklist. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/dct-planning-checklist/SKILL.md -->

# Decentralized Trial Planning Checklist

## Purpose

Decentralized trials trade site walls for a mesh of apps, couriers, home nurses, and
local laboratories. Each substitution solves a participant burden and creates a
coordination surface where things quietly go wrong: an unanswered consent question, a
wearable stream nobody pre-specified an analysis for, a safety event with no reachable
human. This skill reviews a DCT or hybrid plan and drafts the readiness checklist in
four layers. It is a planning and education tool; regulatory determinations stay with
the sponsor's advisors.

## The four layers

- **Participant-facing.** Remote consent works when it is a conversation, not a PDF:
  the checklist asks how questions are answered before signing and how comprehension
  is checked. Direct-to-participant shipping needs chain of custody and temperature
  records. Digital exclusion is a design fact: participants without devices or
  connectivity need a documented alternative route, or the study's population claim
  narrows to match.
- **Data flows.** Every stream (ePRO, wearable, home nursing note, local laboratory)
  has a versioned instrument, a defined raw-versus-derived boundary, and an analysis
  plan written before the data arrive. Identity mapping between local laboratories and
  the sponsor must never expose identifiers to third-party platforms; the checklist
  asks for the mapping's architecture, not just its existence.
- **Oversight and safety at distance.** The escalation path for a safety report that
  arrives through an app at 2 a.m., the response-time expectations, remote source-data
  review agreed with sites, and training and delegation standards for home nursing
  visits. Distance is not an excuse for slow safety routes; it is a reason to write
  them down.
- **Regulatory readiness.** The authorities converged on allowing decentralized
  elements with conditions: FDA's final DCT guidance (2023, with later
  clarifications), EU CTR provisions with national variations, and ICH E6(R3)'s
  risk-based, technology-enabled oversight. The checklist asks the plan to map its
  elements to the applicable guidance and to state which elements are decentralized,
  because terminology differs between authorities.

## Common failure modes

- Consent that is legally valid and practically uncomprehended.
- Wearable data collected at cost with no pre-specified analysis and no firmware
  version control.
- A safety route that assumes the participant will call the site, when the site is
  three hundred kilometers away.
- Vendor contracts that accidentally make a third party a data controller.

## Integration with other skills

The SPIRIT Checklist Helper aligns the protocol sections, the Statistical Analysis
Plan Template carries the wearable and ePRO analysis plans, the Healthcare AI Safety
Checklist applies where an algorithm sits in the data flow, and the Data Sharing Plan
Builder covers the streams' eventual deposit.
