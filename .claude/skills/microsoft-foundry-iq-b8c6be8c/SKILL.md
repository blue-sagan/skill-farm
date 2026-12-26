---
name: microsoft-foundry-iq-b8c6be8c
description: "Microsoft (SDKs and Foundry) skill for foundry iq. Use when designing, building, configuring, integrating, reviewing, debugging, securing, or deploying foundry iq or related APIs and services. Load the full source playbook when this specialist area is relevant."
---

<!-- Imported from Megan catalogue. Original source: https://raw.githubusercontent.com/microsoft/skills/main/.github/plugins/foundry-iq-skills/skills/foundry-iq/SKILL.md -->

## Intent routing

Failures first; one route. Ask if unclear.
Diagnose before setup or quality; relevance needs proven freshness.

| Intent | Load |
|---|---|
| Graphs or ontologies | `workflows/graph/graph.md` |
| Other Search requests | [Azure AI Search documentation](https://learn.microsoft.com/en-us/azure/search/), using [context](references/context-resolution.md) and the shared rules below |

Use official documentation and shared guidance for Search requests.
Cleanup follows [shared safety](references/safety-and-idempotency.md#scenario-cleanup).

## Shared rules

Read [HTTP](references/http-contract.md), [versions](references/api-version-policy.md), [safety](references/safety-and-idempotency.md); return [handoff](references/output-contract.md). Resolve/reuse `managementApiVersion`/`dataApiVersion` before requests.
For errors, provisioning/429, or private access/DNS/connectivity, use [errors](references/error-taxonomy.md), [limits](references/limits-and-capacity.md) and [networking](references/networking.md).

For protected content, source access, or permission changes, load the matching
[source security section](references/source-security.md).
Keep caller, Search outbound identity, and end-user authorization distinct.
Entra/least privilege/reuse; approve billable/permission/network/production/destructive/credential/data-movement. No data/secrets.
