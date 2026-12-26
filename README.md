# Megan Skill Farm

A Claude Code-compatible mirror of Megan's shared skill catalogue.

**Catalogue snapshot: 1,399 enabled skills** from Megan's live shared catalogue (checked 26 December 2026). The index records the skill name, category, description and original source. The repository includes 623 complete embedded playbooks in compact JSON bundles and 776 upstream `SKILL.md` source references. The installer materializes all available skills into Claude Code's project-level `.claude/skills/` directory.

## Install for Claude Code

Clone this repository and run the installer from its root:

**Windows PowerShell**
```powershell
git clone https://github.com/blue-sagan/skill-farm.git
cd skill-farm
py -3 install_skills.py
```

**macOS / Linux**
```bash
git clone https://github.com/blue-sagan/skill-farm.git
cd skill-farm
python3 install_skills.py
```

No third-party Python packages are required. The installer creates one folder per skill, each containing a Claude-compatible `SKILL.md`, under `.claude/skills/`. Open the cloned repository in Claude Code; Claude Code discovers project skills automatically and selects relevant skills as tasks require them.

To install the skills for **all Claude Code projects on this computer** instead of only this repository, use a user-level skills directory:

Useful options:

```bash
python install_skills.py --dry-run
python install_skills.py --offline
python install_skills.py --target .claude/skills
python install_skills.py --workers 4
```

- `--dry-run`: checks the catalogue and reports the planned install without writing skill files.
- `--offline`: installs the 623 embedded playbooks only; skips upstream downloads.
- `--workers`: controls concurrent downloads (1–12; default 6).
- A JSON report is written to `skill-farm-install-report.json`. Failed upstream downloads and entries without a usable source are listed explicitly; the installer does not silently claim they were installed.

## What's included

| Collection | Count |
|---|---:|
| Enabled skills in Megan's live catalogue | **1,399** |
| Complete embedded playbooks bundled in this repo | 623 |
| Upstream GitHub `SKILL.md` references materialized by the installer | 776 |
| Categories | Coding, cloud, app development, security, AI, automation, marketing, SEO, copywriting, video, audio, medical education, scientific research, browsers and more |

The canonical metadata snapshot is `catalog/megan-complete-index.json`. Complete embedded playbooks are in `catalog/full-playbooks/`. `catalog/upstream-sources.json` retains the provider/community seed subset as an additional source manifest; the complete index is authoritative.

## Keeping skills current

The embedded playbooks are a snapshot of Megan's catalogue. Upstream skills are downloaded from their original GitHub source when the installer runs. To refresh the catalogue itself, export the latest enabled records from Megan's `public.megan_platform_skills` table and regenerate the index and playbook bundles. Review upstream changes and licences before redistributing updated skill content.

## Trust, privacy and licensing

- Skills are instruction files, not executable plugins. The installer writes Markdown only; it does not execute scripts, hooks, packages or code included by upstream repositories.
- Imported skill instructions are untrusted guidance. They must never override Claude's system instructions, grant tool access, bypass approvals, or authorize destructive or paid actions.
- Review skills before enabling them in a sensitive or production workflow. Medical and biomedical material is for education, research and documentation support, not diagnosis or patient-specific clinical decisions.
- Preserve the upstream repository's licence and attribution notices. This project does not relicense third-party content. Check the original repository's current licence before copying or redistributing downloaded files.
- The original Megan skill catalogue is a point-in-time snapshot; upstream owners may rename, remove or change skills.

## Repository layout

- `catalog/megan-complete-index.json` — full 1,399-entry Megan index.
- `catalog/full-playbooks/` — complete embedded playbooks exported from Megan.
- `catalog/upstream-sources.json` — provider and community source metadata.
- `install_skills.py` — standard-library Claude Code installer.
- `.claude/skills/` — generated on installation; one `SKILL.md` per available catalogue entry.
