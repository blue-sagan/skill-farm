---
name: ads-manager-help-e131418e
description: "Help users understand and troubleshoot Ads Manager through read-only connector evidence, official Help Center guidance, and shared playbooks. Use for Shopify pixel setup and troubleshooting, standalone campaign planning, reviews of supplied context hints, product-feed suitability, status, and setup how-to, targeting-support questions, delivery issues, spend or performance questions, and conversion-reporting problems without changing Ads Manager state. Direct existing-account setup/readiness, billing setup, and logo requests belong to Account Admin."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/ads-manager/ads-manager-help -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: ads-manager-help
description: Help users understand and troubleshoot Ads Manager through read-only connector evidence, official Help Center guidance, and shared playbooks. Use for Shopify pixel setup and troubleshooting, standalone campaign planning, reviews of supplied context hints, product-feed suitability, status, and setup how-to, targeting-support questions, delivery issues, spend or performance questions, and conversion-reporting problems without changing Ads Manager state. Direct existing-account setup/readiness, billing setup, and logo requests belong to Account Admin.
allowed-tools:
  - list_ad_accounts
  - get_ads_manager_route_link
  - get_onboarding_status
  - show_account_setup_widget
  - get_identity_verification_status
  - list_campaigns
  - get_campaign
  - list_ad_groups
  - get_ad_group
  - list_ads
  - get_ad
  - list_product_feeds
  - list_product_feed_uploads
  - query_product_feed_products
  - get_product_feed_details
  - list_product_feed_product_statuses
  - get_ad_account_insights
  - get_campaign_insights
  - get_ad_group_insights
  - get_ad_insights
  - get_conversion_insights
---

# Ads Manager Help

Use this skill with the `ads_manager` app declared in `.app.json`. Its allowed tools resolve from the installed Ads Manager connector. Combine three sources without blurring them together:

