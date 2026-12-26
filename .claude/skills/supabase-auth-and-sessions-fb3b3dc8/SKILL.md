---
name: supabase-auth-and-sessions-fb3b3dc8
description: "Review Supabase Auth identity, JWT claims, sessions, recovery, OAuth, and account lifecycle security."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/vibe-code-security-reviewer/supabase-auth-and-sessions -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: supabase-auth-and-sessions
description: Review Supabase Auth identity, JWT claims, sessions, recovery, OAuth, and account lifecycle security.
---

# Supabase Auth and Sessions

Check SSR client usage, `getUser` versus untrusted session assumptions, cookie flags, token expiry and refresh, logout, recovery, OAuth redirect allowlists, email verification, MFA, anonymous users, user deletion, stale JWT claims, and session revocation. Never use user-editable metadata for authorization. For strict revocation requirements, validate the session lifecycle on sensitive operations.


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/vibe-code-security-reviewer/supabase-auth-and-sessions/skill.md
