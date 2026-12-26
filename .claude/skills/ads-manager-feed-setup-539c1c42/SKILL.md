---
name: ads-manager-feed-setup-539c1c42
description: "Set up or resume an Ads Manager Product feed. Use when the advertiser asks to create a feed, connect a hosted URL or SFTP source, upload a catalog file, or fix a feed import."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/ads-manager/ads-manager-feed-setup -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: ads-manager-feed-setup
description: Set up or resume an Ads Manager Product feed. Use when the advertiser asks to create a feed, connect a hosted URL or SFTP source, upload a catalog file, or fix a feed import.
allowed-tools:
  - list_ad_accounts
  - get_ads_manager_route_link
  - list_campaigns
  - list_product_feeds
  - create_product_feed
  - get_product_feed_hosted_url
  - preview_product_feed_hosted_url
  - connect_product_feed_hosted_url
  - preview_product_feed_file
  - upload_product_feed_file
  - get_product_feed_upload_diagnostic_preview
  - get_product_feed_sftp_access
  - set_product_feed_sftp_ssh_key
  - enable_product_feed_sftp_uploads
  - list_product_feed_uploads
  - get_product_feed_details
---

# Ads Manager Feed Setup

## Resolve the account and feed

- Resume at the earliest incomplete step. Keep the confirmed account, feed, source choice, and successful writes. Use [Feed Management Handoff](references/_shared/product-feed-contract.md#feed-management-handoff) and follow [write safety](references/_shared/write-safety.md) before changing anything.
- Resolve the selected account with `list_ad_accounts` when needed. If there is no account and the advertiser wants to create one, invoke `$ads-manager-onboarding` and resume with the returned account. Preserve the [feed setup handoff state](references/_shared/handoff-state.md#feed-setup) and any pending campaign proposal.
- Use `list_product_feeds` to verify an existing target, including on resumption or account switch. Resolve ambiguous names with the advertiser. An empty list can support a proposal to create a new feed. Preserve an explicitly requested existing feed and resolve a failed or incomplete list before changing it.
- Check live availability for the current step before collecting its inputs. Use exact-action discovery when a required action schema is not loaded. Use `get_ads_manager_route_link(route_kind="feeds")` for the selected account when a step requires Ads Manager. See the shared contract for fallbacks.

## Choose the source and create the feed if needed

Use the requested source or one established by the conversation. When the advertiser is choosing, briefly describe hosted HTTPS URL, CSV attachment, and SFTP, noting any option that needs Ads Manager. Add this optional note alongside the choices:

> If you sell on Shopify, you can sync your catalog directly through the [ChatGPT Shopify integration](https://apps.shopify.com/chatgpt?utm_source=ads_manager_connector&utm_medium=chat&utm_campaign=feed_setup).

Continue with the advertiser’s chosen source. When they choose Shopify, use the integration link for setup and check `list_product_feeds` when they return. Verify the account-linked Shopify feed before using it for a campaign. Shopify manages its own catalog sync.

For a requested new Product feed, confirm the account, display name, and any selected countries, then call `create_product_feed` with a stable idempotency key. Use its returned `feed_id` for later steps. Reuse the exact approved body and key if an ambiguous create needs to be retried. Continue with source setup after creation succeeds.

## Import products

### Hosted URL

1. Read the feed’s settings with `get_product_feed_hosted_url`. For password-protected URLs or sources with saved credentials, use the Ads Manager handoff.
2. Preview the advertiser’s public HTTPS CSV URL and show the sample and actionable issues. Confirm the selected feed, URL, and Once or Daily cadence before calling `connect_product_feed_hosted_url` once. Capture the latest feed upload history before starting the fetch.
3. Report a rejected fetch start separately from the saved configuration. For an unconfirmed start, check history before offering another fetch. Use a single new source-matching history row as a likely match. When multiple rows could match or history is delayed, report the uncertainty.

### CSV attachment

1. Before asking for an attachment, state the **20 MiB** limit and offer hosted URL or SFTP for larger files. Reuse the advertiser’s existing attachment if available. Preview it with `preview_product_feed_file` and show actionable sample issues before upload.
2. Confirm the selected account, feed, and exact attachment, then call `upload_product_feed_file`. Use the returned `upload_id` to follow the upload. If the result is unconfirmed, check the feed’s history and wait until the previous outcome is clear before offering a retry.
3. Use `get_product_feed_upload_diagnostic_preview` for affected rows when upload history includes the required diagnostic code and field. Explain the concrete fixes and confirm the corrected file before uploading it.

### SFTP

1. Verify the existing account-linked feed and use `get_product_feed_sftp_access` before changing access. Disabled can mean paused access or missing credentials. Verify login through the advertiser's transfer. For Shopify or hosted URL source changes, and for password setup or reset, use the Ads Manager handoff.
2. If access is already enabled, use the returned state. To resume disabled access, confirm the target and the request, then call `enable_product_feed_sftp_uploads`. If credentials are required, explain the requirement before proposing any change. To set or replace an SSH key, ask for the **public** key. Confirm the exact change, including that it replaces the existing key and disables password login, then call `set_product_feed_sftp_ssh_key`. Read back access after a write and before considering a retry.
3. Show the returned host, port, username, and upload path. Record feed-scoped upload history before the advertiser transfers the file in their own SFTP client. Match the new SFTP upload using the feed, upload ID, and timing. Ask for transfer timing if more than one row could match.

## Verify the import and continue

Use feed-scoped upload history to report receipt, processing status, accepted and rejected rows, and returned issues for the identified upload. Use `get_product_feed_details(include=["counts"])` for the distinct whole-feed Ready count. Label pending processing and unavailable counts explicitly. If an import failed, explain the supported correction and resume from that step after confirmation.

After reporting the result, follow [Continue after import](references/_shared/product-feed-contract.md#continue-after-import), including after a corrected upload. Carry the [feed setup handoff state](references/_shared/handoff-state.md#feed-setup) into the next step.

Example after a successful import with no linked campaign and verified counts:

> Your upload imported 1,240 products. The Summer collection feed now has 1,215 Ready products. Want me to put together a campaign using this feed for you to review?


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/ads-manager/ads-manager-feed-setup/skill.md
skills://plugins/ads-manager/ads-manager-feed-setup/references/_shared/handoff-state.md
skills://plugins/ads-manager/ads-manager-feed-setup/references/_shared/product-feed-contract.md
skills://plugins/ads-manager/ads-manager-feed-setup/references/_shared/write-safety.md
