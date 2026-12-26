---
name: java-nats-jetstream
description: "Use for Java NATS and JetStream delivery semantics, jnats, pull consumers, acknowledgements and drain."
---

# Java NATS and JetStream

Check the Java NATS and JetStream Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_nats_jetstream.md + java-nats-jetstream` pair even with list or stack selection. Apply `java_nats_jetstream.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-messaging`
- `.agents/rules/java_messaging.md`

## Workflow

1. Identify subjects, permissions, stream, storage, replicas, retention, deduplication and durable consumer ownership.
2. Map jnats dispatch or pull execution to available capacity, ack deadlines, redelivery and shutdown.
3. Exercise duplicate publication, late completion, consumer restart, exhausted delivery and reconnect. Verify effect cardinality and consumer progress.

## Focused references

- [Core, JetStream and publication](references/delivery.md)
- [Pull, acknowledgements and redelivery](references/consumers.md)
- [Exhaustion and lifecycle](references/operations.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Set processing longer than the first redelivery window in a fixture and observe overlapping deliveries.
- Exhaust deliveries with the advisory observer offline. Verify how the missed event and payload can be recovered.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-resilience`, `java-observability`, `java-service-e2e-testing` only for matching tasks when independently enabled and dependency-valid.
