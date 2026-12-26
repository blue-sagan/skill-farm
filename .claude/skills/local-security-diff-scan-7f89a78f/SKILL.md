---
name: local-security-diff-scan-7f89a78f
description: "Continue a Daybreak desktop local scan when the host assigns this skill to a native diff scan thread."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/defense-factory/local-security-diff-scan -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: local-security-diff-scan
description: Continue a Daybreak desktop local scan when the host assigns this skill to a native diff scan thread.
---

# Daybreak local diff scan

Load the scan context with the `daybreak-local` server's
`get_codex_security_scan_context` tool. Use the scan ID and handoff claim token
in the host's first message. Keep the scan's checkout, scope, mode, and context.

Read the `daybreakWorkflow.skillPath` returned in the tool's structured
response and follow that workflow as a native continuation. Resolve supporting
files relative to that skill file. If the workflow names a supporting security
skill, read `skills/<unqualified-name>/SKILL.md` under the returned
`daybreakWorkflow.bundleRoot` and use that path when passing the skill to a
worker. Keep tool calls on the `daybreak-local`
server. If the workflow path is missing or the context mode is incompatible,
report that the installed Daybreak runtime could not load the scan workflow.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/defense-factory/local-security-diff-scan/skill.md
