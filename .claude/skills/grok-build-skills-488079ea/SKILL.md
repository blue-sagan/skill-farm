---
name: grok-build-skills-488079ea
description: "Melyqra-curated guide based on official Grok documentation. Use when authoring, packaging, installing, or troubleshooting SKILL.md workflows in Grok Build or Grok coding agents."
---

<!-- Imported from Megan catalogue. Original source: https://docs.grok.com/build/agents-window/skills -->

# Grok Build skill packaging

Grok supports reusable `SKILL.md` instruction packages. Verify the current Grok surface and its official skills documentation before changing a project's skill layout.

## Project skill conventions

- A reusable skill is a directory containing a `SKILL.md` file with a concise name and description in YAML frontmatter.
- The current Grok Build documentation lists `.agents/skills/` and `.cursor/skills/` as project skill locations, and documents compatibility with Claude and Codex skill directories. Grok Terminal has its own `.grok/skills/` locations and may use additional configured skill paths.
- Keep each skill focused on one repeatable workflow. Put detailed reference files, scripts, and assets in sibling directories and reference them with relative paths.
- Make the description specific: state what the skill does and the tasks that should trigger it.
- Keep skills version-controlled when the project team should share them. Avoid overwriting a same-named local or user skill without checking which source has priority.

## Installation and validation

- Check the active Grok surface and the relevant directories before installing.
- For a repository-based skill, inspect the full source repository, copy the complete skill folder (not only the markdown if it relies on sibling references), and preserve any required scripts or assets.
- Validate frontmatter, directory naming, referenced files, and any executable scripts. Test skill discovery in the target Grok interface before claiming the skill is available.
- Use the official Grok plugin marketplace when the user asks to install a marketplace plugin; distinguish first-party xAI plugins from third-party marketplace entries.
- Do not assume a skill imported into Megan is automatically installed into a user's local Grok environment.

Official reference: https://docs.grok.com/build/agents-window/skills
