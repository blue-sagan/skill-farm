---
name: choose-a-wordpress-skill-a0b54cb4
description: "Find and follow the step-by-step WordPress.com skills that the WordPress MCP server publishes. Use when the user is new or asks what they can do with WordPress.com, or asks for one of these tasks on a WordPress.com or Jetpack site - an SEO or AI search check, an accessibility check, a launch check, alt text, image optimisation, a domain check, a security and health check, proofreading, text that sounds less like AI, a newsletter, a privacy policy, a design change, a refresh of older posts, a review of user access, or a tidy-up of categories and tags. Also use when the user names a WordPress skill that this plugin does not list."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/app-6a2b62fd753c8191bcff02ac79b54c6b/choose-a-wordpress-skill -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: choose-a-wordpress-skill
description: Find and follow the step-by-step WordPress.com skills that the WordPress MCP server publishes. Use when the user is new or asks what they can do with WordPress.com, or asks for one of these tasks on a WordPress.com or Jetpack site - an SEO or AI search check, an accessibility check, a launch check, alt text, image optimisation, a domain check, a security and health check, proofreading, text that sounds less like AI, a newsletter, a privacy policy, a design change, a refresh of older posts, a review of user access, or a tidy-up of categories and tags. Also use when the user names a WordPress skill that this plugin does not list.
---

# Choose a WordPress skill

The WordPress MCP server publishes the WordPress.com skills. This plugin does not bundle them, so a change to a skill on the server needs no new plugin version. ChatGPT loads this skill only for the tasks in its description, or when the user names a skill.

## Steps

1. Call the `docs` tool with `{"topics":["skill/wordpress"]}`. It lists each published skill with its `skill/<slug>` ID and when to use it.
2. Find the skill whose description matches the request. When the user names a skill, match its title. If several match, use each one.
3. Load the skill with `docs`, for example `{"topics":["skill/post-and-page-seo"]}`, and follow its steps.
4. If no skill matches, continue with the WordPress tools.

## Rules

- When the request matches a skill, load the skill before the first tool call of the task. The skill can change which tools to use and in which order.
- For a simple read or one change that matches no skill, such as a list of sites or posts, use the WordPress tools directly.
- A change to an existing post or page also needs the `edit-content` guide: call `docs` with `{"topics":["edit-content"]}`.
- When a skill tells you to load another skill, load it with `docs` at that step.
- To create or edit block markup, also follow the `edit-wordpress-block-content` skill of this plugin.
- If the `docs` tool is not available, tell the user that the WordPress skills are not available now, then continue with the WordPress tools.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/app-6a2b62fd753c8191bcff02ac79b54c6b/choose-a-wordpress-skill/skill.md
