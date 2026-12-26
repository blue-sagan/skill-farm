---
name: openmed-randomization-allocation-helper-d7cbdc3a
description: "Governed medical education, research, and documentation skill for randomization allocation helper. Uses OpenMedSkills risk classes and human-review requirements. Synthetic or public research data only; no PHI, real patient data, diagnosis, dosing, triage, or clinical decision-making. Clinical documentation drafts require qualified healthcare professional review. Source licence: CC-BY-4.0."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/salikkhann/openmedskills/main/dist/agent-skills/randomization-allocation-helper/SKILL.md -->

# Randomization Allocation Helper

## Purpose

The randomization section of a protocol is where trials are won and lost on paper.
The method, the concealment, and the implementation determine whether the final
comparison is fair. This skill drafts that section from the design and site
logistics, so the team writes the plan before the first participant is enrolled.

## What the section must state

- **Sequence generation.** The method (random number table, computer generator),
  the block structure if blocking is used, and the seed and software version for
  reproducibility. The plan must be detailed enough that a reader could
  reproduce it.
- **Allocation concealment.** The mechanism that keeps the next assignment hidden
  until it is used. Central or pharmacy-controlled randomization is the strong
  default; opaque sealed envelopes are the weak fallback that the draft flags.
- **Implementation.** Who generates the sequence, who enrolls, and who assigns.
  The person who enrolls must not be the person who holds the allocation list.
- **Blinding interplay.** The randomization section states when the list is
  released and the rule for unblinding requests, which the protocol's blinding
  section then details.

## How to use this skill

1. Describe the trial's arms, ratio, sample size, sites, and any factors that
   need balance.
2. Run the skill and review the recommended defaults against the team's
   capabilities (a small team may not have a web randomization service).
3. Resolve each open decision and write the section into the protocol.
4. Have the biostatistician confirm the described method matches the actual
   implementation plan.

## Common failure modes

- Specifying "randomized" without a method, which the review will reject.
- Using sealed envelopes in an open-label trial, where the envelope sequence is
  guessable from previous allocations.
- Stratifying on too many factors, which fragments the sample into empty cells.
- Leaving the unblinding rule out, which causes a protocol violation the moment
  anyone asks.

## Integration with other skills

The Protocol Outline Helper places the section in the full protocol. The Sample
Size Rationale Helper sets the numbers the design feeds the randomization plan,
and the Spirit Checklist Helper verifies the randomization items against SPIRIT
2025.
