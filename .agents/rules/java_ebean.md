# Java Ebean rules

Select through `java_ebean.md` in Active Rules, `java-ebean` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Ebean Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_ebean.md + java-ebean` pair even with list or stack selection.

## Required skills

- `java-ebean`
- `java-sql`
- `.agents/rules/java_sql.md`

## Engineering constraints

- Verify Query Bean generation and bytecode enhancement separately on every consumed output. An IDE plugin alone cannot prove a release build.
- Establish which database and transaction the ORM actually uses. Do not assume JPA or Spring transaction participation.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.
