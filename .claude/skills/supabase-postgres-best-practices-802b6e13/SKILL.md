---
name: supabase-postgres-best-practices-802b6e13
description: "Postgres performance optimization and best practices from Supabase. Use this skill when writing, reviewing, or optimizing Postgres queries, schema designs, or database configurations."
---

<!-- Imported from Megan catalogue. Original source: skills://plugins/supabase/supabase-postgres-best-practices -->

MEGAN RUNTIME ADAPTER: Imported ChatGPT workflow guidance only. Use it only when relevant and translate it to tools actually available in Megan and this user's authorized Composio connections. ChatGPT-only MCP actions, app sessions, local files, secrets, and browser controls are not automatically available. Never claim unavailable tools, request credentials in chat, or bypass Megan's shared policy, account isolation, approvals, and permissions.

---
name: supabase-postgres-best-practices
description: Postgres performance optimization and best practices from Supabase. Use this skill when writing, reviewing, or optimizing Postgres queries, schema designs, or database configurations.
license: MIT
metadata:
  author: supabase
  version: "1.1.1"
  organization: Supabase
  date: January 2026
  abstract: Comprehensive Postgres performance optimization guide for developers using Supabase and Postgres. Contains performance rules across 8 categories, prioritized by impact from critical (query performance, connection management) to incremental (advanced features). Each rule includes detailed explanations, incorrect vs. correct SQL examples, query plan analysis, and specific performance metrics to guide automated optimization and code generation.
---

# Supabase Postgres Best Practices

Comprehensive performance optimization guide for Postgres, maintained by Supabase. Contains rules across 8 categories, prioritized by impact to guide automated query optimization and schema design.

## When to Apply

Reference these guidelines when:
- Writing SQL queries or designing schemas
- Implementing indexes or query optimization
- Reviewing database performance issues
- Configuring connection pooling or scaling
- Optimizing for Postgres-specific features
- Working with Row-Level Security (RLS)

## Rule Categories by Priority

| Priority | Category | Impact | Prefix |
|----------|----------|--------|--------|
| 1 | Query Performance | CRITICAL | `query-` |
| 2 | Connection Management | CRITICAL | `conn-` |
| 3 | Security & RLS | CRITICAL | `security-` |
| 4 | Schema Design | HIGH | `schema-` |
| 5 | Concurrency & Locking | MEDIUM-HIGH | `lock-` |
| 6 | Data Access Patterns | MEDIUM | `data-` |
| 7 | Monitoring & Diagnostics | LOW-MEDIUM | `monitor-` |
| 8 | Advanced Features | LOW | `advanced-` |

## How to Use

Read individual rule files for detailed explanations and SQL examples:

```
references/query-missing-indexes.md
references/query-partial-indexes.md
references/_sections.md
```

Each rule file contains:
- Brief explanation of why it matters
- Incorrect SQL example with explanation
- Correct SQL example with explanation
- Optional EXPLAIN output or metrics
- Additional context and references
- Supabase-specific notes (when applicable)

## References

- https://www.postgresql.org/docs/current/
- https://supabase.com/docs
- https://wiki.postgresql.org/wiki/Performance_Optimization
- https://supabase.com/docs/guides/database/overview
- https://supabase.com/docs/guides/auth/row-level-security


---
Available file URIs for this installed plugin skill. Use these exact URIs when reading files:

skills://plugins/supabase/supabase-postgres-best-practices/skill.md
skills://plugins/supabase/supabase-postgres-best-practices/references/_contributing.md
skills://plugins/supabase/supabase-postgres-best-practices/references/_sections.md
skills://plugins/supabase/supabase-postgres-best-practices/references/_template.md
skills://plugins/supabase/supabase-postgres-best-practices/references/advanced-full-text-search.md
skills://plugins/supabase/supabase-postgres-best-practices/references/advanced-jsonb-indexing.md
skills://plugins/supabase/supabase-postgres-best-practices/references/conn-idle-timeout.md
skills://plugins/supabase/supabase-postgres-best-practices/references/conn-limits.md
skills://plugins/supabase/supabase-postgres-best-practices/references/conn-pooling.md
skills://plugins/supabase/supabase-postgres-best-practices/references/conn-prepared-statements.md
skills://plugins/supabase/supabase-postgres-best-practices/references/data-batch-inserts.md
skills://plugins/supabase/supabase-postgres-best-practices/references/data-n-plus-one.md
skills://plugins/supabase/supabase-postgres-best-practices/references/data-pagination.md
skills://plugins/supabase/supabase-postgres-best-practices/references/data-upsert.md
skills://plugins/supabase/supabase-postgres-best-practices/references/lock-advisory.md
skills://plugins/supabase/supabase-postgres-best-practices/references/lock-deadlock-prevention.md
skills://plugins/supabase/supabase-postgres-best-practices/references/lock-short-transactions.md
skills://plugins/supabase/supabase-postgres-best-practices/references/lock-skip-locked.md
skills://plugins/supabase/supabase-postgres-best-practices/references/monitor-explain-analyze.md
skills://plugins/supabase/supabase-postgres-best-practices/references/monitor-pg-stat-statements.md
skills://plugins/supabase/supabase-postgres-best-practices/references/monitor-vacuum-analyze.md
skills://plugins/supabase/supabase-postgres-best-practices/references/query-composite-indexes.md
skills://plugins/supabase/supabase-postgres-best-practices/references/query-covering-indexes.md
skills://plugins/supabase/supabase-postgres-best-practices/references/query-index-types.md
skills://plugins/supabase/supabase-postgres-best-practices/references/query-missing-indexes.md
skills://plugins/supabase/supabase-postgres-best-practices/references/query-partial-indexes.md
skills://plugins/supabase/supabase-postgres-best-practices/references/schema-constraints.md
skills://plugins/supabase/supabase-postgres-best-practices/references/schema-data-types.md
skills://plugins/supabase/supabase-postgres-best-practices/references/schema-foreign-key-indexes.md
skills://plugins/supabase/supabase-postgres-best-practices/references/schema-lowercase-identifiers.md
skills://plugins/supabase/supabase-postgres-best-practices/references/schema-partitioning.md
skills://plugins/supabase/supabase-postgres-best-practices/references/schema-primary-keys.md
skills://plugins/supabase/supabase-postgres-best-practices/references/security-privileges.md
skills://plugins/supabase/supabase-postgres-best-practices/references/security-rls-basics.md
skills://plugins/supabase/supabase-postgres-best-practices/references/security-rls-performance.md
