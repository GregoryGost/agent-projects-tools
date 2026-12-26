# Java SQL rules

Select through `java_sql.md` in Active Rules, `java-sql` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java SQL Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_sql.md + java-sql` pair even with list or stack selection.

## Required skills

- `java-sql`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Check the actual server, driver and transaction state before choosing dialect syntax or retry scope. Preserve the project's database assessment gates.
- Parameterize values, allowlist structural SQL and release owned cursors and connections. Keep one transaction on its actual managed resource.
- Bound pool demand across replicas. A lost commit response has an unknown outcome until reconciled.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.
