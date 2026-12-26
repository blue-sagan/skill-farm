---
name: microsoft-docs-azure-connector-namespace-57220b6a
description: "Microsoft (Azure documentation) skill for azure connector namespace. Use when designing, building, configuring, integrating, reviewing, debugging, securing, or deploying azure connector namespace or related APIs and services. Load the full source playbook when this specialist area is relevant."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/MicrosoftDocs/agent-skills/main/skills/azure-connector-namespace/SKILL.md -->

# Azure Connector Namespace Skill

This skill provides expert guidance for Azure Connector Namespace. Covers configuration. It combines local quick-reference content with remote documentation fetching capabilities.

## How to Use This Skill

> **IMPORTANT for Agent**: Use the **Category Index** below to locate relevant sections. For categories with line ranges (e.g., `L35-L120`), use `read_file` with the specified lines. For categories with file links (e.g., `[security.md](security.md)`), use `read_file` on the linked reference file

> **IMPORTANT for Agent**: If `metadata.generated_at` is more than 3 months old, suggest the user pull the latest version from the repository. If `mcp_microsoftdocs` tools are not available, suggest the user install it: [Installation Guide](https://github.com/MicrosoftDocs/mcp/blob/main/README.md)

This skill requires **network access** to fetch documentation content:
- **Preferred**: Use `mcp_microsoftdocs:microsoft_docs_fetch` with query string `from=learn-agent-skill`. Returns Markdown.
- **Fallback**: Use `fetch_webpage` with query string `from=learn-agent-skill&accept=text/markdown`. Returns Markdown.

## Category Index

| Category | Lines | Description |
|----------|-------|-------------|
| Configuration | L29-L32 | Configuring hosted MCP servers in Connector Namespace, including setup steps, connection settings, and runtime options for managing MCP server hosting. |

### Configuration
| Topic | URL |
|-------|-----|
| Configure hosted MCP servers in Connector Namespace | https://learn.microsoft.com/en-us/azure/connector-namespace/hosted-mcp-dev-guide |