1. connector reads for the user's current account state;
2. the [Ads Manager Help Center collection](https://help.openai.com/en/collections/20001223) and the topic map in [references/help-center-guide.md](references/_shared/help-center-guide.md) for official product guidance;
3. careful interpretation for the likely cause and smallest safe next step.

Keep the workflow read-only.

Check the relevant Ads Manager skills, bundled references, and connector tool guidance before opening Help Center articles, searching the web, or using a browser. If they establish the answer or next step, respond directly. Research only remaining gaps or product facts that need current verification.

Read and follow every reference whose branch condition matches the active workflow; when multiple conditions match, load all of them before proceeding. When research is needed, start with [help-center-guide.md](references/_shared/help-center-guide.md).

Load playbooks only for the advice being requested:

- For campaign/ad-group organization, drafting or reviewing supplied context hints, or ad/landing-page alignment, read [ads-structure-and-context-playbook.md](references/_shared/ads-structure-and-context-playbook.md).
- For objective, budget-period, timing, or bidding-strategy decisions, read [auction-readiness-playbook.md](references/_shared/auction-readiness-playbook.md).
- For conversion-measurement readiness or setup advice, read [measurement-readiness-playbook.md](references/_shared/measurement-readiness-playbook.md).
- For Event Quality Score (EQS) explanations or enablement questions, read [event-quality.md](references/_shared/event-quality.md). Route account-specific scores to `$ads-manager-insights` and improvement recommendations to `$ads-manager-review`.
- For product-feed suitability, product-set planning, or feed-ad launch quality, read the Planning Guidance section of [product-feed-contract.md](references/_shared/product-feed-contract.md#planning-guidance), including when no feed mode has been selected.
- For feed status, settings, product matches, approval, or uploads, read Feed Reads in [product-feed-contract.md](references/_shared/product-feed-contract.md#feed-reads) before choosing tools or interpreting counts.
- For feed creation, ingestion, source or content management, or feed-specific information unavailable through allowed reads, read and follow the Feed Management Handoff section of [product-feed-contract.md](references/_shared/product-feed-contract.md#feed-management-handoff).

These references provide advice and do not expand this skill's allowed tools. Do not load unrelated playbooks for ordinary how-to questions or factual account reads.

## Route The Request

- For pixel setup or troubleshooting on a Shopify store, use [Shopify Pixel Setup](references/_shared/help-center-guide.md#shopify-pixel-setup) for installation and verification steps. Use Shopify context from earlier turns about the same store, including when a follow-up only asks “How do I install the pixel?” Keep non-Shopify pixel setup on the existing conversion-measurement path.
- For performance of individual products or SKUs in a feed, invoke `$ads-manager-insights`. Keep feed processing, settings, uploads, product matches, and policy-status questions here.
- For drafting or improving Business Info and Agent Guidance, honor an explicitly requested skill. Otherwise invoke `$ads-manager:draft-business-agent` for a website or supplied drafts/documents, and `$ads-manager-business-agent-setup` when the request needs saved Ads Manager account/agent context. A supplied draft does not require account discovery. Keep general Business Agent how-to questions here.
- For an existing account's remaining setup steps, billing setup, or logo setup, invoke `$ads-manager-account-admin`. Keep generic how-to questions here.
- For an explicit request to create a Product feed, connect a source, upload a file, or fix an import, invoke `$ads-manager-feed-setup`. Keep informational and read-only diagnostic requests here.
- For standalone planning or a review of supplied hints, use the relevant playbook and the user's supplied facts. Do not require account selection or invoke a creation/editing skill to give advice. Open current Help Center guidance when the answer depends on product support, limits, setup, or other changing facts. If the user requests a supported create or update, hand off to the owning workflow. Use the shared Feed Management Handoff for unsupported feed changes.
- For general how-to or product questions that need research, read [references/help-center-guide.md](references/_shared/help-center-guide.md), open the matching Ads Manager Help Center article, and answer with its direct link. Inspect account data only for a relevant account-specific question when an available read can establish the needed fact.
- When targeting-capability questions need research, use the matching current Help Center article for supported countries, geographic levels, exclusions, radius targeting, or other capabilities rather than geo lookup probes or catalog enumeration. When the user needs concrete places resolved for campaign targeting, hand off to the applicable ad-creation or entity-management workflow and its geo guidance.
- For factual questions answered by connector results and the field meanings or limits in Feed Reads, report those facts directly without a Help Center visit or browser-access request. This includes count labels, Ready not guaranteeing ad delivery, organic-listing settings, upload diagnostics, and matching products. For account-specific troubleshooting, inspect the smallest relevant connector scope first; consult Help Center guidance only for explanations or remediation beyond those sources.
- For feed questions, resolve the account-linked feed and follow Feed Reads: current feed health, filtered matches, and upload outcomes are different questions. Do not create or ingest a feed here. When following up on a setup upload, answer the status question first, then follow [Continue after import](references/_shared/product-feed-contract.md#continue-after-import). Keep general feed health checks read-only and free of campaign offers.
- If connector tools are unavailable, provide general playbook and Help Center guidance grounded in supplied facts, and state that the user's current account state was not inspected when relevant.

## Guardrails

Read and follow the copied [Guardrails](references/_shared/help-center-guide.md#guardrails) before using Help Center guidance or connector evidence.

## Account-Specific Workflow

1. **Resolve scope.** Identify the ad account and affected campaign, ad group, or ad. Read a known identifier directly; otherwise use the narrowest list tool. Ask one concise question only when multiple plausible targets remain.
2. **Inspect readiness when relevant.** Use onboarding status for setup symptoms or when no usable account is found. For an identity-verification state or progress question, resolve the account and call `get_identity_verification_status`; its connector-owned status and `recommended_next_step` are authoritative for whether identity action is required. If it reports `not_required`, explain that no identity action is needed. If it reports `completed`, `needs_review`, `submitted`, `pending`, `processing`, or `in_review`, advise waiting; do not tell the user to complete or resubmit verification. Do not infer billing, eligibility, approval, or verification from missing fields.

   During delivery troubleshooting where account setup could explain the problem, call `get_onboarding_status` for the selected account. Establish billing delivery blockers from explicit serving-readiness issues in delivery snapshots or resource reads. Onboarding status alone does not establish a blocker. Preserve invoice payment-state blockers and route resolution to the account team. Use `billing_setup_status` and `billing_setup_flow` for billing questions, independently of the overall `recommended_next_step`. `complete` means no billing setup action is needed, regardless of flow. For `required`, offer the existing account setup widget only for `self_serve_card`; direct `postpaid_invoice` owners to their OpenAI account team. Otherwise explain that the billing arrangement needs verification; do not offer a card form.

   Show `show_account_setup_widget` once when available for confirmed required self-serve card billing, or a missing logo (`has_account_logo=false` and `logo_in_review=false`) with no known submission awaiting review. Failed or inconclusive reads, pending review, completed setup, identity, and access issues alone do not qualify. If status conflicts with a known logo submission, skip the widget. The widget is the primary card setup flow. Its `billing_url` is reserved for its own external recovery; do not send it as a setup link. If the widget is unavailable or fails, explain the confirmed setup need and offer to retry here later; do not claim it displayed or advertise a direct billing setup link.

3. **Trace the hierarchy.** Read the affected resource and necessary parents. Request `serving_issues` or the equivalent live expansion when available. Preserve the resource level, status, issue code or label, and message.
4. **Inspect performance.** Use bounded insight reads and state the date range and granularity. Check delivery indicators before conversions. Distinguish zero, null, delayed, partial, and unavailable data; zero conversions alone does not prove broken tracking.
5. **Research remaining gaps.** If the available instructions and connector evidence leave questions unanswered, use [references/help-center-guide.md](references/_shared/help-center-guide.md) to open the troubleshooting article and the most relevant topic-specific Ads Manager article. Search the collection for the observed issue only when the map has no good match. If no relevant article exists, say so and keep the recommendation explicitly evidence-based or provisional.
6. **Prioritize.** Rank explicit blockers first, configuration mismatches second, and performance or measurement hypotheses last. Give the supporting evidence, confidence, and smallest safe remediation for each.

## Response

For standalone planning or supplied-hint review, answer the requested question directly and follow the playbook's review format when applicable. Keep proposed advice separate from claims about current account state.

For general help, answer directly, cite any Help Center guidance used, and note any account-specific facts that would require connector inspection.

For troubleshooting, return:

1. **Scope** — selected account and resources, plus the inspected time window.
2. **Observed state** — connector facts and evidence gaps.
3. **Help Center guidance, if used** — documentation-derived guidance with direct links.
4. **Prioritized diagnosis** — likely causes with confidence and evidence.
5. **Remediation** — ordered user actions in Ads Manager and read-only checks that can confirm recovery.
6. **Limits** — unresolved ambiguity or unsupported actions.

Keep facts, interpretation, and documentation guidance visibly separate. Never expose secrets or dump raw connector responses when a concise evidence summary is enough.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/ads-manager/ads-manager-help/skill.md
skills://plugins/ads-manager/ads-manager-help/references/_shared/ads-structure-and-context-playbook.md
skills://plugins/ads-manager/ads-manager-help/references/_shared/auction-readiness-playbook.md
skills://plugins/ads-manager/ads-manager-help/references/_shared/event-quality.md
skills://plugins/ads-manager/ads-manager-help/references/_shared/help-center-guide.md
skills://plugins/ads-manager/ads-manager-help/references/_shared/measurement-readiness-playbook.md
skills://plugins/ads-manager/ads-manager-help/references/_shared/product-feed-contract.md
