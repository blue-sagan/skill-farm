---
name: verify-fix-03e01475
description: "Use only when the user explicitly requests verification that a security fix remediates a reported vulnerability. Do not invoke automatically while implementing fixes, reviewing ordinary code changes, or running tests. Do not use for non-security fixes, candidate finding validation, or full repository scans."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/defense-factory/verify-fix -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: verify-fix
description: Use only when the user explicitly requests verification that a security fix remediates a reported vulnerability. Do not invoke automatically while implementing fixes, reviewing ordinary code changes, or running tests. Do not use for non-security fixes, candidate finding validation, or full repository scans.
---

<!-- Generated from the pinned Codex Security SDK by scripts/csc-desktop-sdk/build.sh. -->

# Run the bundled verify-fix workflow

Use the Daybreak plugin root containing this skill. In one shell command, run:

```sh
<daybreak-plugin-root>/scripts/launch_codex_security_mcp --skill-path verify-fix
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

skills://plugins/defense-factory/verify-fix/skill.md
