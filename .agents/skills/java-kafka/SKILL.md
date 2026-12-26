---
name: java-kafka
description: "Use for Apache Kafka producers and consumer groups, offset commits, rebalances and transactions."
---

# Java Kafka

Check the Java Kafka Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_kafka.md + java-kafka` pair even with list or stack selection. Apply `java_kafka.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-messaging`
- `.agents/rules/java_messaging.md`

## Workflow

1. Inspect key serialization, producer retries, broker durability, consumer group, assignment and explicit offset policy.
2. Trace records from poll to bounded execution and per-partition progress. Handle revoked or lost ownership and partition reassignment.
3. Exercise a slow record, out-of-order completion, rebalance, restart and failed publication. Verify no skipped work and bounded duplicates.

## Focused references

- [Producer and transaction boundaries](references/producer.md)
- [Consumer group progress](references/consumer.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- For offsets 40, 41 and 42, finish 40 and 42 first. A commit must not skip 41.
- Finish a task from the previous assignment after reassignment. Verify its completion cannot move the new cursor.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-kafka`, `java-observability` only for matching tasks when independently enabled and dependency-valid.
