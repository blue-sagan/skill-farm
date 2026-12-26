---
name: threat-model-visualize-9efda2b4
description: "Turn an existing threat model into an interactive architecture and threat-path explorer. Resolve simple requests for a target's last scan; do not perform a new assessment."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/defense-factory/threat-model-visualize -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: threat-model-visualize
description: Turn an existing threat model into an interactive architecture and threat-path explorer. Resolve simple requests for a target's last scan; do not perform a new assessment.
---

<!-- Generated from the pinned Codex Security SDK by scripts/csc-desktop-sdk/build.sh. -->

# Run the bundled threat-model-visualize workflow

Use the Daybreak plugin root containing this skill. In one shell command, run:

```sh
<daybreak-plugin-root>/scripts/launch_codex_security_mcp --skill-path threat-model-visualize
```

On Windows, use the `launch_codex_security_mcp.cmd` launcher with the same
arguments. Read the returned `skillPath`, resolve references and helper scripts
relative to the returned `bundleRoot`, and follow the workflow. For cross-skill
references, use the corresponding workflow under `bundleRoot/skills/`.
Use only the Daybreak tools already enabled for this thread. If the workflow
requires a tool or native scan context that is unavailable, explain the
limitation; for a new scan, direct the user to New Scan in Daybreak. Do not
start a second server or use the extracted MCP server directly. When finished,
clean up only the returned `scratchDirectory`.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/defense-factory/threat-model-visualize/skill.md
