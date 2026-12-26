---
name: spring-data-jpa
description: "Use for Spring Data JPA repositories and persistence contexts, fetch plans, locking and flush."
---

# Spring Data JPA

Check the Spring Data JPA Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_data_jpa.md + spring-data-jpa` pair even with list or stack selection. Apply `spring_data_jpa.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-sql`
- `.agents/rules/java_sql.md`
- `spring-framework`
- `.agents/rules/spring_framework.md`

## Workflow

1. Trace repository calls to the persistence unit and the actual SQL. Determine new versus detached state and the owning association side.
2. Choose a fetch strategy per use case, limit rows, and handle writes, flushes and version checks explicitly.
3. Use realistic data cardinalities, clear the first-level cache and test competing writers with separate transactions.

## Focused references

- [Identity and transaction state](references/entities.md)
- [Queries and projections](references/queries.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Compare SQL counts for one and many roots. Check page cardinality with a to-many association.
- Update a row using bulk DML while a managed copy exists. Check for stale reads and lost updates.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-boot-testing`, `java-data-contracts`, `jvm-proguard` only for matching tasks when independently enabled and dependency-valid.
