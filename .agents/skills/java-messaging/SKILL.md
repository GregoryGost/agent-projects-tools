---
name: java-messaging
description: "Use for Java message delivery and replay safety, inbox, outbox, backpressure and quarantine."
---

# Java Messaging

Check the Java Messaging Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_messaging.md + java-messaging` pair even with list or stack selection. Apply `java_messaging.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-concurrency`
- `.agents/rules/java_concurrency.md`

## Workflow

1. Draw each persist, publish, delivery, effect, acknowledgement and crash point. Identify who can repeat the operation.
2. Select the smallest mechanism that proves the required delivery semantics. Specify key scope, ordering and concurrency across replicas.
3. Exercise concurrent duplicates, consumer crash, lost acknowledgement, poison payload and recovery after downtime. Check durable effect counts and backlog.

## Focused references

- [Inbox, outbox and external effects](references/atomicity.md)
- [Retries, quarantine and drain](references/recovery.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Let two consumers race on the same operation. Check that rollback cannot leave a permanent processed marker.
- Fail quarantine publication and verify the source is not silently discarded.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-sql`, `java-resilience`, `java-observability`, `java-service-e2e-testing` only for matching tasks when independently enabled and dependency-valid.
