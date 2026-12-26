---
name: java-sql
description: "Use for JDBC transactions and SQL dialect behavior, HikariCP, PostgreSQL, MySQL and SQL Server."
---

# Java SQL

Check the Java SQL Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_sql.md + java-sql` pair even with list or stack selection. Apply `java_sql.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Identify the affected invariant, engine configuration, key constraints and transaction boundary. Read the actual query plan where authorized.
2. Trace acquisition, statements, batching, commit, rollback and error translation. Separate deadlock, serialization failure, timeout and network ambiguity.
3. Use independent sessions on the target engine for contention and recovery tests. Verify committed state, timing and pool recovery.

## Focused references

- [Statements, transactions and HikariCP](references/jdbc.md)
- [PostgreSQL](references/postgresql.md)
- [MySQL InnoDB](references/mysql.md)
- [Microsoft SQL Server (MSSQL)](references/sql-server.md)
- [Schema and deployment](references/migrations.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Race two conditional updates for the same key. Check affected row counts and the final invariant.
- Interrupt acknowledgement of commit in a disposable fixture. Prove reconciliation avoids a duplicate write.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-jdbc`, `spring-data-jpa`, `java-ebean`, `java-resilience`, `java-service-e2e-testing` only for matching tasks when independently enabled and dependency-valid.
