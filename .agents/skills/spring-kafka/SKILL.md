---
name: spring-kafka
description: "Use for Spring Kafka listener container semantics, acknowledgements, retry topics and DLT recovery."
---

# Spring Kafka

Check the Spring Kafka Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_kafka.md + spring-kafka` pair even with list or stack selection. Apply `spring_kafka.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-kafka`
- `.agents/rules/java_kafka.md`
- `spring-framework`
- `.agents/rules/spring_framework.md`

## Workflow

1. Inspect container factory, deserializers, concurrency, poll configuration, listener return type and effective AckMode.
2. Trace failure before deserialization, during processing, on commit and on recovery publication. Identify which component controls redelivery.
3. Verify offsets, headers, attempt counts, DLT write outcome and partition ordering on a compatible broker.

## Focused references

- [Listener and acknowledgement semantics](references/listeners.md)
- [Blocking and nonblocking recovery](references/retry.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Fail the first record while later work completes. Verify missing acknowledgements and recovery after restart.
- Reject DLT writes and check whether the configured recoverer actually propagates the failure.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-boot`, `spring-boot-testing`, `java-resilience` only for matching tasks when independently enabled and dependency-valid.
