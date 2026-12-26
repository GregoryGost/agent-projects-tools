# Java Redis rules

Select through `java_redis.md` in Active Rules, `java-redis` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Redis Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_redis.md + java-redis` pair even with list or stack selection.

## Required skills

- `java-redis`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Match connection ownership to the actual client API. Keep synchronous operations off nonblocking threads.
- Define atomicity, TTL, key scope and replay behavior per operation. Bound scans, pipelines and result size.
- Protect tenant data and credentials. No shared keyspace flush or unbounded production key scan.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.
