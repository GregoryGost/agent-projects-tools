# Spring JDBC rules

Select through `spring_jdbc.md` in Active Rules, `spring-jdbc` in Active Stack Profiles or the enabled profile with the exact pair. Check the Spring JDBC Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_jdbc.md + spring-jdbc` pair even with list or stack selection.

## Required skills

- `spring-jdbc`
- `java-sql`
- `.agents/rules/java_sql.md`
- `spring-framework`
- `.agents/rules/spring_framework.md`

## Engineering constraints

- Use the transaction-aware resource corresponding to the selected manager. Preserve exception classification and rollback semantics.
- Bound queries, list expansion, batch size and open streams. Distinguish no row, SQL NULL and multiple rows.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.
