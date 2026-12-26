---
name: spring-jdbc
description: "Use for Spring JDBC templates and transaction scope, JdbcClient, result mapping and batching."
---

# Spring JDBC

Check the Spring JDBC Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_jdbc.md + spring-jdbc` pair even with list or stack selection. Apply `spring_jdbc.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-sql`
- `.agents/rules/java_sql.md`
- `spring-framework`
- `.agents/rules/spring_framework.md`

## Workflow

1. Trace connection binding through the actual template and transaction entry point. Inspect generated SQL and bind types.
2. Choose the existing template or fluent client for the operation. Define row mapping, cardinality, update-count and failure contracts.
3. Exercise the deployed driver with empty input, duplicates, partial failures and rollback. Observe resources after short-circuiting a stream.

## Focused references

- [Template choice and binding](references/templates.md)
- [Transactions and streaming](references/transactions.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Feed an empty ID collection and a list above the driver's parameter limit. Verify defined behavior without a broad query.
- Trigger a constraint violation mid-batch and inspect durable rows from another connection.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-boot`, `java-testing` only for matching tasks when independently enabled and dependency-valid.
