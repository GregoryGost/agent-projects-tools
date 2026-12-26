---
name: java-ebean
description: "Use for Ebean ORM enhancement and Query Beans, transactions, lazy loading and generated SQL."
---

# Java Ebean

Check the Java Ebean Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_ebean.md + java-ebean` pair even with list or stack selection. Apply `java_ebean.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-sql`
- `.agents/rules/java_sql.md`

## Workflow

1. Match runtime, annotation processor and enhancer versions to the selected Ebean release and JDK.
2. Trace a changed property through generated queries, enhanced entities, bound connection, SQL and result materialization.
3. Use a fresh build and the actual packaged runtime. Exercise insert, dirty update, fetch paths and rollback on the selected engine.

## Focused references

- [Generation and enhancement](references/generation.md)
- [Queries and transactions](references/queries.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Remove a property and check for stale generated accessors after incremental compilation.
- Force rollback around combined JDBC and Ebean writes. Verify neither persists if atomicity is claimed.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-gradle`, `jvm-proguard`, `spring-framework` only for matching tasks when independently enabled and dependency-valid.
