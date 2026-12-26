# Spring Data JPA rules

Select through `spring_data_jpa.md` in Active Rules, `spring-data-jpa` in Active Stack Profiles or the enabled profile with the exact pair. Check the Spring Data JPA Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_data_jpa.md + spring-data-jpa` pair even with list or stack selection.

## Required skills

- `spring-data-jpa`
- `java-sql`
- `.agents/rules/java_sql.md`
- `spring-framework`
- `.agents/rules/spring_framework.md`

## Engineering constraints

- Keep entity identity and equality stable. Keep persistence context use inside its supported transaction and thread scope.
- Verify emitted SQL, query counts and committed behavior. Distinguish flush, clear and commit.
- Preserve version and cache consistency for bulk or native writes. Do not rely on an open web session for correctness.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.
