# Java Observability rules

Select through `java_observability.md` in Active Rules, `java-observability` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Observability Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_observability.md + java-observability` pair even with list or stack selection.

## Required skills

- `java-observability`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Keep metric and Loki label cardinality bounded. Exclude secrets, payloads and private identifiers from telemetry under project policy.
- Preserve context within its actual lifetime and restore reused threads. Bound exporter queues and define failure behavior.
- Verify endpoint access and distinguish liveness from readiness. Telemetry failure must have an explicit effect on the application.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.
